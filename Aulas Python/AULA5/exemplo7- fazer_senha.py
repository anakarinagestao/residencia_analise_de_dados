senha_correta="123"
tentativa=0

while tentativa < 3:
    senha = input("Digite a senha:")
    
    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa = tentativa + 1
        print(f"Senha incorreta tentativas restantes {3-tentativa}")
        #imprime a quantidade de tentativas restantes ,o f é para formatar a string e colocar o valor da variável dentro da string.
else:
    print("Usuário bloqueado....")
    # o print dentro do else é executado quando o while termina sem que o break seja acionado, ou seja, quando o usuário esgota as tentativas.