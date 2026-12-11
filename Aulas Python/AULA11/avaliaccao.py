# Sistema de reserva de assentos de um Cinema
filas = 10
colunas = 12
valor_assento = 25.00

# Cinema vazio, colocando todos os assentos com zero
cinema = []

for i in range(filas):
    linha = [0] * colunas
    cinema.append(linha)

# Função para exibir todos os assentos
def exibir_assentos():
    print("\n===== MAPA DE ASSENTOS =====")
    print("     ", end="")

    for j in range(colunas):
        print(f"{j + 1:3}", end="")

    print()

    for i in range(filas):
        print(f"Fila {i + 1:2}", end=" ")

        for j in range(colunas):
            print(f"{cinema[i][j]:3}", end="")

        print()
#print(exibir_assentos())

# Loop principal de reservas
while True:

    print("\n===== RESERVA DE CINEMA =====")

    fila = int(input("Digite a fila (negativo para sair): "))

    # Verificar se deseja encerrar
    if fila < 0:
        break

    coluna = int(input("Digite o assento/coluna: "))

      # Verificar se a fila e a coluna existem
    if fila < 1 or fila > filas:
        print("Erro! Fila inexistente.")

    elif coluna < 1 or coluna > colunas:
        print("Erro! Assento inexistente.")

    # Verificar se o assento já está reservado
    elif cinema[fila - 1][coluna - 1] == 1:
        print("Erro! Este assento já está reservado.")

    else:
        # Realizar a reserva
        cinema[fila - 1][coluna - 1] = 1

        print("Reserva realizada com sucesso!")

    # Exibir todos os assentos
    exibir_assentos()
    # Calcular resultados finais
reservados = 0
disponiveis = 0

for i in range(filas):
    for j in range(colunas):
        if cinema[i][j] == 1:
            reservados += 1
        else:
            disponiveis += 1

# Estatisticas
total_assentos = filas * colunas

perc_reservados = (reservados/total_assentos)*100
perc_disponiveis = (disponiveis/total_assentos)*100

arrecadacao = reservados * valor_assento

# Relatorio final
print("---- Relatorio Final -----")
print("Total assentos:", total_assentos)
print("Assentos reservados:", reservados)
print(f"Percentual reservado:, {perc_reservados:.2f}%")

print("Assentos disponiveis:", disponiveis)
print(f"Percentual disponivel:, {perc_disponiveis:.2f}%")

print(f"Total arrecadado: R$ {arrecadacao:.2f}")
print("Fim do programa!")