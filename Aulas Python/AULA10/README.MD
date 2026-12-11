# Residência de Dados — Aula 10  
## Funções em Python

Resumo da matéria sobre funções, com base nos exemplos desenvolvidos em sala.

## Objetivos da aula

- Criar e chamar funções com `def`.
- Trabalhar com parâmetros obrigatórios, nomeados e com valor padrão (`default`).
- Utilizar o `return` para devolver valores.
- Entender funções com **retorno múltiplo**.
- Aplicar **anotações de tipo** (`type hints`).
- Usar funções com **listas** e **dicionários**.
- Conhecer **docstrings** para documentar funções.

## O que é uma função?

Uma função é um bloco de código reutilizável que executa uma tarefa específica. As principais vantagens de usar funções são:

- **Organizar** o código em partes menores e legíveis.
- **Reutilizar** o mesmo bloco sem repetir código.
- Facilitar a **entrada e saída** de dados (parâmetros e retorno).
- Facilitar a **realização de testes** em partes isoladas do programa.

## Criando uma função com `def`

Para criar uma função, usamos a palavra-chave `def`, seguida do nome da função, parênteses e dois-pontos. O corpo da função fica indentado.

```python
def saudacao():
    print("teste")

# Chamando a função duas vezes
saudacao()
saudacao()
```

Ao chamar `saudacao()` duas vezes, a mensagem é exibida duas vezes — isso mostra a reutilização de código.

### Função para exibir um menu

Funções também podem ser usadas para organizar telas e menus:

```python
def mostrar_menu():
    print("--------Sistema de Gerenciamento de Clientes--------")
    print("1-Cadastrar")
    print("2-Alterar")
    print("3-Excluir")
    print("4-Consultar")

mostrar_menu()
```

## Parâmetros

Parâmetros são valores que a função **espera receber** no momento da chamada. Eles precisam ser passados na ordem em que foram definidos, caso não sejam nomeados.

```python
def saudar(nome):
    print(f"Olá,{nome}!")

saudar("Ana")
```

### Parâmetros e argumentos

- **Parâmetro:** a variável declarada na definição da função (no exemplo, `nome`).
- **Argumento:** o valor enviado na chamada (no exemplo, `"Ana"`).

## Retorno com `return`

A palavra `return` devolve um valor da função para quem a chamou. Depois do `return`, a função encerra a execução.

```python
def soma(a, b, c):
    return a + b + c

print(f"Resultado: {soma(20, 40, 10)}")
```

Nesse exemplo, os parâmetros `a`, `b` e `c` são obrigatórios, e a função devolve a soma dos três valores.

## Parâmetros nomeados

Na chamada, podemos indicar o nome de cada parâmetro, sem depender da ordem original.

```python
def cadastro(nome, idade):
    print(nome, idade)

cadastro(nome="Roberto", idade=20)
```

## Parâmetros com valor padrão (`default`)

Um parâmetro pode ter um valor predefinido. Quando a função é chamada sem esse argumento, o valor padrão é usado.

```python
def saudar(nome="Visitante"):
    print(nome)

saudar()        # usa o valor padrão: "Visitante"
saudar("Roni")  # usa o argumento informado
```

## Anotações de tipo (`type hints`)

As anotações de tipo informam qual tipo de dado se espera em cada parâmetro e no retorno. Elas funcionam como documentação e não impedem que valores de outros tipos sejam passados.

```python
def cadastro(nome: str, idade: int):
    print(nome, idade)
```

Aqui indicamos que `nome` deve ser uma `str` e `idade` um `int`.

## Funções com mais de um retorno

Uma função pode devolver vários valores ao mesmo tempo. Python agrupa esses valores em uma **tupla**, e podemos desempacotá-los em variáveis separadas.

```python
def operacoes(a, b):
    return a + b, a - b, a * b, a / b

soma, sub, mult, div = operacoes(10, 2)

print(f"Soma: {soma}")
print(f"Subtração: {sub}")
print(f"Multiplicação: {mult}")
print(f"Divisão: {div}")
```

Também é possível acessar apenas um dos valores usando o índice:

```python
resultado = operacoes(10, 2)
print(f"Divisão: {resultado[3]}")
```

## Funções com listas

Funções podem receber listas como parâmetro e processar seus elementos.

### Exemplo: cálculo de comissão

Uma função que recebe uma lista de vendas e calcula:

- **Comissão por quantidade:** R$ 20,00 por venda → `20 * len(lista)`.
- **Comissão percentual:** 1% sobre o total vendido → `0.01 * sum(lista)`.

```python
def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_quant_venda, comissao_percentual

vendas = [200, 500, 1000, 2000, 5000, 3000]

comissao1, comissao2 = calcular_comissao(vendas)

print("Comissão por quantidade:", comissao1)
print("Comissão por percentual:", comissao2)
```

### Retornando uma lista

A mesma função pode devolver os resultados dentro de uma lista e acessá-los pelo índice:

```python
def calcular_comissao(lista: list):
    comissao_quant_venda = 20.00 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return [comissao_quant_venda, comissao_percentual]

vendas = [200, 500, 1000, 2000, 5000, 3000]

print(f'Valor por quantidade: {calcular_comissao(vendas)[0]}')
print(f'Valor percentual: {calcular_comissao(vendas)[1]}')
```

## Funções com dicionários

A função pode processar os dados de um dicionário. No exemplo, cada chave é o nome de um vendedor e o valor é a lista de vendas daquele vendedor.

```python
def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_quant_venda, comissao_percentual

vendas = {
    "Carlos":  [200, 600, 1000, 2000, 5000, 3000],
    "Ana":     [800, 100, 1000, 2000, 5000, 3000],
    "Adriana": [100, 400, 1000, 2000, 5000, 3000],
    "Alberto": [250, 200, 1000, 2000, 5000, 3000]
}

for vendedor in vendas:
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])
    print(f"Vendedor: {vendedor}")
    print(f"Comissão por quantidade: {comissao1:.2f}")
    print(f"Comissão por percentual: {comissao2:.2f}")
```

Pontos importantes:

- `vendas[vendedor]` retorna a **lista de vendas** de cada vendedor.
- `len(lista)` conta quantas vendas existem.
- `sum(lista)` soma todos os valores da lista.
- `:.2f` formata o resultado com duas casas decimais.

## Docstring

A `docstring` é um texto de documentação colocado logo no início da função, entre três aspas. Ela explica o que a função faz.

```python
def calcular_comissao(lista: list):
    '''
    Recebe uma lista de vendas e calcula suas comissões.
    '''
    comissao_quant_venda = 20.00 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return [comissao_quant_venda, comissao_percentual]
```

## Observações e dicas

- Depois de `def`, a linha termina com dois-pontos (`:`) e o corpo é indentado.
- `return` **não recebe sinal de igual**: o correto é `return a + b + c`, e não `return = a + b + c`.
- Parâmetros obrigatórios devem ser passados na chamada; caso contrário, ocorre erro.
- Parâmetros com valor padrão permitem chamadas mais flexíveis.
- Funções que não têm `return` devolvem `None` automaticamente.
- Um retorno múltiplo na prática devolve uma **tupla**, que pode ser desempacotada.
- Documentar com `docstring` e anotações de tipo deixa o código mais claro para a equipe.

## Exercícios de fixação

1. Crie uma função `saudacao()` que exiba uma mensagem de boas-vindas e chame-a duas vezes.
2. Crie uma função `saudar(nome)` que receba um nome e imprima `Olá, {nome}!`.
3. Crie uma função `soma(a, b, c)` que retorne a soma de três números e imprima o resultado.
4. Crie uma função `cadastro(nome, idade)` que exiba os dados usando argumentos nomeados.
5. Crie uma função `saudar(nome="Visitante")` e teste a chamada com e sem argumento.
6. Crie uma função `operacoes(a, b)` que retorne soma, subtração, multiplicação e divisão, e desempacote os resultados.
7. Crie uma função que receba uma lista de vendas e retorne a comissão por quantidade (R$ 20,00 por venda) e a comissão percentual (1% do total).
8. Refaça o exercício anterior usando um dicionário de vendedores e exiba a comissão de cada um.

## Resumo

Funções são blocos reutilizáveis que recebem parâmetros, processam dados e podem devolver resultados com `return`. O Python permite parâmetros nomeados, valores padrão, anotações de tipo, retorno múltiplo e documentação por docstring. Combinadas com listas e dicionários, as funções ajudam a escrever códigos mais organizados, legíveis e fáceis de manter.
