from flask import Blueprint, render_template, redirect, url_for, request, session
from controllers.auth import login_obrigatorio
from models import db
from models.aula import Aula
from models.modulo import Modulo
from controllers.funcao import verificar_admin

aula = Blueprint("aula", __name__)

@aula.route('/modulo/<int:id_m>/aulas')
def listar_aulas(id_m):
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    modulo = Modulo.query.filter_by(id_modulo=id_m).first()

    if modulo is None:
        return 'Módulo não encontrado', 404

    aulas = Aula.query.filter_by(id_modulo=id_m).all()

    return render_template(
        'aulas.html',
        aulas=aulas,
        modulo=modulo
    )

@aula.route('/modulo/<int:id_m>/cadastrar_aula', methods=['GET', 'POST'])
def cadastrar_aula(id_m):
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    modulo = Modulo.query.filter_by(id_modulo=id_m).first()
    id_usuario = session['usuario_id']
    
    if not verificar_admin(id_usuario):
        return redirect(url_for('aula.listar_aulas', id_m=id_m))

    if modulo is None:
        return 'Módulo não encontrado', 404

    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        video = request.form.get('video', '').strip()
        material = request.form.get('material', '').strip()

        if not titulo or not video:
            return render_template(
                'cadastro_aula.html',
                modulo=modulo,
                erro='Preencha o título e o vídeo.'
            )

        nova_aula = Aula(
            titulo=titulo,
            video=video,
            material=material or None,
            id_modulo=id_m
        )

        db.session.add(nova_aula)
        db.session.commit()

        return redirect(url_for(
            'aula.listar_aulas',
            id_m=id_m
        ))

    return render_template('cadastro_aula.html', modulo=modulo)


@aula.route('/editar_aula/<int:id_a>', methods=['GET', 'POST'])
def editar_aula(id_a):
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    aula_atual = Aula.query.filter_by(id_aula=id_a).first()
    id_usuario = session['usuario_id']
        
    if not verificar_admin(id_usuario):
        return redirect(url_for('aula.listar_aulas', id_m=aula_atual.id_modulo))

    if aula_atual is None:
        return 'Aula não encontrada', 404

    modulo = Modulo.query.filter_by(
        id_modulo=aula_atual.id_modulo
    ).first()

    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        video = request.form.get('video', '').strip()
        material = request.form.get('material', '').strip()

        if not titulo or not video:
            return render_template(
                'editar_aula.html',
                aula=aula_atual,
                modulo=modulo,
                erro='Preencha o título e o vídeo.'
            )

        aula_atual.titulo = titulo
        aula_atual.video = video
        aula_atual.material = material or None

        db.session.commit()

        return redirect(url_for(
            'aula.listar_aulas',
            id_m=aula_atual.id_modulo
        ))

    return render_template(
        'editar_aula.html',
        aula=aula_atual,
        modulo=modulo
    )

@aula.route('/excluir_aula/<int:id_a>', methods=['POST'])
def excluir_aula(id_a):
    if not login_obrigatorio():
        return redirect(url_for('auth.login'))

    aula_atual = Aula.query.filter_by(id_aula=id_a).first()
    id_usuario = session['usuario_id']

    if aula_atual is None:
        return 'Aula não encontrada', 404

    id_m = aula_atual.id_modulo
    
    if not verificar_admin(id_usuario):
            return redirect(url_for('aula.listar_aulas', id_m=id_m))
    db.session.delete(aula_atual)
    db.session.commit()

    return redirect(url_for(
        'aula.listar_aulas',
        id_m=id_m
    ))
