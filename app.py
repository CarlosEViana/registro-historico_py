from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Conexão com o banco
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Criar tabela se não existir
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS registros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            nome_cliente TEXT NOT NULL,
            valor REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = request.form['data']
        horario = request.form['horario']
        nome = request.form['nome']
        valor = request.form['valor']

        conn = get_db_connection()
        conn.execute("INSERT INTO registros (data, horario, nome_cliente, valor) VALUES (?, ?, ?, ?)",
                     (data, horario, nome, valor))
        conn.commit()
        conn.close()
        return redirect('/historico')

    return render_template('index.html')

@app.route('/historico')
def historico():
    conn = get_db_connection()
    registros = conn.execute("SELECT * FROM registros ORDER BY data DESC").fetchall()
    conn.close()
    return render_template('historico.html', registros=registros)

if __name__ == '__main__':
    app.run(debug=True)


@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("DELETE FROM servicos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT id, nome, telefone, servico, data FROM servicos")
    servicos = c.fetchall()
    conn.close()
    return render_template('index.html', servicos=servicos)
