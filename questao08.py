
estudantes = {}

for i in range(3):
    nome = input("Digite o nome do estudante:")
    nota = float(input("Digite a nota final do estudante:"))

    estudantes[nome] = nota

print("\n--- SITUAÇÃO ACADÊMICA ---")

for nome, nota in estudantes.items():

    if nota >= 7:
        situacao = "Aprovado"

    elif nota >= 5:
        situacao = "Recuperação"

    else:
        situacao = "Reprovado"

    print("Nome:", nome)
    print("Nota:", nota)
    print("Situação:", situacao)
