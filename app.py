import os
from datetime import timezone, timedelta
from flask import Flask
import config
from database.db import init_db
from routes.main  import main_bp
from routes.auth  import auth_bp
from routes.admin import admin_bp


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"]                     = config.SECRET_KEY
    app.config["SQLALCHEMY_DATABASE_URI"]        = config.DATABASE_URL
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["UPLOAD_FOLDER"]                  = config.UPLOAD_FOLDER
    app.config["MAX_CONTENT_LENGTH"]             = config.MAX_UPLOAD_MB * 1024 * 1024

    os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)
    init_db(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)

    # ── Filtro de horário Brasil (UTC-3) ──────────────────────────
    @app.template_filter('br_time')
    def br_time(dt):
        if dt is None:
            return ''
        br = dt.replace(tzinfo=timezone.utc).astimezone(timezone(timedelta(hours=-3)))
        return br.strftime('%d/%m/%Y às %H:%M')

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=False)