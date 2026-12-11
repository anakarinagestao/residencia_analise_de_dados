# Escreva um programa que remova todos os elementos ímpares de uma lista.

lista = list(range(1,101)) #range  percorre toda a lista e 101 porque ele sempre para no0

for numeros in lista[:]: 
    if numeros % 2 != 0: #! diferente de 0
        lista.remove(numeros)
print("numeros:",lista)

