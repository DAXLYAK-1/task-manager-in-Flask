from flask import Flask, render_template, request, url_for, redirect, flash
import sqlite3

app = Flask(__name__)
app.secret_key = 'ewknglnwg2pih4i24nfwek'

def get_db():
    conn = sqlite3.connect('bs.db')
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        password TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()


@app.route('/', methods=['POST', 'GET'])
def base():
    if request.method == 'POST':
        name = request.form.get('name')
        password = request.form.get('password')


        if name and password:
            conn = get_db()
            conn.execute('INSERT INTO users (name, password) VALUES (?, ?)',
                         (name, password))
            conn.commit()
            conn.close()
            return redirect(url_for('main'))


    return render_template('reg.html')


@app.route('/main', methods=['POST', 'GET'])
def main():
    conn = get_db()
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    return render_template('main.html', table=users)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)