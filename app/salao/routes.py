
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from app import db
from app.salao.models import AgendamentoVisita
from app.salao.forms import AgendamentoVisitaForm
from app.salao import salao_bp

@salao_bp.route("/salao", methods=["GET", "POST"])
def salao():
    form = AgendamentoVisitaForm()

    if form.validate_on_submit():
        try:
            agendamento = AgendamentoVisita(
                nome=form.nome.data,
                email=form.email.data,
                telefone=form.telefone.data,
                data_visita=form.data_visita.data,
                horario=form.horario.data,
                observacoes=form.observacoes.data
            )

            db.session.add(agendamento)
            db.session.commit()

            current_app.logger.debug(
                "Agendamento de visita cadastrado: %s",
                agendamento.nome
            )

            flash("Agendamento enviado com sucesso!", "success")
            return redirect(url_for("salao.salao"))

        except Exception:
            db.session.rollback()
            current_app.logger.exception(
                "Erro ao cadastrar agendamento de visita."
            )
            flash("Não foi possível realizar o agendamento.", "danger")

    return render_template("salao/salao.html", form=form)
