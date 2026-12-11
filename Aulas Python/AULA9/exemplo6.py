salarios = []

for f in funcionarios:
    salarios.append(f[1]) 

total = sum(salarios)      
print(f"Total: R$ {total}")
