import json

#Menu
def menu():
    print("\n === MENU DE CONTATOS ===")
    print("1 - Adicionar Produto ➕")
    print("2 - Carrinho 🛒")
    print("3 - Atualizar produto")
    print("4 - Deletar")
    print("0 - Sair")

#Escolha entre vestimenta ou acessório
def escolher_grupo():
    print("\n Tipo do Produto: ")
    print("1 - Vestimenta")
    print("2 - Acessório")
    opcao = input("Escolha o tipo do produto: ")

    if opcao == "1":
        return "Vestimenta" 
    elif opcao == "2":
        return "Acessorio"
    else:
        print("Opção inválida. Voltando ao menu principal.")
        return

#lER DADOS DO ARQUIVO JSON
def ler_dados():
    with open("produtos.json", "r") as arquivos:
        return json.load(arquivos)

def salvar_dados(dados):
    with open("produtos.json", "w") as arquivos:
        json.dump(dados, arquivos, indent=2, ensure_ascii=False)
#Adicionar um novo produto
def adicionar():
    grupo = escolher_grupo()
    if not grupo:
        return

    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))

    dados = ler_dados()
    dados[grupo].append({"nome": nome, 
                         "Preco": preco})
    salvar_dados(dados)
    print("Produto adicionado com sucesso!")

#ver o carrinho de compras
def ver_Carrinho():
    grupo = escolher_grupo()
    if not grupo:
        return

    dados = ler_dados()
    print(f"\nLista de {grupo.upper()}: ")

    #Percorrer a lista (Matriz)
    for index, contato in enumerate(dados[grupo]):
        print(f"{index + 1} - Nome: {contato['nome']}, Preço: R${contato['Preco']:.2f}")

#Atualizar um produto do carrinho
def atualizar():
    grupo = escolher_grupo()
    if not grupo:
        return

    dados = ler_dados()
    print(f"\nLista de {grupo.upper()}: ")

    for index, contato in enumerate(dados[grupo]):
        print(f"{index + 1} - Nome: {contato['nome']}, Preço: R${contato['Preco']:.2f}")

    escolha = int(input("Digite o número do produto que deseja atualizar: ")) - 1

    if 0 <= escolha < len(dados[grupo]):
        novo_nome = input("Digite o novo nome do produto: ")
        novo_preco = float(input("Digite o novo preço do produto: "))

        dados[grupo][escolha] = {"nome": novo_nome, "Preco": novo_preco}
        salvar_dados(dados)
        print("Produto atualizado com sucesso!")
    else:
        print("Número inválido. Voltando ao menu principal.")

#Excluir um produto do carrinho
def excluir():
    grupo = escolher_grupo()
    if not grupo:
        return
    dados = ler_dados()

    index = int(input("Digite o número do produto que deseja Remover: ")) - 1
    if 0 <= index < len(dados[grupo]):
        del dados[grupo][index]
        salvar_dados(dados)
        print("Produto Removido com sucesso!")
    else:
        print("Número inválido. Voltando ao menu principal.")

def main(): 
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar()
        elif opcao == "2":
            ver_Carrinho()
        elif opcao == "3":
            atualizar()
        elif opcao == "4":
            excluir()
        elif opcao == "0":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")

main()