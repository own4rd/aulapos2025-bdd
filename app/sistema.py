class SistemaCadastro:
    def __init__(self):
        self.usuarios = []

    def adicionar_usuario(self, nome):
        if not nome or not nome.strip():
            return "Nome inválido."
        if nome in self.usuarios:
            return "Usuário já existe."
        self.usuarios.append(nome)
        return "Usuário cadastrado com sucesso."

    def listar(self):
        return self.usuarios

    def remover_usuario(self, nome):
        if nome in self.usuarios:
            self.usuarios.remove(nome)
            return "Usuário removido com sucesso."
        return "Usuário não encontrado."

    def buscar_usuario(self, nome):
        print(self.usuarios)
        return nome in self.usuarios

    def atualizar_usuario(self, nome_antigo, nome_novo):
        if nome_antigo not in self.usuarios:
            return "Usuário antigo não encontrado."
        if not nome_novo or not nome_novo.strip():
            return "Nome novo inválido."
        if nome_novo in self.usuarios:
            return "O novo nome já existe."

        index = self.usuarios.index(nome_antigo)
        self.usuarios[index] = nome_novo
        return "Usuário atualizado com sucesso."

    def limpar_usuarios(self):
        self.usuarios = []
        return "Lista de usuários limpa."

    def contar_usuarios(self):
        return len(self.usuarios)


def menu():
    sistema = SistemaCadastro()
    while True:
        print("\n--- Menu ---")
        print("1 - Adicionar usuário")
        print("2 - Listar usuários")
        print("3 - Remover usuário")
        print("4 - Buscar usuário")
        print("5 - Atualizar usuário")
        print("6 - Limpar todos os usuários")
        print("7 - Contar usuários")
        print("8 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do usuário: ")
            print(sistema.adicionar_usuario(nome))

        elif opcao == "2":
            print("Usuários cadastrados:", sistema.listar())

        elif opcao == "3":
            nome = input("Nome do usuário a remover: ")
            print(sistema.remover_usuario(nome))

        elif opcao == "4":
            nome = input("Nome do usuário a buscar: ")
            if sistema.buscar_usuario(nome):
                print("Usuário encontrado.")
            else:
                print("Usuário não encontrado.")

        elif opcao == "5":
            antigo = input("Nome atual do usuário: ")
            novo = input("Novo nome do usuário: ")
            print(sistema.atualizar_usuario(antigo, novo))

        elif opcao == "6":
            print(sistema.limpar_usuarios())

        elif opcao == "7":
            print("Total de usuários:", sistema.contar_usuarios())

        elif opcao == "8":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")
