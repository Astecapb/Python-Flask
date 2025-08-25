<<<<<<< HEAD
from flask import Flask, jsonify
from flask import request
from app import db                    # 1) importa db do pacote app
from app.services.sql_service import ClienteService
from config import SQLALCHEMY_DATABASE_URI

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
db.init_app(app)

@app.route("/")
def index():
    return jsonify({"message": "Bem-vindo ao sistema de gerenciamento de clientes!"})

@app.route("/clientes", methods=["GET"])
def lista_clientes_route():
    clientes = ClienteService.listar_clientes()  # 2) usa o método da classe
    return jsonify([
        {
            "id": c.id,
            "nome": c.nome,
            "email": c.email,
            "cpf": c.cpf,
            "data_nascimento": c.data_nascimento.strftime('%Y-%m-%d')
        }
        for c in clientes
    ])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # opcional: criar tabelas se ainda não existirem
=======
from flask import Flask, jsonify
from flask import request
from app import db                    # 1) importa db do pacote app
from app.services.sql_service import ClienteService
from config import SQLALCHEMY_DATABASE_URI

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
db.init_app(app)

@app.route("/")
def index():
    return jsonify({"message": "Bem-vindo ao sistema de gerenciamento de clientes!"})

@app.route("/clientes", methods=["GET"])
def lista_clientes_route():
    clientes = ClienteService.listar_clientes()  # 2) usa o método da classe
    return jsonify([
        {
            "id": c.id,
            "nome": c.nome,
            "email": c.email,
            "cpf": c.cpf,
            "data_nascimento": c.data_nascimento.strftime('%Y-%m-%d')
        }
        for c in clientes
    ])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # opcional: criar tabelas se ainda não existirem
>>>>>>> 943f817dda6d18a1369189a4ba8886c3621d4599
    app.run(debug=True)