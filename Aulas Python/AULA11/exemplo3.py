#aprendendo a usar o zip - combinar duas listas

#a mesma quantidade de valores na lista 1, tem que ter na lista 2 
nomes = ['Bernardo', 'Jorge', 'Marechal']
idades = [25 , 36, 81]

#vamos utilizar o comando dict() para gerar um dicionario
#o comando zip yem que estar dentro do dict para juntar as listas
dicionario_novo = dict(zip(nomes, idades))
print(dicionario_novo)

#podemos transformar em tuplas ou listas também, utilizando o tuple() e o list()
tupla_nova = tuple(zip(nomes, idades))
print(tupla_nova)

lista_nova = list(zip(nomes, idades))
print(lista_nova)