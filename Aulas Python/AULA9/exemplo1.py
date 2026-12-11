pessoa = ("João",23,"Solteiro",("Programador","Java"))
#           0     1    2              3
#                                       0         1                   
#o type retorna do tipo de dados   
print(type(pessoa))
#o len retorna o tamanho da lista ou tupla
print(len(pessoa))
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3][0])

print(id(pessoa))
pessoa_antiga = pessoa
pessoa = pessoa + ('joao@gmail.com',)
print(id(pessoa))
print(pessoa_antiga)
print(pessoa)
