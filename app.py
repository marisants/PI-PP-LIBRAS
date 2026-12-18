from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

from models import db

from models.usuario import Usuario
from models.perfil import Perfil
from models.modulo import Modulo
from models.aula import Aula
from models.quiz import Quiz
from models.progresso import Progresso

from controllers.auth import auth
from controllers.modulo_c import modulo
from controllers.aula_c import aula

app = Flask(__name__)
app.config["SECRET_KEY"] = "chave"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"

db.init_app(app)

app.register_blueprint(auth)
app.register_blueprint(modulo)
app.register_blueprint(aula)
 
@app.route("/")
def index():
    return redirect(url_for("auth.cadastro"))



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
