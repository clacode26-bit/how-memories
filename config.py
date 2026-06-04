import os

# ─────────────────────────────────────────────
#  CONFIGURAÇÕES GERAIS
# ─────────────────────────────────────────────
SECRET_KEY = os.environ.get("SECRET_KEY", "troque-esta-chave-secreta-antes-de-subir")

# ─────────────────────────────────────────────
#  BANCO DE DADOS
# ─────────────────────────────────────────────
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///how_memories.db")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# ─────────────────────────────────────────────
#  PAINEL ADMIN
# ─────────────────────────────────────────────
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")

# ─────────────────────────────────────────────
#  NOTIFICAÇÕES — EMAIL
#  Use Gmail com "Senha de app" (não a senha normal)
#  Ative em: myaccount.google.com > Segurança > Senhas de app
# ─────────────────────────────────────────────
SMTP_HOST    = os.environ.get("SMTP_HOST",    "smtp.gmail.com")
SMTP_PORT    = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER    = os.environ.get("SMTP_USER",    "silveiracefet7@gmail.com")
SMTP_PASS    = os.environ.get("SMTP_PASS",    "osou tlkq uwcv lmew")          # Senha de app do Gmail
NOTIFY_EMAIL = os.environ.get("NOTIFY_EMAIL", "silveiracefet7@gmail.com")

# ─────────────────────────────────────────────
#  NOTIFICAÇÕES — TELEGRAM
#  1. Crie um bot com @BotFather → copie o token
#  2. Mande uma msg pro bot e acesse:
#     https://api.telegram.org/bot<TOKEN>/getUpdates
#     → copie o "id" dentro de "chat"
# ─────────────────────────────────────────────
TELEGRAM_TOKEN   = os.environ.get("TELEGRAM_TOKEN",   "8953482948:AAHpK2-FQDJ2In7jpddXrDcPmKwBngxLZ_c")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "6156270826")

# ─────────────────────────────────────────────
#  UPLOAD DE FOTOS
# ─────────────────────────────────────────────
import os as _os
UPLOAD_FOLDER  = _os.path.join(_os.path.dirname(__file__), "static", "uploads")
MAX_UPLOAD_MB  = 10
ALLOWED_EXTS   = {"png", "jpg", "jpeg", "gif", "webp"}
