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
