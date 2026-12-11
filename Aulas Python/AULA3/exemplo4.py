#Vamos construir a média do aluno
nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))
media = (nota1 + nota2)
print(f"Média: {media:.1f}")

if media >=9:
    print ("Aprovado com louvor!")
elif media >=7:
    print("Aprovado")
elif media >=5:
    print ("Recuperação")
else:
    print("Reprovado") 

#Algumas observações , o programa le em ordem sempre devemos começar do maior
#Observação sobre as condições precisa começar com if e terminar com else , o elif pode repetir quantas vezes precisar 
#O elif é liberado quantas vezes precisar 
# O if é a condição e o else termina essa condição. O else é o contraposto
#.1f é uma casa decimal
#% é o resto da divisão
#input retorna ao texto
#int antes do input , significa numero inteiro e float é numero quebrado (precisa ser com . e não com , )
#o print
#elif é a condição de if , e o else é o caso contrário.
#if =se , elif = se não se , else = se não
