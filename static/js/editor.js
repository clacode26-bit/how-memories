/* editor.js — notificações, modais, toast, utils */

/* ── Auto-save desabafo ── */
function autoSaveDesabafo(ta) {
  localStorage.setItem("desabafo_draft", ta.value);
}
function loadDraftDesabafo(ta) {
  const d = localStorage.getItem("desabafo_draft");
  if (d && !ta.value) ta.value = d;
}

/* ── Enviar notificação ── */
async function enviarNotificacao(mensagem = null) {
  const btn = document.getElementById("btn-notify");
  if (btn) { btn.disabled = true; btn.textContent = "enviando..."; }

  const body = new FormData();
  if (mensagem) body.append("mensagem", mensagem);

  try {
    const resp = await fetch("/notificar", { method: "POST", body });
    const data = await resp.json();
    mostrarToast(data.email || data.telegram
      ? "Notificação enviada! 💜"
      : "Enviado — verifique as configurações de e-mail/Telegram."
    );
  } catch {
    mostrarToast("Erro ao enviar. Tente novamente.");
  } finally {
    if (btn) { btn.disabled = false; btn.innerHTML = '<i class="ti ti-bell"></i> tô pensando em você'; }
  }
}

/* ── Modal de notificação com mensagem ── */
function abrirModalNotif()  { document.getElementById("modal-notif").classList.add("open"); }
function fecharModalNotif() { document.getElementById("modal-notif").classList.remove("open"); }

async function enviarComMensagem() {
  const msg = document.getElementById("notif-msg-input")?.value?.trim();
  fecharModalNotif();
  await enviarNotificacao(msg || null);
}

/* ── Toast ── */
function mostrarToast(texto) {
  let t = document.getElementById("hm-toast");
  if (!t) {
    t = document.createElement("div");
    t.id = "hm-toast";
    t.style.cssText = [
      "position:fixed", "bottom:24px", "left:50%", "transform:translateX(-50%)",
      "background:#180808", "border:1px solid #6a0010", "color:#ffd0d8",
      "padding:12px 24px", "border-radius:99px", "font-family:Georgia,serif",
      "font-size:0.9rem", "z-index:999", "transition:opacity 0.3s", "pointer-events:none"
    ].join(";");
    document.body.appendChild(t);
  }
  t.textContent = texto;
  t.style.opacity = "1";
  clearTimeout(t._timer);
  t._timer = setTimeout(() => { t.style.opacity = "0"; }, 3000);
}

/* ── Confirmar delete ── */
async function confirmarDelete(url, msg = "Tem certeza?") {
  if (!confirm(msg)) return;
  const resp = await fetch(url, { method: "POST" });
  if (resp.ok) window.location.reload();
}

/* ── Toggle lista de desejo ── */
async function toggleConcluido(id) {
  const resp = await fetch(`/lista/${id}/concluir`, { method: "POST" });
  if (resp.ok) {
    const row = document.querySelector(`[data-lista-id="${id}"]`);
    if (row) row.classList.toggle("concluido");
  }
}
