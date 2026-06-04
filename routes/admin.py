import os
from functools import wraps
from flask import (Blueprint, render_template, request, redirect,
                   url_for, session, jsonify, current_app)
from werkzeug.utils import secure_filename
from database.db import db
from database.models import Frase, Piada, Cantada, Musica, Foto, Notificacao
from services.notificacoes import notificar
import config

admin_bp = Blueprint("admin", __name__)


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated


def allowed_file(filename):
    return "." in filename and filename.rsplit(".",1)[1].lower() in config.ALLOWED_EXTS


# ── Dashboard ─────────────────────────────────────────────────────────────
@admin_bp.route("/admin")
@admin_required
def dashboard():
    nao_lidas = Notificacao.query.filter_by(lida=False, origem="julia").count()
    return render_template("admin/dashboard.html", nao_lidas=nao_lidas)


# ── Frases ────────────────────────────────────────────────────────────────
@admin_bp.route("/admin/frases")
@admin_required
def frases():
    return render_template("admin/frases.html",
        frases=Frase.query.order_by(Frase.criado_em.desc()).all())

@admin_bp.route("/admin/frases/adicionar", methods=["POST"])
@admin_required
def adicionar_frase():
    db.session.add(Frase(texto=request.form["texto"]))
    db.session.commit()
    return redirect(url_for("admin.frases"))

@admin_bp.route("/admin/frases/<int:fid>/deletar", methods=["POST"])
@admin_required
def deletar_frase(fid):
    f = Frase.query.get_or_404(fid)
    db.session.delete(f); db.session.commit()
    return redirect(url_for("admin.frases"))


# ── Piadas ────────────────────────────────────────────────────────────────
@admin_bp.route("/admin/piadas")
@admin_required
def piadas():
    return render_template("admin/piadas.html",
        piadas=Piada.query.order_by(Piada.criado_em.desc()).all())

@admin_bp.route("/admin/piadas/adicionar", methods=["POST"])
@admin_required
def adicionar_piada():
    db.session.add(Piada(pergunta=request.form["pergunta"], resposta=request.form["resposta"]))
    db.session.commit()
    return redirect(url_for("admin.piadas"))

@admin_bp.route("/admin/piadas/<int:pid>/deletar", methods=["POST"])
@admin_required
def deletar_piada(pid):
    p = Piada.query.get_or_404(pid)
    db.session.delete(p); db.session.commit()
    return redirect(url_for("admin.piadas"))


# ── Cantadas ──────────────────────────────────────────────────────────────
@admin_bp.route("/admin/cantadas")
@admin_required
def cantadas():
    return render_template("admin/cantadas.html",
        cantadas=Cantada.query.order_by(Cantada.criado_em.desc()).all())

@admin_bp.route("/admin/cantadas/adicionar", methods=["POST"])
@admin_required
def adicionar_cantada():
    db.session.add(Cantada(texto=request.form["texto"]))
    db.session.commit()
    return redirect(url_for("admin.cantadas"))

@admin_bp.route("/admin/cantadas/<int:cid>/deletar", methods=["POST"])
@admin_required
def deletar_cantada(cid):
    c = Cantada.query.get_or_404(cid)
    db.session.delete(c); db.session.commit()
    return redirect(url_for("admin.cantadas"))


# ── Músicas ───────────────────────────────────────────────────────────────
@admin_bp.route("/admin/musicas")
@admin_required
def musicas():
    return render_template("admin/musicas.html",
        musicas=Musica.query.order_by(Musica.criado_em.desc()).all())

@admin_bp.route("/admin/musicas/adicionar", methods=["POST"])
@admin_required
def adicionar_musica():
    db.session.add(Musica(
        titulo=request.form["titulo"],
        artista=request.form.get("artista",""),
        spotify_url=request.form.get("spotify_url","")
    ))
    db.session.commit()
    return redirect(url_for("admin.musicas"))

@admin_bp.route("/admin/musicas/<int:mid>/deletar", methods=["POST"])
@admin_required
def deletar_musica(mid):
    m = Musica.query.get_or_404(mid)
    db.session.delete(m); db.session.commit()
    return redirect(url_for("admin.musicas"))


# ── Galeria ───────────────────────────────────────────────────────────────
@admin_bp.route("/admin/galeria")
@admin_required
def galeria():
    return render_template("admin/galeria.html",
        fotos=Foto.query.order_by(Foto.criado_em.desc()).all())

@admin_bp.route("/admin/galeria/upload", methods=["POST"])
@admin_required
def upload_foto():
    file = request.files.get("foto")
    if not file or not allowed_file(file.filename):
        return redirect(url_for("admin.galeria"))
    filename = secure_filename(file.filename)
    file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))
    db.session.add(Foto(filename=filename, legenda=request.form.get("legenda","")))
    db.session.commit()
    return redirect(url_for("admin.galeria"))

@admin_bp.route("/admin/galeria/<int:fid>/deletar", methods=["POST"])
@admin_required
def deletar_foto(fid):
    foto = Foto.query.get_or_404(fid)
    try:
        os.remove(os.path.join(current_app.config["UPLOAD_FOLDER"], foto.filename))
    except FileNotFoundError:
        pass
    db.session.delete(foto); db.session.commit()
    return redirect(url_for("admin.galeria"))


# ── Notificações ──────────────────────────────────────────────────────────
@admin_bp.route("/admin/notificacoes")
@admin_required
def notificacoes():
    Notificacao.query.filter_by(lida=False, origem="julia").update({"lida": True})
    db.session.commit()
    items = Notificacao.query.order_by(Notificacao.criado_em.desc()).limit(100).all()
    return render_template("admin/notificacoes.html", notificacoes=items)

@admin_bp.route("/admin/notificar", methods=["POST"])
@admin_required
def enviar_admin():
    mensagem = request.form.get("mensagem","").strip() or None
    resultado = notificar(mensagem=mensagem, origem="admin")
    db.session.add(Notificacao(mensagem=mensagem, origem="admin"))
    db.session.commit()
    return jsonify({"ok": True, **resultado})
