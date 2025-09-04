from flask import Flask, jsonify
import mysql.connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Libera o acesso para o front-end

def get_connection():
    return mysql.connector.connect(
        host="host_do_banco",
        user="usuario",
        password="senha",
        database="pato_branco_db"
    )

@app.route('/api/bairros')
def bairros():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT nome, populacao, descricao FROM bairros")
    bairros = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(bairros)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
