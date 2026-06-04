# How Memories 💜

Site pessoal para a Julia — dark, preto, vermelho e rosa.

---

## Estrutura do projeto

```
how-memories/
├── app.py                        # Entrada Flask
├── config.py                     # Todas as configurações
├── requirements.txt
├── render.yaml                   # Deploy no Render
│
├── database/
│   ├── db.py                     # Conexão SQLAlchemy
│   └── models.py                 # Tabelas do banco
│
├── routes/
│   ├── main.py                   # Rotas públicas (Julia)
│   ├── auth.py                   # Login/logout admin
│   └── admin.py                  # Painel admin
│
├── services/
│   └── notificacoes.py           # Email + Telegram
│
├── static/
│   ├── css/
│   │   ├── base.css              # Variáveis de cor, reset
│   │   ├── layout.css            # Header, nav
│   │   ├── components.css        # Cards, botões, forms
│   │   └── admin.css             # Estilos do painel
│   ├── js/
│   │   ├── tabs.js               # Nav ativa
│   │   └── editor.js             # Notificações, toast, modais
│   └── uploads/                  # Fotos da galeria
│
└── templates/
    ├── base.html                 # Template base
    ├── index.html                # Home (2 itens aleatórios por seção)
    ├── historias.html
    ├── desabafos.html
    ├── frases.html
    ├── piadas.html
    ├── cantadas.html
    ├── musicas.html
    ├── galeria.html
    ├── lista.html                # Filmes, séries, livros
    └── admin/
        ├── base_admin.html
        ├── login.html
        ├── dashboard.html
        ├── frases.html
        ├── piadas.html
        ├── cantadas.html
        ├── musicas.html
        ├── galeria.html
        └── notificacoes.html
```

---

## Rodar localmente

```bash
cd how-memories
python -m venv venv

# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
python app.py
```

- Site: http://localhost:5000
- Admin: http://localhost:5000/admin  (senha padrão: `admin123`)

---

## Deploy no Render

1. Suba o projeto no GitHub
2. Render → New → PostgreSQL → nome: `how-memories-db`
3. Render → New → Web Service → conecte o repo
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`
4. Variáveis de ambiente:

| Variável | Valor |
|---|---|
| `DATABASE_URL` | URL do PostgreSQL do Render |
| `ADMIN_PASSWORD` | Sua senha do admin |
| `SECRET_KEY` | String longa aleatória |
| `SMTP_USER` | silveiradavid2009@gmail.com |
| `SMTP_PASS` | Senha de app do Gmail* |
| `NOTIFY_EMAIL` | silveiradavid2009@gmail.com |
| `TELEGRAM_TOKEN` | Token do bot (@BotFather) |
| `TELEGRAM_CHAT_ID` | Seu chat ID |

*Gmail → Minha Conta → Segurança → Senhas de app

---

## Configurar Telegram

1. Abra o Telegram → procure **@BotFather**
2. `/newbot` → siga as instruções → anote o **token**
3. Mande qualquer mensagem pro seu bot
4. Acesse: `https://api.telegram.org/bot<TOKEN>/getUpdates`
5. Copie o `"id"` dentro de `"chat"` → esse é o `TELEGRAM_CHAT_ID`

---

## DBeaver (visualizar banco)

1. DBeaver → Nova conexão → PostgreSQL
2. Use as credenciais da aba **Connections** no painel do Render
3. Tabelas: `historias`, `desabafos`, `frases`, `piadas`,
   `cantadas`, `musicas`, `fotos`, `lista_desejo`, `notificacoes`
