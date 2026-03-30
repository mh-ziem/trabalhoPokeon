from src.services import MaquinaPokemon


def main():
    cadeia = input("Digite a cadeia de elementos (ex: Te | Fa | Ag | Fo | Dr): ")

    maquina = MaquinaPokemon(cadeia)

    if not maquina.validar_sintaxe():
        print("Sintaxe inválida.")
        return

    print("Sintaxe válida.")
    print(f"Tokens identificados: {maquina.elementos}")

    if maquina.validar_transicoes():
        print("A cadeia é válida na máquina de estados.")
    else:
        print("A cadeia possui transição inválida.")


if __name__ == "__main__":
    main()