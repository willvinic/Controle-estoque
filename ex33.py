class Estoque:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade

    def aumentar_estoque(self, valor):
        if valor > 0:
            self.quantidade += valor
            print(f"Estoque de {self.nome} aumentado em {valor}. Quantidade atual: {self.quantidade}")
        else:
            print("O valor para aumentar o estoque deve ser positivo.")

    def diminuir_estoque(self, valor):
        if valor > 0:
            if valor <= self.quantidade:
                self.quantidade -= valor
                print(f"Estoque de {self.nome} diminuído em {valor}. Quantidade atual: {self.quantidade}")
            else:
                print("Quantidade insuficiente no estoque para essa operação.")
        else:
            print("O valor para diminuir o estoque deve ser positivo.")

    def exibir_estoque(self):
        print(f"Estoque atual de {self.nome}: {self.quantidade}")


def menu():
    print("\n==== Menu de Estoque ====")
    print("1. Aumentar estoque")
    print("2. Diminuir estoque")
    print("3. Exibir estoque")
    print("4. Sair")

if __name__ == "__main__":
    nome_produto = input("Digite o nome do produto: ")
    quantidade_inicial = int(input("Digite a quantidade inicial no estoque: "))

    estoque = Estoque(nome_produto, quantidade_inicial)

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            valor = int(input("Digite o valor a ser aumentado no estoque: "))
            estoque.aumentar_estoque(valor)
        elif opcao == "2":
            valor = int(input("Digite o valor a ser diminuído no estoque: "))
            estoque.diminuir_estoque(valor)
        elif opcao == "3":
            estoque.exibir_estoque()
        elif opcao == "4":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")
