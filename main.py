"""Agente de IA simples com memória e ferramentas.

Este exemplo foi feito do zero para mostrar os blocos principais de um agente:
1) Memória curta de conversas
2) Planejamento básico (decisão de ferramenta)
3) Execução de ferramentas
4) Resposta final para o usuário

Para usar com modelo de linguagem real, defina OPENAI_API_KEY e OPENAI_MODEL.
Sem chave, ele roda em modo local (heurístico) para fins de aprendizado.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from dataclasses import dataclass, field
from typing import Callable
from urllib import request
from urllib.error import HTTPError, URLError


@dataclass
class Message:
    """Representa uma mensagem de conversa."""

    role: str
    content: str
    timestamp: str = field(default_factory=lambda: dt.datetime.now().isoformat(timespec="seconds"))


class Memory:
    """Memória de curto prazo do agente."""

    def __init__(self, max_messages: int = 20) -> None:
        self.max_messages = max_messages
        self._messages: list[Message] = []

    def add(self, role: str, content: str) -> None:
        self._messages.append(Message(role=role, content=content))
        if len(self._messages) > self.max_messages:
            self._messages = self._messages[-self.max_messages :]

    def as_prompt(self) -> str:
        history = []
        for msg in self._messages:
            history.append(f"[{msg.timestamp}] {msg.role.upper()}: {msg.content}")
        return "\n".join(history)


class ToolBox:
    """Catálogo de ferramentas que o agente pode chamar."""

    def __init__(self) -> None:
        self._tools: dict[str, Callable[[str], str]] = {
            "hora_atual": self._current_time,
            "somar": self._sum_numbers,
            "eco": self._echo,
        }

    def list_tools(self) -> list[str]:
        return list(self._tools.keys())

    def run(self, name: str, argument: str) -> str:
        tool = self._tools.get(name)
        if not tool:
            return f"Ferramenta '{name}' não encontrada."
        return tool(argument)

    @staticmethod
    def _current_time(_: str) -> str:
        now = dt.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        return f"Agora são {now}."

    @staticmethod
    def _sum_numbers(argument: str) -> str:
        try:
            numbers = [float(x.strip()) for x in argument.split(",") if x.strip()]
            if not numbers:
                return "Envie números separados por vírgula. Ex: 10, 20, 3.5"
            total = sum(numbers)
            return f"Soma = {total}"
        except ValueError:
            return "Não consegui somar. Use apenas números separados por vírgula."

    @staticmethod
    def _echo(argument: str) -> str:
        return f"Você disse: {argument}"


class LLMClient:
    """Cliente simples para API compatível com OpenAI Chat Completions."""

    def __init__(self) -> None:
        self.api_key = os.getenv("OPENAI_API_KEY", "").strip()
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")

    def available(self) -> bool:
        return bool(self.api_key)

    def chat(self, system_prompt: str, user_prompt: str) -> str:
        if not self.available():
            return self._local_fallback(user_prompt)

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.2,
        }

        req = request.Request(
            url=f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with request.urlopen(req, timeout=30) as response:
                body = json.loads(response.read().decode("utf-8"))
                return body["choices"][0]["message"]["content"]
        except (HTTPError, URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
            return f"Falha ao consultar o modelo remoto ({exc}). Usando fallback local: {self._local_fallback(user_prompt)}"

    @staticmethod
    def _local_fallback(user_prompt: str) -> str:
        """Fallback simples para o agente funcionar sem API."""
        low = user_prompt.lower()
        if "hora" in low:
            now = dt.datetime.now().strftime("%H:%M")
            return f"(fallback) A hora atual é {now}."
        if "oi" in low or "olá" in low:
            return "(fallback) Oi! Como posso te ajudar hoje?"
        return "(fallback) Entendi. Posso responder perguntas, fazer contas e usar ferramentas básicas."


class AIAgent:
    """Agente principal: memória + decisão + execução + resposta."""

    def __init__(self) -> None:
        self.memory = Memory()
        self.tools = ToolBox()
        self.llm = LLMClient()

    def _choose_tool(self, user_text: str) -> tuple[str | None, str]:
        text = user_text.lower().strip()

        if "que horas" in text or "hora" in text:
            return "hora_atual", ""

        if "soma" in text or "somar" in text:
            # pega tudo após ':' como argumento, ou tenta usar a frase toda
            argument = user_text.split(":", maxsplit=1)[-1].strip()
            return "somar", argument

        if text.startswith("eco"):
            argument = user_text[3:].strip()
            return "eco", argument

        return None, ""

    def respond(self, user_text: str) -> str:
        self.memory.add("user", user_text)

        tool_name, tool_arg = self._choose_tool(user_text)
        tool_result = ""
        if tool_name:
            tool_result = self.tools.run(tool_name, tool_arg)
            self.memory.add("tool", f"{tool_name}({tool_arg}) -> {tool_result}")

        system_prompt = (
            "Você é um agente de IA didático e objetivo. "
            "Use o histórico e o resultado da ferramenta, quando existir, "
            "para responder em português de forma clara."
        )

        user_prompt = (
            f"Histórico:\n{self.memory.as_prompt()}\n\n"
            f"Ferramentas disponíveis: {', '.join(self.tools.list_tools())}\n"
            f"Resultado da ferramenta atual: {tool_result or 'nenhum'}\n\n"
            f"Pergunta atual: {user_text}"
        )

        answer = self.llm.chat(system_prompt=system_prompt, user_prompt=user_prompt)
        self.memory.add("assistant", answer)
        return answer


def main() -> None:
    print("Agente de IA iniciado! (digite 'sair' para encerrar)\n")
    agent = AIAgent()

    while True:
        user_text = input("Você: ").strip()
        if user_text.lower() in {"sair", "exit", "quit"}:
            print("Agente: Até mais! 👋")
            break
        if not user_text:
            print("Agente: Digite alguma mensagem para eu responder.")
            continue

        response = agent.respond(user_text)
        print(f"Agente: {response}\n")


if __name__ == "__main__":
    main()
