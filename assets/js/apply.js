(function () {
  var form = document.getElementById("apply-form");
  if (!form) return;
  var lang = document.documentElement.lang === "en" ? "en" : "it";
  var t = lang === "en" ? {
    need: "Answer to continue.",
    email: "Please check the email address.",
    tel: "Please check the phone number.",
    consent: "We need your consent to send your application.",
    sending: "Sending",
    start: "Start",
    cont: "Continue",
    next: "Next",
    back: "Back",
    review: "Review answers",
    edit: "Edit",
    send: "Send application",
    optional: "OPTIONAL",
    required: "REQUIRED",
    qof: "QUESTION",
    of: "OF",
    sentTitle: "Application sent.",
    sentBody: "Thank you, we have your application. We'll write to you by email.",
    preview: "Preview: sending is not active.",
    fail: "Something went wrong. Try again, or write to edoardoviero@seiza.it."
  } : {
    need: "Rispondi per continuare.",
    email: "Controlla l'indirizzo email.",
    tel: "Controlla il numero di telefono.",
    consent: "Per inviare la candidatura ci serve il tuo consenso.",
    sending: "Invio in corso",
    start: "Inizia",
    cont: "Continua",
    next: "Avanti",
    back: "Indietro",
    review: "Rivedi le risposte",
    edit: "Modifica",
    send: "Invia candidatura",
    optional: "FACOLTATIVA",
    required: "OBBLIGATORIA",
    qof: "DOMANDA",
    of: "DI",
    sentTitle: "Candidatura inviata.",
    sentBody: "Grazie, la tua candidatura e arrivata. Ti scriviamo via email.",
    preview: "Anteprima: l'invio non e attivo.",
    fail: "Qualcosa non ha funzionato. Riprova, oppure scrivi a edoardoviero@seiza.it."
  };
  t.sentBody = lang === "en"
    ? "Thank you, we have your application. We'll write to you by email."
    : "Grazie, la tua candidatura è arrivata. Ti scriviamo via email.";
  t.preview = lang === "en" ? "Preview: sending is not active." : "Anteprima: l'invio non è attivo.";
  t.fail = lang === "en"
    ? "Something went wrong. Try again, or write to edoardoviero@seiza.it."
    : "Qualcosa non ha funzionato. Riprova, oppure scrivi a edoardoviero@seiza.it.";

  var questions = Array.prototype.slice.call(form.querySelectorAll("[data-q]"));
  var chapters = Array.prototype.slice.call(form.querySelectorAll("[data-chap]"));
  var review = form.querySelector("[data-review]");
  var done = form.querySelector("[data-done]");
  var startScreen = form.querySelector("[data-start]");
  var A = {};
  var pos = -1;
  var fromReview = false;

  function val(q) {
    var id = q.getAttribute("data-q");
    var type = q.getAttribute("data-type");
    if (type === "radio" || type === "scale" || type === "stars") {
      var c = q.querySelector("input[name='" + id + "']:checked");
      if (!c) return "";
      if (c.value === "__other") return "__other";
      return c.value;
    }
    var f = q.querySelector("[name='" + id + "']");
    return f ? f.value : "";
  }

  function otherVal(q) {
    var id = q.getAttribute("data-q");
    var o = q.querySelector("[name='" + id + "_other']");
    return o ? o.value : "";
  }

  function errorFor(q) {
    var req = q.getAttribute("data-req") === "true";
    var type = q.getAttribute("data-type");
    var input = q.getAttribute("data-input");
    var v = val(q);
    if (!v) return req ? t.need : "";
    if (v === "__other" && !otherVal(q).trim()) return t.need;
    if (type === "select" && v === q.getAttribute("data-other") && !otherVal(q).trim()) return t.need;
    if (input === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())) return t.email;
    if (input === "tel") {
      var d = v.replace(/[\s.\-()/]/g, "");
      if (!/^\+?\d{6,15}$/.test(d)) return t.tel;
    }
    return "";
  }

  function answerText(q) {
    var v = val(q);
    if (!v) return "";
    if (v === "__other") return (lang === "en" ? "Other: " : "Altro: ") + otherVal(q);
    if (q.getAttribute("data-type") === "select" && v === q.getAttribute("data-other")) {
      return (lang === "en" ? "Other: " : "Altro: ") + otherVal(q);
    }
    return v;
  }

  function hideAll() {
    startScreen.hidden = true;
    chapters.forEach(function (c) { c.hidden = true; });
    questions.forEach(function (q) { q.hidden = true; });
    review.hidden = true;
    done.hidden = true;
  }

  function showError(q, err) {
    var box = q.querySelector(".err");
    if (!box) {
      box = document.createElement("p");
      box.className = "err form-msg";
      q.appendChild(box);
    }
    box.textContent = err || "";
  }

  function render() {
    hideAll();
    if (pos === -1) {
      startScreen.hidden = false;
      return;
    }
    if (pos < questions.length) {
      var q = questions[pos];
      q.hidden = false;
      var chap = q.getAttribute("data-chap-id");
      var meta = q.querySelector("[data-meta]");
      if (meta) {
        var n = String(pos + 1).padStart(2, "0");
        var tot = String(questions.length).padStart(2, "0");
        meta.textContent = t.qof + " " + n + " " + t.of + " " + tot + " · " + (q.getAttribute("data-req") === "true" ? t.required : t.optional);
      }
      var nextBtn = q.querySelector("[data-next]");
      if (nextBtn) nextBtn.textContent = pos === questions.length - 1 ? t.review : t.next;
      var h = q.querySelector("legend, .qlabel, input, select, textarea");
      if (h) h.focus({ preventScroll: true });
      window.scrollTo(0, 0);
      return;
    }
    if (pos === questions.length) {
      review.hidden = false;
      fillReview();
      window.scrollTo(0, 0);
      return;
    }
    done.hidden = false;
  }

  function fillReview() {
    var host = review.querySelector("[data-review-list]");
    host.innerHTML = "";
    questions.forEach(function (q, i) {
      var row = document.createElement("div");
      row.className = "figure";
      var dt = document.createElement("p");
      dt.innerHTML = "<strong>" + String(i + 1).padStart(2, "0") + "</strong> " + q.getAttribute("data-plain");
      var dd = document.createElement("p");
      dd.textContent = answerText(q) || (lang === "en" ? "No answer" : "Nessuna risposta");
      var ed = document.createElement("button");
      ed.type = "button";
      ed.className = "btn small";
      ed.textContent = t.edit;
      ed.addEventListener("click", function () {
        fromReview = true;
        pos = i;
        render();
      });
      row.appendChild(dt);
      row.appendChild(dd);
      row.appendChild(ed);
      host.appendChild(row);
    });
  }

  form.addEventListener("click", function (e) {
    var go = e.target.closest("[data-go]");
    if (!go) return;
    var a = go.getAttribute("data-go");
    if (a === "start") { pos = 0; render(); }
    if (a === "next") {
      if (pos >= 0 && pos < questions.length) {
        var err = errorFor(questions[pos]);
        showError(questions[pos], err);
        if (err) return;
      }
      pos += 1;
      fromReview = false;
      render();
    }
    if (a === "back") {
      if (pos <= 0) pos = -1;
      else pos -= 1;
      render();
    }
    if (a === "toreview") {
      var err2 = errorFor(questions[pos]);
      showError(questions[pos], err2);
      if (err2) return;
      pos = questions.length;
      render();
    }
  });

  form.addEventListener("change", function (e) {
    var q = e.target.closest("[data-q]");
    if (!q) return;
    if (q.getAttribute("data-type") === "select") {
      var other = q.querySelector("[data-other-wrap]");
      if (other) other.hidden = e.target.value !== q.getAttribute("data-other");
    }
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (pos !== questions.length) return;
    var consent = form.querySelector("[name=consenso]");
    var msg = document.getElementById("apply-msg");
    if (!consent.checked) {
      msg.textContent = t.consent;
      consent.focus();
      return;
    }
    var url = form.getAttribute("data-endpoint");
    var payload = { inviata: new Date().toISOString() };
    questions.forEach(function (q, i) {
      var key = String(i + 1).padStart(2, "0") + " " + q.getAttribute("data-sheet");
      payload[key] = answerText(q);
    });
    var btn = form.querySelector("[data-send]");
    btn.disabled = true;
    btn.textContent = t.sending;
    if (!url) {
      done.hidden = false;
      review.hidden = true;
      done.querySelector("h2").textContent = t.sentTitle;
      done.querySelector("[data-done-body]").textContent = t.preview;
      return;
    }
    fetch(url, {
      method: "POST",
      mode: "no-cors",
      headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: JSON.stringify(payload)
    }).then(function () {
      window.location.href = form.getAttribute("data-thanks");
    }).catch(function () {
      btn.disabled = false;
      btn.textContent = t.send;
      msg.textContent = t.fail;
    });
  });

  questions.forEach(function (q) { q.hidden = true; });
  chapters.forEach(function (c) { c.hidden = true; });
  review.hidden = true;
  done.hidden = true;
  render();
})();
