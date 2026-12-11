# Residência de Dados — Avaliações

Este repositório contém as atividades avaliativas da Residência de Software, organizadas por trabalho.

## Visão geral

| Avaliação | Título | Pontuação | Pasta |
|---|---|---|---|
| 1 | Reserva de Assentos de Cinema | 10 pts | `avaliacao1/` |
| 2 | Hospital XPTO | 10 pts | `avaliacao2/` |
| 3 | Sistema de Gestão de Oficina Mecânica | 60 pts | `avaliacao3/` |

---

## Avaliação 1 — Reserva de Assentos de Cinema

### Objetivo

Desenvolver um algoritmo em Python para reserva de assentos em um cinema com **10 filas × 12 colunas**, totalizando **120 assentos**.

### Regras

- O programa deve funcionar até que o usuário digite um valor **negativo** para a fila.
- Todos os assentos começam com `0` (livre) e passam para `1` (ocupado) após a reserva.
- A fila e a coluna são digitadas pelo usuário (valores a partir de 1).
- Reservas em assentos já ocupados ou em posições inexistentes devem ser criticadas.
- Ao encerrar, exibir:
  - Quantidade e percentual de assentos reservados e disponíveis.
  - Total arrecadado (cada assento reservado custa R$ 25,00).

### Código completo

```python
# Sistema de reserva de assentos de um Cinema
filas = 10
colunas = 12
valor_assento = 25.00

# Cinema vazio, colocando todos os assentos com zero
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

### Explicação

- A matriz `cinema` é criada com `0` em todas as posições.
- A função `exibir_assentos()` imprime o mapa, usando `end=""` para não quebrar a linha e `f"{valor:3}"` para alinhamento.
- O loop `while True` só é interrompido quando a fila digitada é **negativa**.
- As validações seguem a ordem: fila inexistente → coluna inexistente → assento já reservado → reserva.
- Ao final, dois laços percorrem a matriz para contar assentos reservados e disponíveis.
- O percentual é calculado por `(parte / total) * 100` e formatado com `:.2f`.

---

## Avaliação 2 — Hospital XPTO

### Objetivo

Desenvolver um sistema de gerenciamento e faturamento hospitalar em Python, explorando listas, dicionários, funções, condicionais e laços.

### Funcionalidades

O menu principal deve conter:

```
========================================
HOSPITAL XPTO
========================================
1 - Consulta Ambulatorial
2 - Internação
3 - Alta Hospitalar
4 - Listar Quartos
5 - Faturamento
6 - Sair do Programa
========================================
Escolha uma opção:
```

### Regras e requisitos

#### Internação

- O hospital possui **20 quartos**.
- Preencher dados do paciente: nome, telefone e data.
- Verificar disponibilidade do quarto.
  - Se disponível, marcar como ocupado (`True`) e exibir `"Quarto reservado com sucesso!"`.
  - Se ocupado, exibir `"Quarto Ocupado!"`.
- Armazenar o número de pacientes internados e o total geral de internações.
- Valor da internação: **R$ 500,00**.
- A alta libera o quarto (volta a ficar disponível), mas o total de internações realizadas deve ser mantido.

#### Listar quartos

- Exibir todos os quartos, indicando **ocupados** e **desocupados**.

#### Consulta ambulatorial

- Preencher dados do paciente: nome, telefone e especialidade.
- Valor da consulta:
  - **Pediatria**: R$ 150,00
  - **Outras especialidades**: R$ 120,00
- Armazenar o total geral de consultas e o número de pessoas consultadas.

#### Faturamento

- Listar:
  - Número de consultas.
  - Número de internações.
  - Total faturado de consultas.
  - Total faturado de internações.
  - Total geral arrecadado.

#### Funções obrigatórias

1. Preencher dados do paciente (nome, telefone, data, especialidade).
2. Verificar quartos ocupados.
3. Verificar se o número do quarto foi digitado corretamente (1 a 20).
4. Listagem de quartos.
5. Listagem de vagas.

#### Validação

- Não permitir cadastro de pacientes com **nome vazio**.

---

## Avaliação 3 — Sistema de Gestão de Oficina Mecânica

### Objetivo

Desenvolver um sistema completo para gerenciamento de uma oficina mecânica, utilizando **funções, listas, dicionários, estruturas condicionais, repetição e validação de dados**.

### Menu principal

```
========================================
OFICINA MECÂNICA
========================================
1 - Cadastro de Cliente
2 - Cadastro de Veículo
3 - Registrar Serviço
4 - Listar Veículos
5 - Consultar Serviços
6 - Finalizar Serviço
7 - Faturamento
0 - Sair do Programa
========================================
Escolha uma opção:
```

### Funcionalidades detalhadas

#### 1. Cadastro de clientes

- Criar função para cadastrar clientes com:
  - Código do cliente (gerado automaticamente).
  - Nome completo.
  - Telefone.
  - CPF.

Regras:

- Nome vazio não é permitido.
- CPF duplicado não é permitido.
- Telefone obrigatório.
- Código único.

#### 2. Cadastro de veículos

- Cada veículo deve armazenar:
  - Código do veículo (automático).
  - Código do cliente responsável.
  - Marca.
  - Modelo.
  - Ano de fabricação.
  - Placa.

Regras:

- Não permitir veículo sem cliente previamente cadastrado.
- Não permitir placa duplicada.
- Validar o ano.
- Placa é o identificador do veículo.

#### 3. Registrar serviço

- Função `registrar_servico()`.
- Serviços disponíveis e valores:

| Serviço | Valor |
|---|---|
| Troca de óleo | R$ 180,00 |
| Alinhamento | R$ 100,00 |
| Balanceamento | R$ 80,00 |
| Revisão completa | R$ 450,00 |
| Troca de pastilhas de freio | R$ 250,00 |
| Diagnóstico eletrônico | R$ 120,00 |

Passos:

1. Solicitar a placa do veículo.
2. Verificar se o veículo está cadastrado.
3. Apresentar serviços disponíveis.
4. Selecionar o serviço.
5. Armazenar data de entrada e valor.
6. Status inicial: `"Em andamento"`.

Regras:

- Um veículo pode ter vários serviços.
- Não permitir serviço para veículo não cadastrado.
- Cada serviço tem código único.
- O valor é armazenado para cálculo do faturamento.

#### 4. Listar veículos

- Exibir todos os veículos cadastrados.
- Se não houver veículos, exibir `"Não existem veículos cadastrados!"`.

#### 5. Consultar serviços

- Usuário informa a placa.
- Exibir:
  - Dados do veículo.
  - Código do serviço.
  - Descrição do serviço.
  - Data de entrada.
  - Valor.
  - Situação.

#### 6. Finalizar serviço

- Função `finalizar_servico()`.
- Localizar serviço pelo código e mudar status de `"Em andamento"` para `"Finalizado"`.
- Registrar data de conclusão.
- Atualizar faturamento.
- Exibir mensagem de sucesso.
- Não permitir finalizar novamente um serviço já concluído.

#### 7. Faturamento

- Relatório com:
  - Quantidade total de serviços registrados.
  - Quantidade de serviços em andamento.
  - Quantidade de serviços finalizados.
  - Valor total dos serviços finalizados.
  - Valor total dos serviços em andamento.
  - Faturamento geral.
- Somente serviços **finalizados** contam como faturamento recebido.

#### 8. Exportação e importação

- Opção de salvar cadastros e serviços em **JSON**.
- Possibilidade de carga em **CSV** ou **JSON**.

---

## Estrutura sugerida do repositório

```
Residencia-Software-Avaliacoes/
├── avaliacao1/
│   └── cinema.py
├── avaliacao2/
│   └── hospital.py
├── avaliacao3/
│   └── oficina.py
└── README.md
```

## Como executar

1. Tenha o Python 3 instalado.
2. Navegue até a pasta da avaliação desejada.
3. Execute o arquivo:
   ```bash
   python cinema.py       # Avaliação 1
   python hospital.py     # Avaliação 2
   python oficina.py      # Avaliação 3
   ```

---

_Este README reúne as três avaliações da Residência de Software. Preencha as pastas com os respectivos códigos e mantenha a documentação atualizada._
