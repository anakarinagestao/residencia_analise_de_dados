nome = input("Digite do cliente: ")
saldo = float(input("Digite o saldo do cliente:"))
saque = float(input("Digite o valor do saque: "))

if saque <= 0:
    print("Valor de saque inválido.")
elif saque > saldo:
    print("Saldo insuficiente para realizar o saque.")
else:
    saldo -= saque # saldo = saldo - saque
    print(f"Saque realizado com sucesso! \t Novo saldo: R${saldo:.2f}")

