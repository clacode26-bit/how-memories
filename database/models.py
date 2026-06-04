from database.db import db
from datetime import datetime


class Historia(db.Model):
    __tablename__ = "historias"
    id         = db.Column(db.Integer, primary_key=True)
    titulo     = db.Column(db.String(200), nullable=False)
    conteudo   = db.Column(db.Text, nullable=False)
    criado_em  = db.Column(db.DateTime, default=datetime.utcnow)
    editado_em = db.Column(db.DateTime, onupdate=datetime.utcnow)


class Desabafo(db.Model):
    __tablename__ = "desabafos"
    id        = db.Column(db.Integer, primary_key=True)
    titulo    = db.Column(db.String(200))
    conteudo  = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)


class Frase(db.Model):
    __tablename__ = "frases"
    id        = db.Column(db.Integer, primary_key=True)
    texto     = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)


class Piada(db.Model):
    __tablename__ = "piadas"
    id        = db.Column(db.Integer, primary_key=True)
    pergunta  = db.Column(db.Text, nullable=False)
    resposta  = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)


class Cantada(db.Model):
    __tablename__ = "cantadas"
    id        = db.Column(db.Integer, primary_key=True)
    texto     = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)


class Musica(db.Model):
    __tablename__ = "musicas"
    id          = db.Column(db.Integer, primary_key=True)
    titulo      = db.Column(db.String(200), nullable=False)
    artista     = db.Column(db.String(200))
    spotify_url = db.Column(db.String(500))
    criado_em   = db.Column(db.DateTime, default=datetime.utcnow)


class Foto(db.Model):
    __tablename__ = "fotos"
    id        = db.Column(db.Integer, primary_key=True)
    filename  = db.Column(db.String(300), nullable=False)
    legenda   = db.Column(db.String(300))
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)


class ListaDesejo(db.Model):
    __tablename__ = "lista_desejo"
    id        = db.Column(db.Integer, primary_key=True)
    tipo      = db.Column(db.String(20), nullable=False)   # filme | serie | livro
    titulo    = db.Column(db.String(300), nullable=False)
    nota      = db.Column(db.String(500))
    concluido = db.Column(db.Boolean, default=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)


class Notificacao(db.Model):
    __tablename__ = "notificacoes"
    id        = db.Column(db.Integer, primary_key=True)
    origem    = db.Column(db.String(20), default="julia")
    mensagem  = db.Column(db.Text)
    lida      = db.Column(db.Boolean, default=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
