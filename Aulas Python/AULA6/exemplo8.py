paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome do pais")

for i in paises: 
    if pais.lower() == i.lower():
        print ("Pais encontrado")
        break
else: 
    print("Pais não encontrado")
    