
numeros = []

for i in range(10):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

search = int(input("Digite o número que deseja buscar: "))

positions = []

for i in range(len(numeros)):
    if numeros[i] == search:
        positions.append(i)

if len(positions) > 0:
    print("Número encontrado!")
    print("Quantidade:", len(positions))
    print("Posições:", positions)
else:
    print("Número não encontrado!")
