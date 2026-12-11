import os
import json
lista_arquivos = os.listdir("\\curso") #lista os arquivos de curso
print(lista_arquivos)
texto = '{"nome": "Roni", "curso": "Programação"}'
aluno = json.loads(texto)
print(aluno)
#