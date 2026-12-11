paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome de um país: ") #O usuário digita o nome do país que deseja verificar se existe na lista.

if pais in paises: #If verifica se o país digitado pelo usuário está na lista de países.
    print("Esse país já existe na lista!")

else:#else é usado quando a condição do if não é satisfeita, ou seja, quando o país digitado pelo usuário não está na lista de países.
    print("Esse país não existe na lista.")

    resposta = input("Deseja adicionar esse país? (sim/não): ").lower()

    if resposta == "sim": #if novamente verifica se a resposta do usuário é sim, caso seja sim ele adiciona o país na lista de países.
        paises.append(pais)
        print("País adicionado com sucesso!")

    else: #else é usado quando a condição do if não é satisfeita, ou seja, quando a resposta do usuário não é sim, nesse caso ele imprime que o país não foi adicionado na lista de países.
        print("País não adicionado.")

print("Lista atualizada:", paises)