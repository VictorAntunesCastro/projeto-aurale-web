# Aurale — Trabalho 2 (Aplicação Web em Flask)

> Status deste README: escrito pelo Lucas antes da integração final de todas
> as partes do grupo. As seções marcadas **pendente** ainda não foram
> concluídas pelos responsáveis e devem ser atualizadas por eles (ou revisadas
> por quem fizer a entrega) antes da submissão final.

## Preâmbulo

**Grupo:** Aurale

**Componentes e divisão de tarefas:**

| Integrante            | Módulo                              | Responsabilidade                                                                              | Status |
| :--------------------- | :----------------------------------- | :---------------------------------------------------------------------------------------------- | :----- |
| Pâmella de Azevedo     | Base Flask / Home                    | Estrutura inicial do projeto (`app/`, `config.py`), `base.html`, logging, páginas de erro 404/500, rota `/` | Concluído |
| João Vitor Fonseca     | Catálogo                             | Model `Produto`, `seed.py`, rotas `/catalogo` e `/catalogo/<id>`                                 | Concluído |
| Victor Antunes Castro  | Orçamento                            | Models `Orcamento`/`ItemOrcamento`, `OrcamentoForm`/`ConsultaOrcamentoForm`, rotas `/orcamento`, `/orcamento/consultar`, `/orcamento/<protocolo>` | Concluído |
| Kamyle Pontes Lino     | Salão de Festas                      | Model de agendamento/avaliação do salão, form e rota `/salao`                                   | Pendente |
| Lucas Paixão de Lima   | Contato, Painel, Deploy e README     | Model `MensagemContato`, `ContatoForm`, rota `/contato`, rota `/painel`, deploy no PythonAnywhere e este README | Contato/Painel Concluído · Deploy pendente |

**Links de entrega:**

- Repositório no GitHub: <https://github.com/VictorAntunesCastro/projeto-aurale-web>
- Aplicação no PythonAnywhere: **pendente** (preencher após o deploy)

## Organização da aplicação

```text
projeto-aurale-web/
├── run.py                     # Ponto de entrada (cria a app via app.create_app())
├── config.py                  # Config (SECRET_KEY, banco), lê variáveis do .env
├── seed.py                    # Popula a tabela produto com os itens do Trabalho 1
├── requirements.txt           # Dependências (Flask, Flask-SQLAlchemy, Flask-WTF, python-dotenv...)
├── .env.example                # Modelo de variáveis de ambiente (copiar para .env)
│
├── app/
│   ├── __init__.py            # create_app(): configura db, logging, registra os blueprints
│   ├── models.py               # Model Produto (compartilhado por catálogo e orçamento)
│   ├── home.py                 # Blueprint "home": rota "/"
│   │
│   ├── catalogo/                # Blueprint "catalogo" — João Vitor
│   │   ├── __init__.py
│   │   └── routes.py            # /catalogo (lista + filtro) e /catalogo/<id>
│   │
│   ├── orcamento/                # Blueprint "orcamento" — Victor (autocontido)
│   │   ├── __init__.py
│   │   ├── models.py             # Orcamento, ItemOrcamento
│   │   ├── forms.py              # OrcamentoForm, ConsultaOrcamentoForm
│   │   ├── routes.py             # /orcamento, /orcamento/consultar, /orcamento/<protocolo>
│   │   ├── templates/orcamento/
│   │   └── static/               # CSS/JS próprios do módulo
│   │
│   ├── contato/                  # Blueprint "contato" — Lucas (autocontido)
│   │   ├── __init__.py
│   │   ├── models.py             # MensagemContato
│   │   ├── forms.py              # ContatoForm
│   │   ├── routes.py             # /contato (GET/POST)
│   │   └── templates/contato/
│   │
│   ├── painel/                   # Blueprint "painel" — Lucas (página de apoio à correção)
│   │   ├── __init__.py
│   │   ├── routes.py             # /painel (lista orçamentos e mensagens)
│   │   └── templates/painel/
│   │
│   ├── salao/                    # Pendente — Kamyle (ainda não integrado à main)
│   │
│   ├── templates/                # Templates compartilhados: base.html, index.html, 404.html, 500.html
│   └── static/                   # CSS, JS e imagens compartilhadas
│
├── catalogo.html, contato.html,  # Páginas estáticas originais do Trabalho 1
├── orcamento.html, salao.html,   # (mantidas no repositório como referência histórica,
├── index.html, css/, js/, img/   #  não são mais usadas pela aplicação Flask)
│
└── docs/superpowers/             # Notas internas de planejamento (ignoradas pelo Git)
```

### Banco de dados e logs

- Banco SQLite em `instance/aurale.db` (criado automaticamente, não vai para o Git).
- Log de debug em `logs/aurale.log` — todo acesso às rotas gera uma entrada
  `DEBUG`; operações importantes (orçamento criado, mensagem salva, erros)
  geram `INFO`/`WARNING`/`ERROR`.

### Rotas da aplicação

| Método   | Rota                      | Descrição                                     | Responsável |
| -------- | -------------------------- | ---------------------------------------------- | ----------- |
| GET      | `/`                         | Home                                            | Pâmella     |
| GET      | `/catalogo`                 | Lista de produtos (com filtro por categoria/busca) | João Vitor |
| GET      | `/catalogo/<id>`            | Detalhe de um produto                           | João Vitor  |
| GET/POST | `/orcamento`                | Formulário de orçamento                         | Victor      |
| GET/POST | `/orcamento/consultar`      | Consulta de orçamento pelo protocolo            | Victor      |
| GET      | `/orcamento/<protocolo>`    | Resumo de um orçamento salvo                    | Victor      |
| GET/POST | `/contato`                  | Formulário de contato                           | Lucas       |
| GET      | `/painel`                   | Painel com orçamentos e mensagens salvos        | Lucas       |
| GET/POST | `/salao`                    | Pendente                                      | Kamyle      |

## Como executar o projeto localmente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # e troque a SECRET_KEY por uma chave aleatória

python seed.py                   # popula a tabela de produtos (necessário para orçamento/catálogo)

python -m flask --app run run --debug
```

A aplicação sobe em `http://127.0.0.1:5000`.

## Guia do usuário

- **Home (`/`)** — visão geral da Aurale, números e atalhos para catálogo e orçamento.
- **Catálogo (`/catalogo`)** — veja os itens disponíveis para locação, filtre por categoria ou busque pelo nome; clique em um item para ver detalhes e solicitar orçamento.
- **Orçamento (`/orcamento`)** — preencha seus dados e os do evento, marque os itens desejados e envie. Você recebe um **protocolo** (ex.: `AUR-20261203-7F3K`) para consultar depois em **Consulte pelo protocolo**.
- **Contato (`/contato`)** — envie uma mensagem com nome, e-mail, telefone e mensagem; confira o endereço, horário de funcionamento e as perguntas frequentes (FAQ) na mesma página.
- **Painel (`/painel`)** — página de apoio para a correção: lista todos os orçamentos e mensagens de contato salvos no banco, mais recentes primeiro. Não está no menu principal; acesse direto pela URL.
- **Salão (`/salao`)** — pendente de integração.
