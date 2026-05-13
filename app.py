from flask import Flask, render_template, request, redirect, url_for
import psycopg2
from psycopg2.extras import RealDictCursor
import os

app = Flask(__name__)

# Tu URL de conexión (la que ya te funciona)
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://db_practica_opcional_cvap_user:PNM3SpoHu4k9Z8kKgKtT1UZTWMgkdaEY@dpg-d81e9jrrjlhs73b3fvg0-a.frankfurt-postgres.render.com/db_practica_opcional_cvap')

def get_db_connection():
    return psycopg2.connect(DATABASE_URL)

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT * FROM usuarios ORDER BY id ASC;')
    lista_usuarios = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', usuarios=lista_usuarios)

@app.route('/add', methods=['POST'])
def add_user():
    nombre = request.form['nombre']
    email = request.form['email']
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO usuarios (nombre, email) VALUES (%s, %s)', (nombre, email))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

@app.route('/eliminar/<int:id>')
def delete_user(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM usuarios WHERE id = %s', (id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)