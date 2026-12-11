paises= ["Brasil", "Estados Unidos", "China", "Chile", "Bolivia"]
pais = input("Insira o país que será removido da lista:")

if pais in paises: #o in verifica se o país digitado pelo usuário está na lista de países.
    paises.remove(pais)
print(paises)
