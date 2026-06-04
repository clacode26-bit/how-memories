import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import config


def _send_email(subject: str, body_html: str) -> bool:
    if not config.SMTP_PASS:
        print("[EMAIL] SMTP_PASS não configurado — pulando envio.")
        return False
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"]    = config.SMTP_USER
        msg["To"]      = config.NOTIFY_EMAIL
        msg.attach(MIMEText(body_html, "html", "utf-8"))
        with smtplib.SMTP(config.SMTP_HOST, config.SMTP_PORT) as s:
            s.ehlo(); s.starttls(); s.login(config.SMTP_USER, config.SMTP_PASS)
            s.sendmail(config.SMTP_USER, config.NOTIFY_EMAIL, msg.as_string())
        return True
    except Exception as e:
        print(f"[EMAIL ERROR] {e}")
        return False


def _send_telegram(text: str) -> bool:
    if not config.TELEGRAM_TOKEN or not config.TELEGRAM_CHAT_ID:
        print("[TELEGRAM] Token ou Chat ID não configurados — pulando.")
        return False
    try:
        url  = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}/sendMessage"
        resp = requests.post(url, json={
            "chat_id": config.TELEGRAM_CHAT_ID,
            "text": text,
            "parse_mode": "HTML"
        }, timeout=10)
        return resp.ok
    except Exception as e:
        print(f"[TELEGRAM ERROR] {e}")
        return False


def notificar(mensagem: str = None, origem: str = "julia") -> dict:
    nome = "Julia" if origem == "julia" else "Admin"

    if mensagem:
        subject = f"💜 {nome} mandou uma mensagem — How Memories"
        email_body = f"""
        <div style="font-family:Georgia,serif;background:#0a0a0a;color:#ffd0d8;
                    padding:28px;border-radius:10px;max-width:500px;">
          <h2 style="color:#ffd0d8;margin-bottom:6px;">How Memories</h2>
          <p style="color:#c07888;font-size:14px;margin-bottom:16px;">
            {nome} enviou uma mensagem:
          </p>
          <blockquote style="border-left:3px solid #c0001a;margin:0;
                             padding:14px 18px;background:#180808;
                             border-radius:0 8px 8px 0;
                             font-style:italic;color:#ffd0d8;font-size:16px;">
            {mensagem}
          </blockquote>
        </div>"""
        tg_text = (
            f"💜 <b>How Memories</b>\n"
            f"{nome} enviou uma mensagem:\n\n"
            f"<i>{mensagem}</i>"
        )
    else:
        subject = "💜 Julia está pensando em você — How Memories"
        email_body = """
        <div style="font-family:Georgia,serif;background:#0a0a0a;color:#ffd0d8;
                    padding:28px;border-radius:10px;max-width:500px;">
          <h2 style="color:#ffd0d8;margin-bottom:6px;">How Memories</h2>
          <p style="color:#e0a0b0;font-size:16px;">
            Julia clicou no botão — ela está pensando em você. 🖤
          </p>
        </div>"""
        tg_text = "💜 <b>How Memories</b>\nJulia está pensando em você. 🖤"

    email_ok    = _send_email(subject, email_body)
    telegram_ok = _send_telegram(tg_text)
    return {"email": email_ok, "telegram": telegram_ok}
