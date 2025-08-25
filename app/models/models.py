from flask import Flask, jsonify
from flask import request
from flask_sqlalchemy import SQLAlchemy
#from flask_pymongo import PyMongo


db=SQLAlchemy()

class Cliente(db.Model):
    __tablename__ = 'clientes'
    id_cliente = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    cpf = db.Column(db.String(11), nullable=False, unique=True)
    data_nascimento = db.Column(db.Date, nullable=True)

    def __repr__(self):
            return f'<Cliente {self.nome}>'
        
        
    class Pedido(db.Model):
        __tablename__ = 'pedidos'
        id_pedido = db.Column(db.Integer, primary_key=True)
        id_cliente = db.Column(db.Integer, db.ForeignKey('clientes.id_cliente'), nullable=False)
        data_pedido = db.Column(db.Date, nullable=False)
    
        def __repr__(self):
            return f'<Pedido {self.id_pedido}>'



