(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function stars() {
    var canvas = document.querySelector("[data-stars]");
    if (!canvas) return;
    var ctx = canvas.getContext("2d");
    var dots = [];
    function resize() {
      var r = canvas.parentElement.getBoundingClientRect();
      canvas.width = Math.max(1, Math.floor(r.width));
      canvas.height = Math.max(1, Math.floor(r.height));
      var n = Math.round((canvas.width * canvas.height) / 9000);
      dots = [];
      for (var i = 0; i < n; i++) {
        dots.push({
          x: Math.random() * canvas.width,
          y: Math.random() * canvas.height,
          r: Math.random() * 1.1 + 0.2,
          a: Math.random() * 0.7 + 0.15
        });
      }
      draw(0);
    }
    function draw(t) {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      for (var i = 0; i < dots.length; i++) {
        var d = dots[i];
        var tw = reduce ? d.a : d.a * (0.65 + 0.35 * Math.sin(t / 900 + i));
        ctx.fillStyle = "rgba(255,255,255," + tw.toFixed(3) + ")";
        ctx.beginPath();
        ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
        ctx.fill();
      }
    }
    resize();
    window.addEventListener("resize", resize);
    if (!reduce) {
      (function loop(t) {
        draw(t);
        requestAnimationFrame(loop);
      })(0);
    }
  }

  function pricing() {
    var root = document.querySelector("[data-pricing]");
    if (!root) return;
    var buttons = root.querySelectorAll("[data-billing]");
    var annual = root.querySelectorAll("[data-price-annual]");
    var monthly = root.querySelectorAll("[data-price-monthly]");
    function set(mode) {
      buttons.forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-billing") === mode ? "true" : "false");
      });
      annual.forEach(function (el) { el.hidden = mode !== "annual"; });
      monthly.forEach(function (el) { el.hidden = mode !== "monthly"; });
    }
    buttons.forEach(function (b) {
      b.addEventListener("click", function () { set(b.getAttribute("data-billing")); });
    });
    set("annual");
  }

  function accordion() {
    document.querySelectorAll("[data-acc]").forEach(function (acc) {
      acc.querySelectorAll(".acc-btn").forEach(function (btn) {
        btn.addEventListener("click", function () {
          var open = btn.getAttribute("aria-expanded") === "true";
          acc.querySelectorAll(".acc-btn").forEach(function (other) {
            other.setAttribute("aria-expanded", "false");
            var p = document.getElementById(other.getAttribute("aria-controls"));
            if (p) p.hidden = true;
            var mark = other.querySelector(".pm");
            if (mark) mark.textContent = "+";
          });
          if (!open) {
            btn.setAttribute("aria-expanded", "true");
            var panel = document.getElementById(btn.getAttribute("aria-controls"));
            if (panel) panel.hidden = false;
            var m = btn.querySelector(".pm");
            if (m) m.textContent = "-";
          }
        });
      });
    });
  }

  function planLinks() {
    document.querySelectorAll("[data-plan]").forEach(function (a) {
      a.addEventListener("click", function () {
        var sel = document.getElementById("livello");
        if (sel) sel.value = a.getAttribute("data-plan");
      });
    });
    var params = new URLSearchParams(location.search);
    var plan = params.get("livello");
    var sel = document.getElementById("livello");
    if (plan && sel) sel.value = plan;
  }

  function companyForm() {
    var form = document.getElementById("company-form");
    if (!form) return;
    var msg = document.getElementById("company-msg");
    var lang = document.documentElement.lang === "en" ? "en" : "it";
    var t = lang === "en" ? {
      req: "Please fill in this field.",
      email: "Please check the email address.",
      consent: "We need your consent to reply to you.",
      ok: "Thank you. We have your request and will reply soon.",
      err: "Something went wrong. Try again, or write to sales@seiza.it."
    } : {
      req: "Compila questo campo.",
      email: "Controlla l'indirizzo email.",
      consent: "Per inviarti una risposta ci serve il tuo consenso.",
      ok: "Grazie. Abbiamo ricevuto la tua richiesta e ti rispondiamo a breve.",
      err: "Qualcosa non ha funzionato. Riprova, oppure scrivici a sales@seiza.it."
    };
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      msg.textContent = "";
      var data = new FormData(form);
      if (data.get("website")) return;
      var required = ["azienda", "nome", "email"];
      for (var i = 0; i < required.length; i++) {
        if (!String(data.get(required[i]) || "").trim()) {
          msg.textContent = t.req;
          form.querySelector("[name='" + required[i] + "']").focus();
          return;
        }
      }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(data.get("email")).trim())) {
        msg.textContent = t.email;
        form.querySelector("[name=email]").focus();
        return;
      }
      if (!form.querySelector("[name=consenso]").checked) {
        msg.textContent = t.consent;
        form.querySelector("[name=consenso]").focus();
        return;
      }
      var payload = {
        tipo: "azienda",
        inviata: new Date().toISOString(),
        lingua: lang,
        azienda: data.get("azienda"),
        nome: data.get("nome"),
        email: data.get("email"),
        telefono: data.get("telefono") || "",
        livello: data.get("livello") || "",
        messaggio: data.get("messaggio") || "",
        consenso: "si"
      };
      var url = form.getAttribute("data-endpoint");
      var btn = form.querySelector("[type=submit]");
      btn.disabled = true;
      fetch(url, {
        method: "POST",
        mode: "no-cors",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(payload)
      }).then(function () {
        window.location.href = form.getAttribute("data-thanks");
      }).catch(function () {
        btn.disabled = false;
        msg.textContent = t.err;
      });
    });
  }

  function sticky() {
    var bar = document.querySelector("[data-sticky]");
    var hero = document.querySelector("[data-hero]");
    if (!bar || !hero) return;
    function onScroll() {
      bar.classList.toggle("is-on", window.scrollY > hero.offsetHeight - 40);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  function cookies() {
    var btn = document.querySelector("[data-cookie-prefs]");
    var panel = document.getElementById("cookie-panel");
    if (!btn || !panel) return;
    btn.addEventListener("click", function () {
      panel.hidden = !panel.hidden;
      btn.setAttribute("aria-expanded", panel.hidden ? "false" : "true");
    });
  }

  stars();
  pricing();
  accordion();
  planLinks();
  companyForm();
  sticky();
  cookies();
})();
