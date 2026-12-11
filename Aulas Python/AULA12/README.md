# Residência de Dados — Aula 12
## Módulos, Bibliotecas, Arquivos e Conjuntos

Resumo do conteúdo praticado na Aula 12, com base nos exemplos desenvolvidos em sala.

## Objetivos da aula

- Importar e utilizar **módulos e bibliotecas** do Python (`os`, `json`, `math`, `random`, `pandas`, `csv`).
- Criar a **função `main()`** e estruturar um menu com `while` e `break`.
- Aplicar **conjuntos (sets)** em problemas reais.
- **Ler arquivos** CSV e processar dados com `csv.DictReader`.
- Trabalhar com **JSON** usando `json.loads`.

## Módulos e bibliotecas

O Python organiza código extra em **módulos** e **bibliotecas**. Para usar, fazemos o `import` no início do arquivo.

### `os` — sistema operacional

O módulo `os` permite interagir com o sistema, como listar arquivos de uma pasta.

```python
import os

lista_arquivos = os.listdir("\\curso")  # lista os arquivos da pasta curso
print(lista_arquivos)
```

- `os.listdir(caminho)` retorna uma **lista** com os nomes dos arquivos e pastas do diretório informado.

### `json` — dados JSON

O módulo `json` trabalha com o formato JSON (texto estruturado em pares de dados). A função `loads` converte um texto JSON em um **dicionário** Python.

```python
import json

texto = '{"nome": "Roni", "curso": "Programação"}'
aluno = json.loads(texto)
print(aluno)
# {'nome': 'Roni', 'curso': 'Programação'}
```

- `json.loads(texto)` transforma a string JSON em um dicionário.

### `math` — funções matemáticas

O módulo `math` possui funções matemáticas. No exemplo, usamos `sqrt` para raiz quadrada.

```python
from math import sqrt

resultado = sqrt(25)
print(resultado)  # 5.0
```

- `from math import sqrt` importa **apenas** a função `sqrt`.
- `sqrt(25)` retorna a raiz quadrada de 25.

### `random` — números aleatórios

O módulo `random` gera números aleatórios.

```python
import random

print(random.randint(1, 100))  # número inteiro entre 1 e 100
```

- `random.randint(inicio, fim)` gera um inteiro aleatório incluindo os extremos.

### `pandas` — análise de dados

A biblioteca `pandas` é usada para análise e manipulação de dados em tabelas (**DataFrame**).

```python
import pandas as pd

dados = {
    'nome': ['Alice', 'Bernardo', 'Daniel', 'Adriana', 'Roberto'],
    'idade': [25, 30, 50, 23, 18],
    'media': [10.0, 8.0, 7.5, 9.5, 6.0]
}

df = pd.DataFrame(dados)
print(df)
```

- `pd.DataFrame(dicionario)` cria uma tabela a partir de um dicionário, onde cada chave vira uma coluna.

### `csv` — leitura de arquivos CSV

O módulo `csv` permite ler e escrever arquivos CSV (planilhas de texto separadas por vírgula).

```python
import csv

with open(r'\curso\alunos.csv', 'r', encoding='utf-8', newline='') as arquivo:
    leitor = csv.DictReader(arquivo)
    for aluno in leitor:
        print(aluno['nome'], aluno['nota'])
```

- `open(caminho, 'r', encoding='utf-8', newline='')` abre o arquivo para **leitura**.
- O `r` antes do caminho (ex.: `r'\curso\...'`) indica uma **raw string** (texto bruto), que interpreta a barra invertida literalmente.
- `encoding='utf-8'` garante a leitura correta dos caracteres acentuados.
- `newline=''` evita problemas de espaçamento entre as linhas.
- `csv.DictReader(arquivo)` lê cada linha como um **dicionário**, onde as chaves são os cabeçalhos das colunas.
- O bloco `with` fecha o arquivo automaticamente ao final.

## Função `main()` e menu

Uma prática comum é criar a função `main()`, que concentra o fluxo principal do programa. Ela é executada apenas se o arquivo for rodado diretamente.

```python
def cadastrar_usuario():
    print("Usuário cadastrado!")

def listar_usuarios():
    print("Listar usuários!")

def sair():
    print("Encerrando o sistema!")

def main():
    while True:
        print("\n===Menu===")
        print("1-Cadastrar usuário")
        print("2-Listar Usuários")
        print("3-Sair")

        opcao = int(input("Escolha uma opção:"))

        if opcao == 1:
            cadastrar_usuario()
        elif opcao == 2:
            listar_usuarios()
        elif opcao == 3:
            sair()
            break
        else:
            print("Opção inválida")

if __name__ == "__main__":
    main()
```

Como funciona:

- Cada ação do menu é uma **função separada** (`cadastrar_usuario`, `listar_usuarios`, `sair`).
- O `while True` mantém o menu em execução até o usuário escolher a opção de sair.
- O `break` encerra o laço quando a opção `3` é escolhida.
- A estrutura `if __name__ == "__main__":` executa o `main()` somente quando o script é rodado diretamente (padrão de boas práticas).

## Conjuntos aplicados a dados reais

Os **conjuntos (sets)** são ótimos para resolver problemas com grupos de pessoas, já que eliminam duplicados e facilitam operações de união, interseção e diferença.

Exemplo: três minicursos com participantes.

```python
python = {"Ana", "Bruno", "Carlos", "Daniel"}
ia = {"Carlos", "Daniel", "Eduardo", "Fernanda"}
web = {"Ana", "Carlos", "Gabriel", "Helena"}

# Quem participou de pelo menos um dos minicursos (união)
print(python | ia | web)
# print(python.union(ia).union(web))

# Quem participou dos três minicursos (interseção)
print(python & ia & web)

# Quem participou somente do curso de web
print(web - python - ia)

# Quantas pessoas participaram dos cursos
print(len(python | ia | web))
```

Operações utilizadas:

- **União** (`|`): juntar todos os participantes de todos os cursos.
- **Interseção** (`&`): quem está nos três cursos ao mesmo tempo.
- **Diferença** (`-`): quem participou apenas de um curso específico.
- **`len()`**: quantidade total de pessoas distintas.

## Resumo dos comandos e conceitos

| Item | Descrição |
|---|---|
| `import os` | Módulo de interação com o sistema operacional |
| `os.listdir(caminho)` | Lista arquivos e pastas de um diretório |
| `import json` | Módulo para trabalhar com JSON |
| `json.loads(texto)` | Converte texto JSON em dicionário |
| `from math import sqrt` | Importa a função raiz quadrada |
| `import random` | Módulo de números aleatórios |
| `random.randint(a, b)` | Gera inteiro aleatório entre `a` e `b` |
| `import pandas as pd` | Biblioteca de análise de dados |
| `pd.DataFrame(dados)` | Cria uma tabela a partir de um dicionário |
| `import csv` | Módulo para ler/escrever arquivos CSV |
| `csv.DictReader(arquivo)` | Lê CSV como dicionários |
| `open(caminho, 'r', ...)` | Abre arquivo para leitura |
| `if __name__ == "__main__":` | Executa o `main()` ao rodar o script |
| `python | ia | web` | União de conjuntos |
| `python & ia & web` | Interseção de conjuntos |
| `web - python - ia` | Diferença entre conjuntos |
| `len(conjunto)` | Quantidade de elementos do conjunto |

## Observações e dicas da aula

- O `r` antes de uma string (`r"\curso"`) cria uma **raw string**, evitando que a barra invertida seja interpretada como escape.
- `json.loads` recebe um texto e devolve um dicionário; o inverso é `json.dumps`.
- `csv.DictReader` é prático porque cada linha vira um dicionário com os cabeçalhos como chaves.
- O `with open(...) as arquivo` garante que o arquivo seja fechado automaticamente.
- A função `main()` organiza o fluxo principal e segue o padrão profissional.
- Conjuntos resolvem problemas de participação, estoque e interseção de grupos rapidamente, sem duplicar elementos.
- Ao ler arquivos com acentos, sempre use `encoding='utf-8'`.
