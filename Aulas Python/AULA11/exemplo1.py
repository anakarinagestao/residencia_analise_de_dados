#Desempacotamento (unpacking)

pessoa = ['Jorge', 18, 'Programado', 'Java']
#dentro da variavel 'a' vai ficar o primeiro valor que é 'Jorge'
#por conta do asterisco, todo o resto vai estar dentro do 'b' - idade, curso e disciplina
a, *b = pessoa

#nesse caso tudo que for antes de 'c' vai estar dentro dessa variavel, Jorge 18 e programador
#na variavel 'd' vai ter so o Java
*c, d = pessoa

#o nome vai estar dentro da variavel 'e', a idade dentro da variavel 'f' e o resto dentro da variavel'g'
e, f, *g = pessoa

print(a)
print(b)
print(e)
print(g)
