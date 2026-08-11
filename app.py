from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return redirect(url_for('cadastro'))

@app.route('/cadastro')
def cadastro():
    return render_template('cadastro.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/modulos')
def modulos():
    return render_template('modulos.html')

@app.route('/modulo1')
def modulo1():
    return render_template('m-intro.html')

@app.route('/modulo1/aulas')
def modulo1_aulas():
    return render_template('m-aulas.html')