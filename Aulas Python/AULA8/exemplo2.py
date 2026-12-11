try:
    numero = int(input('Digite um número:'))
    print(60/numero)
    print("Continuação de programa...")
except ZeroDivisionError: #erro (descrito abaixo)
    print('Não é possível dividir número por zero!')
except ValueError: #coloca uma letra dentro do código. Você trabalha os erros possíveis e testa
    print("Caracteres inválidos na entrada de dados!")
except Exception: #generaliza todos os erros sem especificar
    print("Ocorreu um erro inesperado!")
print("Fim de programa!")

#except avisa o erro , você pode ir encontrando os erros e adicionando ou usar o exception 
