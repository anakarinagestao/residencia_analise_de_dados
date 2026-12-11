numero = [20,40,19]

print(numeros[3])

#buscamos o erro possivel e achamos , quando o erro aparece vem o indexerror.

try:
    numeros = [20,40,19]
    print(numero[3])
except IndexError:
    print("Tentativa de acesso a um indice fora do vetor!")
finally:
    print("Fecha os arquivos, encerra conexão com o banco de dados")#avisa que vai fehca os arquivos
print("Fim de programa!")