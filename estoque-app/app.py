from flask import Flask, jsonify, request, render_template

app = Flask(__name__)


class Estoque:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade

    def aumentar_estoque(self, valor):
        if valor <= 0:
            return False, "O valor para aumentar o estoque deve ser positivo."
        self.quantidade += valor
        return True, f"Estoque de {self.nome} aumentado em {valor}."

    def diminuir_estoque(self, valor):
        if valor <= 0:
            return False, "O valor para diminuir o estoque deve ser positivo."
        if valor > self.quantidade:
            return False, "Quantidade insuficiente no estoque para essa operação."
        self.quantidade -= valor
        return True, f"Estoque de {self.nome} diminuído em {valor}."

    def to_dict(self):
        return {"nome": self.nome, "quantidade": self.quantidade}


# Armazenamento em memória: { nome_produto: Estoque }
produtos = {}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/produtos", methods=["GET"])
def listar_produtos():
    return jsonify([p.to_dict() for p in produtos.values()])


@app.route("/api/produtos", methods=["POST"])
def criar_produto():
    dados = request.get_json(force=True)
    nome = (dados.get("nome") or "").strip()
    quantidade = dados.get("quantidade")

    if not nome:
        return jsonify({"erro": "Informe o nome do produto."}), 400
    if nome in produtos:
        return jsonify({"erro": "Já existe um produto com esse nome."}), 400
    try:
        quantidade = int(quantidade)
        if quantidade < 0:
            raise ValueError
    except (TypeError, ValueError):
        return jsonify({"erro": "Quantidade inicial inválida."}), 400

    produtos[nome] = Estoque(nome, quantidade)
    return jsonify(produtos[nome].to_dict()), 201


@app.route("/api/produtos/<nome>", methods=["DELETE"])
def remover_produto(nome):
    if nome not in produtos:
        return jsonify({"erro": "Produto não encontrado."}), 404
    del produtos[nome]
    return jsonify({"mensagem": "Produto removido."})


@app.route("/api/produtos/<nome>/aumentar", methods=["POST"])
def aumentar(nome):
    if nome not in produtos:
        return jsonify({"erro": "Produto não encontrado."}), 404
    dados = request.get_json(force=True)
    try:
        valor = int(dados.get("valor"))
    except (TypeError, ValueError):
        return jsonify({"erro": "Valor inválido."}), 400

    sucesso, mensagem = produtos[nome].aumentar_estoque(valor)
    status = 200 if sucesso else 400
    return jsonify({"sucesso": sucesso, "mensagem": mensagem, "produto": produtos[nome].to_dict()}), status


@app.route("/api/produtos/<nome>/diminuir", methods=["POST"])
def diminuir(nome):
    if nome not in produtos:
        return jsonify({"erro": "Produto não encontrado."}), 404
    dados = request.get_json(force=True)
    try:
        valor = int(dados.get("valor"))
    except (TypeError, ValueError):
        return jsonify({"erro": "Valor inválido."}), 400

    sucesso, mensagem = produtos[nome].diminuir_estoque(valor)
    status = 200 if sucesso else 400
    return jsonify({"sucesso": sucesso, "mensagem": mensagem, "produto": produtos[nome].to_dict()}), status


if __name__ == "__main__":
    app.run(debug=True)
