from flask import Blueprint

painel_bp = Blueprint(
    "painel",
    __name__,
    template_folder="templates",
)

from app.painel import routes  # noqa: E402,F401
