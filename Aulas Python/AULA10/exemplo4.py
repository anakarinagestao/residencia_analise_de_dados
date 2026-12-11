#funções com mais de um retorno 
def operacoes (a,b):
    return a+b, a-b, a*b, a/b

soma, sub, mult, div = operacoes(10,2)
print(f"Soma:{soma}")
print(f"Subtração:{sub}")
print(f"Multiplicação:{mult}")
print(f"Divisão:{div}")

#para fazer so a divisão
div = operacoes(10,2)
print(f"Divisão{div[3]}")  #colocou pelo indice 
