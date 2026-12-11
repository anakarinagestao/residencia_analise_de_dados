
#função men padrão de outras linguagens 

def cadastrar_usuario():
    print("Usuário cadastrado!")

def listar_usuarios():
    print("Listar usuários!")

def sair():
    print("Encerrando o sistema!")    

def main():
    while True:
        print("\n===Menu===")
        print("1-Cadastrar usuário")
        print("2-Listar Usuários")
        print("3-Sair")

        opcao = int(input("Escolha uma opção:"))

        if opcao == 1:
            cadastrar_usuario()
        elif opcao == 2:
            listar_usuarios()
        elif opcao == 3:
            sair()
            break
        else:
            print("Opção inválida")    

if __name__ == "__main__":
    main()