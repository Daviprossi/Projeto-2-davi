def somar(x, y):
    return x + y

def subtrair(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir(x, y):
    if y == 0:
        return "Erro: Não é possível dividir por zero!"
    return x / y

def iniciar_calculadora():
    print("=== Calculadora em Python ===")
    print("Selecione a operação:")
    print("1. Somar (+)")
    print("2. Subtrair (-)")
    print("3. Multiplicar (*)")
    print("4. Dividir (/)")

    while True:
        escolha = input("\nDigite sua escolha (1/2/3/4) ou 's' para sair: ")

        if escolha.lower() == 's':
            print("Encerrando a calculadora. Até mais!")
            break

        if escolha in ('1', '2', '3', '4'):
            try:
                # O try/except impede que o programa quebre se o usuário digitar texto
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("❌ Entrada inválida! Por favor, digite apenas números.")
                continue

            # Executa a operação baseada na escolha
            if escolha == '1':
                print(f"Resultado: {num1} + {num2} = {somar(num1, num2)}")
            elif escolha == '2':
                print(f"Resultado: {num1} - {num2} = {subtrair(num1, num2)}")
            elif escolha == '3':
                print(f"Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")
            elif escolha == '4':
                print(f"Resultado: {num1} / {num2} = {dividir(num1, num2)}")
        else:
            print("❌ Opção inválida. Escolha um número de 1 a 4.")

# Inicia o programa
if __name__ == "__main__":
    iniciar_calculadora()