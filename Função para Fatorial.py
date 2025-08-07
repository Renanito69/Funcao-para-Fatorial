def fatorial(Numero, Fatorial=False):
    
    result = 1
    if Fatorial == "True":
        print("Calculando o numero 5! = ", end='')
        while Numero > 0:
            print(Numero, end='')
            print(" X " if Numero > 1 else " = ", end='')
            result *= Numero
            Numero -= 1
    elif Fatorial == "False":
        for num in range(Numero, 0, -1):
            result *= num
    else:
        print("Erro!!!!")
    return result


# Programa principal
escolha = int(input("Escolha um numero: "))
opçao = str(input("Escolha entre fatorial avançada ou so o resultado: [True/False] ")).strip().capitalize()
while opçao not in ["True", "False"]:
    print("Opção invalida, escolha True ou False")
    opçao = str(
        input("Escolha entre fatorial avançada ou simples: [True/False] ")).strip().capitalize()
print(fatorial(escolha, opçao))
