def soma (a,b,c):
    return = a+b+c

#resultado = soma(20,40) ou tambem pode colocar soma(20,40,10) ou como no exemplo abaixo
#print(resultado)
#ou pode fazer de outra maneira
print(f"Resultado:{soma(20,40,10)}")

#chama a função soma , ele retorna com o valor ou o que pede
#parametros precisam ser passados na ordem

#parametros nomeados
#defull a variavel já fica na função 

def soma(a,b,c):
    #resultado= a+b+c
    #return resultado
    return a+b+c

print(f"Resultado:{soma(20,40,10)}")

#Parâmetros nomeados
def cadastro(nome:str, idade:int):
    print(nome, idade)

cadastro(nome="Roberto",idade=20)

#Parâmetros com valor default
def saudar(nome="Visitante"):
    print(nome)

saudar()
saudar("Roni")
