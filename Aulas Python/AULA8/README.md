# Residência de Dados — Aula 8
## Tratamento de Exceções em Python

Resumo da matéria de tratamento de exceções, com base nos exemplos desenvolvidos em sala.

## O que são exceções?

Exceções são **erros que ocorrem durante a execução** do programa. Em vez de o programa simplesmente "quebrar" e encerrar, o Python permite capturar esses erros e tratá-los de forma controlada.

Exemplos comuns de exceções:

| Exceção | Causa |
|---|---|
| `ZeroDivisionError` | Divisão por zero |
| `ValueError` | Conversão inválida de tipo (ex.: digitar letra onde se espera um número) |
| `IndexError` | Acesso a um índice que não existe na lista |
| `TypeError` | Operação com tipos incompatíveis |
| `Exception` | Classe-base que representa qualquer erro |

## Estrutura `try` / `except`

O bloco `try` contém o código que pode gerar erro. Se um erro ocorrer, a execução pula imediatamente para o bloco `except`, sem encerrar o programa.

```python
try:
    numero = int(input("Digite um número: "))
    print(60 / numero)
    print("Continuação do programa...")
except:
    print("Não é possível dividir número por zero!")
print("Fim de programa!")
```

Pontos importantes:

- O `except` **sem especificar o erro** captura qualquer exceção — funciona, mas é uma prática pouco recomendada, pois esconde qual erro aconteceu.
- Se nenhum erro ocorrer, o bloco `except` não executa.
- O `print("Fim de programa!")` está **fora** do `try`/`except`, por isso executa sempre, com ou sem erro.

## Capturando erros específicos

É possível ter **vários `except`**, cada um tratando um tipo de erro diferente. Os mais específicos devem vir **antes** dos mais genéricos.

```python
try:
    numero = int(input("Digite um número: "))
    print(60 / numero)
    print("Continuação do programa...")
except ZeroDivisionError:
    print("Não é possível dividir número por zero!")
except ValueError:
    print("Caracteres inválidos na entrada de dados!")
except Exception:
    print("Ocorreu um erro inesperado!")
print("Fim de programa!")
```

Como funciona:

- Se o usuário digitar `0` → `ZeroDivisionError` → mensagem de divisão por zero.
- Se digitar uma letra (ex.: `"a"`) → `ValueError` → mensagem de caracteres inválidos.
- Qualquer outro erro → capturado pelo `Exception` (genérico).

A ordem importa: se o `Exception` viesse primeiro, ele capturaria tudo e os `except` específicos nunca seriam alcançados.

## Bloco `finally`

O `finally` executa **sempre**, independentemente de ter ocorrido erro ou não. É ideal para ações de encerramento, como fechar arquivos ou conexões com banco de dados.

```python
try:
    numeros = [20, 40, 19]
    print(numeros[3])
except IndexError:
    print("Tentativa de acesso a um índice fora do vetor!")
finally:
    print("Fecha os arquivos, encerra conexão com o banco de dados")
print("Fim de programa!")
```

Observações:

- A lista `numeros` tem índices válidos de `0` a `2`. O acesso a `numeros[3]` gera `IndexError`.
- O bloco `finally` aparece comummente associado a fechamento de recursos.

## `raise` — lançando exceções manualmente

O `raise` permite **gerar uma exceção intencionalmente** quando uma regra de negócio não é atendida, mesmo que o Python não acuse erro sozinho.

Exemplo: validar idade entre 0 e 130.

```python
import traceback

try:
    idade = int(input("Digite sua idade: "))

    if idade < 0 or idade > 130:
        raise ValueError("Idade deve ser entre 0 e 130!")

    print("Idade correta!")
    print("Continuando programa...")
except ValueError as erro:
    print("Erro:", erro)
```

Como funciona:

- Se a idade estiver **fora** do intervalo permitido, o `raise` interrompe o bloco `try` e envia o erro para o `except`.
- `ValueError as erro` guarda a mensagem do erro na variável `erro`, que pode ser exibida com `print("Erro:", erro)`.

## Tratando a mensagem do erro com `str(erro)`

Podemos **inspecionar o texto do erro** para decidir qual mensagem mostrar.

```python
import traceback

try:
    idade = int(input("Digite a idade: "))

    if idade < 0 or idade > 130:
        raise ValueError("Idade deve ser entre 0 e 130!")

    print("Idade correta!")
    print("Continuando programa......")
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("Você digitou um caracter")
    else:
        print("Erro:", erro)
```

Explicação:

- Quando o usuário digita uma **letra** no lugar de número, o Python gera a mensagem padrão `invalid literal for int()...`.
- O `in` verifica se esse texto está presente em `str(erro)` e, se estiver, mostra "Você digitou um caracter".
- Se o erro for o da validação (`raise`), mostra a mensagem "Erro: Idade deve ser entre 0 e 130!".

## `traceback`

O módulo `traceback` permite exibir o rastreamento completo do erro (linha, arquivo e sequência de chamadas).

```python
import traceback

try:
    idade = int(input("Digite a idade: "))
    if idade < 0 or idade > 130:
        raise ValueError("Idade deve ser entre 0 e 130!")
except ValueError:
    traceback.print_exc()
```

- `traceback.print_exc()` imprime o **rastreamento completo** do erro no console.
- É útil durante o desenvolvimento para depurar, mas costuma ser desativado no programa final.

## Ordem recomendada dos `except`

Ao combinar vários tratamentos, coloque:

1. Exceções **específicas** (`ZeroDivisionError`, `ValueError`, `IndexError`...).
2. Por último, `Exception` para capturar erros **inesperados**.

Isso garante que cada erro receba o tratamento mais adequado.

## Resumo

O tratamento de exceções torna o programa mais **robusto e amigável**. Com `try`/`except`, o programa pode falhar de forma controlada, sem travamentos abruptos. Erros específicos permitem respostas precisas, o `finally` garante tarefas de encerramento, o `raise` valida regras próprias e o `traceback` auxilia na depuração. A prática dos exemplos ajuda a reconhecer os erros mais comuns e a escrever validações completas.
