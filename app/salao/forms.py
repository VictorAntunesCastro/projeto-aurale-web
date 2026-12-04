
from flask_wtf import FlaskForm
from wtforms import StringField, DateField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Regexp, Optional


class AgendamentoVisitaForm(FlaskForm):

    nome = StringField(
        "Nome completo",
        validators=[
            DataRequired(message="Informe seu nome."),
            Length(max=100)
        ]
    )

    email = StringField(
        "E-mail",
        validators=[
            DataRequired(message="Informe seu e-mail."),
            Email(message="Digite um e-mail válido."),
            Length(max=120)
        ]
    )

    telefone = StringField(
        "Telefone",
        validators=[
            DataRequired(message="Informe seu telefone."),
            Length(min=8, max=20),
            Regexp(
                r"^[0-9()+\-\s]+$",
                message="Digite um telefone válido."
            )
        ]
    )

    data_visita = DateField(
        "Data desejada para visita",
        format="%Y-%m-%d",
        validators=[
            DataRequired(message="Selecione uma data.")
        ],
        render_kw={"type": "date"}
    )

    horario = StringField(
        "Horário desejado",
        validators=[
            DataRequired(message="Informe o horário."),
            Regexp(
                r"^([01]\d|2[0-3]):[0-5]\d$",
                message="Informe um horário válido."
            )
        ],
        render_kw={"type": "time"}
    )

    observacoes = TextAreaField(
        "Observações",
        validators=[
            Optional(),
            Length(max=500)
        ]
    )

    enviar = SubmitField("Agendar visita")
