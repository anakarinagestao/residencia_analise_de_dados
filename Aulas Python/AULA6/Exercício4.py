#4)Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for.

texto=input("Digite uma palavra:")
texto_invertido=""

for i in texto:
    texto_invertido = i + texto_invertido
    print(texto_invertido)
if texto == texto_invertido:
    print("é um palíndromo")
else:
    print("Não é palíndromo")

#Imprime a paralavra invertida
