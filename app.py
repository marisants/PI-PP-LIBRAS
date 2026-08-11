from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = "chave"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)

class Usuario(db.Model):
    __tablename__ = "usuario"
    id_usuario = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    senha = db.Column(db.String(255), nullable=False)
class Perfil(db.Model):
    __tablename__ = "perfil"
    id_perfil = db.Column(db.Integer, primary_key=True, autoincrement=True)
    tipo = db.Column(db.String(20), nullable=False)
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuario.id_usuario"), nullable=False)
class Modulo(db.Model):
    __tablename__ = "modulo"
    id_modulo = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(500), nullable=False)
    nivel = db.Column(db.String(20), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
class Aula(db.Model):
    __tablename__ = "aula"
    id_aula = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(100), nullable=False)
    video = db.Column(db.String(255), nullable=False)
    material = db.Column(db.String(255))
    id_modulo = db.Column(db.Integer, db.ForeignKey("modulo.id_modulo"), nullable=False)
class Quiz(db.Model):
    __tablename__ = "quiz"
    id_quiz = db.Column(db.Integer, primary_key=True, autoincrement=True)
    pergunta = db.Column(db.String(500), nullable=False)
    alternativas = db.Column(db.String(500), nullable=False)
    resposta = db.Column(db.String(255), nullable=False)
    id_modulo = db.Column(db.Integer, db.ForeignKey("modulo.id_modulo"), nullable=False)
class Progresso(db.Model):
    __tablename__ = "progresso"
    id_progresso = db.Column(db.Integer, primary_key=True, autoincrement=True)
    porcentagem = db.Column(db.Float, nullable=False)
    data_atualizacao = db.Column(db.Date, nullable=False)
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuario.id_usuario"), nullable=False)
    id_modulo = db.Column(db.Integer, db.ForeignKey("modulo.id_modulo"), nullable=False)

@app.route("/")
def index():
    return redirect(url_for("cadastro"))

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        usuario_existe = Usuario.query.filter_by(email=email).first()

        if usuario_existe:
            return redirect(url_for("cadastro"))

        usuario = Usuario(nome=nome, email=email, senha=generate_password_hash(senha))
        db.session.add(usuario)
        db.session.commit()

        perfil = Perfil(tipo='usuario', id_usuario=usuario.id_usuario)
        db.session.add(perfil)
        db.session.commit()

        return redirect(url_for("login"))
    return render_template('cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]
        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.senha, senha):
            perfil = Perfil.query.filter_by(id_usuario=usuario.id_usuario).first()
            session['usuario_id'] = usuario.id_usuario
            session['tipo'] = perfil.tipo

            return redirect(url_for("modulos"))
        return redirect(url_for("login"))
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

with app.app_context():
    db.create_all()
    admin = Usuario.query.filter_by(email='admin@libras.com').first()

    if admin is None:
        admin = Usuario(nome='Administrador', email='admin@libras.com', senha=generate_password_hash('Bola54321-'))
        db.session.add(admin)
        db.session.commit()

        perfil = Perfil(tipo='admin', id_usuario=admin.id_usuario)
        db.session.add(perfil)
        db.session.commit()