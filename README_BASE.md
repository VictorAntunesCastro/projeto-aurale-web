# Base Flask — Pâmella
Execute `python -m pip install -r requirements.txt` e `python -m flask --app run run --debug`. Copie `.env.example` para `.env` e altere a chave.

Templates herdam `base.html` com blocos `title`, `styles`, `content`, `scripts`. Assets compartilhados em `app/static`. Banco SQLite em `instance/aurale.db`; logs em `logs/aurale.log`. A Home consulta a contagem da tabela `produto` (zero antes da integração). Os demais números originais permanecem estáticos.

João: exportar `Produto` em `app/models.py`, tabela `produto`, campos id, nome, categoria, preco, conforme contrato do Victor. O orçamento será registrado quando esse model existir. Demais integrantes: registrar blueprints em `create_app` antes de `db.create_all()`. Links do menu apontam para as rotas previstas, retornando 404 até integração. Os arquivos HTML originais e módulo Victor foram preservados.
