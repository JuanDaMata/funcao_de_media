def media (numero1, numero2, numero3):
    calculo_media = (numero1 + numero2 + numero3) / 3

    return calculo_media

numero_01 = int(input("Digite o 1º número para saber a média: "))
numero_02 = int(input("Digite o 2º número para saber a média: "))
numero_03 = int(input("Digite o 3º número para saber a média: "))

argumento = media(numero_01, numero_02, numero_03)

print(f"A média é: {argumento}")