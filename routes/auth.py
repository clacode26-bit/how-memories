from flask import Blueprint, render_template, request, redirect, url_for, session
import config

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/admin/login", methods=["GET","POST"])
def login():
    erro = None
    if request.method == "POST":
        if request.form.get("senha") == config.ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("admin.dashboard"))
        erro = "Senha incorreta."
    return render_template("admin/login.html", erro=erro)

@auth_bp.route("/admin/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("auth.login"))
