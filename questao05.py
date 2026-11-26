days = ("Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo")

numero = int(input("Digite um número de 1 a 7:"))

if numero >= 1 and numero <= 7:
    print("Dia da semana:", days[numero - 1])
else:
    print("Número inválido!")