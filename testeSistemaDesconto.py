def calcular_desconto():
    # A indentação padrão é de 4 espaços
    print("=== SISTEMA DE DESCONTOS v1.0 (QA TEST) ===")

    try:
        # Requisito 1: Valor da compra deve ser positivo.
        valor_compra = float(input("Digite o valor da compra: "))

        # Requisito 2: Descontos válidos apenas entre 0% e 50%.
        percentual = float(input("Digite o percentual de desconto (ex: 10 para 10%): "))

        # Correção: Adicionado o sinal de "-" para subtrair o desconto do valor original
        valor_final = valor_compra - (valor_compra * (percentual / 100))

        print("\n✅ Processado com sucesso!")
        print(f"Valor Final: R$ {valor_final:.2f}")  # Adicionado :.2f para formatar centavos

    except ValueError:
        print("Erro no sistema: Por favor, digite apenas números.")


if __name__ == "__main__":
    calcular_desconto()