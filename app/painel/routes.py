from flask import current_app, render_template
from sqlalchemy import inspect

from app import db
from app.contato.models import MensagemContato
from app.orcamento.models import Orcamento
from app.painel import painel_bp

try:
    from app.salao.models import AgendamentoVisita
except ImportError:
    AgendamentoVisita = None


@painel_bp.get("/painel")
def index():
    orcamentos = Orcamento.query.order_by(Orcamento.criado_em.desc()).all()
    mensagens = MensagemContato.query.order_by(MensagemContato.criado_em.desc()).all()
    visitas = []
    if AgendamentoVisita is not None and inspect(db.engine).has_table(
        AgendamentoVisita.__tablename__
    ):
        visitas = AgendamentoVisita.query.order_by(AgendamentoVisita.id.desc()).all()
    current_app.logger.debug(
        "Painel acessado: %d orcamentos, %d mensagens, %d visitas",
        len(orcamentos),
        len(mensagens),
        len(visitas),
    )
    return render_template(
        "painel/painel.html",
        orcamentos=orcamentos,
        mensagens=mensagens,
        visitas=visitas,
    )
