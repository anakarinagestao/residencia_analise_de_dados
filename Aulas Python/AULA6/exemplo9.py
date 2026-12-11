paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome de um país: ")

if pais in paises:
    print("Esse país já existe na lista!")

else:
    print("Esse país não existe na lista.")

    resposta = input("Deseja adicionar esse país? (sim/não): ").lower()

    if resposta == "sim":
        paises.append(pais)
        print("País adicionado com sucesso!")

    else:
        print("País não adicionado.")

print("Lista atualizada:", paises)
