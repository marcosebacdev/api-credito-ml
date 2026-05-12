
import sqlite3
from flask import Flask, request, jsonify
from modelo import prever_risco

app = Flask(__name__)

# CONEXÃO COM BANCO
def conectar():
    return sqlite3.connect("database.db")

# CRIAR TABELA
def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pessoas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        idade INTEGER
    )
    """)

    conn.commit()
    conn.close()

# ROTA HOME
@app.route('/')
def home():
    return jsonify({"mensagem": "API com banco 🚀"})

# ROTA SALVAR
@app.route('/dados', methods=['POST'])
def receber_dados():
    dados = request.json

    if not dados.get("nome") or not dados.get("idade"):
        return jsonify({"erro": "Dados inválidos"}), 400

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO pessoas (nome, idade) VALUES (?, ?)",
        (dados["nome"], dados["idade"])
    )

    conn.commit()
    conn.close()

    return jsonify({"status": "salvo no banco"})

# ROTA LISTAR
@app.route('/listar', methods=['GET'])
def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT nome, idade FROM pessoas")
    resultados = cursor.fetchall()

    conn.close()

    lista = []
    for nome, idade in resultados:
        lista.append({
            "nome": nome,
            "idade": idade
        })

    return jsonify(lista)

# 🔥 NOVA ROTA ML
@app.route('/prever', methods=['POST'])
def prever():
    dados = request.json

    renda = dados.get("renda")

    if renda is None:
        return jsonify({"erro": "Informe a renda"}), 400

    risco = prever_risco(renda)

    return jsonify({
        "renda": renda,
        "risco": risco
    })

if __name__ == '__main__':
    criar_tabela()
    app.run(debug=True)
