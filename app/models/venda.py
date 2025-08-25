from datetime import datetime
from app import db

class Venda(db.Model):
    __tablename__ = 'vendas'

    id         = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    produto_id = db.Column(db.Integer, db.ForeignKey('produtos.id'), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    valor_total= db.Column(db.Numeric(10,2), nullable=False)
    data_venda = db.Column(db.DateTime, default=datetime.utcnow)

    cliente = db.relationship('Cliente', backref='vendas')
    produto = db.relationship('Produto', backref='vendas')

    def to_dict(self):
        return {
            'id': self.id,
            'cliente_id': self.cliente_id,
            'produto_id': self.produto_id,
            'quantidade': self.quantidade,
            'valor_total': float(self.valor_total),
            'data_venda': self.data_venda.isoformat()
        }