# Residência de Dados — Aula Git  
## Controle de Versão com Git e GitHub

Resumo do conteúdo estudado na aula sobre ferramentas de controle de versão, com foco em Git e GitHub.

## O que é controle de versão?

Controle de versão é utilizado para **gerenciar projetos de desenvolvimento em equipe**, controlando as alterações realizadas e resolvendo conflitos em códigos. Principais características:

- Comparar um código com uma versão anterior
- Recuperar um código de versão anterior
- Histórico de atualizações
- Facilita o trabalho em equipe

Um controle de versão possui duas partes: o **repositório** (armazena todo o histórico de evolução do projeto) e a **área de trabalho** (cópia local onde os desenvolvedores trabalham).

## Principais ferramentas de controle de versão

### CVS
Controle de versão mais antigo, ainda utilizado em alguns projetos.

### SVN (Subversion)
Desenvolvido pela Apache Foundation, muito utilizado em projetos corporativos. Possui histórico de todas as alterações realizadas por um determinado usuário. Utiliza os seguintes conceitos:

- **Branch** — área do projeto que contém divisões ou etapas do desenvolvimento
- **Tags** — diretório que contém a versão liberada para o cliente após o branch estar finalizado
- **Trunk** — diretório que contém todas as alterações realizadas diariamente

### Git
Desenvolvido por **Linus Torvalds em 2005**, tornou-se a ferramenta mais utilizada para controle de versão. No Git, todo desenvolvedor tem uma cópia local do projeto. O repositório fica armazenado em um servidor Git, como o GitHub.

## GitHub

O **GitHub** é um serviço gratuito que oferece funcionalidades adicionais aplicadas ao Git. Diversos projetos open source estão hospedados no GitHub, onde desenvolvedores podem contribuir com correções ou códigos adicionais.

### Instalação do Git

- **Windows:** [https://git-scm.com/download/win](https://git-scm.com/download/win)
- **Linux (Debian/Ubuntu/Mint):** `sudo apt-get install git`
- **Linux (Red Hat/CentOS):** `yum install git`

### Criação de conta no GitHub

Acessar [https://github.com/](https://github.com/), criar conta e cadastrar login de acesso.

## Criando um repositório

Ao criar um novo repositório no GitHub, temos as seguintes opções:

- **Public** — deixa o projeto disponível para qualquer usuário realizar alterações
- **README file** — permite uma descrição inicial com detalhes sobre o projeto
- **.gitignore** — arquivos que não são importantes são ignorados no envio do projeto
- **License** — podemos escolher um tipo de licença

## Clonando um repositório

Na página inicial do repositório, clicamos no botão **Code** para copiar a URL. No prompt de comando:

```bash
git clone <url-do-repositorio>
```

Isso cria uma cópia local do repositório remoto. Os commits feitos localmente não afetam o repositório remoto até que sejam enviados.

## Comandos essenciais do Git

### `git status`

Exibe o status do repositório: arquivos novos, alterados ou removidos. Se o arquivo não está sendo rastreado, é necessário usar `git add`.

### `git add`

Adiciona arquivos alterados à área de staging, preparando-os para o commit.

```bash
git add <nome-do-arquivo>    # adiciona um arquivo específico
git add --all                # adiciona todos os arquivos alterados
git add .                    # adiciona todos os arquivos da pasta atual
```

### `git commit`

Salva as alterações no repositório local com uma mensagem obrigatória.

```bash
git commit -m "Mensagem descrevendo a alteração"
```

As alterações são efetuadas somente no repositório local e não refletem no GitHub.

### `git log`

Exibe o histórico de alterações.

```bash
git log                      # histórico completo
git log --stat               # exibe quais arquivos foram alterados
git log --oneline            # exibe os commits em apenas uma linha
git log -p                   # mostra os arquivos e o conteúdo que foi alterado
git log --graph              # exibe linhas representando o desenvolvimento
```

### `git remote`

Retorna informações sobre o repositório remoto.

### `git push`

Envia todos os commits locais para o GitHub.

```bash
git push                     # envia os commits para o repositório remoto
```

Na primeira vez que envia uma branch, ela será criada no servidor. Nos próximos envios, basta usar `git push`.

### `git pull`

Sincroniza o repositório remoto com o repositório local. É uma junção dos comandos `fetch` (buscar) e `merge` (fundir).

```bash
git pull
```

Quando trabalhamos em equipe, é necessário sincronizar o que está no repositório remoto antes de fazer push.

### `git reflog`

Outra forma de exibir o histórico de alterações.

## Branches

Branches são **divisões dentro do repositório**. São utilizadas em situações específicas, como adicionar um novo recurso ou corrigir um erro, para garantir que o código instável não seja modificado na branch principal.

### Comandos de branch

```bash
git branch                   # exibe as branches do repositório
git branch -a                # exibe as branches locais e remotas
git branch <nome-da-branch>  # cria uma nova branch
git checkout <nome-da-branch> # acessa a branch criada
```

A branch destacada com `*` é a que estamos acessando no momento.

Quando criamos uma branch, ela é uma cópia do último commit da branch atual.

### Deletando branches

```bash
git branch -d <nome-da-branch>   # deleta a branch (avisa se não foi feito merge)
git branch -D <nome-da-branch>   # deleta a branch diretamente
```

### `git merge`

Mescla as modificações de uma branch para outra branch selecionada.

```bash
git checkout main            # volta para a branch principal
git merge <nome-da-branch>   # mescla as alterações da branch criada para a main
```

Quando não temos conflito de código entre as branches, a propriedade **Fast-Forward** realiza o mesmo commit feito pela branch para fazer o merge com a branch principal.

## Resolvendo conflitos

Conflitos ocorrem quando há alterações no mesmo arquivo tanto no repositório local quanto no remoto.

**Procedimento correto:**

1. Trazer o que tem no repositório remoto primeiro com `git pull`
2. Resolver os conflitos manualmente no arquivo
3. Fazer o commit das alterações resolvidas
4. Enviar para o repositório remoto com `git push`

## Git Bash

Podemos usar o Git Bash para trabalhar com Git diretamente na pasta do projeto.

### Configurando usuário e email

```bash
git config user.name "Seu Nome"
git config user.email "seu@email.com"
```

### Listar configurações

```bash
git config --list            # lista todas as configurações
git config user.email        # exibe o email configurado
git config user.name         # exibe o nome configurado
```

### Criando repositório local

```bash
git init                     # inicializa um repositório Git na pasta atual
```

Uma pasta oculta chamada `.git` será criada para o controle do versionamento.

### Associando projeto local com repositório remoto

```bash
git remote add origin <url-do-repositorio>
git push -u origin main      # primeiro envio (configura o rastreamento)
```

Nos próximos envios, usar apenas `git push`.

## Links de estudo

- [Learn Git Branching](https://learngitbranching.js.org/) — tutorial interativo para aprender branches
- [Explain Git with D3](https://onlywei.github.io/explain-git-with-d3/) — visualização gráfica de comandos Git

## Resumo dos comandos mais utilizados

| Comando | Função |
|---|---|
| `git init` | Inicializa um repositório local |
| `git clone <url>` | Clona um repositório remoto |
| `git status` | Verifica o estado dos arquivos |
| `git add <arquivo>` | Adiciona arquivo à área de staging |
| `git add .` | Adiciona todos os arquivos |
| `git commit -m "msg"` | Salva as alterações localmente |
| `git log` | Exibe o histórico de commits |
| `git push` | Envia commits para o repositório remoto |
| `git pull` | Atualiza o repositório local com o remoto |
| `git branch` | Lista, cria ou deleta branches |
| `git checkout <branch>` | Alterna entre branches |
| `git merge <branch>` | Mescla uma branch na atual |
| `git remote -v` | Exibe repositórios remotos configurados |
