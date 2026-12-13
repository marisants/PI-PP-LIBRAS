from flask import Blueprint, render_template , redirect , url_for, request
from controllers.auth import login_obrigatorio
from models import db
from models.modulo import Modulo


modulo = Blueprint("modulo", __name__)

# não precisa implementar agr (Arthur: só vi depois que implementei)
@modulo.route('/modulos')
def modulos():
    if not login_obrigatorio ():
        return redirect(url_for('auth.login'))
    
    modulos = Modulo.query.all()
    
    return render_template('modulos.html', modulos = modulos)

@modulo.route('/modulo/<int:id_m>')
def modulo_intro(id_m):
    if not login_obrigatorio ():
        return redirect(url_for('auth.login'))

    modulo = Modulo.query.filter_by(id_modulo=id_m).first()
    if modulo is None:
        return 'Modulo não encontrado', 404
    
    return render_template('m-intro.html', modulo=modulo)

@modulo.route('/modulo1/aulas')
def modulo1_aulas():
    if not login_obrigatorio ():
        return redirect(url_for('auth.login'))
       
    return render_template('m-aulas.html')

@modulo.route('/cadastro_modulo', methods={'POST', 'GET'})
def cadastro_modulo():
    if request.method == 'POST':
        titulo = request.form.get('titulo', "").strip()
        descricao = request.form.get('descricao', "").strip()
        nivel = request.form.get('nivel', "").strip()
        tipo = request.form.get('tipo', "").strip()

        if not titulo or not descricao or not nivel or not tipo:
            return redirect(url_for('modulo.cadastro_modulo'))

        modulo = Modulo(titulo=titulo, descricao=descricao, nivel=nivel, tipo=tipo)
        db.session.add(modulo)
        db.session.commit()

        return redirect(url_for('modulo.modulos'))
    return render_template('cadastro_modulo.html')

@modulo.route('/Excluir/<int:id_m>', methods=['POST'])
def excluir_modulo(id_m):
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    modulo = Modulo.query.filter_by(id_modulo=id_m).first()
    if modulo is None:
        return 'Modulo não encontrado', 404
    
    db.session.delete(modulo)
    db.session.commit()

    return redirect(url_for('modulo.modulos'))

@modulo.route('/Editar/<int:id_m>', methods = ['GET', 'POST'])
def editar_modulo(id_m):
    modulo = Modulo.query.filter_by(id_modulo=id_m).first()
    if modulo is None:
        return 'Modulo não encontrado', 404

    if request.method == 'POST':
        titulo_novo = request.form.get('titulo', "").strip()
        descricao_novo = request.form.get('descricao', "").strip()
        nivel_novo = request.form.get('nivel', "").strip()
        tipo_novo = request.form.get('tipo', "").strip()

        if not titulo_novo or not descricao_novo or not nivel_novo or not tipo_novo:
            return redirect(url_for('modulo.editar_modulo', id_m=modulo.id_modulo))    

        modulo.titulo = titulo_novo
        modulo.descricao = descricao_novo
        modulo.nivel = nivel_novo
        modulo.tipo = tipo_novo
        db.session.commit()

        return redirect(url_for('modulo.modulos'))    
        
    return render_template('editar_modulo.html', modulo=modulo)
