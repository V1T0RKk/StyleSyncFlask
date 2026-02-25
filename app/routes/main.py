from flask import Blueprint, jsonify

main_bp = Blueprint('main_bp', __name__)

#Requisitos Funcionais (RE)

#RF: O sistema deve permitir que um usuário se autentique para obter um token
@main_bp.route('/login', methods=['POST'])
def login():
    return jsonify({'message': 'Realizar o login'})

#RF: O sistema deve permitir que um usuário obtenha uma listagem de todos os produtos
@main_bp.route('/produtos', methods=['GET'])
def get_produtos():
    return jsonify({'message': 'Esta é a rota de listagem dos produtos'})

#RF: O sistema deve permitir a criação de um novo produto
@main_bp.route('/produtos', methods=['POST'])
def criar_produto():
    return jsonify({'message': 'Rota de criação de um novo produto'})

#RF: O sistema deve permitir a visualização de detalhes de um produto específico
@main_bp.route('/produtos/<int:produto_id>', methods=['GET'])
def get_produtos_by_id(produto_id):
    return jsonify({'message': f'Esta é a rota de visualização dos detalhes do produto {produto_id}'})

#RF: O sistema deve permitir a atualização de um produto existente
@main_bp.route('/produtos/<int:produto_id>', methods=['PUT'])
def atualizar_produto(produto_id):
    return jsonify({'message': f'Esta é a rota de atualização do produto {produto_id}'})
    
#RF: O sistema deve permitir a exclusão de um produto existente
@main_bp.route('/produtos/<int:produto_id>', methods=['DELETE'])
def deletar_produto(produto_id):
    return jsonify({'message': f'Esta é a rota de exclusão do produto {produto_id}'})

#RF: O sistema deve permitir a importação de vendas através de um arquivo
@main_bp.route('/vendas/upload', methods=['POST'])
def upload_vendas():
    return jsonify({'message': f'Esta é a rota de upload de vendas do produto'})


@main_bp.route('/')
def index():
    return jsonify({'message': 'Bem vindo ao StyleSync!'})



