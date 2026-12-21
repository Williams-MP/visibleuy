(function () {
  var c = window.VISIBLEUY || {};
  var wa = "https://wa.me/" + c.whatsapp + "?text=" + encodeURIComponent(c.whatsappMensaje || "");
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.href = wa; a.target = "_blank"; a.rel = "noopener";
  });
  document.querySelectorAll("[data-email]").forEach(function (a) {
    a.href = "mailto:" + c.email; a.textContent = c.email;
  });
  var form = document.getElementById("form-contacto");
  if (form && c.formAlias) form.action = "https://formsubmit.co/" + c.formAlias;

  // Menú móvil
  var btn = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
  }
  // Año en el pie
  var y = document.getElementById("anio");
  if (y) y.textContent = new Date().getFullYear();

  // Animación suave al aparecer
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("visible"); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    document.querySelectorAll(".reveal").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("visible"); });
  }
})();
