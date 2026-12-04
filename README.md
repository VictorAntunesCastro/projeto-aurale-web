# Aurale — Trabalho 2 (Aplicação Web em Flask)

Aplicação web dinâmica da **Aurale** (locação de salão, brinquedos, mesas, cadeiras e itens de decoração para festas e eventos), desenvolvida em Python com **Flask**, **Jinja2**, **Flask-WTF**, **Flask-SQLAlchemy** e **python-dotenv**.

## Preâmbulo

**Nome do grupo:** Aurale

**Componentes e divisão de tarefas:**

| Integrante            | Módulo                           | Responsabilidade na implementação                                                                                                   |
| :-------------------- | :------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------- |
| Pâmella de Azevedo    | Base Flask, Home e Log           | Estrutura inicial do projeto (`app/`, `config.py`, `run.py`, `.env.example`, `requirements.txt`), template `base.html` (navbar, footer e mensagens `flash`), rota `/`, sistema de log de debug (`logs/aurale.log`) e páginas de erro `404`/`500` |
| Kamyle Pontes Lino    | Salão de Festas                  | Model `AgendamentoVisita`, form `AgendamentoVisitaForm` (Flask-WTF), rota `/salao` (GET/POST) com persistência, log e template `salao.html` |
| João Vitor Fonseca    | Catálogo de Produtos             | Model `Produto`, script `seed.py` com os itens e preços do catálogo, rotas `/catalogo/` (filtro por categoria e busca) e `/catalogo/<id>`, templates dinâmicos e logs |
| Victor Antunes Castro | Orçamentos                       | Models `Orcamento` e `ItemOrcamento`, forms `OrcamentoForm` e `ConsultaOrcamentoForm` (Flask-WTF), rotas `/orcamento`, `/orcamento/consultar` e `/orcamento/<protocolo>`, cálculo em JS + recálculo no servidor, protocolo único e logs |
| Lucas Paixão de Lima  | Contato, Painel, README e Deploy | Model `MensagemContato`, form `ContatoForm` (Flask-WTF), rota `/contato` (GET/POST) com FAQ e mapa, rota `/painel` (listando orçamentos, mensagens e visitas), documentação (`README.md`) e deploy no PythonAnywhere |

**Links de entrega:**

- Repositório no GitHub: <https://github.com/VictorAntunesCastro/projeto-aurale-web>
- Aplicação no PythonAnywhere: *(inserir URL após o deploy)*

## Organização da aplicação

```text
projeto-aurale-web/
├── run.py                                  # Ponto de entrada da aplicação (expõe `app = create_app()`)
├── config.py                               # Configurações (SECRET_KEY, SQLALCHEMY_DATABASE_URI) via .env
├── seed.py                                 # Script que popula a tabela `produto` com os itens do catálogo
├── requirements.txt                        # Dependências Python (Flask, Flask-SQLAlchemy, Flask-WTF, python-dotenv, email-validator)
├── .env.example                            # Modelo de variáveis de ambiente (copiar para .env)
├── README.md                               # Documentação principal do projeto
├── README_BASE.md                          # Notas da base Flask (Pâmella)
│
├── app/
│   ├── __init__.py                         # Factory `create_app()`: SQLAlchemy, logging em arquivo, blueprints, context processor e handlers 404/500
│   ├── models.py                           # Model `Produto` (compartilhado por catálogo, home e orçamento)
│   ├── home.py                             # Blueprint `home`: rota `/` (exibe contagem dinâmica de produtos)
│   │
│   ├── catalogo/                           # Blueprint `catalogo` — João Vitor
│   │   ├── __init__.py                     # Cria `catalogo_bp` com prefixo `/catalogo`
│   │   └── routes.py                       # Rotas `/catalogo/` (filtro/busca) e `/catalogo/<id>`
│   │
│   ├── salao/                              # Blueprint `salao` — Kamyle
│   │   ├── __init__.py                     # Cria `salao_bp`
│   │   ├── models.py                       # Model `AgendamentoVisita`
│   │   ├── forms.py                        # Form `AgendamentoVisitaForm` (Flask-WTF)
│   │   └── routes.py                       # Rota `/salao` (GET/POST)
│   │
│   ├── orcamento/                          # Blueprint `orcamento` — Victor (módulo autocontido)
│   │   ├── __init__.py                     # Cria `orcamento_bp`
│   │   ├── models.py                       # Models `Orcamento` e `ItemOrcamento`
│   │   ├── forms.py                        # Forms `OrcamentoForm` e `ConsultaOrcamentoForm` (Flask-WTF)
│   │   ├── routes.py                       # Rotas `/orcamento`, `/orcamento/consultar`, `/orcamento/<protocolo>` e filtro Jinja `brl`
│   │   ├── README_ORCAMENTO.md             # Documentação específica do módulo
│   │   ├── templates/orcamento/            # `orcamento.html`, `detalhe.html`, `consultar.html`
│   │   └── static/                         # `css/orcamento.css` e `js/orcamento.js`
│   │
│   ├── contato/                            # Blueprint `contato` — Lucas (módulo autocontido)
│   │   ├── __init__.py                     # Cria `contato_bp`
│   │   ├── models.py                       # Model `MensagemContato`
│   │   ├── forms.py                        # Form `ContatoForm` (Flask-WTF)
│   │   ├── routes.py                       # Rota `/contato` (GET/POST)
│   │   └── templates/contato/              # `contato.html`
│   │
│   ├── painel/                             # Blueprint `painel` — Lucas (apoio à avaliação)
│   │   ├── __init__.py                     # Cria `painel_bp`
│   │   ├── routes.py                       # Rota `/painel` (lista orçamentos, mensagens e visitas)
│   │   └── templates/painel/               # `painel.html`
│   │
│   ├── templates/                          # Templates compartilhados e das páginas base/catálogo/salão
│   │   ├── base.html                       # Layout base (Bootstrap 5, navbar, mensagens flash, footer)
│   │   ├── index.html                      # Página inicial
│   │   ├── 404.html                        # Página de erro 404
│   │   ├── 500.html                        # Página de erro 500
│   │   ├── catalogo/                       # `catalogo.html`, `detalhe.html`
│   │   └── salao/                          # `salao.html`
│   │
│   └── static/                             # Arquivos estáticos compartilhados (`css/`, `img/`, `js/`)
│
└── index.html, catalogo.html, salao.html,  # Arquivos estáticos originais do Trabalho 1
    orcamento.html, contato.html,           # (mantidos no repositório apenas como referência histórica;
    css/, js/, img/                         #  a aplicação Flask utiliza apenas a pasta `app/`)
```

### Resumo técnico (rotas, models, forms, banco e logs)

* **Rotas (9 no total):**

| Método   | Rota                     | Descrição                                                      | Responsável |
| :------- | :----------------------- | :------------------------------------------------------------- | :---------- |
| GET      | `/`                      | Página inicial com resumo da Aurale e contagem de produtos     | Pâmella     |
| GET      | `/catalogo/`             | Listagem dinâmica de produtos com filtro por categoria e busca | João Vitor  |
| GET      | `/catalogo/<int:id>`     | Página de detalhes de um produto específico                    | João Vitor  |
| GET/POST | `/salao`                 | Apresentação do salão, pacotes e agendamento de visita         | Kamyle      |
| GET/POST | `/orcamento`             | Formulário dinâmico de orçamento com simulação e persistência  | Victor      |
| GET/POST | `/orcamento/consultar`   | Busca de orçamento salvo pelo número de protocolo              | Victor      |
| GET      | `/orcamento/<protocolo>` | Resumo detalhado do orçamento salvo (itens, total e status)    | Victor      |
| GET/POST | `/contato`               | Formulário de contato, localização/mapa e FAQ                  | Lucas       |
| GET      | `/painel`                | Painel com orçamentos, mensagens de contato e visitas salvas   | Lucas       |

* **Models SQLAlchemy (5 no total):**
  1. `Produto` (`produto`) — itens disponíveis para locação (`app/models.py`).
  2. `Orcamento` (`orcamentos`) — solicitações de orçamento com protocolo, dados do evento, total e status (`app/orcamento/models.py`).
  3. `ItemOrcamento` (`itens_orcamento`) — itens e quantidades vinculados a cada orçamento (`app/orcamento/models.py`).
  4. `AgendamentoVisita` (`agendamentos_visita`) — agendamentos de visita ao salão (`app/salao/models.py`).
  5. `MensagemContato` (`mensagens_contato`) — mensagens enviadas pela página de contato (`app/contato/models.py`).

* **Formulários Flask-WTF (4 no total):**
  1. `OrcamentoForm` (`app/orcamento/forms.py`)
  2. `ConsultaOrcamentoForm` (`app/orcamento/forms.py`)
  3. `AgendamentoVisitaForm` (`app/salao/forms.py`)
  4. `ContatoForm` (`app/contato/forms.py`)

* **Persistência e logs de debug:**
  * **Banco de dados:** SQLite criado automaticamente em `instance/aurale.db` (ou conforme `DATABASE_URL` no `.env`).
  * **Logs de debug:** `RotatingFileHandler` configurado em `app/__init__.py` no nível `DEBUG`, gravando em `logs/aurale.log` (rotação automática em 1 MB, até 3 backups). Todas as rotas registram acessos (`DEBUG`), criações/consultas (`INFO`), erros de validação (`WARNING`) e falhas de banco (`ERROR`).

## Como executar localmente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # altere SECRET_KEY para uma chave segura

python seed.py                   # popula a tabela `produto` no SQLite
python -m flask --app run run --debug
```

Acesse `http://127.0.0.1:5000` no navegador.

## Deploy no PythonAnywhere

1. No console Bash do PythonAnywhere, clone o repositório e crie o ambiente virtual:
   ```bash
   git clone https://github.com/VictorAntunesCastro/projeto-aurale-web.git
   cd projeto-aurale-web
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env   # edite .env e defina uma SECRET_KEY forte
   python seed.py
   ```
2. Na aba **Web**, crie uma aplicação manual (**Manual configuration** -> Python 3.x), informe o caminho do virtualenv (`/home/<usuario>/projeto-aurale-web/.venv`) e configure o arquivo **WSGI** com:
   ```python
   import sys
   path = '/home/<usuario>/projeto-aurale-web'
   if path not in sys.path:
       sys.path.insert(0, path)

   from run import app as application
   ```
3. Clique em **Reload** e teste o site pelo endereço `https://<usuario>.pythonanywhere.com`.

## Guia do usuário

1. **Página Inicial (`/`):** apresenta a Aurale, a contagem dinâmica de itens cadastrados no banco, cards de serviços, depoimentos e atalhos diretos para o catálogo e para solicitar orçamento.
2. **Catálogo de Itens (`/catalogo/`):** liste todos os produtos ativos disponíveis para locação. Use o campo de busca por nome ou o seletor de categoria (*Mesas*, *Cadeiras*, *Decoração*, *Brinquedos*) para filtrar. Clique em **Ver detalhes** em qualquer card para abrir `/catalogo/<id>` com descrição completa e atalho para orçamento.
3. **Salão de Festas (`/salao`):** conheça a galeria de fotos, a estrutura e os pacotes do salão. No final da página, preencha o formulário **Agende uma visita** com nome, e-mail, telefone, data, horário e observações opcionais; ao enviar, o agendamento é salvo no banco de dados com mensagem de confirmação.
4. **Solicitar Orçamento (`/orcamento`):** preencha seus dados e os dados do evento (a data não pode estar no passado), selecione os itens desejados (carregados diretamente do catálogo no banco) e ajuste as quantidades para ver a simulação do total em tempo real. Ao clicar em **Enviar solicitação de orçamento**, o servidor recalcula o valor oficial, salva o pedido e exibe um **protocolo único** (ex.: `AUR-20261204-7F3K`) com o resumo e status **Pendente**.
5. **Consultar Orçamento (`/orcamento/consultar`):** acesse pelo link **Consulte pelo protocolo** na página de orçamento, digite o código do protocolo recebido e clique em **Consultar** para reabrir o resumo completo em `/orcamento/<protocolo>`. Protocolos inexistentes exibem mensagem de erro (ou página `404` se acessados direto pela URL).
6. **Contato (`/contato`):** envie dúvidas ou mensagens pelo formulário (salvas no banco com confirmação visual), consulte endereço, horário de funcionamento, mapa interativo e perguntas frequentes (FAQ).
7. **Painel de Acompanhamento (`/painel`):** rota de apoio à correção (acessada diretamente pela URL `/painel`, fora do menu público) que lista todos os **orçamentos** (com link para o detalhe de cada protocolo), **mensagens de contato** e **agendamentos de visita ao salão** persistidos no banco de dados.
