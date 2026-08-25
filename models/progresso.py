from . import db

class Progresso(db.Model):
    __tablename__ = "progresso"
    id_progresso = db.Column(db.Integer, primary_key=True, autoincrement=True)
    porcentagem = db.Column(db.Float, nullable=False)
    data_atualizacao = db.Column(db.Date, nullable=False)
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuario.id_usuario"), nullable=False)
    id_modulo = db.Column(db.Integer, db.ForeignKey("modulo.id_modulo"), nullable=False)
