
#hora =int(input("Digite a hora (0 a 23)')
#and aceita varias condições porem somente se elas forem verdadeiras , se 1 das variaveis for falso tudo será falso.
# se tiver varias falsas e uma verdadeira , a resposta será verdadeira 
#tabela verdade
# a = 1
b = 2
c = a<1 or 2 or a==1
print(c):]
#Ver tabela verdade

hora = int(input("Digite a hora (0-23): "))
if hora < 0 or hora > 23:
    print("Hora inválida. Digite um valor entre 0 e 23.")
elif hora >= 8 and hora <= 12:
    print("Horario comercial")
elif hora >=13 and hora<=14:
    print("Horario almoco!")
elif hora >= 15 and hora <= 18:
    print("Horario comercial")    
else:
    print("Fora horario comercial")