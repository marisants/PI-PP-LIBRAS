from models import db
from models.usuario import Usuario
from models.perfil import Perfil

def verificar_admin(id_usuario):
  usuario = db.session.query(Usuario).join(Perfil).filter(
    Usuario.id_usuario == id_usuario,
    Perfil.tipo == 'admin'
  ).first()
  
  return usuario is not None