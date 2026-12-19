from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

from models import db
from models.usuario import Usuario
from models.perfil import Perfil


auth = Blueprint("auth", __name__)



@auth.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if session.get('usuario_id'):
            return redirect(url_for('modulo.modulos'))
        
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()
        senha = request.form.get("senha", "")

        if not nome or not email or not senha.strip():
            return render_template(
                'cadastro.html',
                erro="Preencha todos os campos."
            )

        usuario_existe = Usuario.query.filter_by(email=email).first()

        if usuario_existe:
            return render_template(
                'cadastro.html',
                erro="Este e-mail já está cadastrado."
            )

        try:
            usuario = Usuario(
                nome=nome,
                email=email,
                senha=generate_password_hash(senha)
            )

            db.session.add(usuario)
            db.session.flush()

            perfil = Perfil(
                tipo='usuario',
                id_usuario=usuario.id_usuario
            )

            db.session.add(perfil)
            db.session.commit()

            return redirect(url_for('auth.login'))

        except Exception:
            db.session.rollback()
            return render_template(
                'cadastro.html',
                erro="Não foi possível realizar o cadastro."
            )

    return render_template('cadastro.html')


@auth.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('usuario_id'):
        return redirect(url_for('modulo.modulos'))
    
    if request.method == "POST":
        email = request.form.get("email","").strip()
        senha = request.form.get("senha","")

        if not email or not senha.strip():
            return render_template('login.html', erro="Preencha todos os campos.")

        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.senha, senha):
            perfil = Perfil.query.filter_by(id_usuario=usuario.id_usuario).first()
            session['usuario_id'] = usuario.id_usuario
            session['tipo'] = perfil.tipo

            return redirect(url_for("modulo.modulos"))
        return redirect(url_for("auth.login"))
    return render_template('login.html')

def login_obrigatorio():
    if 'usuario_id' not in session:
        return False
    return True

@auth.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))

@auth.route('/perfil',methods=['GET', 'POST'])
def perfil():
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    usuario = db.session.get(Usuario, session['usuario_id'])

    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()

        if not nome:
            return render_template('perfil.html', usuario=usuario, erro="O nome não pode ficar vazio.")

        usuario.nome = nome
        db.session.commit()

        return redirect(url_for('auth.perfil'))

    return render_template('perfil.html', usuario=usuario)

@auth.route('/excluir_conta', methods=['POST'])
def excluir_conta():
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    usuario = db.session.get(Usuario, session['usuario_id'])

    db.session.delete(usuario)
    db.session.commit()

    session.clear()

    return redirect(url_for('auth.cadastro'))
