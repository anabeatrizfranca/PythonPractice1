estoque = {}

while True:
    print("\n---CONTROLE DE ESTOQUE DA LOJA---")
    print("1 - Cadastrar produto")
    print("2 - Atualizar quantidade")
    print("3 - Consultar produto")
    print("4 - Exibir todos os produtos")
    print("5 - Sair do programa")

    opcao = int(input("Escolha uma das opções do menu:"))

    if opcao == 1:
        produto = input("Nome do produto:")
        quantidade = int(input("Quantidade em estoque do produto"))

        estoque[produto] = quantidade
        print("Produto cadastrado!")

    elif opcao == 2:
        produto = input("Qual o produto que você deseja atualizar no estoque?")

        if produto in estoque:
            quantidade = int(input("Nova quantidade:"))
            estoque[produto] = quantidade
            print("Estoque atualizado!")

        else:
            print("Produto não cadastrado no estoque")

    elif opcao == 3:
        produto = input("Qual produto deseja consultar? ")

        if produto in estoque:
            print("Quantidade disponível:", estoque[produto])
        else:
            print("Produto não cadastrado!")

    elif opcao == 4:
        print("\n--- PRODUTOS CADASTRADOS ---")

        for produto, quantidade in estoque.items():
            print(produto, ":", quantidade)

    elif opcao == 5:
        print("Encerrando programa...")
        break

    else:
        print("Opção inválida!")
    

