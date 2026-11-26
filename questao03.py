numeros = []
sem_repeticao = []

for i in range(10):
    numero = int(input("Digite um número:"))
    numeros.append(numero)

for numero in numeros:
    if numero not in sem_repeticao:
        sem_repeticao.append(numero)

print("Lista original:", numeros)
print("Nova lista:", sem_repeticao)
