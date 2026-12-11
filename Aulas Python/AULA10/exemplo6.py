#FUNÇÃO COM LISTAS

def calcular_comissao(lista: list):
    '''
    Recebe uma lista de vendas e calcula suas comissões
    '''
    comissao_quant_venda = 20.00 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return [comissao_quant_venda, comissao_percentual]


vendas = [200, 500, 1000, 2000, 5000, 3000]
print(f'Valor por quantidade: {calcular_comissao(vendas)[0]}')
print(f'Valor percentual: {calcular_comissao(vendas)[1]}')