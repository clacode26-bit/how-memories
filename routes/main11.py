from flask import Blueprint, render_template, jsonify, request
from sqlalchemy import func
from database.db import db
from database.models import (Frase, Piada, Cantada, Musica,
                              Foto, Historia, Desabafo, ListaDesejo,
                              Notificacao, MensagemParaJulia, ChatMensagem)
from services.notificacoes import notificar

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    frases    = Frase.query.order_by(func.random()).limit(2).all()
    piadas    = Piada.query.order_by(func.random()).limit(2).all()
    cantadas  = Cantada.query.order_by(func.random()).limit(2).all()
    musicas   = Musica.query.order_by(func.random()).limit(2).all()
    historias = Historia.query.order_by(func.random()).limit(2).all()
    fotos     = Foto.query.order_by(func.random()).limit(2).all()
    # mensagens não lidas para popup
    msg_nova  = MensagemParaJulia.query.filter_by(lida=False).order_by(MensagemParaJulia.criado_em.desc()).first()
    return render_template("index.html",
        frases=frases, piadas=piadas, cantadas=cantadas,
        musicas=musicas, historias=historias, fotos=fotos,
        msg_nova=msg_nova)


# ── Marcar mensagem popup como lida ───────────────────────────────────────
@main_bp.route("/mensagem/<int:mid>/lida", methods=["POST"])
def marcar_lida(mid):
    msg = MensagemParaJulia.query.get_or_404(mid)
    msg.lida = True
    db.session.commit()
    return jsonify({"ok": True})


# ── Chat ──────────────────────────────────────────────────────────────────
@main_bp.route("/chat")
def chat():
    mensagens = ChatMensagem.query.order_by(ChatMensagem.criado_em.asc()).all()
    return render_template("chat.html", mensagens=mensagens)

@main_bp.route("/chat/enviar", methods=["POST"])
def chat_enviar():
    texto = request.form.get("texto", "").strip()
    if not texto:
        return jsonify({"ok": False})
    msg = ChatMensagem(autor="julia", texto=texto)
    db.session.add(msg)
    db.session.commit()
    # notifica o admin via telegram/email
    notificar(mensagem=f"[Chat] Julia: {texto}", origem="julia")
    return jsonify({"ok": True, "id": msg.id})

@main_bp.route("/chat/mensagens")
def chat_mensagens():
    """Polling — retorna mensagens novas desde um ID."""
    desde = request.args.get("desde", 0, type=int)
    msgs  = ChatMensagem.query.filter(ChatMensagem.id > desde)\
                              .order_by(ChatMensagem.criado_em.asc()).all()
    return jsonify([{
        "id":     m.id,
        "autor":  m.autor,
        "texto":  m.texto,
        "hora":   m.criado_em.strftime("%H:%M")
    } for m in msgs])


# ── Histórias ──────────────────────────────────────────────────────────────
@main_bp.route("/historias")
def historias():
    items = Historia.query.order_by(Historia.criado_em.desc()).all()
    return render_template("historias.html", historias=items)

@main_bp.route("/historias/nova", methods=["POST"])
def nova_historia():
    h = Historia(titulo=request.form["titulo"], conteudo=request.form["conteudo"])
    db.session.add(h); db.session.commit()
    return jsonify({"ok": True, "id": h.id})

@main_bp.route("/historias/<int:hid>/deletar", methods=["POST"])
def deletar_historia(hid):
    h = Historia.query.get_or_404(hid)
    db.session.delete(h); db.session.commit()
    return jsonify({"ok": True})


# ── Desabafos ──────────────────────────────────────────────────────────────
@main_bp.route("/desabafos")
def desabafos():
    items = Desabafo.query.order_by(Desabafo.criado_em.desc()).all()
    return render_template("desabafos.html", desabafos=items)

@main_bp.route("/desabafos/novo", methods=["POST"])
def novo_desabafo():
    d = Desabafo(titulo=request.form.get("titulo",""), conteudo=request.form["conteudo"])
    db.session.add(d); db.session.commit()
    return jsonify({"ok": True, "id": d.id})

@main_bp.route("/desabafos/<int:did>/deletar", methods=["POST"])
def deletar_desabafo(did):
    d = Desabafo.query.get_or_404(did)
    db.session.delete(d); db.session.commit()
    return jsonify({"ok": True})


# ── Frases ─────────────────────────────────────────────────────────────────
@main_bp.route("/frases")
def frases():
    return render_template("frases.html", frases=Frase.query.order_by(Frase.criado_em.desc()).all())


# ── Piadas ─────────────────────────────────────────────────────────────────
@main_bp.route("/piadas")
def piadas():
    return render_template("piadas.html", piadas=Piada.query.order_by(Piada.criado_em.desc()).all())


# ── Cantadas ───────────────────────────────────────────────────────────────
@main_bp.route("/cantadas")
def cantadas():
    return render_template("cantadas.html", cantadas=Cantada.query.order_by(Cantada.criado_em.desc()).all())


# ── Músicas ────────────────────────────────────────────────────────────────
@main_bp.route("/musicas")
def musicas():
    return render_template("musicas.html", musicas=Musica.query.order_by(Musica.criado_em.desc()).all())


# ── Galeria ────────────────────────────────────────────────────────────────
@main_bp.route("/galeria")
def galeria():
    return render_template("galeria.html", fotos=Foto.query.order_by(Foto.criado_em.desc()).all())


# ── Lista ──────────────────────────────────────────────────────────────────
@main_bp.route("/lista")
def lista():
    filmes = ListaDesejo.query.filter_by(tipo="filme").order_by(ListaDesejo.criado_em.desc()).all()
    series = ListaDesejo.query.filter_by(tipo="serie").order_by(ListaDesejo.criado_em.desc()).all()
    livros = ListaDesejo.query.filter_by(tipo="livro").order_by(ListaDesejo.criado_em.desc()).all()
    return render_template("lista.html", filmes=filmes, series=series, livros=livros)

@main_bp.route("/lista/adicionar", methods=["POST"])
def adicionar_lista():
    item = ListaDesejo(tipo=request.form["tipo"], titulo=request.form["titulo"], nota=request.form.get("nota",""))
    db.session.add(item); db.session.commit()
    return jsonify({"ok": True, "id": item.id})

@main_bp.route("/lista/<int:lid>/concluir", methods=["POST"])
def concluir_lista(lid):
    item = ListaDesejo.query.get_or_404(lid)
    item.concluido = not item.concluido
    db.session.commit()
    return jsonify({"ok": True, "concluido": item.concluido})

@main_bp.route("/lista/<int:lid>/deletar", methods=["POST"])
def deletar_lista(lid):
    item = ListaDesejo.query.get_or_404(lid)
    db.session.delete(item); db.session.commit()
    return jsonify({"ok": True})


# ── Notificações Julia → Admin ─────────────────────────────────────────────
@main_bp.route("/notificar", methods=["POST"])
def enviar_notificacao():
    mensagem = request.form.get("mensagem","").strip() or None
    resultado = notificar(mensagem=mensagem, origem="julia")
    db.session.add(Notificacao(mensagem=mensagem, origem="julia"))
    db.session.commit()
    return jsonify({"ok": True, **resultado})


# ── Músicas (Julia adiciona) ───────────────────────────────────────────────
@main_bp.route("/musicas/adicionar", methods=["POST"])
def adicionar_musica_julia():
    m = Musica(
        titulo=request.form["titulo"],
        artista=request.form.get("artista",""),
        spotify_url=request.form.get("spotify_url","")
    )
    db.session.add(m); db.session.commit()
    return jsonify({"ok": True, "id": m.id})

@main_bp.route("/musicas/<int:mid>/deletar", methods=["POST"])
def deletar_musica_julia(mid):
    m = Musica.query.get_or_404(mid)
    db.session.delete(m); db.session.commit()
    return jsonify({"ok": True})


# ── Fotos (Julia faz upload) ───────────────────────────────────────────────
@main_bp.route("/fotos/upload", methods=["POST"])
def upload_foto_julia():
    import os as _os
    from werkzeug.utils import secure_filename as sf
    file = request.files.get("foto")
    if not file or not ("." in file.filename and
                        file.filename.rsplit(".",1)[1].lower() in config.ALLOWED_EXTS):
        return jsonify({"ok": False, "erro": "Arquivo inválido"}), 400
    filename = sf(file.filename)
    upload_path = _os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    file.save(upload_path)
    foto = Foto(filename=filename, legenda=request.form.get("legenda",""))
    db.session.add(foto); db.session.commit()
    return jsonify({"ok": True, "id": foto.id})

@main_bp.route("/fotos/<int:fid>/deletar", methods=["POST"])
def deletar_foto_julia(fid):
    import os as _os
    foto = Foto.query.get_or_404(fid)
    try:
        _os.remove(_os.path.join(current_app.config["UPLOAD_FOLDER"], foto.filename))
    except FileNotFoundError:
        pass
    db.session.delete(foto); db.session.commit()
    return jsonify({"ok": True})
