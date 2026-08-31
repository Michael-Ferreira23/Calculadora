def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida."
    return a / b

def exibir_menu():
    print("\n" + "="*35)
    print("   CALCULADORA DE OPERAÇÕES BÁSICAS")
    print("="*35)
    print("1. Soma (+)")
    print("2. Subtração (-)")
    print("3. Multiplicação (*)")
    print("4. Divisão (/)")
    print("0. Sair")
    print("="*35)

def calculadora():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (0-4): ").strip()
        
        if opcao == '0':
            print("\nEncerrando a calculadora. Até mais!")
            break
            
        if opcao in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("\nErro: Entrada inválida! Por favor, digite apenas números.")
                continue
            
            if opcao == '1':
                print(f"\nResultado: {num1} + {num2} = {soma(num1, num2)}")
            elif opcao == '2':
                print(f"\nResultado: {num1} - {num2} = {subtracao(num1, num2)}")
            elif opcao == '3':
                print(f"\nResultado: {num1} * {num2} = {multiplicacao(num1, num2)}")
            elif opcao == '4':
                res = divisao(num1, num2)
                if isinstance(res, str):
                    print(f"\n{res}")
                else:
                    print(f"\nResultado: {num1} / {num2} = {res}")
        else:
            print("\nOpção inválida! Escolha um número entre 0 e 4.")

if __name__ == "__main__":
    calculadora()
