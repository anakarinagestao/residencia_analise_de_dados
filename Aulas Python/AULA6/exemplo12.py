#Escreva um programa que calcule a soma de todos os elementos
#  de uma lista.
lista = [10,40,20,30]
soma=0
maior=0
menor = 9999
for i in lista:
    soma= soma + i
    if i > maior:
        maior = i
    if i < menor:
        menor = i
print("soma da lista:",soma) 
print("maior:",maior)   
print("menor:",menor)

