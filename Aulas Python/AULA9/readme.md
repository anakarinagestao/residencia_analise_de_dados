# Residência de Software — Aula 9  
## Tuplas e Dicionários em Python

Resumo do conteúdo praticado na Aula 9, com base nos exemplos e exercícios desenvolvidos em sala.

## Objetivos da aula

- Conhecer as **tuplas**: estrutura ordenada, indexada e **imutável**.
- Acessar elementos de tuplas simples e aninhadas.
- Entender o comportamento da tupla na memória com `id()`.
- Ordenar tuplas com `sorted()`, `reversed()` e a função `lambda`.
- Percorrer tuplas com laços e calcular totais com `sum()`.
- Conhecer os **dicionários**: estrutura de pares `chave: valor`.
- Criar, consultar, alterar e adicionar dados em dicionários.
- Utilizar os métodos `update()`, `get()`, `values()` e `items()`.

## Tuplas em Python

Uma tupla é uma estrutura de dados **ordenada** e **imutável**. A principal diferença para a lista é que, depois de criada, uma tupla **não pode ser alterada**. Ela é representada por parênteses:

```python
pessoa = ("João", 23, "Solteiro", ("Programador", "Java"))
```

### Características principais

- **Imutável:** não é possível adicionar, remover ou alterar itens diretamente.
- **Ordenada:** os elementos permanecem na posição em que foram criados.
- **Indexada:** cada item possui um índice, começando do zero.
- **Heterogênea:** pode guardar textos, números e até outras tuplas no mesmo conjunto.

### Verificando o tipo e o tamanho

A função `type()` mostra o tipo do dado, e `len()` retorna a quantidade de elementos:

```python
print(type(pessoa))   # <class 'tuple'>
print(len(pessoa))    # 4
```

Como a tupla pode ter outra tupla dentro, o acesso a posições aninhadas é feito com índices sucessivos:

```python
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3][0])
# João 23 Solteiro Programador
```

Nesse exemplo, `pessoa[3]` é a tupla `("Programador", "Java")`, e `pessoa[3][0]` acessa o primeiro elemento dela: `"Programador"`.

## Imutabilidade e o comportamento de `id()`

A função `id()` retorna um identificador único do objeto enquanto ele existe na memória. Como a tupla é imutável, qualquer operação que pareça alterá-la **cria uma nova tupla**, mantendo a original intacta.

```python
pessoa = ("João", 23, "Solteiro", ("Programador", "Java"))
print(id(pessoa))

pessoa_antiga = pessoa
pessoa = pessoa + ("joao@gmail.com",)

print(id(pessoa))
print(pessoa_antiga)  # permanece como estava
print(pessoa)         # nova tupla com o e-mail
```

Pontos importantes:

- A concatenação `pessoa + ("joao@gmail.com",)` gera uma **nova tupla**.
- `pessoa_antiga` continua apontando para a tupla original.
- O `id()` muda, pois a nova tupla é um novo objeto na memória.

## Ordenando tuplas

A tupla não possui o método `sort()`, mas podemos usar funções que retornam listas ou novas tuplas ordenadas.

### `sorted()`

Retorna uma **lista** em ordem crescente, sem alterar a tupla original:

```python
times = ('Flamengo', 'Vasco', 'Botafogo', 'Fluminense', 'América', 'Serrano')
print(sorted(times))
```

### Ordem decrescente

Com o parâmetro `reverse=True`:

```python
print(sorted(times, reverse=True))
```

### Invertendo a ordem com `reversed()`

`reversed()` retorna um iterador com os elementos na ordem inversa. Para transformar novamente em tupla, usamos `tuple()`:

```python
print(tuple(reversed(times)))
```

### Ordenando tuplas aninhadas com `lambda`

Quando a tupla contém outras tuplas, podemos indicar **qual campo será usado na ordenação** com o parâmetro `key`:

```python
times2 = (
    (1, 'Flamengo'),
    (2, 'Vasco'),
    (3, 'Botafogo'),
    (4, 'Fluminense'),
    (5, 'América'),
    (6, 'Serrano')
)

print(sorted(times2, key=lambda time: time[1], reverse=False))
```

Nesse código:

- `key=lambda time: time[1]` faz a ordenação pelo **segundo elemento** de cada tupla interna (o nome do time).
- Para ordenar pelo número, bastaria usar `time[0]`.
- `reverse=False` mantém a ordem crescente; `True` inverteria.

## Percorrendo tuplas com `for`

Quando temos uma tupla de tuplas, o `for` percorre cada item da tupla externa:

```python
funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

for f in funcionarios:
    print(f[1])
```

Aqui, `f` é cada tupla interna (ex.: `("Ana", 5000)`), e `f[1]` acessa o salário.

## Somando elementos de uma tupla

Existem várias formas de somar os valores de uma tupla aninhada. A mais compacta usa `sum()` com uma expressão geradora:

```python
total = sum(f[1] for f in funcionarios)
print(f'Total pago aos funcionários: R$ {total:.2f}')
```

Também é possível montar uma lista com os salários e depois somar:

```python
salarios = []

for f in funcionarios:
    salarios.append(f[1])

total = sum(salarios)
print(f"Total: R$ {total}")
```

Ou usar um acumulador manual:

```python
salario_total = 0

for f in funcionarios:
    salario_total = salario_total + f[1]

print(salario_total)
```

## Dicionários em Python

Um dicionário é uma estrutura de dados que guarda pares de **chave e valor**:

```python
aluno = {
    "nome": "Antônio",
    "idade": 25,
    "curso": "Programação"
}
```

### Alterando valores

Para atualizar o valor de uma chave existente, atribuímos um novo valor:

```python
aluno['curso'] = 'Programação em Python'
```

### Adicionando novas chaves

Se a chave ainda não existe, a atribuição simplesmente cria um novo par:

```python
aluno['peso'] = 80
aluno['ativo'] = True
```

### Adicionando vários itens com `update()`

O método `update()` permite adicionar ou atualizar vários pares de uma só vez:

```python
aluno.update({'bairro': 'Centro', 'uf': 'RJ'})
```

### Consultando valores com `get()`

O método `get()` retorna o valor associado a uma chave, sem gerar erro caso ela não exista:

```python
print(aluno.get('nome'))
```

### Percorrendo valores com `values()`

`values()` retorna somente os valores do dicionário:

```python
for a in aluno.values():
    print(f'{a}')
```

### Percorrendo chaves e valores com `items()`

`items()` retorna pares `(chave, valor)` para percorrer o dicionário por completo:

```python
for nome, curso in aluno.items():
    print(nome, curso)
```

## Criando um dicionário a partir do teclado

Podemos começar com um dicionário vazio e preenchê-lo com dados digitados pelo usuário:

```python
aluno2 = {}

aluno2['nome'] = input("Digite o seu nome: ")
aluno2['idade'] = int(input("Digite a idade: "))
aluno2['curso'] = input("Digite o curso: ")

print(aluno2)
```

## Observações e dicas da aula

- Tupla usa **parênteses** e é **imutável**; lista usa **colchetes** e é mutável.
- Para criar uma tupla com um único elemento, a vírgula é obrigatória: `("a",)`.
- A concatenação de tuplas gera uma **nova tupla**; a original permanece na memória.
- `sorted()` funciona com tuplas e devolve uma **lista** ordenada.
- `reversed()` devolve um iterador; para ter uma tupla novamente, use `tuple()`.
- Em tuplas aninhadas, `key=lambda` define qual elemento será considerado na ordenação.
- Dicionários usam **chaves** como identificadores, e as chaves devem ser únicas.
- A função `sum()` sobre uma expressão geradora é uma forma elegante de totalizar valores.

## Resumo

Nesta aula exploramos duas estruturas de dados fundamentais do Python. As **tuplas** são ideais para guardar dados fixos e imutáveis, como cadastros e registros que não devem ser alterados. Já os **dicionários** são perfeitos para organizar informações em pares de chave e valor, facilitando buscas e atualizações. O domínio de índices, ordenação e laços sobre essas estruturas é essencial para avançar na lógica de programação.
