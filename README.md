# Aurale — Trabalho 2 (Aplicação Web em Flask)

## Preâmbulo

**Nome do grupo:** Aurale

**Visão geral:** O projeto transforma o site estático da **Aurale** (empresa de locação de salão, brinquedos, mesas, cadeiras e itens de decoração para festas e eventos) em uma aplicação web dinâmica com persistência de dados em banco SQLite. O objetivo é profissionalizar a presença digital do negócio, oferecendo páginas institucionais, catálogo dinâmico, agendamento de visitas ao salão, solicitação/consulta de orçamentos com protocolo, formulário de contato e um painel de acompanhamento.

**Componentes e divisão de tarefas:**

| Integrante            | Módulo                           | Responsabilidade na implementação                                                                                                   |
| :-------------------- | :------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------- |
| Pâmella de Azevedo    | Base Flask, Home e Log           | Estrutura inicial do projeto (`app/`, `config.py`, `run.py`, `.env.example`, `requirements.txt`), template `base.html` (navbar responsiva, dropdown, mensagens `flash` e footer), rota `/` com contagem dinâmica do banco, sistema de log de debug (`logs/aurale.log`) e páginas de erro `404`/`500` |
| Kamyle Pontes Lino    | Salão de Festas                  | Página dinâmica do salão (galeria de fotos, estrutura, diferenciais e pacotes), model `AgendamentoVisita`, form `AgendamentoVisitaForm` (Flask-WTF), rota `/salao` (GET/POST) com persistência no banco e logs |
| João Vitor Fonseca    | Catálogo de Produtos             | Model `Produto`, script `seed.py` com os 14 itens e preços do catálogo, rotas `/catalogo/` (filtro por categoria e busca por nome) e `/catalogo/<int:id>`, templates dinâmicos e logs |
| Victor Antunes Castro | Orçamentos                       | Models `Orcamento` e `ItemOrcamento`, forms `OrcamentoForm` e `ConsultaOrcamentoForm` (Flask-WTF), rotas `/orcamento`, `/orcamento/consultar` e `/orcamento/<protocolo>`, simulação interativa em JS + recálculo no servidor, protocolo único, filtro Jinja `brl` e logs |
| Lucas Paixão de Lima  | Contato, Painel, README e Deploy | Model `MensagemContato`, form `ContatoForm` (Flask-WTF), rota `/contato` (GET/POST) com localização, mapa e FAQ, rota `/painel` (listando orçamentos, mensagens e agendamentos de visita), documentação (`README.md`) e publicação |

**Links de entrega:**

- **Aplicação em execução (PythonAnywhere):** <https://auraleuff.pythonanywhere.com>
- **Repositório no GitHub:** <https://github.com/VictorAntunesCastro/projeto-aurale-web>

## Tecnologias utilizadas

- **Python 3 e Flask:** backend, factory `create_app()`, blueprints, rotas e handlers de erro.
- **Jinja2:** herança de templates (`base.html`), macros e filtros personalizados.
- **Flask-SQLAlchemy e SQLite:** modelagem ORM e persistência de dados em `instance/aurale.db`.
- **Flask-WTF, WTForms e email-validator:** construção, validação server-side e proteção CSRF dos formulários.
- **python-dotenv:** carregamento de variáveis de ambiente (`SECRET_KEY`, `DATABASE_URL`) a partir do `.env`.
- **Logging (`RotatingFileHandler`):** registro de eventos em nível `DEBUG` no arquivo `logs/aurale.log`.
- **HTML5, CSS3, Bootstrap 5 e JavaScript:** interface responsiva e simulação instantânea do orçamento.

## Organização da aplicação

```text
projeto-aurale-web/
├── run.py                                  # Ponto de entrada da aplicação (expõe `app = create_app()`)
├── config.py                               # Configurações (SECRET_KEY, SQLALCHEMY_DATABASE_URI) carregadas via .env
├── seed.py                                 # Script que popula a tabela `produto` com os 14 itens iniciais
├── requirements.txt                        # Dependências Python do projeto
├── .env.example                            # Modelo de variáveis de ambiente (copiar para .env)
├── .gitignore                              # Ignora .env, .venv/, __pycache__/, instance/ e logs/
├── README.md                               # Documentação principal do Trabalho 2
├── README_BASE.md                          # Notas técnicas da base Flask (Pâmella)
│
├── app/
│   ├── __init__.py                         # Factory `create_app()`: SQLAlchemy, logging em `logs/aurale.log`, registro de blueprints, `pagina_url` e handlers 404/500
│   ├── models.py                           # Model `Produto` (compartilhado por home, catálogo e orçamento)
│   ├── home.py                             # Blueprint `home`: rota `/` (exibe contagem dinâmica de produtos)
│   │
│   ├── catalogo/                           # Blueprint `catalogo` — João Vitor
│   │   ├── __init__.py                     # Cria `catalogo_bp` com prefixo `/catalogo`
│   │   └── routes.py                       # Rotas `/catalogo/` (filtro/busca) e `/catalogo/<int:id>`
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
│   │   ├── README_ORCAMENTO.md             # Documentação específica do módulo de orçamentos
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
│   │   ├── routes.py                       # Rota `/painel` (lista orçamentos, mensagens e agendamentos de visita)
│   │   └── templates/painel/               # `painel.html`
│   │
│   ├── templates/                          # Templates compartilhados e das páginas base/catálogo/salão
│   │   ├── base.html                       # Layout base (Bootstrap 5, navbar, mensagens `flash`, footer)
│   │   ├── index.html                      # Página inicial
│   │   ├── 404.html                        # Página de erro 404
│   │   ├── 500.html                        # Página de erro 500
│   │   ├── catalogo/                       # `catalogo.html` e `detalhe.html`
│   │   └── salao/                          # `salao.html`
│   │
│   └── static/                             # Arquivos estáticos compartilhados
│       ├── css/                            # `style.css`, `base.css`, `index.css`, `catalogo.css`, `salao.css`, `orcamento.css`
│       ├── img/                            # Fotos do salão, brinquedos, móveis, decoração e grafismo
│       └── js/                             # Scripts compartilhados
│
└── index.html, catalogo.html, salao.html,  # Arquivos estáticos originais do Trabalho 1
    orcamento.html, contato.html,           # (mantidos no repositório apenas como referência histórica;
    css/, js/, img/                         #  a aplicação Flask utiliza apenas a pasta `app/`)
```

### Resumo técnico (rotas, models, forms, banco e logs)

* **Rotas (9 no total — mínimo exigido: 5):**

| Método   | Rota                     | Descrição                                                      | Responsável |
| :------- | :----------------------- | :------------------------------------------------------------- | :---------- |
| GET      | `/`                      | Página inicial com visão geral e contagem dinâmica de produtos | Pâmella     |
| GET      | `/catalogo/`             | Listagem dinâmica de produtos com filtro por categoria e busca | João Vitor  |
| GET      | `/catalogo/<int:id>`     | Página de detalhes de um produto específico                    | João Vitor  |
| GET/POST | `/salao`                 | Galeria, estrutura, pacotes e agendamento de visita ao salão   | Kamyle      |
| GET/POST | `/orcamento`             | Formulário dinâmico de orçamento com simulação e persistência  | Victor      |
| GET/POST | `/orcamento/consultar`   | Busca de orçamento salvo pelo número de protocolo              | Victor      |
| GET      | `/orcamento/<protocolo>` | Resumo detalhado do orçamento salvo (itens, total e status)    | Victor      |
| GET/POST | `/contato`               | Formulário de contato, localização/mapa e FAQ                  | Lucas       |
| GET      | `/painel`                | Painel com orçamentos, mensagens de contato e visitas salvas   | Lucas       |

* **Models SQLAlchemy (5 no total — mínimo exigido: 3):**
  1. `Produto` (`produto`) — itens disponíveis para locação (`app/models.py`).
  2. `Orcamento` (`orcamentos`) — solicitações de orçamento com protocolo, dados do cliente/evento, valor total e status (`app/orcamento/models.py`).
  3. `ItemOrcamento` (`itens_orcamento`) — itens, preços unitários e quantidades vinculados a cada orçamento (`app/orcamento/models.py`).
  4. `AgendamentoVisita` (`agendamentos_visita`) — agendamentos de visita ao salão (`app/salao/models.py`).
  5. `MensagemContato` (`mensagens_contato`) — mensagens enviadas pela página de contato (`app/contato/models.py`).

* **Formulários Flask-WTF (4 no total — mínimo exigido: 2):**
  1. `OrcamentoForm` (`app/orcamento/forms.py`)
  2. `ConsultaOrcamentoForm` (`app/orcamento/forms.py`)
  3. `AgendamentoVisitaForm` (`app/salao/forms.py`)
  4. `ContatoForm` (`app/contato/forms.py`)

* **Persistência e logs de debug:**
  * **Banco de dados:** SQLite criado automaticamente em `instance/aurale.db` (ou conforme `DATABASE_URL` no `.env`).
  * **Logs de debug:** `RotatingFileHandler` configurado em `app/__init__.py` no nível `DEBUG`, gravando em `logs/aurale.log` (rotação automática em 1 MB, até 3 backups). As rotas registram acessos (`DEBUG`), cadastros/consultas (`INFO`), falhas de validação (`WARNING`) e erros de persistência/404/500 (`WARNING`/`ERROR`).

## Como executar o projeto localmente

```bash
git clone https://github.com/VictorAntunesCastro/projeto-aurale-web.git
cd projeto-aurale-web

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # altere SECRET_KEY para uma chave aleatória segura

python seed.py                   # popula a tabela `produto` no SQLite
python -m flask --app run run --debug
```

Acesse `http://127.0.0.1:5000` no navegador.

## Deploy no PythonAnywhere

A aplicação está publicada em <https://auraleuff.pythonanywhere.com>. Para reproduzir o deploy:

1. No console **Bash** do PythonAnywhere, clone o repositório, crie o ambiente virtual, instale as dependências, configure o `.env` e popule o banco com `python seed.py`:
   ```bash
   git clone https://github.com/VictorAntunesCastro/projeto-aurale-web.git
   cd projeto-aurale-web
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env   # defina uma SECRET_KEY aleatória e FLASK_DEBUG=0
   python seed.py
   ```
2. Na aba **Web**, crie uma aplicação em **Manual configuration** (Python 3.13), aponte o **Virtualenv** para `/home/auraleuff/projeto-aurale-web/.venv` e configure o arquivo **WSGI** com:
   ```python
   import sys

   path = '/home/auraleuff/projeto-aurale-web'
   if path not in sys.path:
       sys.path.insert(0, path)

   from run import app as application
   ```
3. Clique em **Reload** para iniciar a aplicação.

## Guia do usuário

1. **Página Inicial (`/`):** apresenta a Aurale, os números de destaque (incluindo a contagem dinâmica de produtos cadastrados no banco), cards de serviços, depoimentos e atalhos para o catálogo e para solicitar orçamento.
2. **Catálogo de Itens (`/catalogo/`):** exibe todos os produtos ativos disponíveis para locação. É possível pesquisar por nome ou filtrar por categoria (*Mesas*, *Cadeiras*, *Decoração* e *Brinquedos*). Clique em **Ver detalhes** em qualquer item para acessar `/catalogo/<id>` com descrição completa, preço e atalho para orçamento.
3. **Salão de Festas (`/salao`):** apresenta a galeria de fotos do espaço, estrutura e diferenciais (capacidade, climatização, cozinha equipada, estacionamento, acessibilidade e segurança), pacotes disponíveis (*Básico*, *Completo* e *Premium*) e o formulário **Agende uma visita**. Basta informar nome completo, e-mail, telefone, data desejada, horário e observações opcionais e clicar em **Agendar visita**; os dados são validados, salvos no banco e confirmados por mensagem na tela.
4. **Solicitar Orçamento (`/orcamento`):** preencha seus dados e as informações do evento (não são aceitas datas no passado), selecione os itens desejados (carregados dinamicamente do banco) e ajuste as quantidades para acompanhar a simulação de valor em tempo real. Ao clicar em **Enviar solicitação de orçamento**, o servidor recalcula o valor oficial com os preços do banco, persiste o pedido e exibe um **protocolo único** (ex.: `AUR-20261204-7F3K`) com o resumo completo e status **Pendente**.
5. **Consultar Orçamento (`/orcamento/consultar`):** acesse pelo link **Consulte pelo protocolo** na página de orçamento, informe o código recebido e clique em **Consultar** para reabrir o resumo salvo em `/orcamento/<protocolo>`. Protocolos inexistentes exibem mensagem de erro no formulário (ou página `404` ao acessar diretamente pela URL).
6. **Contato (`/contato`):** permite enviar mensagens (nome, e-mail, telefone e texto), salvas no banco com confirmação visual, além de exibir endereço, horário de funcionamento, mapa interativo e perguntas frequentes (FAQ).
7. **Painel de Acompanhamento (`/painel`):** página de apoio à correção (acessada diretamente pela URL `/painel`, fora do menu público) que lista em tempo real todos os **orçamentos** (com link clicável para o protocolo), **mensagens de contato** e **agendamentos de visita ao salão** persistidos no banco de dados.
