import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from flask import Flask, app, render_template, url_for, request
from flask_sqlalchemy import SQLAlchemy
from config import Config
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    logs = Path(app.root_path).parent / 'logs'
    logs.mkdir(exist_ok=True)
    handler = RotatingFileHandler(logs / 'aurale.log', maxBytes=1000000, backupCount=3, encoding='utf-8')
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(message)s'))
    app.logger.setLevel(logging.DEBUG)
    if not any(isinstance(h, RotatingFileHandler) for h in app.logger.handlers):
        app.logger.addHandler(handler)
    else:
        handler.close()
    from app.home import home_bp
    app.register_blueprint(home_bp)

    from app.catalogo import catalogo_bp
    app.register_blueprint(catalogo_bp)

    from app.salao import salao_bp
    app.register_blueprint(salao_bp)

    # O módulo de orçamento depende do model Produto, ainda não entregue.
    if (Path(app.root_path) / 'models.py').exists():
        from app import models
        if hasattr(models, 'Produto'):
            from app.orcamento import orcamento_bp
            app.register_blueprint(orcamento_bp)
    from app.contato import contato_bp
    app.register_blueprint(contato_bp)

    from app.painel import painel_bp
    app.register_blueprint(painel_bp)
    # Registrar aqui o blueprint de salão após integração.
    @app.context_processor
    def navigation():
        def pagina_url(nome):
            caminho = '/' if nome == 'home' else '/' + nome
            for regra in app.url_map.iter_rules():
                if regra.rule == caminho and 'GET' in regra.methods:
                    return url_for(regra.endpoint)
            return caminho
        return dict(pagina_url=pagina_url)
    @app.errorhandler(404)
    def not_found(error):
        app.logger.warning('404: %s', request.path)
        return render_template('404.html'), 404
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        app.logger.error('500: %s', request.path)
        return render_template('500.html'), 500

    from app import models

    with app.app_context():
        db.create_all()
    return app
