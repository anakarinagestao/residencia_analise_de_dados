#função de comissão que vai recber uma lista de vendas e ela vai calcular por quantidade de venda e para 
# cada venda você irá pagar 20 reais e a comissão pelo 
# pecentual vai ser 1%  pela quantidade total de venda
def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista) #1% = 0.01 # sum soma tudo da lista 
    return comissao_quant_venda, comissao_percentual

vendas=[200,500,1000,2000,5000,3000]
#colocar a saida dos valores separados 
comissao1,comissao2 = calcular_comissao(vendas)
print("Comissão por quatidade:", comissao1)
print("Comissão por percentual:", comissao2)

#para abrir um dicionário abre chaves e um identificador 

vendas={
    "Carlos": [200,600,1000,2000,5000,3000],
    "Ana":    [800,100,1000,2000,5000,3000],
    "Adriana":[100,400,1000,2000,5000,3000]
    "Alberto":[250,200,1000,2000,5000,3000]
}
# o indice é o vendedor 
for vendedor in vendas:
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])
    print(f"Vendedor:{vendedor}")
    print(f"Comissão por quantidade:{comissao1:.2f}")
    print(f"Comissão por percentual:{comissao2:.2f}")




}
