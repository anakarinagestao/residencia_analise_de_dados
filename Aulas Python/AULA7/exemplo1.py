#Resumo do fluxo
#O computador sorteia um número de 1 a 100.
#O jogador digita um palpite.
#O contador de tentativas aumenta.
#Se acertou, o jogo mostra a quantidade de tentativas e termina.
Se errou, o jogo dá a dica (maior ou menor) e volta ao passo 2.

import random #importa a biblioteca que gera números aleatórios

numero_secreto = random.randint(1,100)
#random.randint(1,100) gera um número aleatório entre 1 e 100 e o resultado fica guardado na variavel numero_secreto
tentativas = 0
#cria uma variável que começa em zero e vai contar quantos palpites o jogador ja fez
print("Tentativas de acerto de um número")

while True:#cria um laço infinito que só vai parar quando o jogador acertar o número secreto
    palpite = int(input("Digite seu palpite:"))
    tentativas += 1 #o mesmo que tentativa mais um

    if palpite == numero_secreto:
        print(f"Você acertou o número {numero_secreto} em {tentativas} tentativas!")
        break
    elif palpite < numero_secreto: 
        print("Dica o número deve ser maior!")    
    else:
        print("Dica o número deve ser menor!")
        