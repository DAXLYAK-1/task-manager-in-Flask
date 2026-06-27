from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3 as sq

app = Flask(__name__)
app.secret_key = 'flewmfwkemp12nlf'

def init_db():
    with sq.connect('tasks.db') as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                date_creation DATE,
                date_end,
                status INTEGER DEFAULT 1        
            )
        ''')
        conn.commit()

#1 - не выполнено
#-1 - выполнено

@app.route('/')
def index():
    with sq.connect('tasks.db') as conn:
        tasks = conn.execute('SELECT * FROM tasks ORDER BY date_creation DESC').fetchall()
    return render_template('main.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        date = request.form.get('date', '')
        date_end = request.form.get('date_end', '')
        status = 1
        if not text:
            flash('Заполните название!')
            return render_template('add.html')
        with sq.connect('tasks.db') as conn:
            conn.execute(
                'INSERT INTO tasks (task, date_creation, date_end, status) VALUES (?, ?, ?, ?)',
                (text, date, date_end ,status) )
            conn.commit()
        flash('Задача добавлена!')
        return redirect(url_for('index'))
    return render_template('add.html')


@app.route('/done/<int:task_id>', methods=['POST', 'GET'])
def mark_done(task_id):
    with sq.connect('tasks.db') as conn:
        conn.execute('UPDATE tasks SET status = -1 WHERE id = ?', (task_id,))
        conn.commit()
    flash('✅ Задача выполнена!')
    return redirect(url_for('index'))

@app.route('/remove/<int:task_id>', methods=["POST","GET"])
def remove(task_id):
    with sq.connect('tasks.db') as conn:
        conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
    flash('🗑️ Задача удалена!')
    return redirect(url_for('index'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)