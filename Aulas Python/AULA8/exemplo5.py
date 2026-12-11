#Criar um algoritmo que leia uma idade e caso o usuário
#digite letra, idades negativas e acima 130
import traceback
try:
    idade = int(input("Digite a idade:"))
    if idade < 0  or idade > 130:
         raise ValueError("Idade deve ser entre 0 e 130!")
    print("idade correta!")
    print("Continuando programa......")
except ValueError as erro:
     if "invalid literal for int()" in str(erro):
         print("Você digitou um caracter")
     else:
        print("Erro:", erro)
               
     #traceback.print_exc()

     #listas de exception 