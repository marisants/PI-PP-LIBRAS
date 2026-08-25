from flask import Blueprint, render_template


modulo = Blueprint("modulo", __name__)


@modulo.route('/modulos')
def modulos():
    return render_template('modulos.html')

@modulo.route('/modulo1')
def modulo1():
    return render_template('m-intro.html')

@modulo.route('/modulo1/aulas')
def modulo1_aulas():
    return render_template('m-aulas.html')
