from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

from models import db
from models.usuario import Usuario
from models.perfil import Perfil


auth = Blueprint("auth", __name__)



@auth.route('/cadastro', methods=['GET', 'POST'])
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

        return redirect(url_for("auth.login"))
    return render_template('cadastro.html')


@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]
        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.senha, senha):
            perfil = Perfil.query.filter_by(id_usuario=usuario.id_usuario).first()
            session['usuario_id'] = usuario.id_usuario
            session['tipo'] = perfil.tipo

            return redirect(url_for("modulo.modulos"))
        return redirect(url_for("auth.login"))
    return render_template('login.html')
