import argparse
import secrets
import string


def build_charset(
    use_uppercase: bool,
    use_lowercase: bool,
    use_digits: bool,
    use_symbols: bool,
) -> str:
    """Monta o conjunto de caracteres com base nas opções selecionadas."""
    charset = ""

    if use_uppercase:
        charset += string.ascii_uppercase
    if use_lowercase:
        charset += string.ascii_lowercase
    if use_digits:
        charset += string.digits
    if use_symbols:
        charset += "!@#$%&*()-_=+[]{};:,.?"

    if not charset:
        raise ValueError("Selecione pelo menos um tipo de caractere para gerar a senha.")

    return charset


def generate_password(length: int, charset: str) -> str:
    """Gera uma senha segura com o comprimento desejado."""
    if length < 4:
        raise ValueError("O tamanho mínimo da senha é 4 caracteres.")

    return "".join(secrets.choice(charset) for _ in range(length))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Gerador de senhas seguras em Python")
    parser.add_argument("--length", type=int, default=12, help="Tamanho da senha (padrão: 12)")
    parser.add_argument("--symbols", action="store_true", help="Inclui símbolos na senha")
    parser.add_argument(
        "--no-uppercase",
        action="store_true",
        help="Remove letras maiúsculas",
    )
    parser.add_argument(
        "--no-lowercase",
        action="store_true",
        help="Remove letras minúsculas",
    )
    parser.add_argument("--no-digits", action="store_true", help="Remove números")
    parser.add_argument("--no-symbols", action="store_true", help="Remove símbolos")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    use_uppercase = not args.no_uppercase
    use_lowercase = not args.no_lowercase
    use_digits = not args.no_digits

    # --symbols habilita; --no-symbols força desabilitar
    use_symbols = args.symbols and not args.no_symbols

    charset = build_charset(use_uppercase, use_lowercase, use_digits, use_symbols)
    password = generate_password(args.length, charset)

    print("Senha gerada:")
    print(password)


if __name__ == "__main__":
    main()
