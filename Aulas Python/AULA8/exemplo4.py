#Criar um algoritmo que leia uma idade e caso o usuário.
#Digite letra,idades negativas e acima 130


import traceback
try:
    idade = int(input("Digite sua idade:"))
    print("idade correta!")
    if idade < 0 or idade > 130:
        raise ValueError("Idade deve ser entre 0 e 130!") # Interrompe a sessão e leva a classe que gera o erro  é uma excessão para erro 
    print("Continuandi programa...")
except ValueError as erro:
    print("Erro:", erro)
    if "invalid literal for int()" in str(erro):
    #print("Idade inválida!")
    #traceback.print_exc() #ela diz o erro