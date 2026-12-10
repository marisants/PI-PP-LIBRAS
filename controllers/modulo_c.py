from flask import Blueprint, render_template , redirect , url_for
from controllers.auth import login_obrigatorio


modulo = Blueprint("modulo", __name__)

# não precisa implementar agr
@modulo.route('/modulos')
def modulos():
    if not login_obrigatorio ():
        return redirect(url_for('auth.login'))
    
    return render_template('modulos.html')

@modulo.route('/modulo1')
def modulo1():
    if not login_obrigatorio ():
        return redirect(url_for('auth.login'))
    
    return render_template('m-intro.html')

@modulo.route('/modulo1/aulas')
def modulo1_aulas():
    if not login_obrigatorio ():
        return redirect(url_for('auth.login'))
       
    return render_template('m-aulas.html')
