from . import db

class Modulo(db.Model):
    __tablename__ = "modulo"
    id_modulo = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(500), nullable=False)
    nivel = db.Column(db.String(20), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
