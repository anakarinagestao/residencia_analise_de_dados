# Aula 01: Introdução ao Python

Material da disciplina **Fundamentos de Dados e Lógica de Programação** (Prof. Roni Schanuel).

## Conteúdo
- Conceitos básicos de algoritmo e programa
- Fluxograma
- Dado, informação e conhecimento
- Python: histórico, uso e instalação
- Função `print()` e comentários
- Variáveis e tipos de dados
- Constantes (convenção em letras maiúsculas)
- Operadores aritméticos
- Strings e métodos (`upper`, `strip`, `replace`)
- Entrada de dados com `input()` e formatação com `f-strings`

## Principais conceitos

**Algoritmo:** sequência finita de passos que levam à execução de uma tarefa.

**Programa:** algoritmo escrito em uma linguagem de programação. O compilador transforma o código-fonte em código de máquina.

**Fluxograma:** representação gráfica do algoritmo, com figuras geométricas para início/fim, entrada, saída, cálculos e decisões.

**Dado → Informação → Conhecimento → Decisão:**
- Dado: registro bruto, como `25` ou `R$ 500`.
- Informação: dado com contexto, como "João realizou uma compra de R$ 500".
- Conhecimento: informação interpretada para tomar decisões.

**Tipos de variáveis em Python:**
- `int`: números inteiros (`15`, `-7`)
- `float`: números com casas decimais (`3.14`)
- `str`: texto entre aspas (`"Python"`)
- `bool`: `True` ou `False`

**Operadores:** `+`, `-`, `*`, `/` (divisão), `//` (divisão inteira), `%` (resto) e `**` (potenciação).

**Entrada e conversão:** `input()` sempre retorna texto. Use `int(input(...))` para inteiros e `float(input(...))` para decimais.

**f-string:** `f"Você terá {idade} anos."` insere o valor da variável no texto.

## Exercícios
1. Calcular a média de três notas (`exercicio_01.py`)
2. Ler nome, e-mail, peso e altura e imprimir tudo em uma linha (`exercicio_02.py`)
3. Converter Celsius para Fahrenheit: F = C × 1,8 + 32 (`exercicio_03.py`)
4. Ler dois inteiros e mostrar dividendo, divisor, quociente e resto (`exercicio_04.py`)
5. Calcular o consumo médio do carro a partir da distância e do combustível (`exercicio_05.py`)
6. Converter segundos para o formato hora:minuto:segundos (`exercicio_06.py`)
7. Sistema de folha de pagamento com INSS e vale transporte (`exercicio_07.py`)

## Anotações
- ...