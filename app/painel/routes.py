from flask import current_app, render_template

from app.contato.models import MensagemContato
from app.orcamento.models import Orcamento
from app.painel import painel_bp


@painel_bp.get("/painel")
def index():
    orcamentos = Orcamento.query.order_by(Orcamento.criado_em.desc()).all()
    mensagens = MensagemContato.query.order_by(MensagemContato.criado_em.desc()).all()
    current_app.logger.debug(
        "Painel acessado: %d orcamentos, %d mensagens",
        len(orcamentos),
        len(mensagens),
    )
    return render_template(
        "painel/painel.html", orcamentos=orcamentos, mensagens=mensagens
    )
