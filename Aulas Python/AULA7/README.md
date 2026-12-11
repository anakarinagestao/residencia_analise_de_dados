# Residência de Dados — Aula 7
## Listas Avançadas, Matrizes e Aplicações Práticas

Resumo do conteúdo praticado na Aula 7, com base nos exercícios e exemplos desenvolvidos em sala.

## Objetivos da aula

- Gerar números aleatórios com a biblioteca `random`.
- Trabalhar com laços infinitos controlados por `break`.
- Entender matrizes como listas aninhadas (listas dentro de listas).
- Utilizar *list comprehension* para transformar listas de forma concisa.
- Aplicar métodos de string (`strip`, `upper`) em listas.
- Remover elementos de forma segura iterando sobre uma cópia.
- Inverter listas com slicing e com o método `reverse()`.
- Calcular médias com `sum()` e `len()`.
- Remover duplicados com `set()`.
- Diferenciar `sorted()` de `sort()`.
- Compreender referências de listas com `id()`.

## Números aleatórios com `random`

A biblioteca `random` permite gerar números aleatórios. Para usá-la, primeiro importamos o módulo:

```python
import random
```

A função `randint(inicio, fim)` gera um número inteiro aleatório entre `inicio` e `fim`, incluindo os dois extremos:

```python
numero_secreto = random.randint(1, 100)
```

No exemplo, o valor sorteado fica guardado na variável `numero_secreto`.

### Exemplo completo — jogo de adivinhação

```python
import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print("Tentativas de acerto de um número")

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Você acertou o número {numero_secreto} em {tentativas} tentativas!")
        break
    elif palpite < numero_secreto:
        print("Dica: o número deve ser maior!")
    else:
        print("Dica: o número deve ser menor!")
```

Como funciona:

- `while True` cria um **laço infinito** — ele só para quando um `break` é executado.
- `tentativas += 1` é o mesmo que `tentativas = tentativas + 1`.
- `break` encerra o laço imediatamente quando o palpite é igual ao número secreto.
- Quando o palpite é menor, o programa orienta a digitar um número maior; quando é maior, orienta a digitar um menor.

## Matrizes (listas aninhadas)

Uma matriz é uma **lista dentro de outra lista**. Cada lista interna representa uma **linha**, e cada item dentro dela representa uma **coluna**.

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

### Acessando elementos

Para acessar um elemento, usamos dois índices: `[linha][coluna]`. A contagem começa sempre no **zero**, tanto para linhas quanto para colunas.

```python
print(matriz[0][1])   # 2 — linha 0, coluna 1
```

### Percorrendo a matriz

Usamos **dois loops aninhados**: o primeiro percorre cada linha e o segundo percorre cada elemento dentro da linha.

```python
for linha in matriz:
    for elemento in linha:
        print(elemento)
```

Saída:

```
1
2
3
4
5
6
7
8
9
```

### Adicionando uma nova coluna

Podemos adicionar uma coluna percorrendo cada linha da matriz com `range(len(matriz))` e usando `append()`:

```python
nova_coluna = [10, 11, 12]

for i in range(len(matriz)):
    matriz[i].append(nova_coluna[i])

print(matriz)
```

Resultado:

```python
[[1, 2, 3, 10], [4, 5, 6, 11], [7, 8, 9, 12]]
```

Observação importante: `len(matriz)` retorna a quantidade de **linhas** da matriz.

## List comprehension

*List comprehension* é uma forma concisa de criar ou transformar listas em uma única linha.

Sintaxe básica:

```python
[expressão for item in lista]
```

### Exemplo prático — limpar e transformar com `strip()` e `upper()`

O método `strip()` remove espaços no início e no fim da string, e `upper()` transforma tudo em maiúsculas.

```python
produtos = ['Fogão', ' Geladeira', 'Kindle', 'Som']

produtos = [produto.strip().upper() for produto in produtos]

print(produtos)
```

Saída:

```python
['FOGÃO', 'GELADEIRA', 'KINDLE', 'SOM']
```

O mesmo resultado pode ser obtido com `for` tradicional:

```python
for i in produtos:
    print(i.strip().upper())
```

Ou alterando a lista original pelos índices:

```python
for i in range(len(produtos)):
    produtos[i] = produtos[i].strip().upper()
```

## Removendo elementos iterando sobre uma cópia

Quando removemos itens de uma lista durante a iteração, o ideal é percorrer uma **cópia** da lista para evitar que elementos sejam pulados. A cópia é feita com `lista[:]`.

### Exemplo — remover todos os números ímpares

```python
lista = list(range(1, 101))

for numeros in lista[:]:
    if numeros % 2 != 0:
        lista.remove(numeros)

print("números:", lista)
```

Detalhes:

- `list(range(1, 101))` gera uma lista de 1 a 100. O `101` não é incluído.
- `lista[:]` cria uma cópia para a iteração; a remoção acontece na lista original.
- `numeros % 2 != 0` verifica se o número é ímpar (resto da divisão por 2 diferente de zero).

## Invertendo listas

Existem duas formas principais de inverter a ordem de uma lista.

### Com slicing `[::-1]`

Retorna uma **nova lista** invertida, sem alterar a original:

```python
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
invertida = numeros[::-1]

print(invertida)   # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
```

### Com `reverse()`

Inverte a lista **original**, modificando-a diretamente:

```python
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista.reverse()

print(lista)   # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
```

## Médias com `sum()` e `len()`

A função `sum()` soma todos os elementos numéricos de uma lista, e `len()` retorna a quantidade de elementos. Juntas, permitem calcular a média:

```python
media = sum(notas) / len(notas)
```

### Exemplo — média de notas

```python
notas = []

for i in range(4):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

print("Notas:", notas)
print("Média:", sum(notas) / len(notas))
```

### Exemplo — temperaturas e média anual

```python
meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
         "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
temperaturas = []

for i in range(12):
    temp = float(input(f"Digite a temperatura média de {meses[i]}: "))
    temperaturas.append(temp)

media_anual = sum(temperaturas) / len(temperaturas)

print(f"Média anual: {media_anual:.2f}")
print("Temperaturas acima da média anual:")

for i in range(12):
    if temperaturas[i] > media_anual:
        print(f"{meses[i]}: {temperaturas[i]:.2f}")
```

## Remover elementos pelo conteúdo com verificação `in`

Antes de remover, podemos verificar se o item existe na lista usando o operador `in`:

```python
paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolivia"]
pais = input("Insira o país que será removido da lista: ")

if pais in paises:
    paises.remove(pais)

print(paises)
```

## Removendo duplicados com `set()`

O `set()` cria uma estrutura que **não aceita elementos duplicados**. Convertendo o resultado de volta para lista, eliminamos as repetições:

```python
numeros = [10, 4, 9, 10, 5, 4, 30, 20]
nums = list(set(numeros))

print(nums)
```

Atenção: o `set()` **não garante a ordem original** dos elementos.

## `sorted()` vs `sort()`

### `sorted()`

Retorna uma **nova lista** ordenada, sem modificar a original:

```python
cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]

print(sorted(cores))   # lista ordenada
print(cores)           # lista original mantida
```

### `sort()`

Ordena a lista **original**, modificando-a diretamente:

```python
cores.sort()
print(cores)   # lista original agora está ordenada
```

## Referências de listas e `id()`

Em Python, quando atribuímos uma lista a outra variável, estamos criando uma **referência** ao mesmo objeto na memória — não uma cópia independente.

A função `id()` retorna um **identificador único** do objeto na memória:

```python
cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
cores2 = ["Rosa", "Marrom", "Cinza", "Laranja"]
cores3 = cores2

print(id(cores))
print(id(cores2))
print(id(cores3))
```

Observações:

- `cores` e `cores2` são listas diferentes, portanto os `id()` são diferentes.
- `cores3 = cores2` cria uma referência: `cores3` e `cores2` apontam para o **mesmo objeto**, então os `id()` são iguais.
- Uma alteração em `cores3` também afeta `cores2` — e vice-versa.

Para criar uma cópia independente, usamos:

```python
cores3 = cores2.copy()
```

## Resumo dos principais comandos e métodos

| Comando/Método | Função |
|---|---|
| `import random` | Importa a biblioteca de números aleatórios |
| `random.randint(a, b)` | Gera inteiro aleatório entre `a` e `b` |
| `while True` + `break` | Laço infinito controlado |
| `matriz[linha][coluna]` | Acessa elemento de uma matriz |
| `for linha in matriz` | Percorre as linhas da matriz |
| `lista[i].append(item)` | Adiciona item a uma linha da matriz |
| `[expr for item in lista]` | List comprehension |
| `str.strip()` | Remove espaços nas pontas |
| `str.upper()` | Transforma em maiúsculas |
| `lista[:]` | Cria uma cópia da lista |
| `lista[::-1]` | Retorna a lista invertida |
| `lista.reverse()` | Inverte a lista original |
| `sum(lista)` | Soma os elementos numéricos |
| `len(lista)` | Retorna a quantidade de elementos |
| `item in lista` | Verifica se o item existe na lista |
| `lista.remove(item)` | Remove um item pelo conteúdo |
| `set(lista)` | Remove duplicados |
| `sorted(lista)` | Retorna nova lista ordenada |
| `lista.sort()` | Ordena a lista original |
| `id(objeto)` | Retorna o identificador único do objeto |
| `lista.copy()` | Cria uma cópia independente |

## Observações e dicas da aula

- `range(1, 101)` gera números de 1 a 100 — o valor final **não** é incluído.
- Iterar sobre `lista[:]` enquanto remove itens evita pular elementos durante o laço.
- `strip()` remove apenas os espaços das pontas, não os internos.
- `upper()` retorna uma nova string em maiúsculas, sem alterar caracteres que não sejam letras.
- `% 2 != 0` identifica números ímpares; `% 2 == 0` identifica os pares.
- Em matrizes, o primeiro índice é a **linha** e o segundo é a **coluna** — ambos começam em zero.
- `sum()` e `len()` simplificam o cálculo de médias sem precisar de um acumulador manual.
- `set()` elimina duplicados, mas não preserva a ordem original.
- Atribuir uma lista a outra variável cria referência ao mesmo objeto; para cópia independente, use `copy()`.
