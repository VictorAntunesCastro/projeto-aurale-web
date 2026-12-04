"""
Models do módulo de Orçamentos.

- Orcamento: uma solicitação de orçamento feita por um cliente.
- ItemOrcamento: cada item (produto + quantidade) dentro de um orçamento.

O preço unitário e o nome do produto são copiados para o ItemOrcamento
no momento da solicitação. Assim, se o preço do catálogo mudar depois,
o orçamento antigo continua mostrando o valor que foi calculado na época.
"""

import secrets
from datetime import datetime

from app import db


class Orcamento(db.Model):
    __tablename__ = "orcamentos"

    STATUS_PENDENTE = "Pendente"
    STATUS_APROVADO = "Aprovado"
    STATUS_RECUSADO = "Recusado"

    id = db.Column(db.Integer, primary_key=True)
    protocolo = db.Column(db.String(20), unique=True, nullable=False, index=True)

    # Dados do cliente
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(30), nullable=False)

    # Dados do evento
    convidados = db.Column(db.Integer, nullable=False)
    tipo_evento = db.Column(db.String(50), nullable=False)
    data_evento = db.Column(db.Date, nullable=False)
    observacoes = db.Column(db.Text)

    # Controle
    valor_total = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    status = db.Column(db.String(20), nullable=False, default=STATUS_PENDENTE)
    criado_em = db.Column(db.DateTime, nullable=False, default=datetime.now)

    itens = db.relationship(
        "ItemOrcamento",
        backref="orcamento",
        lazy=True,
        cascade="all, delete-orphan",
    )

    @staticmethod
    def gerar_protocolo():
        """Gera um protocolo legível e único, ex.: AUR-20261203-7F3K."""
        while True:
            sufixo = secrets.token_hex(2).upper()
            protocolo = f"AUR-{datetime.now():%Y%m%d}-{sufixo}"
            if not Orcamento.query.filter_by(protocolo=protocolo).first():
                return protocolo

    def __repr__(self):
        return f"<Orcamento {self.protocolo} - {self.nome} - R$ {self.valor_total}>"


class ItemOrcamento(db.Model):
    __tablename__ = "itens_orcamento"

    id = db.Column(db.Integer, primary_key=True)
    orcamento_id = db.Column(
        db.Integer, db.ForeignKey("orcamentos.id"), nullable=False
    )
    produto_id = db.Column(db.Integer, db.ForeignKey("produto.id"), nullable=True)

    # Cópia dos dados do produto no momento do pedido
    nome_produto = db.Column(db.String(120), nullable=False)
    preco_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False, default=1)

    @property
    def subtotal(self):
        return self.preco_unitario * self.quantidade

    def __repr__(self):
        return f"<ItemOrcamento {self.quantidade}x {self.nome_produto}>"
