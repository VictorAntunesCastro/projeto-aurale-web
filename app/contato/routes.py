from flask import current_app, flash, redirect, render_template, request, url_for

from app import db
from app.contato import contato_bp
from app.contato.forms import ContatoForm
from app.contato.models import MensagemContato


@contato_bp.route("/contato", methods=["GET", "POST"])
def index():
    form = ContatoForm()
    current_app.logger.debug("Contato: %s %s", request.method, request.path)

    if form.validate_on_submit():
        mensagem = MensagemContato(
            nome=form.nome.data.strip(),
            email=form.email.data.strip().lower(),
            telefone=form.telefone.data.strip(),
            mensagem=form.mensagem.data.strip(),
        )
        try:
            db.session.add(mensagem)
            db.session.commit()
        except Exception:
            db.session.rollback()
            current_app.logger.exception("Erro ao salvar mensagem de %s", form.email.data)
            flash("Não foi possível enviar sua mensagem. Tente novamente.", "danger")
        else:
            current_app.logger.info(
                "Mensagem de contato salva: %s (%s)", mensagem.nome, mensagem.email
            )
            flash(
                "Mensagem enviada com sucesso! Em breve entraremos em contato.",
                "success",
            )
            return redirect(url_for("contato.index"))
    elif form.errors:
        current_app.logger.warning("Contato inválido: %s", form.errors)

    return render_template("contato/contato.html", form=form)
