from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ljfwekhfwhefpiw1324fwoejf'

miku = ['Булки,кефир, Рок-н-ролл','Мику-рут из оригинала','Реквием по 7 дней лета']

@app.route('/')
def index():
    return render_template('index.html', title='Маша', miku=miku)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        if len(request.form['username']) > 2:
            flash("Сообщение отправлено", "success")
        else:
            flash("Имя должно быть длиннее 2 символов", "error")
        return redirect(url_for('index'))
    return render_template('contact.html')

if __name__ == "__main__":
    app.run(debug=True)





















# with app.test_request_context():
#     print(url_for("index"))