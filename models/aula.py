from . import db

class Aula(db.Model):
    __tablename__ = "aula"
    id_aula = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(100), nullable=False)
    video = db.Column(db.String(255), nullable=False)
    material = db.Column(db.String(255))
    id_modulo = db.Column(db.Integer, db.ForeignKey("modulo.id_modulo"), nullable=False)
