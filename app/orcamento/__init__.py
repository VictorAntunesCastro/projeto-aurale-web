"""
Módulo de Orçamentos da Aurale (Blueprint).

Responsável: Victor Antunes Castro

Este pacote é autocontido: tem seus próprios models, forms, rotas,
templates e arquivos estáticos. Para ativá-lo, basta registrar o
blueprint dentro do create_app() (feito pela base do projeto):

    from app.orcamento import orcamento_bp
    app.register_blueprint(orcamento_bp)

Dependências externas do módulo (definidas por outros integrantes):
    - `db` (instância do Flask-SQLAlchemy) exportada em `app/__init__.py`
    - model `Produto` em `app/models.py` com os campos:
      id, nome, categoria, preco
    - template `base.html` com os blocos: title, styles, content, scripts
"""

from flask import Blueprint

orcamento_bp = Blueprint(
    "orcamento",
    __name__,
    template_folder="templates",
    static_folder="static",
    static_url_path="/orcamento/static",
)

# Importado no final para evitar import circular (as rotas usam orcamento_bp)
from app.orcamento import routes  # noqa: E402,F401
