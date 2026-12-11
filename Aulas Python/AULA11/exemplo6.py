estoque = {'Notebook','Mouse','Teclado','Monitor'}
pedido = {'Mouse','Monitor','Impressora'}

#Quais são os produtos disponíveis
print(estoque.intersection(pedido))

#Quais são os produtos indisponíveis
print(pedido.difference(estoque))
