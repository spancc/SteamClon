from random import randint
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_your_app'

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '-1'
    return response

@app.route('/')
def home():
    a = randint(1, 100)
    name = "Artem"
    return render_template('home.html', number=a, user_name=name)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == 'admin' and password == '1234':
            session['user'] = username
            return redirect(url_for('profile'))
        else:
            return "<body style='background:#1b2838;color:#c7d5e0;font-family:sans-serif;text-align:center;padding-top:50px;'><h2>Помилка авторизації! Неправильний логін або пароль.</h2><a href='/login' style='color:#66c0f4;'>Спробувати знову</a></body>", 400
            
    return render_template('login_page.html')

@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == 'POST':
        return redirect(url_for('login'))
        
    return render_template('registration_page.html')

@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('profile.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)