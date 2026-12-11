matriz =[ 
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
#matriz.append([10,20,30])
#print(matriz[0][1])
for linha in matriz:
    for elemento in linha:
        print(elemento)

nova_coluna = [10, 11, 12]
for i in range(len(matriz)):
    matriz[i].append(nova_coluna[i])
print(matriz)

