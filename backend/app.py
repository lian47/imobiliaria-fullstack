from flask import Flask, request, jsonify
from flask_cors import CORS
from database import get_connection


app = Flask(__name__)
CORS(app)

@app.route("/imoveis", methods=["GET"])
def listar_imoveis():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM imoveis").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/imoveis", methods=["POST"])
def criar_imovel():
    dados = request.get_json()
    conn = get_connection()
    conn.execute("""
        INSERT INTO imoveis (titulo, descricao, tipo_negocio, tipo_imovel, cidade, endereco, preco, quartos, banheiros, area, imagem)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        dados["titulo"],
        dados.get("descricao"),
        dados["tipo_negocio"],
        dados["tipo_imovel"],
        dados["cidade"],
        dados.get("endereco"),
        dados["preco"],
        dados.get("quartos"),
        dados.get("banheiros"),
        dados.get("area"),
        dados.get("imagem")
    ))
    conn.commit()
    conn.close()
    return jsonify({"mensagem": "Imóvel cadastrado com sucesso!"}), 201

@app.route("/imoveis/<int:id>", methods=["DELETE"])
def deletar_imovel(id):
    conn = get_connection()
    conn.execute("DELETE FROM imoveis WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"mensagem": "Imóvel removido com sucesso!"})

@app.route("/leads", methods=["GET"])
def listar_leads():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM leads ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/leads", methods=["POST"])
def criar_lead():
    dados = request.get_json()
    conn = get_connection()
    conn.execute(
        "INSERT INTO leads (nome, email, telefone, mensagem, imovel_id, data_contato) VALUES (?, ?, ?, ?, ?, datetime('now', 'localtime'))",
        (dados["nome"], dados["email"], dados["telefone"], dados.get("mensagem"), dados.get("imovel_id"))
    )

    conn.commit()
    conn.close()
    return jsonify({"mensagem": "Contato enviado com sucesso!"}), 201

if __name__ == "__main__":
    app.run(debug=True)