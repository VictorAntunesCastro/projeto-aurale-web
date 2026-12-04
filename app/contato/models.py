from datetime import datetime

from app import db


class MensagemContato(db.Model):
    __tablename__ = "mensagens_contato"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(30), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False, default=datetime.now)

    def __repr__(self):
        return f"<MensagemContato {self.nome} - {self.email}>"
