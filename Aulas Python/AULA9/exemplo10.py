aluno = {
    "nome": "António",
    "idade": 25,
    "curso": "Programação"
}

aluno['curso'] = 'Programação em Python'
aluno['peso'] = 80
aluno['ativo'] = True

for a in aluno.values():
    print(f'{a}')