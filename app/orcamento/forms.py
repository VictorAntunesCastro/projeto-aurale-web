"""
Forms (Flask-WTF) do módulo de Orçamentos.

- OrcamentoForm: dados do cliente e do evento.
- ConsultaOrcamentoForm: busca de um orçamento pelo protocolo.

Obs.: os itens escolhidos (checkbox + quantidade) são gerados
dinamicamente a partir da tabela Produto, então eles são lidos e
validados diretamente na rota (ver routes.py -> _ler_itens_do_form).
"""

from datetime import date

from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    IntegerField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import (
    DataRequired,
    Length,
    NumberRange,
    Optional,
    Regexp,
    ValidationError,
)

TIPOS_EVENTO = [
    ("", "Selecione..."),
    ("Aniversário infantil", "Aniversário infantil"),
    ("Aniversário adulto", "Aniversário adulto"),
    ("Casamento", "Casamento"),
    ("Formatura", "Formatura"),
    ("Evento corporativo", "Evento corporativo"),
    ("Outro", "Outro"),
]


class OrcamentoForm(FlaskForm):
    # Seus dados
    nome = StringField(
        "Nome completo *",
        validators=[
            DataRequired(message="Informe seu nome."),
            Length(min=3, max=120, message="O nome deve ter entre 3 e 120 caracteres."),
        ],
    )
    email = StringField(
        "E-mail *",
        validators=[
            DataRequired(message="Informe seu e-mail."),
            Length(max=120),
            Regexp(
                r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                message="Informe um e-mail válido.",
            ),
        ],
    )
    telefone = StringField(
        "Telefone / WhatsApp *",
        validators=[
            DataRequired(message="Informe um telefone para contato."),
            Regexp(
                r"^[\d\s()+-]{8,20}$",
                message="Telefone inválido. Use apenas números, espaços, ( ) e -.",
            ),
        ],
    )
    convidados = IntegerField(
        "Nº estimado de convidados *",
        validators=[
            DataRequired(message="Informe o número de convidados."),
            NumberRange(min=1, max=1000, message="Informe um valor entre 1 e 1000."),
        ],
    )

    # Sobre o evento
    tipo_evento = SelectField(
        "Tipo de evento *",
        choices=TIPOS_EVENTO,
        validators=[DataRequired(message="Selecione o tipo de evento.")],
    )
    data_evento = DateField(
        "Data desejada *",
        validators=[DataRequired(message="Informe uma data válida.")],
    )

    observacoes = TextAreaField(
        "Observações adicionais",
        validators=[Optional(), Length(max=1000)],
    )

    enviar = SubmitField("Enviar solicitação de orçamento ✦")

    def validate_data_evento(self, field):
        if field.data and field.data < date.today():
            raise ValidationError("A data do evento não pode estar no passado.")


class ConsultaOrcamentoForm(FlaskForm):
    protocolo = StringField(
        "Protocolo",
        validators=[
            DataRequired(message="Informe o protocolo."),
            Length(max=20),
        ],
        render_kw={"placeholder": "Ex.: AUR-20261203-7F3K"},
    )
    consultar = SubmitField("Consultar")
