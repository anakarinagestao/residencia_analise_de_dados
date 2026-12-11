# Residência de Dados — Aula 11
## Desempacotamento, Empacotamento, `zip()` e Conjuntos

Resumo da matéria da Aula 11, com base nos exemplos e no projeto prático desenvolvidos em sala.

## Objetivos da aula

- Compreender o **desempacotamento** de listas e o operador `*`.
- Passar **argumentos em funções** com `*` (posicionais) e `**` (nomeados).
- Combinar listas com a função **`zip()`** e transformar o resultado em dicionário, tupla ou lista.
- Conhecer a estrutura de dados **set (conjunto)** e suas operações.
- Aplicar conjuntos em situações reais, como comparar estoque e pedido.
- Consolidar o uso de **funções**, **matrizes** e **laços** no projeto de reserva de cinema.

## Desempacotamento (unpacking)

O desempacotamento permite atribuir os elementos de uma lista (ou tupla) a várias variáveis de uma só vez. O operador `*` agrupa o restante dos valores em uma nova lista.

```python
pessoa = ['Jorge', 18, 'Programador', 'Java']

a, *b = pessoa
# a recebe 'Jorge'
# b recebe [18, 'Programador', 'Java']

*c, d = pessoa
# d recebe 'Java'
# c recebe ['Jorge', 18, 'Programador']

e, f, *g = pessoa
# e recebe 'Jorge'
# f recebe 18
# g recebe ['Programador', 'Java']

print(a)   # Jorge
print(b)   # [18, 'Programador', 'Java']
print(e)   # Jorge
print(g)   # ['Programador', 'Java']
```

Regras importantes:

- O `*` pode aparecer **uma única vez** em cada lado da atribuição.
- A variável com `*` sempre recebe uma **lista** (mesmo que fique vazia).
- O nome "desempacotamento" vem do inglês *unpacking*.

## Passando argumentos com `*` e `**`

### `*` — desempacota uma lista em argumentos posicionais

```python
numeros = [10, 40, 60]

def somar(a, b, c):
    print(a + b + c)

somar(*numeros)
# Equivale a somar(10, 40, 60)
# Resultado: 110
```

O `*numeros` transforma cada elemento da lista em um argumento da função, respeitando a ordem.

### `**` — desempacota um dicionário em argumentos nomeados

```python
usuario = {
    "nome": "Mariana",
    "idade": 30,
    "endereco": {"rua": "Rua Bingen", "bairro": "Bingen"}
}

def apresentar(nome, idade, endereco):
    print(nome)
    print(idade)
    print(endereco["rua"])

apresentar(**usuario)
# Equivale a apresentar(nome="Mariana", idade=30, endereco={...})
```

Pontos importantes:

- As **chaves do dicionário precisam ter o mesmo nome** dos parâmetros da função.
- `**usuario` envia cada par `chave=valor` como argumento nomeado.
- Se o dicionário tiver uma chave que não existe na função, ocorre erro.

## Função `zip()`

A função `zip()` combina duas ou mais sequências em **pares**. O resultado pode ser convertido em:

- **`dict()`** → dicionário
- **`tuple()`** → tupla de tuplas
- **`list()`** → lista de tuplas

```python
nomes = ['Bernardo', 'Jorge', 'Marechal']
idades = [25, 36, 81]

dicionario_novo = dict(zip(nomes, idades))
print(dicionario_novo)
# {'Bernardo': 25, 'Jorge': 36, 'Marechal': 81}

tupla_nova = tuple(zip(nomes, idades))
print(tupla_nova)
# (('Bernardo', 25), ('Jorge', 36), ('Marechal', 81))

lista_nova = list(zip(nomes, idades))
print(lista_nova)
# [('Bernardo', 25), ('Jorge', 36), ('Marechal', 81)]
```

Observações:

- O `zip()` para quando a **menor** lista termina.
- É ideal para unir dados que fazem sentido em pares, como nome e idade.
- Usar `dict(zip(...))` é uma forma rápida de criar um dicionário a partir de duas listas.

## Conjuntos (sets)

Um **set** é uma estrutura de dados **não ordenada** e **sem elementos duplicados**. É representado por chaves `{}`, sem pares `chave: valor` (o que diferencia de um dicionário).

```python
a = {1, 2, 3, 4}
b = {1, 2}
```

### Operações principais

| Operação | Operador | Método | Descrição |
|---|---|---|---|
| União | `a | b` | `a.union(b)` | Junta todos os elementos, sem duplicar |
| Diferença | `a - b` | `a.difference(b)` | Elementos que estão em `a` e **não** em `b` |
| Interseção | `a & b` | `a.intersection(b)` | Elementos comuns aos dois conjuntos |
| Diferença simétrica | `a ^ b` | `a.symmetric_difference(b)` | Elementos que estão em um ou outro, mas não nos dois |
| Subconjunto | `a <= b` | `a.issubset(b)` | Verifica se todos os elementos de `a` estão em `b` |
| Superconjunto | `a >= b` | `a.issuperset(b)` | Verifica se todos os elementos de `b` estão em `a` |

### Exemplos

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)                      # {1, 2, 3, 4, 5, 6}
print(a.union(b))                 # {1, 2, 3, 4, 5, 6}

print(b - a)                      # {5, 6}
print(b.difference(a))            # {5, 6}

print(a & b)                      # {3, 4}
print(a.intersection(b))          # {3, 4}

print(a ^ b)                      # {1, 2, 5, 6}
print(a.symmetric_difference(b))  # {1, 2, 5, 6}
```

### Verificando subconjunto e superconjunto

```python
a = {1, 2, 3, 4}
b = {1, 2}

print(a <= b)              # False — a não está contido em b
print(a.issubset(b))       # False

print(a >= b)              # True — a contém todos os elementos de b
print(a.issuperset(b))     # True
```

### Aplicação prática — estoque vs pedido

```python
estoque = {'Notebook', 'Mouse', 'Teclado', 'Monitor'}
pedido = {'Mouse', 'Monitor', 'Impressora'}

# Produtos do pedido que estão disponíveis no estoque
print(estoque.intersection(pedido))
# {'Mouse', 'Monitor'}

# Produtos do pedido que NÃO estão disponíveis no estoque
print(pedido.difference(estoque))
# {'Impressora'}
```

Dica:

- Para saber o que **falta no estoque**, use `pedido.difference(estoque)`.
- Para saber o que o pedido **consegue atender**, use `pedido.intersection(estoque)`.

## Projeto prático — Sistema de reserva de cinema

O projeto da avaliação reúne vários conceitos da aula em um programa: **matrizes**, **funções**, **laços** e **validações**.

### Estrutura do sistema

O cinema é representado por uma **matriz** de 10 filas × 12 colunas. Cada posição guarda:

- `0` → assento **disponível**
- `1` → assento **reservado**

### Código completo (organizado)

```python
# Sistema de reserva de assentos de um Cinema
filas = 10
colunas = 12
valor_assento = 25.00

# Inicializando a matriz do cinema com todos os assentos livres (0)
cinema = []

for i in range(filas):
    linha = [0] * colunas
    cinema.append(linha)

# Função para exibir todos os assentos
def exibir_assentos():
    print("\n===== MAPA DE ASSENTOS =====")
    print("     ", end="")

    for j in range(colunas):
        print(f"{j + 1:3}", end="")

    print()

    for i in range(filas):
        print(f"Fila {i + 1:2}", end=" ")

        for j in range(colunas):
            print(f"{cinema[i][j]:3}", end="")

        print()

# Loop principal de reservas
while True:
    print("\n===== RESERVA DE CINEMA =====")

    fila = int(input("Digite a fila (negativo para sair): "))

    # Verificar se deseja encerrar
    if fila < 0:
        break

    coluna = int(input("Digite o assento/coluna: "))

    # Verificar se a fila e a coluna existem
    if fila < 1 or fila > filas:
        print("Erro! Fila inexistente.")
    elif coluna < 1 or coluna > colunas:
        print("Erro! Assento inexistente.")
    # Verificar se o assento já está reservado
    elif cinema[fila - 1][coluna - 1] == 1:
        print("Erro! Este assento já está reservado.")
    else:
        # Realizar a reserva
        cinema[fila - 1][coluna - 1] = 1
        print("Reserva realizada com sucesso!")

    # Exibir todos os assentos
    exibir_assentos()

# Calcular resultados finais
reservados = 0
disponiveis = 0

for i in range(filas):
    for j in range(colunas):
        if cinema[i][j] == 1:
            reservados += 1
        else:
            disponiveis += 1

# Estatísticas
total_assentos = filas * colunas
perc_reservados = (reservados / total_assentos) * 100
perc_disponiveis = (disponiveis / total_assentos) * 100
arrecadacao = reservados * valor_assento

# Relatório final
print("---- Relatório Final -----")
print("Total assentos:", total_assentos)
print("Assentos reservados:", reservados)
print(f"Percentual reservado: {perc_reservados:.2f}%")
print("Assentos disponíveis:", disponiveis)
print(f"Percentual disponível: {perc_disponiveis:.2f}%")
print(f"Total arrecadado: R$ {arrecadacao:.2f}")
print("Fim do programa!")
```

### Como funciona

1. A matriz é preenchida com `0` (assentos livres).
2. A função `exibir_assentos()` mostra o mapa, numerando filas e colunas.

   - `end=""` evita a quebra de linha entre os números.
   - `f"{valor:3}"` reserva **3 espaços** para alinhar as colunas.
3. O `while True` repete o menu até o usuário digitar uma fila **negativa**, que aciona o `break`.

   - `cinema[fila - 1][coluna - 1]` acessa o assento correto, pois o usuário digita valores a partir de `1`, mas os índices começam em `0`.
4. As validações seguem a ordem:

   - fila inexistente;
   - coluna inexistente;
   - assento já reservado;
   - senão, realiza a reserva.
5. Ao final, dois laços aninhados percorrem a matriz para contar assentos **reservados** e **disponíveis**.

   - `total_assentos = filas * colunas` calcula a capacidade total.
   - Os percentuais são calculados com regra de três: `(parte / total) * 100`.
   - `f"{perc:.2f}%"` formata o percentual com duas casas decimais.
6. A arrecadação é o número de reservados multiplicado pelo valor do assento (`R$ 25,00`).

## Resumo dos comandos e conceitos

| Item | Descrição |
|---|---|
| `a, *b = lista` | Desempacota o primeiro e agrupa o restante em `b` |
| `*c, d = lista` | Agrupa tudo menos o último em `c` |
| `e, f, *g = lista` | Pega os dois primeiros e agrupa o restante em `g` |
| `funcao(*lista)` | Envia os itens da lista como argumentos posicionais |
| `funcao(**dict)` | Envia os pares do dicionário como argumentos nomeados |
| `zip(l1, l2)` | Combina duas listas em pares |
| `dict(zip(l1, l2))` | Cria um dicionário a partir de duas listas |
| `set` (`{}`) | Estrutura sem duplicados e não ordenada |
| `|` / `union()` | União de conjuntos |
| `-` / `difference()` | Diferença de conjuntos |
| `&` / `intersection()` | Interseção de conjuntos |
| `^` / `symmetric_difference()` | Diferença simétrica |
| `<=` / `issubset()` | Verifica subconjunto |
| `>=` / `issuperset()` | Verifica superconjunto |

## Observações e dicas da aula

- O operador `*` no **desempacotamento** é sempre acompanhado de uma variável e agrupa valores em lista.
- Em funções, `*` **desempacota** na chamada (o oposto do empacotamento): `somar(*numeros)`.
- Para `**` funcionar com dicionários, os **nomes das chaves** devem coincidir com os parâmetros da função.
- O `zip()` é útil para transformar rapidamente duas listas em um dicionário, uma tupla ou uma lista de pares.
- Conjuntos **não preservam a ordem** e **eliminam duplicados** automaticamente.
- `difference()` depende da ordem: `a.difference(b)` é diferente de `b.difference(a)`.
- Em matrizes, o primeiro índice é a **linha** e o segundo é a **coluna** — ambos começam no zero.
- Para alinhar saídas em forma de tabela, use a formatação com `f"{valor:3}"` (3 espaços) e o parâmetro `end=""` para manter o conteúdo na mesma linha.
