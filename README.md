# TaskFlow — Gerenciador Ágil de Tarefas

## Objetivo
O TaskFlow é um sistema web acadêmico desenvolvido para simular o gerenciamento de tarefas de uma startup de logística. A aplicação permite cadastrar, visualizar, editar, excluir e acompanhar tarefas por status e prioridade.

## Escopo inicial
- Cadastro de tarefas com título, descrição e prioridade.
- Listagem de tarefas organizadas em A Fazer, Em Progresso e Concluído.
- Edição de informações e mudança de status.
- Exclusão de tarefas.
- Persistência local com SQLite.

## Metodologia
O projeto utiliza Kanban para visualizar o fluxo de trabalho em três colunas: A Fazer, Em Progresso e Concluído. As tarefas são divididas em entregas pequenas e acompanhadas no GitHub Projects. O quadro ajuda a identificar gargalos e limitar atividades simultâneas.

## Tecnologias
- Python 3.11+
- Flask
- SQLite
- Pytest
- GitHub Actions

## Como executar
1. Instale Python 3.11 ou superior.
2. Abra o terminal na pasta do projeto.
3. Crie e ative um ambiente virtual:
   - Windows: `py -m venv .venv` e `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` e `source .venv/bin/activate`
4. Instale as dependências: `pip install -r requirements.txt`
5. Inicie a aplicação: `python app.py`
6. Acesse `http://127.0.0.1:5000`.

## Como executar os testes
Com o ambiente virtual ativo, execute:
`pytest -q`

O GitHub Actions executa os testes automaticamente a cada envio de código (`push`) e solicitação de integração (`pull_request`).

## Estrutura
```text
TaskFlow/
├── app.py
├── database.py
├── requirements.txt
├── pytest.ini
├── templates/
├── static/
├── tests/
├── docs/
└── .github/workflows/tests.yml
```

## Gestão de mudanças — alteração simulada de escopo
Após a definição do escopo inicial, foi solicitada a inclusão de um campo de prioridade (Baixa, Média e Alta) nas tarefas. A mudança foi aceita porque ajuda a startup de logística a identificar atividades urgentes e organizar melhor a operação. O escopo foi atualizado para incluir prioridade no cadastro e na edição, e o quadro Kanban deve receber um card específico para essa melhoria.

## Qualidade
Os testes automatizados verificam o carregamento da página inicial, o cadastro de tarefas e a validação do título obrigatório. O pipeline do GitHub Actions instala as dependências e executa o Pytest, oferecendo uma verificação repetível a cada alteração.

## Limitações da versão acadêmica
A aplicação é uma demonstração local, sem autenticação, hospedagem pública, notificações ou sincronização multiusuário. O termo “tempo real” no cenário do cliente é tratado como objetivo futuro, não como funcionalidade já implementada nesta versão.



## Funcionalidades implementadas

O TaskFlow oferece as seguintes funcionalidades:

- Cadastro de tarefas com título e descrição.
- Definição de prioridade: Baixa, Média e Alta.
- Organização das tarefas por status.
- Edição de tarefas cadastradas.
- Exclusão de tarefas.
- Armazenamento local das informações utilizando SQLite.
- Filtro de visualização por status.

## Interface do sistema

A interface foi desenvolvida com HTML e CSS, utilizando uma organização visual inspirada no método Kanban.

O painel apresenta três colunas principais:

- **A Fazer:** tarefas ainda não iniciadas.
- **Em Progresso:** tarefas em execução.
- **Concluído:** tarefas finalizadas.

## Testes automatizados

Os testes foram desenvolvidos utilizando a biblioteca Pytest.

Foram realizados testes para verificar:

- Carregamento da página inicial.
- Cadastro de tarefas.
- Validação de título obrigatório.
- Atualização de tarefas.
- Exclusão de tarefas.

**Resultado local:** 6 testes aprovados.

## Integração contínua

O projeto utiliza GitHub Actions para executar automaticamente os testes a cada atualização enviada ao repositório.

O fluxo de trabalho realiza:
1. Configuração do ambiente Python.
2. Instalação das dependências.
3. Execução dos testes automatizados.
4. Apresentação do resultado da execução.

A última execução registrada no GitHub apresentou resultado positivo.

## Considerações finais

O desenvolvimento do TaskFlow permitiu aplicar conceitos de Engenharia de Software, incluindo levantamento de requisitos, organização de atividades com Kanban, desenvolvimento de aplicações web, persistência de dados, controle de versão e testes automatizados.

O projeto demonstra como ferramentas simples e integradas podem auxiliar na organização de tarefas e no acompanhamento de processos operacionais.

## Requisitos do sistema
Python 3 instalado e pip dispon�vel.

## Instalacao
Execute pip install -r requirements.txt para instalar as dependencias.

## Execucao
Execute python app.py para iniciar o sistema localmente.

## Banco de dados
O projeto utiliza SQLite para armazenar as tarefas.

## Integracao continua
O GitHub Actions executa os testes automaticamente a cada envio.

## Funcionalidades
Cadastro, edicao, exclusao e filtros de tarefas.
