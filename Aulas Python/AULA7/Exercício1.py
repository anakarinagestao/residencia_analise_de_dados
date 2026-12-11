#Na lista abaixo retire os espaços e transforme em maiúsculo

produtos = ['Fogão',' Geladeira','Kindle','Som']

produtos = [produto.strip().upper() for produto in produtos]

print(produtos)


#ou

for i in produtos :
    print(i.strip().upper())

#ou

produtos = ['Fogão',' Geladeira','Kindle','Som']

for i in range(len(produtos)):
    produtos[i] = produtos[i].strip().upper()
print(produtos)

