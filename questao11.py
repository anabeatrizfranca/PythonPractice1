def filtrarPares(numeros):
    pares = []

    for numero in numeros:
        if numero % 2 == 0:
            pares.append(numero)

    return pares


numeros = []

for i in range(5):
    numero = int(input("Digite um número inteiro:"))
    numeros.append(numero)

resultado = filtrarPares(numeros)

print("Lista original:", numeros)
print("Lista com números pares:", resultado)