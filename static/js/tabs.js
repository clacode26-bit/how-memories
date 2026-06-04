/* tabs.js — marca link ativo na nav */
document.addEventListener("DOMContentLoaded", () => {
  const path = window.location.pathname;
  document.querySelectorAll(".hm-nav-link").forEach(link => {
    const href = link.getAttribute("href");
    if (href && (path === href || (href !== "/" && path.startsWith(href)))) {
      link.classList.add("active");
    }
  });
});
