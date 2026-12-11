# Residência de Software — Aula 2  
## Estruturas Condicionais em Python

Resumo do conteúdo estudado na Aula 2 sobre decisões em programas Python.

## Objetivos da aula

- Entender como um programa toma decisões.
- Usar condições para escolher quais instruções serão executadas.
- Combinar condições com operadores relacionais e lógicos.
- Conhecer outras formas de seleção, como `match...case` e o operador ternário.

## O que é uma estrutura condicional?

Uma estrutura condicional verifica se uma condição é verdadeira ou falsa. A partir do resultado, o programa executa o bloco correspondente.

As principais estruturas são:

- **if:** executa um bloco quando a condição é verdadeira.
- **elif:** verifica uma nova condição quando as anteriores não foram atendidas.
- **else:** executa o bloco alternativo quando nenhuma condição anterior é verdadeira.

### Indentação

A indentação define quais instruções pertencem a cada bloco. A recomendação do Python é usar **quatro espaços por nível**. Também é necessário colocar dois-pontos ao final da condição.

## Operadores relacionais

São usados para comparar valores:

| Operador | Significado |
|---|---|
| `==` | Igual a |
| `!=` | Diferente de |
| `>` | Maior que |
| `<` | Menor que |
| `>=` | Maior ou igual a |
| `<=` | Menor ou igual a |

O resultado de uma comparação é verdadeiro ou falso.

## Operadores lógicos

Permitem combinar ou inverter condições:

| Operador | Significado |
|---|---|
| `and` | Verdadeiro quando todas as condições são verdadeiras |
| `or` | Verdadeiro quando pelo menos uma condição é verdadeira |
| `not` | Inverte o resultado de uma condição |

Eles são úteis em validações que dependem de mais de um requisito, como conferir se campos estão preenchidos e se a idade atende a um limite.

## Outras formas de decisão

### match...case

Disponível a partir do Python 3.10, compara um valor com diferentes possibilidades. O caso padrão é representado por `case _`. Não é necessário usar `break`.

### Operador ternário

Permite escolher entre dois resultados em uma decisão simples. É indicado quando a condição e as alternativas são curtas; para regras mais complexas, prefira `if` e `else`.

## Exemplos de regras trabalhadas

- Classificar uma pessoa como criança, adolescente ou adulta pela idade.
- Classificar uma média como aprovação, recuperação ou reprovação.
- Determinar se um horário está dentro do período comercial.
- Calcular o preço de um estacionamento conforme o tempo de permanência.
- Validar um cadastro com nome, e-mail e idade.
- Escolher entre fila preferencial e fila comum.

## Temas dos exercícios

A lista de exercícios da aula propõe praticar:

1. Identificação de número positivo, negativo ou zero.
2. Cálculo da média de notas e definição do resultado.
3. Comparação entre dois números.
4. Criação de uma calculadora simples.
5. Escolha de fila preferencial conforme as condições informadas.
6. Classificação de jogadores por faixa etária.
7. Cálculo de vendas e valor destinado à poupança.
8. Cálculo da quantidade de combustível comprada.
9. Verificação se um número é par ou ímpar.
10. Cálculo do IMC.
11. Classificação das regras de votação por idade.
12. Verificação se dois números são múltiplos um do outro.

## Resumo

As estruturas condicionais permitem que um programa siga caminhos diferentes conforme os dados recebidos. Para escrever decisões corretamente, é importante escolher a condição adequada, usar a indentação correta e combinar operadores relacionais e lógicos quando necessário.
