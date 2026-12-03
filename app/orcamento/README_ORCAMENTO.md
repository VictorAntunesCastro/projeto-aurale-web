# Módulo de Orçamentos — Victor Antunes Castro

Blueprint `orcamento`: tudo de orçamento fica nesta pasta, separado do resto do projeto.

## Arquivos

```text
app/orcamento/
├── __init__.py        # Cria o Blueprint "orcamento"
├── models.py          # Models Orcamento e ItemOrcamento (SQLAlchemy)
├── forms.py           # OrcamentoForm e ConsultaOrcamentoForm (Flask-WTF)
├── routes.py          # Rotas + cálculo do total no servidor + logs + filtro Jinja "brl"
├── templates/orcamento/
│   ├── orcamento.html # Formulário (itens gerados a partir da tabela Produto)
│   ├── detalhe.html   # Resumo do orçamento salvo (protocolo, itens, total, status)
│   └── consultar.html # Busca pelo protocolo
└── static/
    ├── css/orcamento.css
    └── js/orcamento.js  # Simulação do total em tempo real (prévia, sem valor oficial)
```

## Rotas

| Método   | Rota                      | Descrição                                          |
| -------- | ------------------------- | -------------------------------------------------- |
| GET/POST | `/orcamento`              | Formulário; ao enviar, valida, calcula e salva     |
| GET      | `/orcamento/<protocolo>`  | Mostra o orçamento salvo                           |
| GET/POST | `/orcamento/consultar`    | Busca um orçamento pelo protocolo                  |

## O que preciso das outras partes para integrar

1. **Base do projeto (Pâmella)**
   - `app/__init__.py` exportando `db = SQLAlchemy()`; dentro de `create_app()`:
     ```python
     from app.orcamento import orcamento_bp
     app.register_blueprint(orcamento_bp)
     ```
   - `base.html` com os blocos `title`, `styles`, `content` e `scripts`, e mostrando as mensagens `flash` (categorias `success` / `danger`).
   - Página de erro 404 (é usada quando o protocolo não existe).
   - Links do menu e da Home trocados para `url_for('orcamento.solicitar')`.
2. **Model Produto (João Vitor)**, em `app/models.py`
   - Campos `id`, `nome`, `categoria`, `preco`; nome da tabela `produto` (o padrão do Flask-SQLAlchemy para a classe `Produto`).
   - Importar meus models no fim do `models.py` para o `db.create_all()` criar as tabelas:
     `from app.orcamento.models import Orcamento, ItemOrcamento  # noqa`
   - Incluir no `seed.py` o item **"Salão de festas" (R$ 1.500, categoria "Salão")**, que estava no orçamento do Trabalho 1.
3. **requirements.txt**: `Flask`, `Flask-SQLAlchemy`, `Flask-WTF`, `python-dotenv`.

## Guia do usuário (orçamento)

1. Clique em **Solicitar Orçamento** no menu.
2. Preencha seus dados e os dados do evento (a data não pode estar no passado).
3. Marque os itens e ajuste as quantidades: o total estimado é atualizado na hora.
4. Clique em **Enviar solicitação**. Vai aparecer um **protocolo** (ex.: `AUR-20261203-7F3K`) com o resumo e o status **Pendente**.
5. Para ver o orçamento depois, abra **Consulte pelo protocolo** e digite o código.
