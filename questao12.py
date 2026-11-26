
produtos = {}


def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: R$ "))
    quantidade = int(input("Quantidade em estoque: "))

    produtos[nome] = {
        "preco": preco,
        "quantidade": quantidade
    }

    print("Produto cadastrado com sucesso!")


def calcular_total(nome):
    if nome in produtos:
        preco = produtos[nome]["preco"]
        quantidade = produtos[nome]["quantidade"]

        total = preco * quantidade
        print("Valor total em estoque: R$", total)
    else:
        print("Produto não cadastrado!")


def consultar_produto(nome):
    if nome in produtos:
        print("Nome:", nome)
        print("Preço: R$", produtos[nome]["preco"])
        print("Quantidade:", produtos[nome]["quantidade"])
    else:
        print("Produto não cadastrado!")


def listar_produtos():
    if len(produtos) == 0:
        print("Nenhum produto cadastrado!")
    else:
        for nome, dados in produtos.items():
            print("\nProduto:", nome)
            print("Preço: R$", dados["preco"])
            print("Quantidade:", dados["quantidade"])


while True:
    print("\n--- MENU DE PRODUTOS ---")
    print("1 - Cadastrar produto")
    print("2 - Calcular valor total em estoque")
    print("3 - Consultar produto")
    print("4 - Listar todos os produtos")
    print("5 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        cadastrar_produto()

    elif opcao == 2:
        nome = input("Digite o nome do produto: ")
        calcular_total(nome)

    elif opcao == 3:
        nome = input("Digite o nome do produto: ")
        consultar_produto(nome)

    elif opcao == 4:
        listar_produtos()

    elif opcao == 5:
        print("Encerrando programa...")
        break

    else:
        print("Opção inválida!")
