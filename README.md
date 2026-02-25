# Projeto Python para GitHub: Gerador de Senhas 🔐

Um projeto simples e útil para publicar no GitHub: um gerador de senhas seguras em Python com interface de linha de comando (CLI) e testes automatizados.

## Funcionalidades

- Gera senhas com comprimento customizável.
- Permite incluir/excluir:
  - letras maiúsculas
  - letras minúsculas
  - números
  - símbolos
- Validação de parâmetros com mensagens claras de erro.
- Compatível com Python 3.10+.

## Estrutura

```text
.
├── main.py
├── tests/
│   └── test_main.py
└── README.md
```

## Como executar

```bash
python3 main.py --length 16 --symbols
```

### Exemplos

Senha padrão (12 caracteres, com letras e números):

```bash
python3 main.py
```

Senha só com letras minúsculas:

```bash
python3 main.py --length 20 --no-uppercase --no-digits --no-symbols
```

## Rodando os testes

```bash
python3 -m unittest discover -s tests -v
```

## Ideias para evoluir

- Adicionar opção para copiar senha para área de transferência.
- Expor como API com FastAPI.
- Publicar no PyPI como pacote instalável.

---
Se quiser, eu também posso transformar esse projeto em uma versão web (com HTML/CSS/JS) para ficar ainda mais “portfólio”.
