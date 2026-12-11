nomes = ["Ana", "Roberto", "Carlos", "Sandro"]
#Sempre que trabalha com lista precisa usar uma função de repetição como a for que tem inicio e fim
procurar = input("Digite o nome a ser procurado: ")
for nome in nomes:
    if procurar == nome:
        print("Nome encontrado")
        break
#sempre tem que colocar o break para parar a repetição, caso não encontre o nome ele vai continuar procurando e imprimindo "Nome encontrado" várias vezes
else:
    print("Nome não encontrado")
#O else só é executado quando o for termina de percorrer toda a lista e não encontra o nome procurado.
#O else foi para fora porque o for tem um else e se não encontrar temos o else.
#.lower para colocar tudo em minusculo e .upper para colocar tudo em maiusculo, assim não importa se o usuário digitar o nome com letra maiuscula ou minuscula, ele vai encontrar o nome na lista.
#.strip para remover espaços em branco no inicio e no final da string, assim não importa se o usuário digitar o nome com espaços em branco, ele vai encontrar o nome na lista.
#A lista sempre aparece com estrutura de repetição que é o for
