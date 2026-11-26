
numeros = []
pares = []
impares = []

for i in range(10):
    numero = int(input("Digite um número:"))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print("\n--- RESULTADOS ---")
print("Lista original:", numeros)
print("Números pares:", pares)
print("Números ímpares:", impares)

print("Quantidade de números:", len(numeros))
print("Quantidade de pares:", len(pares))
print("Quantidade de ímpares:", len(impares))
