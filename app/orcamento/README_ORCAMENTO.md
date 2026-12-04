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

## Models e forms do módulo

| Tipo  | Nome                    | Descrição                                                                 |
| ----- | ----------------------- | ------------------------------------------------------------------------- |
| Model | `Orcamento`             | Tabela `orcamentos`: protocolo, dados do cliente/evento, total e status    |
| Model | `ItemOrcamento`         | Tabela `itens_orcamento`: produto (FK `produto.id`), nome, preço e quantidade copiados no momento do pedido |
| Form  | `OrcamentoForm`         | Nome, e-mail, telefone, convidados, tipo e data do evento (não aceita data passada) e observações |
| Form  | `ConsultaOrcamentoForm` | Campo do protocolo para consulta                                           |

Regras importantes:
- Só aparecem no formulário os produtos **ativos** (`Produto.ativo = True`), a mesma regra do catálogo.
- O total mostrado pelo JavaScript é só uma prévia; o valor oficial é **recalculado no servidor** com os preços do banco.

## Log (debug)

Tudo vai para `logs/aurale.log` (configurado na base do projeto):
- `DEBUG`: acesso ao formulário, consultas e exibição de orçamentos;
- `INFO`: orçamento criado (protocolo, cliente, nº de itens, total) e protocolos não encontrados;
- `WARNING`: formulário enviado com erros (mostra quais campos falharam);
- `ERROR`: falha ao salvar no banco (com traceback).

## Integração com as outras partes

| Dependência                                                   | Responsável | Situação |
| ------------------------------------------------------------- | ----------- | -------- |
| `db`, `create_app()` registrando `orcamento_bp`, `base.html` com blocos e `flash`, página 404, log em arquivo | Pâmella | ✅ Integrado |
| Links do menu, Home e footer apontando para `/orcamento`      | Pâmella     | ✅ Integrado |
| Model `Produto` (tabela `produto`: `id`, `nome`, `categoria`, `preco`, `ativo`) e `seed.py` | João Vitor | ✅ Integrado |
| Botão "Solicitar orçamento" no detalhe do produto             | João Vitor  | ✅ Integrado |
| Item "Salão de festas" (R$ 1.500, categoria "Salão") no `seed.py`, como no Trabalho 1 | João Vitor | ⏳ Opcional: aparece no orçamento automaticamente quando for cadastrado |
| `/painel` listando orçamentos (`from app.orcamento.models import Orcamento`) | Lucas | ⏳ Parte do Lucas |

## Como testar localmente

```bash
python -m pip install -r requirements.txt
python seed.py                      # cadastra os produtos do catálogo
python -m flask --app run run --debug
```

Abra `/orcamento`, envie um pedido, anote o protocolo e consulte em `/orcamento/consultar`.

## Guia do usuário (orçamento)

1. Clique em **Solicitar Orçamento** no menu.
2. Preencha seus dados e os dados do evento (a data não pode estar no passado).
3. Marque os itens e ajuste as quantidades: o total estimado é atualizado na hora.
4. Clique em **Enviar solicitação**. Vai aparecer um **protocolo** (ex.: `AUR-20261203-7F3K`) com o resumo e o status **Pendente**.
5. Para ver o orçamento depois, abra **Consulte pelo protocolo** e digite o código.
