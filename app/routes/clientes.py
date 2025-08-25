from flask import Blueprint, request, jsonify
from app.services.sql_service import ClienteService

bp = Blueprint('clientes', __name__)

@bp.route('/clientes', methods=['POST'])
def criar():
    data = request.json
    cliente = ClienteService.criar(data['nome'], data['email'])
    return jsonify(cliente.to_dict()), 201

@bp.route('/clientes', methods=['GET'])
def listar():
    clientes = ClienteService.listar()
    return jsonify([c.to_dict() for c in clientes])

@bp.route('/clientes/<int:id>', methods=['GET'])
def buscar(id):
    cliente = ClienteService.buscar(id)
    return jsonify(cliente.to_dict()) if cliente else ('', 404)

@bp.route('/clientes/<int:id>', methods=['PUT'])
def atualizar(id):
    data = request.json
    cliente = ClienteService.atualizar(id, data['nome'], data['email'])
    return jsonify(cliente.to_dict()) if cliente else ('', 404)

@bp.route('/clientes/<int:id>', methods=['DELETE'])
def deletar(id):
    ClienteService.deletar(id)
    return '', 204


#MONGODB- RElatorios

@bp.route (rule:"/dashboard/total_clientes",methods=["GET"])
def dashboard_total_clientes():
    total=obter_dashboard_total()
    return jsonify({""})