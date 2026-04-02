import json


#Menu principal
def menu():
    print("\n Menu para o Acervo")
    print("1. Adicionar")
    print("2. Atualizar")
    print("3. Deletar")
    print("4. Listar")
    print("5. Sair")

#Função para escolher o gênero literário
def escolher_genero():
    print("\n Gêneros disponíveis: ")
    print("\n 1. Romance ")
    print("\n 2. Fantasia ")

    opcao = input("Escolha: ")

    if opcao == "1":
        return "romance"
    if opcao == "2":
        return "fantasia"
    else: 
        print("Opção Inválida")
        return
    
#Função para ler dados
def ler_dados():
    with open("dados.json", "r", encoding="utf-8") as arquivo: 
        return json.load(arquivo)
#Função para salvas os dados
def salvar_dados(dados):
    with open ("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=2, ensure_ascii=False)
#Função para adicionar livros
def adicionarLivro():
    genero= escolher_genero()
    if not genero:
        return
    nome = input("Digite o nome do livro: ")
    autor = input("digite o nome do autor do livro: ")

    dados = ler_dados()
    dados[genero].append ({
        "nome": nome,
        "autor": autor
    })

    salvar_dados (dados)
    print("Livro adicionado com sucesso!")

#Função para listar os livros cadastrados
def listar():
    genero = escolher_genero()
    if not genero:
        return
    dados = ler_dados()
    print(f"\n Lista de livros de {genero.upper()}:")
    for index, dados in enumerate(dados[genero],start=1):
        print(f"{index}.Nome: {dados['nome']} | Autor: {dados['autor']}")

#Função para atualizar a lista de livros
def atualizarLista():
    genero=escolher_genero()
    if not genero:
        return
    dados = ler_dados()
    index = int(input("Digite o número do index: "))-1
    if 0<= index <len(dados[genero]):
        nome = input("Digite o novo título do livro: ")
        autor = input("Digite o novo nome do autor: ")

        dados[genero][index]={
            "nome": nome,
            "autor": autor
        }
        salvar_dados(dados)
        print("Livro atualizado com sucesso!")
    else:
        print("Index inválido!")

#Função para excluir um livro do acervo
def excluirLivro():
    genero=escolher_genero()
    if not genero:
        return
    dados=ler_dados()
    index = int(input("Digite o número do index: "))-1
    if 0<= index <len(dados[genero]):
        del dados[genero][index]
        salvar_dados(dados)
        print("Livro excluído com sucesso!")
    else:
        print("Index inválido!")

#Função que vai fazer tudo funcionar
def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionarLivro()
        elif opcao == "2":
            atualizarLista()
        elif opcao == "3":
            excluirLivro()
        elif opcao == "4":
            listar()
        elif opcao == "5":
            print("Obrigada por utilizar este programa, até mais!!")
            break
        else:
            print("Opção Inválida, tente mais uma vez!")

main()