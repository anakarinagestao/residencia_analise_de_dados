#Variaveis-definição de variaveis
#condicional - estrutura condicional if, else, elif, math case , ternário
# estrutura de repetição - for, while, break, continue, pass 
#listas - definição de listas, funções de listas, métodos de listas, indexação de listas, slicing de listas, iteração em listas

frutas = ["morango","tangerina","abacaxi" ,"uva"]
#len retorna ao numero de elementos da lista
for i in range(len(frutas)):
    print(i,frutas[i])
#i é o indice da lista, ele vai percorrer a lista do inicio ao fim, imprimindo cada elemento da lista.
#i repete todos os elementos.
#usando enumerate para percorrer a lista, ele vai imprimir o indice e o elemento da lista.

for indice, fruta in enumerate(frutas):
    print(indice, fruta)

#enumerate usa o vetor diretamente , ele já sabe o tamanho automaticamente e ele pede para colocar o nome do indice e o nome do elemento da lista, ele vai percorrer a lista do inicio ao fim, imprimindo cada elemento da lista.
#stage, área que você pegou os arquivos.
