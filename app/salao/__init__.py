from flask import Blueprint

salao_bp = Blueprint("salao", __name__)

from app.salao import routes