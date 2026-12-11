funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

total = sum(f[1] for f in funcionarios)

print(f'Total pago aos funcionários: R$ {total:.2f}')
