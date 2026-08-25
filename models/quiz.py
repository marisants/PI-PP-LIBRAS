from . import db

class Quiz(db.Model):
    __tablename__ = "quiz"
    id_quiz = db.Column(db.Integer, primary_key=True, autoincrement=True)
    pergunta = db.Column(db.String(500), nullable=False)
    alternativas = db.Column(db.String(500), nullable=False)
    resposta = db.Column(db.String(255), nullable=False)
    id_modulo = db.Column(db.Integer, db.ForeignKey("modulo.id_modulo"), nullable=False)
