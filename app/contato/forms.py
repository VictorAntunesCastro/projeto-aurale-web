from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, Regexp, ValidationError


class ContatoForm(FlaskForm):
    nome = StringField(
        "Nome",
        validators=[
            DataRequired(message="Informe seu nome."),
            Length(min=3, max=120, message="O nome deve ter entre 3 e 120 caracteres."),
        ],
    )
    email = StringField(
        "E-mail",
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
        "Telefone",
        validators=[
            DataRequired(message="Informe um telefone para contato."),
            Regexp(
                r"^[\d\s()+-]{8,20}$",
                message="Telefone inválido. Use apenas números, espaços, ( ) e -.",
            ),
        ],
    )
    mensagem = TextAreaField(
        "Mensagem",
        validators=[
            DataRequired(message="Escreva sua mensagem."),
            Length(min=5, max=1000, message="A mensagem deve ter entre 5 e 1000 caracteres."),
        ],
    )
    enviar = SubmitField("Enviar mensagem")

    def validate_mensagem(self, field):
        if field.data and len(field.data.strip()) < 5:
            raise ValidationError(
                "A mensagem deve ter pelo menos 5 caracteres (sem contar espaços)."
            )
