# Residência de Dados — Aula 5  
## Estruturas de Repetição em Python — `for` e `while`

Resumo do conteúdo praticado na Aula 5, com base nos exemplos e atividades desenvolvidos em sala.

## Objetivos da aula

- Entender quando usar estruturas de repetição no código.
- Utilizar o laço `for` com strings e com a função `range`.
- Utilizar o laço `while` quando não se sabe previamente o número de repetições.
- Controlar a execução com `break` e `continue`.
- Usar a cláusula `else` associada a laços de repetição.

## Estruturas de repetição

As estruturas de repetição permitem executar um bloco de código várias vezes, evitando repetição manual e deixando o programa mais eficiente. Em Python, as principais são o `for` e o `while`.

## Laço `for`

O `for` percorre uma sequência (como uma string ou um intervalo de números) executando o bloco uma vez para cada item.

### Percorrendo uma string

```python
linguagem = "Python"

for i in linguagem:
    print(i)
```

Como funciona:

- `for i in linguagem` percorre letra por letra da palavra.
- O `for` passa por cada caractere, um de cada vez.
- `print(i)` mostra cada caractere da string.

Saída:

```
P
y
t
h
o
n
```

### Usando `range`

A função `range` gera uma sequência de números. O formato mais comum é `range(início, fim)`, onde o `fim` **não é incluído**.

```python
for i in range(5):
    print(i)
```

Saída:

```
0
1
2
3
4
```

Observações:

- `range(5)` vai de `0` a `4`, pois o último número não entra.
- `range(1, 6)` vai de `1` a `5`.
- `in` dentro do `for` significa "em" ou "dentro de".

### Passo negativo — contagem regressiva

Podemos indicar o passo da contagem como terceiro argumento do `range`.

```python
for i in range(10, 0, -1):
    print(i)
```

Como funciona:

- `10` é o valor inicial.
- `0` é o valor final (não incluído).
- `-1` é o passo — dá um salto de -1 a cada repetição.

Saída: de `10` até `1` em ordem decrescente.

## Comando `break`

O `break` encerra o laço imediatamente quando uma condição é atendida.

```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)
print("Fim de programa")
```

Saída:

```
1
2
Fim de programa
```

O `break` encerra o laço quando encontra o valor desejado, saindo da repetição sem continuar.

## Comando `continue`

O `continue` pula a iteração atual e segue para a próxima, sem encerrar o laço.

```python
for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)
print("Fim de programa!")
```

Saída:

```
1
2
4
5
Fim de programa!
```

O `continue` ignora o valor atual (no caso, o `3`) e continua a execução do laço normalmente.

## Cláusula `else` com `for`

O `else` pode ser usado junto com o `for`. Ele é executado quando o laço termina **sem** ser interrompido por um `break`.

```python
for i in range(10, 0, -1):
    print(i)
else:
    print("Laço finalizado")
```

Se o laço for verdadeiro e terminar normalmente, o `else` é executado. Se for interrompido por `break`, o `else` **não** executa.

## Laço `while`

O `while` repete enquanto uma condição for verdadeira. Ele é usado quando **não sabemos quantas vezes** o bloco será executado.

### Exemplo básico

```python
senha = ""

while senha != "123":
    senha = input("Digite a senha: ")
print("Acesso permitido")
```

Como funciona:

- Enquanto (`while`) a senha for diferente de `123`, o programa continua pedindo.
- Quando o usuário digita `123`, o laço encerra e o acesso é permitido.

### Exemplo com tentativas limitadas

```python
senha_correta = "123"
tentativa = 0

while tentativa < 3:
    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa = tentativa + 1
        print(f"Senha incorreta. Tentativas restantes: {3 - tentativa}")
else:
    print("Usuário bloqueado....")
```

Detalhes:

- A variável `tentativa` controla quantas vezes o laço roda.
- O `break` encerra o laço quando a senha está correta.
- A f-string `f"..."` formata a string para exibir o valor da variável dentro do texto.
- O `else` do `while` é executado quando o laço termina sem `break` — nesse caso, quando o usuário esgota as três tentativas.

## Exercícios práticos

A partir dos exemplos da aula, os exercícios trabalhados e sugeridos foram:

1. Percorrer uma palavra com `for` e exibir cada letra em uma linha.
2. Exibir os números de 0 a 4 usando `range`.
3. Imprimir uma contagem regressiva de 10 até 1 usando passo negativo.
4. Usar `break` para encerrar um laço ao encontrar um valor específico.
5. Usar `continue` para pular um valor e continuar a repetição.
6. Validar senha com `while` repetindo até o usuário acertar.
7. Validar senha com limite de três tentativas e mensagem de bloqueio.
8. Exibir os números pares de 1 a 10 usando `for` e o operador `%`.
9. Exibir os números pares de 2 até um valor informado usando `while`.
10. Usar `else` com `for` ou `while` para exibir uma mensagem ao final do laço.

### Exemplo resolvido — números pares com `for`

```python
for numero in range(1, 11):
    if numero % 2 == 0:
        print(numero)
```

Saída:

```
2
4
6
8
10
```

### Exemplo resolvido — números pares com `while`

```python
numero_final = int(input("Digite um número: "))
numero_inicial = 2

while numero_inicial <= numero_final:
    if numero_inicial % 2 == 0:
        print(f"{numero_inicial} é par")
    numero_inicial = numero_inicial + 1
```

## Resumo dos principais comandos

| Comando/Estrutura | Função |
|---|---|
| `for i in sequencia` | Repete para cada item da sequência |
| `range(início, fim)` | Gera uma sequência de números (fim não incluído) |
| `range(início, fim, passo)` | Gera a sequência com passo definido |
| `while condição` | Repete enquanto a condição for verdadeira |
| `break` | Encerra o laço imediatamente |
| `continue` | Pula a iteração atual e continua o laço |
| `else` com `for`/`while` | Executa quando o laço termina sem `break` |

## Observações e dicas da aula

- Use `for` quando souber o número de repetições ou precisar percorrer uma sequência.
- Use `while` quando a repetição depender de uma condição e o número de vezes for desconhecido.
- No `range`, o valor final **não** é incluído.
- O passo negativo (`-1`) permite percorrer sequências em ordem decrescente.
- `break` para o laço; `continue` apenas pula a repetição atual.
- O `else` associado ao laço executa somente quando não houve `break`.
- O operador `%` (resto da divisão) é útil para identificar números pares: `numero % 2 == 0`.
- A f-string é usada para inserir valores de variáveis dentro de um texto: `f"Tentativas restantes: {3 - tentativa}"`.
