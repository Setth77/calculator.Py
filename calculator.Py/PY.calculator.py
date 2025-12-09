while(True):
    print("Calculadora Simples")
    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    entrada = input(":> ")

    def soma(n1, n2):
        return n1 + n2

    def subt(n1, n2):
        return n1 - n2

    def mult(n1, n2):
        return n1 * n2

    def div(n1, n2):
        return n1 / n2

    if entrada == '1':
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        print(soma(n1, n2))
        break
    elif entrada == '2':
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        print(subt(n1, n2))
        break
    elif entrada == '3':
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        print(mult(n1, n2))
        break
    elif entrada == '4':
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        print(div(n1, n2))
        break
    elif entrada == '5':
        print("Saindo...")
        break

    