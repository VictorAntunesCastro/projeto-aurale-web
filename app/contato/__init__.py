from flask import Blueprint

contato_bp = Blueprint(
    "contato",
    __name__,
    template_folder="templates",
)

from app.contato import routes  # noqa: E402,F401
