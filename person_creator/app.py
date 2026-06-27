from flask import Flask, render_template, request, flash, session
from jinja2 import Environment, FileSystemLoader

app = Flask(__name__)

@app.route('/')
def creator():
    return render_template('creator.html', title="Создание персонажа")


@app.route('/main', methods=['POST', 'GET'])
def main():
    name = request.form['username']
    strong = int(request.form['strong'])
    intelligence = int(request.form['intelligence'])
    kindness = int(request.form['kindness'])
    return render_template('main.html', name=name, strong=strong, intelligence=intelligence, kindness=kindness, title="Страница персонажа")


if __name__ == "__main__":
    app.run(debug=True)