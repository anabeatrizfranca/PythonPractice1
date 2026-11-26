
def calcular_media(notas):
    media = sum(notas) / len(notas)
    return media


notas = []

for i in range(4):
    nota = float(input("Digite uma nota:"))
    notas.append(nota)

resultado = calcular_media(notas)

print("Notas:", notas)
print("Média:", resultado)
