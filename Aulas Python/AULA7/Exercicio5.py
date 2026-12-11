nuns = [1,2,3,4,5,6,7,8,9,10]

nuns = nuns [:: -1]
print(nuns)

ERICA WONG
21:32
4) 
notas = []
for i in range(4):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

print("Notas:", notas)
print("Média:", sum(notas) / len(notas))
5) 
meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
temperaturas = []

for i in range(12):
    temp = float(input(f"Digite a temperatura média de {meses[i]}: "))
    temperaturas.append(temp)

media_anual = sum(temperaturas) / len(temperaturas)
print(f"Média anual: {media_anual:.2f}")

print("Temperaturas acima da média anual:")
for i in range(12):
    if temperaturas[i] > media_anual:
        print(f"{meses[i]}: {temperaturas[i]:.2f}")
        