suario = {
    "nome":"Mariana",
    "idade":30,
    "endereco":{"rua":"Rua Bingen","bairro":"Bingen"}
}

#imprimindo conteúdo do dicionário
print(usuario['nome'],usuario['idade'])

def apresentar(nome,idade,endereco):
    print(nome)
    print(idade)
    print(endereco["rua"])


#apresentar(usuario["nome"], usuario["idade"])
apresentar(**usuario)

numeros=[10,40, 60]
def somar(a, b, c):
    print(a+b+c)
somar(*numeros)