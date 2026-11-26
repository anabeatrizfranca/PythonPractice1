
alunos = {}

def cadastrar_aluno():
    nome = input("Nome do aluno: ")

    notas = []

    for i in range(3):
        nota = float(input(f"Digite a {i + 1} nota: "))
        notas.append(nota)

    alunos[nome] = notas

    print("Aluno cadastrado com sucesso!")

def calcular_media(notas):
    media = sum(notas) / len(notas)
    return media

def situacao_aluno(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

def listar_resultados():
    aprovados = 0
    reprovados = 0

    print("\n--- RESULTADOS DA TURMA ---")

    for nome, notas in alunos.items():
        media = calcular_media(notas)
        situacao = situacao_aluno(media)

        print("\nAluno:", nome)
        print("Notas:", notas)
        print("Média:", round(media, 2))
        print("Situação:", situacao)

        if situacao == "Aprovado":
            aprovados += 1
        else:
            reprovados += 1

    print("\n--- ESTATÍSTICAS DA TURMA ---")
    print("Total de aprovados:", aprovados)
    print("Total de reprovados:", reprovados)

quantidade = int(input("Quantos alunos deseja cadastrar? "))

for i in range(quantidade):
    cadastrar_aluno()

listar_resultados()
