# Residência de Dados — Aula 3  
## Estruturas Condicionais em Python — Prática e Revisão

Resumo do conteúdo estudado e praticado na Aula 3, com base nos exemplos e exercícios desenvolvidos em sala.

## Objetivos da aula

- Revisar e consolidar as estruturas condicionais estudadas na Aula 2.
- Praticar a construção de decisões com `if`, `elif` e `else`.
- Trabalhar com operadores relacionais e lógicos em situações reais.
- Conhecer formas alternativas de seleção: `match...case` e operador ternário.
- Resolver exercícios aplicando os conceitos de tomada de decisão.

## O que é uma estrutura condicional?

Uma estrutura condicional permite que o programa **tome decisões**. Ela verifica se uma condição é verdadeira ou falsa e, conforme o resultado, executa um bloco de código específico.

As principais estruturas em Python são:

- **if:** executa um bloco quando a condição é verdadeira.
- **elif:** verifica uma nova condição quando a anterior não foi atendida.
- **else:** executa o bloco alternativo quando nenhuma condição anterior é verdadeira.

## Indentação

A indentação define quais comandos pertencem a cada bloco. A recomendação oficial do Python é usar **quatro espaços** por nível. Ao final da condição, é obrigatório colocar **dois-pontos** (`:`).

```python
idade = 20
if idade >= 18:
    print("Maior de idade")
print("Fim de Programa")
```

No exemplo, a linha `print("Fim de Programa")` está fora do bloco do `if`, pois não tem indentação — por isso executa sempre.

## Operadores relacionais

São usados para comparar valores. O resultado de uma comparação é um valor booleano: `True` ou `False`.

| Operador | Significado | Exemplo | Resultado |
|---|---|---|---|
| `==` | Igual a | `5 == 5` | `True` |
| `!=` | Diferente de | `5 != 3` | `True` |
| `>` | Maior que | `8 > 5` | `True` |
| `<` | Menor que | `2 < 7` | `True` |
| `>=` | Maior ou igual a | `10 >= 10` | `True` |
| `<=` | Menor ou igual a | `6 <= 8` | `True` |

## Operadores lógicos

Permitem combinar ou inverter condições e são muito usados em estruturas de decisão.

| Operador | Significado |
|---|---|
| `and` | Verdadeiro quando **todas** as condições são verdadeiras |
| `or` | Verdadeiro quando **pelo menos uma** condição é verdadeira |
| `not` | Inverte o resultado da condição |

Observações importantes:

- Com `and`, se uma condição for falsa, o resultado geral é falso.
- Com `or`, basta uma condição verdadeira para o resultado ser verdadeiro.
- `not` nega o valor: `not True` vira `False` e `not False` vira `True`.

## `if`, `elif` e `else`

A estrutura começa com `if`, pode ter vários `elif` e termina com `else`. As condições são avaliadas **em ordem**, por isso é importante começar pelas faixas mais altas ou mais específicas.

```python
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
print(f"Média: {media:.1f}")

if media >= 9:
    print("Aprovado com louvor!")
elif media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")
```

Detalhes importantes desse exemplo:

- `input` retorna texto; `int` converte para inteiro e `float` para número decimal (usando ponto, não vírgula).
- `f"Média: {media:.1f}"` formata o número com uma casa decimal.
- `%` retorna o resto da divisão.
- `if` inicia a estrutura, `else` encerra e `elif` pode ser repetido quantas vezes for necessário.

## `match...case`

Disponível a partir do Python 3.10, compara um valor com diferentes possibilidades. O caso padrão é representado por `case _`, que funciona como o `else`. Ao contrário do `switch` de outras linguagens, não precisa de `break`.

```python
dia_semana = int(input("Digite o n° do dia da semana: "))

match dia_semana:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda")
    case 3:
        print("Terça")
    case 4:
        print("Quarta")
    case 5:
        print("Quinta")
    case 6:
        print("Sexta")
    case 7:
        print("Sábado")
    case _:
        print("Dia inválido!")
```

## Operador ternário

Concentra uma decisão simples em uma única linha. É indicado para condições curtas; não aceita `elif`.

```python
idade = int(input("Digite a idade: "))
resposta = "Maior de idade" if idade >= 18 else "Menor de idade"
print(resposta)
```

Outro exemplo:

```python
a = 10
b = 5
maior = a if a > b else b
print(f"Maior número: {maior}")
```

## Valores booleanos e `not`

Uma condição pode ser testada diretamente quando a variável é um valor booleano (`True` ou `False`).

```python
ativo = True

if ativo:
    print("O recurso está ok")
else:
    print("Recurso inativado")
```

Com `not`, o valor é invertido:

```python
ativo = True

if not ativo:
    print("Recurso inativado")
else:
    print("O recurso está ok")
```

## Exemplo com operadores lógicos

```python
hora = int(input("Digite a hora (0-23): "))

if hora < 0 or hora > 23:
    print("Hora inválida. Digite um valor entre 0 e 23.")
elif hora >= 8 and hora <= 12:
    print("Horário comercial")
elif hora >= 13 and hora <= 14:
    print("Horário de almoço!")
elif hora >= 15 and hora <= 18:
    print("Horário comercial")
else:
    print("Fora do horário comercial")
```

## Exercícios praticados

1. Leia um número e informe se ele é positivo, negativo ou zero.
2. Leia quatro notas, calcule a média e informe se o aluno foi aprovado ou reprovado.
3. Leia dois números e encontre o maior deles.
4. Crie uma calculadora simples para soma, subtração, multiplicação e divisão.
5. Determine se o usuário deve usar fila preferencial ou fila comum.
6. Classifique um jogador por categoria conforme a idade.
7. Calcule a arrecadação da venda de pães e broas e o valor guardado na poupança.
8. Calcule quantos litros de gasolina o motorista conseguiu colocar no tanque.
9. Leia um número e informe se ele é par ou ímpar.
10. Calcule o IMC.
11. Classifique as regras de votação conforme a idade.
12. Verifique se dois números são múltiplos um do outro.

### Exemplo resolvido — positivo, negativo ou zero

```python
numero = int(input("Digite um número inteiro: "))

if numero > 0:
    print("O número é positivo")
elif numero < 0:
    print("O número é negativo")
else:
    print("O número é zero")
```

## Resumo

As estruturas condicionais são a base da tomada de decisão em Python. Com `if`, `elif` e `else`, combinados com operadores relacionais e lógicos, é possível criar regras completas para os mais diversos problemas. O operador ternário simplifica decisões curtas, enquanto `match...case` oferece uma seleção direta por valores. A prática dos exercícios reforça o entendimento e a escrita correta do código.
