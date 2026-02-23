# Agente de IA em Python (do zero)

Este projeto mostra uma implementação **do zero** de um agente de IA simples, com:

- Memória de curto prazo da conversa
- Seleção de ferramentas (hora, soma, eco)
- Integração opcional com API compatível com OpenAI
- Fallback local quando não há chave de API

## Requisitos

- Python 3.10+

## Como executar

```bash
python3 main.py
```

## Como usar com modelo real (opcional)

Defina variáveis de ambiente:

```bash
export OPENAI_API_KEY="sua_chave"
export OPENAI_MODEL="gpt-4o-mini"
# opcional, para provedores compatíveis
export OPENAI_BASE_URL="https://api.openai.com/v1"
python3 main.py
```

## Exemplos de comandos

- `que horas são?`
- `somar: 10, 20, 3.5`
- `eco teste rápido`

## Estrutura

- `main.py`: implementação completa do agente.
