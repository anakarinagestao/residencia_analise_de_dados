numeros = [10, 40, 20, 30]

maior = numeros[0]

for numero in numeros:
    if numero > maior:
        maior = numero

print("O maior valor da lista é: ", maior)
