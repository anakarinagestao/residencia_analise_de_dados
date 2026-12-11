#set nao aceita elementos duplicados, ou seja, se eu tentar adicionar um elemento que ja existe no set, ele nao vai adicionar.
numeros = [10,4,9,10,5,4,30,20]
nums = list(set(numeros))
print(nums)

cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
print(sorted(cores)) #sorted tras a lista em ordem crescente, recebe uma e retorna outra
print(cores)

cores.sort() #sort recebe a lista e a modifica a ordem dos elementos e da original
print(cores)

#segunda parte 
#id = retorna ao idengtificador do objeto 

cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
cores2 = ["Rosa", "Marrom", "Cinza", "Laranja"]
cores3 = cores2

print(id(cores))
print(id(cores2))
print(id(cores3))
