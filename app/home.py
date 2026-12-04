from flask import Blueprint, render_template, current_app
from sqlalchemy import inspect, text
from app import db
home_bp = Blueprint('home', __name__)
@home_bp.get('/')
def index():
    total = 0
    if inspect(db.engine).has_table('produto'):
        total = db.session.execute(text('SELECT COUNT(*) FROM produto')).scalar_one()
    current_app.logger.debug('Home acessada: %s produtos cadastrados', total)
    return render_template('index.html', total_produtos=total)
