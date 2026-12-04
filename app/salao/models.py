from app import db


class AgendamentoVisita(db.Model):
    __tablename__ = "agendamentos_visita"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    data_visita = db.Column(db.Date, nullable=False)
    horario = db.Column(db.String(5), nullable=False)
    observacoes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f"<AgendamentoVisita {self.nome}>"