#     Sistema de Gerenciamento Hospitalar - HOSPITAL XPTO
# Inicialização dos quartos
quartos = {}

for i in range(1, 21):
    quartos[i] = None

# Variáveis de controle
total_internacoes = 0
pacientes_internados = 0
total_consultas = 0

faturamento_internacoes = 0.0
faturamento_consultas = 0.0

valor_internacao = 500.00

# FUNÇÃO PARA LER NÚMEROS INTEIROS

def ler_inteiro(mensagem):

    while True:
        try:
            numero = int(input(mensagem))
            return numero
        except ValueError:
            print("Digite um número inteiro válido!")

# FUNÇÃO PARA PREENCHER DADOS DO PACIENTE
def preencher_dados(tipo):

    while True:
        nome = input("Nome do paciente: ").strip()

        if nome != "":
            break
        else:
            print("Erro! O nome não pode ficar vazio.")

    telefone = input("Telefone: ").strip()

    while telefone == "":
        print("Telefone não pode ficar vazio!")
        telefone = input("Telefone: ").strip()
    paciente = {
        "nome": nome,
        "telefone": telefone
    }    
    if tipo == "internacao":
        paciente["data"] = input("Data da internação: ").strip()

    elif tipo == "consulta":
        paciente["data"] = input("Data da consulta: ").strip()
        paciente["especialidade"] = input(
            "Especialidade da consulta: "
        ).strip()

        while paciente["especialidade"] == "":
            print("Informe a especialidade!")
            paciente["especialidade"] = input(
                "Especialidade da consulta: "
            ).strip()

    return paciente

# FUNÇÃO PARA VERIFICAR NÚMERO DO QUARTO
def verificar_quarto(numero):

    if numero >= 1 and numero <= 20:
        return True
    else:
        return False
    
# FUNÇÃO PARA VERIFICAR QUARTO OCUPADO
def quarto_ocupado(numero):

    if quartos[numero] is not None:
        return True
    else:
        return False
# FUNÇÃO PARA LISTAR QUARTOS
def listar_quartos():
    print("---- QUARTOS DE HOSPITAL ----")

    for numero in quartos:
        if quarto_ocupado(numero):
            print(f"Quarto {numero:02d} - ocupado")
            print("Paciente:", quartos[numero["nome"]])
        else:
            print(f"Quarto {numero:02d} - disponivel")

# FUNÇÃO PARA LISTAR VAGAS

def listar_vagas():
    print(" ---- QUARTOS DISPONIVEIS ----")

vagas = 0

for numero in quartos:
    if not quarto_ocupado(numero):
        print("Quarto:", numero)
        vagas += 1
print("Total de vagas disponiveis:", vagas)


# FUNCAO DE INTERNACAO
def internacao():

    global total_internacoes
    global pacientes_internados
    global faturamento_internacoes

    print("---- INTERNACAO ----")

    if listar_vagas() == 0:
        print("Nao existem quartos disponiveis")
        return

    numero = ler_inteiro("Digite o numero do quarto: ")

    if not verificar_quarto(numero):
        print("Numero do quarto invalido")
        return

    if quarto_ocupado(numero):
        print("Quarto ocupado")
        return

    paciente = preencher_dados("internacao")
    quartos[numero] = paciente

    total_internacoes += 1
    pacientes_internados += 1
    faturamento_internacoes += valor_internacao

    print("\nQuarto reservado com sucesso!")
    print("Paciente:", paciente["nome"])
    print("Numero do quarto:", numero)

# FUNÇÃO DE ALTA HOSPITALAR

def alta_hospitalar():

    global pacientes_internados

    print("\n========== ALTA HOSPITALAR ==========")

    numero = ler_inteiro("Digite o número do quarto: ")

    if not verificar_quarto(numero):
        print("Número do quarto inválido!")
        return

    if not quarto_ocupado(numero):
        print("Este quarto já está disponível!")
        return

    paciente = quartos[numero]

    print("\nPaciente:", paciente["nome"])
    print("Telefone:", paciente["telefone"])

    confirmacao = input("Confirmar alta? (S/N): ").strip().upper()

    if confirmacao == "S":

        quartos[numero] = None
        pacientes_internados -= 1

        print("Alta hospitalar realizada com sucesso!")
        print("Quarto liberado!")

    else:
        print("Operação cancelada!")

# FUNÇÃO DE CONSULTA AMBULATORIAL

def consulta_ambulatorial():

    global total_consultas
    global faturamento_consultas

    print("\n========== CONSULTA AMBULATORIAL ==========")

    paciente = preencher_dados("consulta")

    if paciente["especialidade"].strip().lower() == "pediatria":
        valor = 150.00
    else:
        valor = 120.00

    total_consultas += 1
    faturamento_consultas += valor

    print("\nConsulta cadastrada com sucesso!")
    print("Paciente:", paciente["nome"])
    print("Especialidade:", paciente["especialidade"])
    print(f"Valor da consulta: R$ {valor:.2f}")

# FUNÇÃO DE FATURAMENTO
def faturamento():

    print("\n========== FATURAMENTO ==========")

    print("Número de consultas:", total_consultas)

    print("Número total de internações:", total_internacoes)

    print("Pacientes atualmente internados:", pacientes_internados)

    print(f"Faturamento das consultas: R$ {faturamento_consultas:.2f}")

    print(f"Faturamento das internações: R$ {faturamento_internacoes:.2f}")

    total_geral = faturamento_consultas + faturamento_internacoes

    print(f"TOTAL GERAL ARRECADADO: R$ {total_geral:.2f}")

# MENU PRINCIPAL

while True:

    print("\n========================================")
    print("             HOSPITAL XPTO")
    print("========================================")
    print("1 - Consulta Ambulatorial")
    print("2 - Internação")
    print("3 - Alta Hospitalar")
    print("4 - Listar Quartos")
    print("5 - Faturamento")
    print("6 - Sair do Programa")
    print("========================================")

    opcao = ler_inteiro("Escolha uma opção: ")

    if opcao == 1:

        consulta_ambulatorial()

    elif opcao == 2:

        internacao()

    elif opcao == 3:

        alta_hospitalar()

    elif opcao == 4:

        listar_quartos()

    elif opcao == 5:

        faturamento()

    elif opcao == 6:

        print("\nEncerrando o sistema Hospital XPTO...")
        print("Obrigado por utilizar o sistema!")

        break

    else:

        print("Opção inválida! Escolha uma opção de 1 a 6.")
