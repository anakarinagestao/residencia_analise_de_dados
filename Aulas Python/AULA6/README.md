# Residência de Dados — Aula 6
## Estruturas de Dados em Python — Listas

Resumo do conteúdo estudado na Aula 6, com base na matéria dos PDFs e nos exemplos e exercícios desenvolvidos em sala.

## Objetivos da aula

- Entender o que são estruturas de dados e para que servem.
- Trabalhar com listas: criação, acesso, fatiamento e índices negativos.
- Adicionar, remover, localizar e ordenar elementos.
- Usar `enumerate` e `zip` para percorrer e combinar listas.
- Revisar loops (`for`, `while`) aplicados a listas.
- Resolver exercícios de soma, busca, remoção e processamento de listas.

## Estruturas de dados

Uma estrutura de dados é um modo próprio de **organizar, armazenar e gerenciar dados** para que possam ser usados de forma rápida e eficiente. Os tipos principais são listas, tuplas e dicionários. Elas ajudam a guardar informações na memória do computador de forma lógica.

## Lista

Uma lista em Python é uma estrutura de dados **mutável** e **ordenada**, usada para armazenar uma coleção de itens em uma única variável.

### Características principais

- **Mutável:** permite mudar, adicionar ou remover itens depois que a lista já foi criada.
- **Ordenada:** os itens ficam em uma ordem fixa e não mudam sozinhos.
- **Indexada:** cada item tem um número de posição chamado **índice**, e a contagem começa sempre no **zero**.
- **Misturada:** pode guardar textos, números e outros tipos de dados juntos na mesma lista.

Exemplo:

```python
frutas = ["laranja", "abacate", "morango", "ameixa"]
# índice:       0          1         2          3
```

## Acesso aos elementos

Para acessar um item, usa-se o índice entre colchetes:

```python
frutas = ["laranja", "abacate", "morango", "ameixa"]
print(frutas[0])   # laranja
print(frutas[2])   # morango
```

### Índices negativos

Permitem acessar os elementos **de trás para frente**:

```python
frutas = ["laranja", "abacate", "morango", "ameixa"]
#            -4         -3         -2         -1

print(frutas[-1])   # ameixa
print(frutas[-2])   # morango
print(frutas[-3])   # abacate
print(frutas[-4])   # laranja
```

### Função `len()`

A função `len()` retorna o tamanho da lista (quantidade de elementos):

```python
print(len(frutas))   # 4
```

## Slice (fatiamento)

O slice permite acessar uma parte de uma sequência. A sintaxe é:

```
sequencia[inicio:fim:passo]
```

- **início:** índice onde começa (inclusivo).
- **fim:** índice onde termina (**não é incluído**).
- **passo:** intervalo entre os elementos (opcional).

Exemplos:

```python
numeros = [10, 20, 50, 100, 80, 50, 90]
#           0   1   2    3   4   5   6

print(numeros[3:])      # [100, 80, 50, 90]  — do índice 3 até o final
print(numeros[:3])      # [10, 20, 50]       — do início até o índice 2
print(numeros[0:7:2])   # [10, 50, 80, 90]   — do índice 0 ao 6, pulando de 2 em 2
print(numeros[::-1])    # [90, 50, 80, 100, 50, 20, 10]  — lista invertida
```

## Stride

O stride é o terceiro parâmetro do fatiamento e define o passo entre os elementos selecionados:

- Com passo `1`, todos os elementos são retornados.
- Com passo `2`, o Python pega um elemento e pula um.
- Com stride **negativo**, a lista é percorrida de trás para frente.

A sintaxe geral é:

```
lista[inicio:fim:stride]
```

## Função `enumerate()`

O `enumerate()` percorre uma sequência obtendo, ao mesmo tempo, o **índice** e o **valor** de cada elemento. Sem ele, seria necessário acessar os índices manualmente.

```python
frutas = ["maçã", "banana", "laranja"]

for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")
```

Saída:

```
0: maçã
1: banana
2: laranja
```

### Definindo o índice inicial

Por padrão, o `enumerate()` começa em `0`. Com o parâmetro `start`, é possível escolher outro valor:

```python
tarefas = ["Estudar", "Ler", "Descansar"]

for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero} - {tarefa}")
```

Isso é útil para numerar itens na exibição ao usuário.

## Função `zip()`

A função `zip()` junta duas ou mais listas em **pares**, lendo todas as listas ao mesmo tempo, item por item:

- Para quando a **menor** lista acabar, o loop para.
- É útil para unir nomes e notas, produtos e preços, por exemplo.

```python
nomes = ["Ana", "Bruna", "Carlos"]
notas = [8.5, 9.0, 7.5]

for nome, nota in zip(nomes, notas):
    print(f"{nome}: {nota}")
```

### `zip()` com `enumerate()`

Combinando os dois, obtemos o índice e os elementos emparelhados:

```python
nomes = ["Ana", "Bruna"]
notas = [8.5, 9.0]

for indice, (nome, nota) in enumerate(zip(nomes, notas), start=1):
    print(f"{indice} - {nome}: {nota}")
```

## Adicionando elementos

### `append()`

Insere um elemento **no final** da lista:

```python
frutas = ["morango", "tangerina", "abacaxi", "uva"]
frutas.append("laranja")
```

### `insert()`

Coloca o elemento em uma **posição específica**. O elemento que estava na posição é deslocado para a direita:

```python
frutas.insert(0, "banana")   # insere "banana" no índice 0
```

### Concatenação com `+`

Também é possível adicionar criando uma nova lista:

```python
frutas = frutas + ["carambola"]
```

### Adicionando com entrada do usuário

```python
frutas.append(input("Digite uma fruta: "))
```

## Cópia de listas

Ao atribuir uma lista a outra variável, cria-se apenas uma **referência**. Modificar a nova variável também altera a original, pois ambas apontam para o mesmo objeto na memória.

```python
paises = ["Brasil", "França"]
nacoes = paises      # nacoes é uma referência para paises
nacoes.append("Chile")
print(paises)        # ["Brasil", "França", "Chile"]
```

### Shallow copy (cópia rasa)

Cria uma cópia dos dados, mas os objetos passam a ser diferentes em memória:

```python
nacoes = paises.copy()
```

Também pode ser usada a função `copy()` do módulo `copy`.

## Removendo elementos

### `remove()`

Remove o elemento pelo **conteúdo**.

```python
frutas.remove("uva")
```

### `pop()`

Remove e retorna o **último** elemento da lista (comportamento semelhante ao "Ctrl+X"):

```python
fruta = frutas.pop()
```

Também é possível remover uma posição específica com `pop(indice)`.

### `del`

Remove o elemento de uma posição definida:

```python
del frutas[0]
```

### Removendo com slice

É possível remover partes usando fatiamento.

### `clear()`

Limpa todo o conteúdo da lista:

```python
frutas.clear()
```

### Removendo pelo conteúdo com `if`

```python
pais = input("Digite um país para remover: ")

if pais in paises:
    paises.remove(pais)
    print("País removido.")
else:
    print("País não encontrado.")
```

## Localizando elementos

### Operador `in`

Verifica se um valor existe na lista:

```python
paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]
pais = input("Digite o nome de um país: ")

if pais in paises:
    print("Esse país já existe na lista!")
else:
    print("Esse país não existe na lista.")
```

### Busca com `for` e `break`

```python
paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]
pais = input("Digite o nome do país: ")

for i in paises:
    if pais.lower() == i.lower():
        print("País encontrado")
        break
else:
    print("País não encontrado")
```

O uso de `.lower()` permite comparar o texto ignorando maiúsculas e minúsculas.

## Ordenando elementos

### `sorted()`

Retorna uma **nova** lista ordenada, sem alterar a original.

### `sort()`

Ordena a lista **original**, modificando-a diretamente.

```python
numeros = [3, 1, 2]
numeros.sort()
print(numeros)   # [1, 2, 3]
```

## Removendo duplicados com `set()`

O método `set()` cria uma nova lista **sem elementos duplicados**:

```python
numeros = [1, 2, 2, 3, 3, 3]
sem_duplicados = list(set(numeros))
print(sem_duplicados)   # [1, 2, 3]
```

## Loops e listas

### Loop `for`

Executa um bloco para cada item de uma sequência:

```python
for i in range(5):
    print(i)
```

### `range()`

A função `range()` gera uma sequência de números:

### Sintaxe

```
range(inicio, fim, passo)
```

- **início:** número inicial (opcional; padrão é `0`).
- **fim:** número final **não incluído**.
- **passo:** de quanto em quanto os números aumentam ou diminuem.

```python
for i in range(1, 6):
    print(i)          # 1 2 3 4 5
```

### `break`

Encerra o laço imediatamente:

```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)
# Saída: 1 2
```

### `continue`

Pula a iteração atual e segue para a próxima:

```python
for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)
# Saída: 1 2 4 5
```

### `else` em laços

O `else` em laços é executado somente se o laço terminar **sem** encontrar um `break`:

```python
for i in range(10, 0, -1):
    print(i)
else:
    print("Laço finalizado")
```

Se houver `break`, o `else` **não** executa.

## Loop `while`

O `while` repete enquanto uma condição for verdadeira. É usado quando **não sabemos** o número de repetições.

```python
senha = ""

while senha != "123":
    senha = input("Digite a senha: ")
print("Acesso permitido")
```

### Utilizando `break` com `while`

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
    print("Usuário bloqueado...")
```

O `else` do `while` é executado quando o laço termina **sem** `break`.

## Exemplos práticos com listas

### Soma dos elementos de uma lista

```python
lista = [10, 40, 20, 30]
soma = 0

for i in lista:
    soma = soma + i

print("Soma da lista:", soma)   # 100
```

### Maior e menor elemento

```python
lista = [10, 40, 20, 30]
maior = 0
menor = 9999

for i in lista:
    if i > maior:
        maior = i
    if i < menor:
        menor = i

print("Maior:", maior)   # 40
print("Menor:", menor)   # 10
```

### Encontrando o maior valor usando o índice

```python
numeros = [10, 40, 20, 30]
maior = numeros[0]

for numero in numeros:
    if numero > maior:
        maior = numero

print("O maior valor da lista é:", maior)
```

### Verificando e adicionando país

```python
paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]
pais = input("Digite o nome de um país: ")

if pais in paises:
    print("Esse país já existe na lista!")
else:
    print("Esse país não existe na lista.")
    resposta = input("Deseja adicionar esse país? (sim/não): ").lower()

    if resposta == "sim":
        paises.append(pais)
        print("País adicionado com sucesso!")
    else:
        print("País não adicionado.")

print("Lista atualizada:", paises)
```

## Exercícios da aula

1. Digitar um país no `input` e procurar na lista (maiúsculo ou minúsculo) para remover.
2. Remover todos os elementos de um determinado valor digitado de uma lista.
3. Em uma lista, retirar os espaços e transformar os textos em maiúsculo.
4. Calcular a soma de todos os elementos de uma lista.
5. Encontrar o maior e o menor valor de uma lista.
6. Verificar se um item existe na lista e, caso não exista, dar a opção de adicioná-lo.
7. Contar de 1 até 10 usando `for`.
8. Mostrar apenas os números pares de uma lista.
9. Somar os números de uma lista.
10. Exibir a tabuada de um número.
11. Ler a idade de uma determinada quantidade de pessoas (informada pelo usuário) e dizer quantas são de maior e de menor idade.
12. Criar um menu de eleição com `while` e `break`, contabilizando votos e percentuais.
13. Verificar se uma string é um palíndromo usando `for`.

## Resumo dos principais comandos e métodos

| Comando/Método | Função |
|---|---|
| `lista[indice]` | Acessa o elemento da posição |
| `lista[-indice]` | Acessa o elemento de trás para frente |
| `len(lista)` | Retorna o tamanho da lista |
| `lista[inicio:fim]` | Fatia a lista |
| `lista[inicio:fim:passo]` | Fatia com salto (stride) |
| `append(item)` | Adiciona no final |
| `insert(pos, item)` | Adiciona em posição específica |
| `remove(item)` | Remove por conteúdo |
| `pop()` | Remove o último elemento |
| `del lista[pos]` | Remove por posição |
| `clear()` | Limpa a lista |
| `in` | Verifica se um item existe |
| `sort()` | Ordena a lista original |
| `sorted(lista)` | Retorna uma nova lista ordenada |
| `set(lista)` | Remove duplicados |
| `enumerate(lista)` | Percorre com índice e valor |
| `zip(lista1, lista2)` | Combina listas em pares |
| `break` | Encerra o laço |
| `continue` | Pula a iteração atual |
| `else` com laço | Executa quando não há `break` |

## Observações e dicas da aula

- A lista é como uma coluna do Excel: a posição é a célula, e o índice começa em `0`.
- `len()` é útil para saber quantos elementos existem.
- A atribuição direta de uma lista a outra variável cria uma **referência**, não uma cópia. Para copiar, use `copy()`.
- `append` adiciona ao final; `insert` permite escolher a posição.
- Para busca sem diferenciar maiúsculas de minúsculas, aplique `.lower()`.
- O `break` interrompe o laço; o `continue` apenas pula a repetição atual.
- O `else` associado ao `for`/`while` executa somente quando o laço termina sem `break`.
