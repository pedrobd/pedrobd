/* TRICARNEIRO — interactions (no dependencies) */
(function () {
  "use strict";

  var WHATSAPP = "351934235239";
  var EMAIL = "contact@tricarneiro.com";
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* ignore */ } }
  };
  var waLink = function (text) { return "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(text); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };

  var yearEl = $("#year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------------- Header, menu, scroll UI ---------------- */
  var header = $(".header");
  var stickyCta = $("#sticky-cta");
  var toTop = $("#to-top");
  var hero = $(".hero");
  var diag = $("#diagnostico");

  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle("is-scrolled", y > 10);
    var past = hero ? y > hero.offsetHeight * 0.8 : y > 600;
    var inDiag = false;
    if (diag) {
      var r = diag.getBoundingClientRect();
      inDiag = r.top < window.innerHeight * 0.7 && r.bottom > 0;
    }
    stickyCta.classList.toggle("is-on", past && !inDiag);
    toTop.classList.toggle("is-on", y > 1200);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  toTop.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" }); });

  var menuBtn = $(".menu-btn");
  function setMenu(open) {
    document.body.classList.toggle("menu-open", open);
    menuBtn.setAttribute("aria-expanded", String(open));
    menuBtn.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    document.body.style.overflow = open ? "hidden" : "";
  }
  menuBtn.addEventListener("click", function () { setMenu(!document.body.classList.contains("menu-open")); });
  $$("#drawer a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });

  /* Active nav link */
  var navLinks = $$(".nav a");
  var sections = navLinks.map(function (a) { return $(a.getAttribute("href")); }).filter(Boolean);
  if ("IntersectionObserver" in window) {
    var navObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          navLinks.forEach(function (a) { a.classList.toggle("is-active", a.getAttribute("href") === "#" + en.target.id); });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(function (s) { navObs.observe(s); });
  }

  /* Reveal on scroll */
  var reveals = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var revObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); revObs.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    reveals.forEach(function (el) { revObs.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* Count-up stats */
  var counters = $$("[data-count]");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var cObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target, end = +el.getAttribute("data-count"), t0 = null;
        cObs.unobserve(el);
        (function step(ts) {
          if (!t0) t0 = ts;
          var p = Math.min(1, (ts - t0) / 1400);
          el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
          if (p < 1) requestAnimationFrame(step);
        })(performance.now());
      });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { c.textContent = "0"; cObs.observe(c); });
  }

  /* Hero word rotator */
  var rot = $(".rotator");
  if (rot && !reduceMotion) {
    var words = rot.getAttribute("data-words").split("|");
    rot.setAttribute("aria-hidden", "true");
    var sr = document.createElement("span");
    sr.className = "sr-only"; sr.textContent = "Ironman";
    rot.parentNode.insertBefore(sr, rot);
    rot.innerHTML = words.map(function (w, i) { return '<span class="rotator__word' + (i === 0 ? " is-on" : "") + '">' + esc(w) + "</span>"; }).join("");
    var items = $$(".rotator__word", rot), idx = 0;
    setInterval(function () {
      var cur = items[idx];
      cur.classList.remove("is-on"); cur.classList.add("is-out");
      idx = (idx + 1) % items.length;
      var nxt = items[idx];
      nxt.classList.remove("is-out");
      void nxt.offsetWidth;
      nxt.classList.add("is-on");
      setTimeout(function () { cur.classList.remove("is-out"); }, 600);
    }, 2600);
  }

  /* ---------------- Journey (Percurso) ---------------- */
  var RACES = [
    { year: 2013, name: "Iberman", place: "Isla Cristina, Espanha", flag: "es", swim: 3.8, bike: 180, run: 42.2, time: "12h23m52s",
      note: "O primeiro Ironman. O início da ultra-distância." },
    { year: 2014, name: "Ultraman UK", place: "País de Gales", flag: "gb-wls", swim: 10, bike: 420.2, run: 84.4, time: "28h48m01s",
      note: "A representar Portugal num Ultraman." },
    { year: 2016, name: "Double Ultra Triathlon", place: "Panevėžys, Lituânia", flag: "lt", swim: 7.6, bike: 360, run: 84.4, time: "27h28m25s",
      badge: "Recorde nacional", note: "<b>1º português da história</b> a completar a distância, no campeonato do mundo." },
    { year: 2017, name: "Triple Ultra Triathlon", place: "Lensahn, Alemanha", flag: "de", swim: 11.4, bike: 540, run: 126.6, time: "51h47m36s",
      badge: "Recorde nacional", note: "<b>1º português da história</b> a completar um Triplo Ultra contínuo." },
    { year: 2018, name: "Double Enduroman", place: "New Forest, Reino Unido", flag: "gb", swim: 7.6, bike: 360, run: 84.4, time: "34h19m17s",
      note: "Mais um duplo Ironman, em condições britânicas." },
    { year: 2019, name: "DECA Ultra Triathlon", place: "León, México", flag: "mx", swim: 38, bike: 1800, run: 422, time: "256h47m28s",
      badge: "Recorde nacional", note: "<b>1º atleta ibérico da história</b> a completar um DECA contínuo — dez Ironman seguidos, sem paragem de cronómetro. Distinguido com a Cruz de São Jorge." }
  ];
  var IRONMAN_KM = 226;
  var fmtKm = function (n) { return n.toLocaleString("pt-PT", { maximumFractionDigits: 1 }); };

  var jList = $("#journey-list"), jPanel = $("#race-panel");
  if (jList && jPanel) {
    jList.innerHTML = RACES.map(function (r, i) {
      return '<li role="presentation"><button class="journey__btn" role="tab" id="race-tab-' + i + '" aria-controls="race-panel" aria-selected="false" tabindex="-1" data-i="' + i + '">' +
        '<span class="journey__year">' + r.year + '</span><span class="journey__name">' + esc(r.name) + '</span>' +
        '<img class="journey__flag" src="assets/img/flags/' + r.flag + '.svg" alt="" width="22" height="16"></button></li>';
    }).join("");
    var tabs = $$(".journey__btn", jList);

    var renderRace = function (i) {
      var r = RACES[i], total = r.swim + r.bike + r.run, mult = total / IRONMAN_KM;
      tabs.forEach(function (t, k) { t.setAttribute("aria-selected", String(k === i)); t.tabIndex = k === i ? 0 : -1; });
      jPanel.setAttribute("aria-labelledby", "race-tab-" + i);
      jPanel.setAttribute("data-year", r.year);
      var full = Math.floor(mult + 1e-9), part = mult - full, dots = "";
      for (var d = 0; d < full; d++) dots += '<i style="animation-delay:' + d * 40 + 'ms"></i>';
      if (part > 0.04) dots += '<i class="part" style="--p:' + Math.round(part * 100) + '%;animation-delay:' + full * 40 + 'ms"></i>';
      jPanel.innerHTML =
        '<div class="race__top"><span class="race__place"><img class="journey__flag" src="assets/img/flags/' + r.flag + '.svg" alt="" width="22" height="16">' + esc(r.place) + " · " + r.year + "</span>" +
        (r.badge ? '<span class="race__badge">★ ' + esc(r.badge) + "</span>" : "") + "</div>" +
        '<h3 class="race__title">' + esc(r.name) + "</h3>" +
        '<div class="race__grid">' +
          '<div class="race__metric"><small>Distância total</small><b>' + fmtKm(total) + " km</b></div>" +
          '<div class="race__metric"><small>Tempo final</small><b>' + r.time + "</b></div>" +
          '<div class="race__metric"><small>Equivale a</small><b>' + mult.toLocaleString("pt-PT", { maximumFractionDigits: 1 }) + "× Ironman</b></div>" +
        "</div>" +
        '<div class="race__bar" role="img" aria-label="Natação ' + fmtKm(r.swim) + " km, ciclismo " + fmtKm(r.bike) + " km, corrida " + fmtKm(r.run) + ' km">' +
          '<span style="flex-grow:' + r.swim + ';background:var(--swim)"></span><span style="flex-grow:' + r.bike + ';background:var(--bike)"></span><span style="flex-grow:' + r.run + ';background:var(--run)"></span></div>' +
        '<div class="race__legend"><span><i style="background:var(--swim)"></i>Natação <b>' + fmtKm(r.swim) + ' km</b></span><span><i style="background:var(--bike)"></i>Ciclismo <b>' + fmtKm(r.bike) + ' km</b></span><span><i style="background:var(--run)"></i>Corrida <b>' + fmtKm(r.run) + " km</b></span></div>" +
        '<div class="race__scale"><p>Cada barra é um Ironman completo (226 km). Esta prova: <b>' + mult.toLocaleString("pt-PT", { maximumFractionDigits: 1 }) + "</b>.</p>" +
        '<div class="race__dots" aria-hidden="true">' + dots + "</div></div>" +
        '<p class="race__note">' + r.note + "</p>";
    };
    tabs.forEach(function (t) { t.addEventListener("click", function () { renderRace(+t.getAttribute("data-i")); }); });
    jList.addEventListener("keydown", function (e) {
      var cur = tabs.indexOf(document.activeElement);
      if (cur < 0) return;
      var n = null;
      if (e.key === "ArrowDown" || e.key === "ArrowRight") n = (cur + 1) % tabs.length;
      if (e.key === "ArrowUp" || e.key === "ArrowLeft") n = (cur - 1 + tabs.length) % tabs.length;
      if (e.key === "Home") n = 0;
      if (e.key === "End") n = tabs.length - 1;
      if (n !== null) { e.preventDefault(); tabs[n].focus(); renderRace(n); }
    });
    renderRace(RACES.length - 1);
  }

  /* ---------------- Plans: billing toggle + WhatsApp links ---------------- */
  var billing = "monthly";
  var toggle = $(".toggle");
  var pill = $(".toggle__pill");
  function placePill() {
    var on = $('.toggle button[aria-pressed="true"]');
    if (!on || !pill) return;
    pill.style.width = on.offsetWidth + "px";
    pill.style.transform = "translateX(" + (on.offsetLeft - 4) + "px)";
  }
  function updatePlans() {
    $$(".plan__amount[data-monthly]").forEach(function (el) {
      el.textContent = (billing === "annual" ? el.getAttribute("data-annual") : el.getAttribute("data-monthly")) + "€";
    });
    $$(".plan__sub[data-annual-note]").forEach(function (el) {
      var plan = el.closest(".plan"), amt = $(".plan__amount", plan);
      el.innerHTML = billing === "annual" ? "<s>" + amt.getAttribute("data-monthly") + "€</s>" + esc(el.getAttribute("data-annual-note")) : "&nbsp;";
    });
    $$("[data-wa-plan]").forEach(function (a) {
      var name = a.getAttribute("data-wa-plan");
      var extra = billing === "annual" && name !== "Foundation" ? " (modalidade anual)" : "";
      a.href = waLink("Olá Miguel! Tenho interesse no plano " + name + extra + ". Podemos falar?");
      a.target = "_blank"; a.rel = "noopener";
    });
  }
  if (toggle) {
    $$("button", toggle).forEach(function (b) {
      b.addEventListener("click", function () {
        billing = b.getAttribute("data-billing");
        $$("button", toggle).forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
        placePill(); updatePlans();
      });
    });
    window.addEventListener("resize", placePill);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(placePill);
    placePill();
  }
  updatePlans();

  /* ---------------- Diagnostic quiz ---------------- */
  var Q = [
    { eyebrow: "Nível atual", key: "level", question: "Qual é o teu nível atual em triatlo?",
      options: [{ text: "Estou a começar agora, ou já não treino há algum tempo", val: "beginner" }, { text: "Treino e compito com regularidade", val: "experienced" }] },
    { eyebrow: "Frequência", key: "freq", question: "Quantas vezes por semana treinas atualmente?",
      options: [{ text: "0 a 2 vezes por semana", val: "low" }, { text: "3 ou mais vezes por semana", val: "high" }] },
    { eyebrow: "Treino atual", key: "current", byLevel: {
      beginner: { question: "Como estás a dar os teus primeiros passos?", options: [{ text: "Sozinho, sem plano nenhum" }, { text: "Sigo tutoriais ou planos genéricos que encontro online" }] },
      experienced: { question: "Como estás a treinar neste momento?", options: [{ text: "Sozinho, sem plano estruturado" }, { text: "Sigo um plano genérico que encontrei online" }] } } },
    { eyebrow: "Maior obstáculo", key: "obstacle", byLevel: {
      beginner: { question: "O que mais pesa nos teus primeiros passos?", options: [
        { text: "Não sei se estou a começar da forma certa, e tenho medo de me lesionar", frag: "não sabes se estás a começar da forma certa e tens medo de te lesionares" },
        { text: "Sinto que não sei bem por onde começar", frag: "não sabes bem por onde começar" }] },
      experienced: { question: "O que mais pesa no teu treino atual?", options: [
        { text: "Não sei se estou a fazer a coisa certa, e tenho medo de me lesionar", frag: "não sabes se estás a fazer a coisa certa e tens medo de te lesionares" },
        { text: "Sinto que não evoluo há meses", frag: "sentes que não evoluis há meses" }] } } },
    { eyebrow: "Prova alvo", key: "race", question: "Qual é a distância ou prova que tens como grande objetivo?",
      options: [
        { text: "Sprint ou Super-Sprint", frag: "uma Sprint ou Super-Sprint", val: "short" },
        { text: "Distância Olímpica", frag: "uma Distância Olímpica", val: "short" },
        { text: "Meio Ironman (70.3)", frag: "um Meio Ironman (70.3)", val: "long" },
        { text: "Ironman completo ou ultra-distância", frag: "um Ironman completo ou ultra-distância", val: "long" }] },
    { eyebrow: "Objetivo", key: "goal", question: "Qual é o resultado que procuras a partir de agora?",
      options: [{ text: "Terminar a minha primeira prova, ou baixar o meu tempo", val: "finish" }, { text: "Fazer uma prova mais longa do que alguma vez fiz", val: "further" }] },
    { eyebrow: "Autoavaliação", key: "self", byLevel: {
      beginner: { question: "Sendo honesto contigo: sozinho, vais manter a consistência até ao objetivo?", options: [{ text: "Não tenho a certeza" }, { text: "Provavelmente não sozinho — mas com apoio sei que consigo" }] },
      experienced: { question: "Sendo honesto contigo: sozinho, chegas lá no tempo que querias?", options: [{ text: "Não tenho a certeza" }, { text: "Provavelmente não sozinho — mas com apoio sei que consigo" }] } } },
    { eyebrow: "Ponto de viragem", key: "future", question: "Daqui a um ano, o que preferes sentir?",
      options: [{ text: "Orgulho por finalmente ter dado o passo" }, { text: "Continuar a pensar “e se eu tivesse começado mais cedo”" }] }
  ];
  var PLANS = {
    multisport: { name: "Elite Multisport", price: "90€/mês", why: "Acompanhamento completo nas três modalidades, ajustado todas as semanas — o caminho mais seguro até à meta." },
    foundation: { name: "Foundation", price: "50€ · pagamento único", why: "Já tens rotina de treino: um plano estruturado até à tua prova dá-te direção sem perderes autonomia." }
  };

  var quizBody = $("#quiz-body"), quizStep = $("#quiz-step"), quizBar = $("#quiz-progress");
  if (quizBody) {
    var answers = {}, history = [], qi = 0;
    var TOTAL = Q.length;

    var resolveQ = function (q) {
      if (q.byLevel) {
        var v = q.byLevel[answers.level ? answers.level.val : "beginner"];
        return { eyebrow: q.eyebrow, key: q.key, question: v.question, options: v.options };
      }
      return q;
    };
    var setProgress = function (step, label) {
      quizStep.textContent = label || ("Pergunta " + (step + 1) + " de " + TOTAL);
      quizBar.style.width = Math.round((step / TOTAL) * 100) + "%";
    };
    var recommend = function () {
      var lvl = answers.level && answers.level.val, race = answers.race && answers.race.val, goal = answers.goal && answers.goal.val, freq = answers.freq && answers.freq.val;
      if (lvl === "experienced" && freq === "high" && race === "short" && goal === "finish") return "foundation";
      return "multisport";
    };
    var markRecommended = function (key) {
      $$(".plan").forEach(function (p) { p.classList.toggle("is-recommended", p.getAttribute("data-plan") === key); });
    };

    var renderQ = function () {
      var q = resolveQ(Q[qi]);
      setProgress(qi);
      var picked = answers[q.key];
      quizBody.innerHTML =
        '<div class="quiz__pane">' +
        '<p class="quiz__eyebrow">' + esc(q.eyebrow) + "</p>" +
        '<h3 class="quiz__q" tabindex="-1">' + esc(q.question) + "</h3>" +
        '<div class="quiz__opts">' + q.options.map(function (o, i) {
          return '<button type="button" class="quiz__opt' + (picked && picked.text === o.text ? " is-picked" : "") + '" data-i="' + i + '"><span class="quiz__key">' + String.fromCharCode(65 + i) + "</span><span>" + esc(o.text) + '</span><svg aria-hidden="true"><use href="#i-arrow"/></svg></button>';
        }).join("") + "</div>" +
        '<div class="quiz__nav"><button type="button" class="quiz__back"' + (qi === 0 ? " hidden" : "") + '><svg width="16" height="16" aria-hidden="true"><use href="#i-left"/></svg> Voltar</button><span class="quiz__hint">Atalho: tecla ' + q.options.map(function (_, i) { return String.fromCharCode(65 + i); }).join(" / ") + "</span></div></div>";
      $$(".quiz__opt", quizBody).forEach(function (b) {
        b.addEventListener("click", function () { choose(q, q.options[+b.getAttribute("data-i")], b); });
      });
      var back = $(".quiz__back", quizBody);
      if (back) back.addEventListener("click", goBack);
    };
    var choose = function (q, opt, btn) {
      answers[q.key] = { text: opt.text, frag: opt.frag, val: opt.val, question: q.question };
      $$(".quiz__opt", quizBody).forEach(function (b) { b.classList.remove("is-picked"); });
      btn.classList.add("is-picked");
      history.push(qi);
      setTimeout(function () {
        qi++;
        if (qi === 3) renderBeat(); else if (qi >= TOTAL) renderResult(); else renderQ();
      }, reduceMotion ? 0 : 220);
    };
    var goBack = function () {
      if (!history.length) return;
      qi = history.pop();
      renderQ();
    };
    var renderBeat = function () {
      setProgress(qi, "A meio caminho");
      quizBody.innerHTML = '<div class="quiz__pane quiz__beat"><p>A maior parte dos atletas não falha por falta de esforço. <em>Falha por falta de direção.</em></p>' +
        '<button type="button" class="btn">Continuar <svg aria-hidden="true"><use href="#i-arrow"/></svg></button></div>';
      var b = $(".btn", quizBody);
      b.addEventListener("click", function () { renderQ(); focusQ(); });
      b.focus({ preventScroll: true });
    };
    var summaryText = function () {
      return Q.map(function (q) { var a = answers[q.key]; return a ? "• " + a.question + " → " + a.text : ""; }).filter(Boolean).join("\n");
    };
    var renderResult = function () {
      var key = recommend(), plan = PLANS[key];
      markRecommended(key);
      store.set("tc-quiz", { answers: answers, plan: key });
      setProgress(TOTAL, "Resultado");
      quizBar.style.width = "100%";
      var race = answers.race ? answers.race.frag : "a tua prova", obs = answers.obstacle ? answers.obstacle.frag : "";
      var saved = store.get("tc-contact") || {};
      quizBody.innerHTML =
        '<div class="quiz__pane">' +
        '<div class="quiz__result"><small>A tua recomendação</small><strong>' + esc(plan.name) + ' <span class="accent">· ' + esc(plan.price) + "</span></strong>" +
        "<p>O teu objetivo é " + esc(race) + (obs ? " e " + esc(obs) : "") + ". " + esc(plan.why) + ' <a href="#planos" data-goto-plans>Ver planos</a></p></div>' +
        '<form class="form" novalidate id="lead-form">' +
          field("nome", "Nome", "text", "name", saved.nome) +
          field("tel", "Telemóvel", "tel", "tel", saved.tel) +
          field("email", "Email", "email", "email", saved.email, true) +
          '<div class="field field--full"><label for="f-msg">Mensagem <span style="font-weight:400">(opcional)</span></label><textarea id="f-msg" name="msg" placeholder="Conta-me um pouco sobre ti, a prova e a data."></textarea></div>' +
          '<label class="consent"><input type="checkbox" name="consent" required> <span>Aceito ser contactado sobre o meu plano de treino, de acordo com a <a href="https://tricarneiro.com/politica-de-privacidade" target="_blank" rel="noopener">política de privacidade</a>.</span></label>' +
          '<div class="form__actions"><button type="submit" class="btn" data-via="wa"><svg aria-hidden="true"><use href="#i-wa"/></svg> Enviar por WhatsApp</button><button type="submit" class="btn btn--ghost" data-via="mail"><svg aria-hidden="true"><use href="#i-mail"/></svg> Enviar por email</button></div>' +
          '<p class="form__note">As tuas respostas ao diagnóstico seguem na mensagem para o Miguel preparar a primeira conversa.</p>' +
        "</form>" +
        '<div class="quiz__nav" style="padding-top:18px"><button type="button" class="quiz__back"><svg width="16" height="16" aria-hidden="true"><use href="#i-left"/></svg> Rever respostas</button></div></div>';
      $(".quiz__back", quizBody).addEventListener("click", goBack);
      var form = $("#lead-form");
      var via = "wa";
      $$("[data-via]", form).forEach(function (b) { b.addEventListener("click", function () { via = b.getAttribute("data-via"); }); });
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        if (!validate(form)) return;
        var d = { nome: form.nome.value.trim(), tel: form.tel.value.trim(), email: form.email.value.trim(), msg: form.msg.value.trim() };
        store.set("tc-contact", { nome: d.nome, tel: d.tel, email: d.email });
        var body = "Olá Miguel! Fiz o diagnóstico no site.\n\n" +
          "Nome: " + d.nome + "\nTelemóvel: " + d.tel + (d.email ? "\nEmail: " + d.email : "") +
          "\nPlano recomendado: " + plan.name + "\n\n" + summaryText() + (d.msg ? "\n\nMensagem: " + d.msg : "");
        if (via === "mail") {
          window.location.href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Diagnóstico — " + d.nome) + "&body=" + encodeURIComponent(body);
        } else {
          window.open(waLink(body), "_blank", "noopener");
        }
        renderDone(d.nome, via);
      });
    };
    function field(name, label, type, auto, val, optional) {
      return '<div class="field"><label for="f-' + name + '">' + label + (optional ? ' <span style="font-weight:400">(opcional)</span>' : "") + '</label><input id="f-' + name + '" name="' + name + '" type="' + type + '" autocomplete="' + auto + '"' + (optional ? "" : " required") + ' value="' + esc(val || "") + '"><span class="field__err" aria-live="polite"></span></div>';
    }
    function validate(form) {
      var ok = true;
      var setErr = function (input, msg) {
        var f = input.closest(".field");
        f.classList.toggle("has-error", !!msg);
        $(".field__err", f).textContent = msg || "";
        input.setAttribute("aria-invalid", msg ? "true" : "false");
        if (msg && ok) { input.focus(); ok = false; }
      };
      var n = form.nome, t = form.tel, m = form.email;
      setErr(n, n.value.trim().length < 2 ? "Indica o teu nome." : "");
      var digits = t.value.replace(/[^\d+]/g, "");
      setErr(t, !/^(\+?\d{9,15})$/.test(digits) ? "Indica um número válido (ex.: 912 345 678)." : "");
      setErr(m, m.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m.value.trim()) ? "Este email não parece válido." : "");
      var c = form.consent, cl = c.closest(".consent");
      cl.classList.toggle("has-error", !c.checked);
      if (!c.checked && ok) { c.focus(); ok = false; }
      return ok;
    }
    var renderDone = function (nome, via) {
      quizBody.innerHTML = '<div class="quiz__pane done"><div class="done__icon"><svg aria-hidden="true"><use href="#i-check"/></svg></div>' +
        "<h3>Obrigado, " + esc(nome.split(" ")[0]) + "!</h3>" +
        "<p>" + (via === "mail" ? "A tua app de email abriu com a mensagem pronta — só falta carregar em enviar." : "O WhatsApp abriu com a mensagem pronta — só falta carregar em enviar.") + " O Miguel responde pessoalmente.</p>" +
        '<button type="button" class="btn btn--ghost btn--sm">Refazer diagnóstico</button></div>';
      var qr = $("#quiz").getBoundingClientRect();
      if (qr.top < 0 || qr.top > window.innerHeight) $("#quiz").scrollIntoView({ block: "start", behavior: reduceMotion ? "auto" : "smooth" });
      $(".btn", quizBody).addEventListener("click", function () { answers = {}; history = []; qi = 0; markRecommended(null); renderQ(); focusQ(); });
    };
    var focusQ = function () { var h = $(".quiz__q", quizBody); if (h) h.focus({ preventScroll: true }); };

    quizBody.addEventListener("click", function (e) {
      var a = e.target.closest("[data-goto-plans]");
      if (a) { e.preventDefault(); $("#planos").scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" }); }
    });
    // Keyboard shortcuts A/B/C/D while the quiz is on screen
    document.addEventListener("keydown", function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var tag = (e.target.tagName || "").toLowerCase();
      if (tag === "input" || tag === "textarea" || tag === "select") return;
      var r = quizBody.getBoundingClientRect();
      if (r.top > window.innerHeight || r.bottom < 0) return;
      var k = e.key.toUpperCase();
      if (k.length === 1 && k >= "A" && k <= "D") {
        var opt = $$(".quiz__opt", quizBody)[k.charCodeAt(0) - 65];
        if (opt) { e.preventDefault(); opt.click(); }
      }
    });

    var prev = store.get("tc-quiz");
    if (prev && prev.plan) markRecommended(prev.plan);
    renderQ();
  }

  /* ---------------- Race calculator ---------------- */
  var DIST = {
    ss: { name: "Super Sprint", swim: 0.4, bike: 10, run: 2.5 },
    sprint: { name: "Sprint", swim: 0.75, bike: 20, run: 5 },
    olympic: { name: "Olímpico", swim: 1.5, bike: 40, run: 10 },
    half: { name: "70.3", swim: 1.9, bike: 90, run: 21.1, cutoff: 8.5 * 3600 },
    full: { name: "Ironman", swim: 3.8, bike: 180, run: 42.2, cutoff: 17 * 3600 }
  };
  var rSwim = $("#r-swim"), rBike = $("#r-bike"), rRun = $("#r-run"), t1 = $("#t1"), t2 = $("#t2");
  if (rSwim) {
    var dist = "full";
    var hms = function (s) {
      s = Math.round(s);
      var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = s % 60;
      return h + ":" + String(m).padStart(2, "0") + ":" + String(x).padStart(2, "0");
    };
    var hm = function (s) {
      var m = Math.floor(s / 60), h = Math.floor(m / 60); m = m % 60;
      return h + "h" + (m ? String(m).padStart(2, "0") : "");
    };
    var ms = function (s) { return Math.floor(s / 60) + ":" + String(Math.round(s % 60)).padStart(2, "0"); };
    var parseMs = function (v) {
      var m = String(v).trim().match(/^(\d{1,2})(?::([0-5]?\d))?$/);
      return m ? (+m[1]) * 60 + (+(m[2] || 0)) : null;
    };
    var fill = function (inp) {
      var p = (inp.value - inp.min) / (inp.max - inp.min) * 100;
      inp.style.setProperty("--fill", p + "%");
    };
    var calc = function () {
      var D = DIST[dist];
      var sp = +rSwim.value, bk = +rBike.value, rn = +rRun.value;
      var a = parseMs(t1.value), b = parseMs(t2.value);
      t1.setAttribute("aria-invalid", a === null ? "true" : "false");
      t2.setAttribute("aria-invalid", b === null ? "true" : "false");
      a = a || 0; b = b || 0;
      var swim = D.swim * 10 * sp, bike = D.bike / bk * 3600, run = D.run * rn, tr = a + b;
      var total = swim + bike + run + tr;
      $("#o-swim").textContent = ms(sp);
      $("#o-bike").textContent = bk.toLocaleString("pt-PT", { minimumFractionDigits: 1 }) + " km/h";
      $("#o-run").textContent = ms(rn);
      [rSwim, rBike, rRun].forEach(fill);
      $("#c-total").textContent = hms(total);
      $("#c-dist").textContent = D.name + " · " + fmtKm(D.swim + D.bike + D.run) + " km";
      $("#cs-swim").textContent = hms(swim); $("#cs-bike").textContent = hms(bike); $("#cs-run").textContent = hms(run); $("#cs-t").textContent = hms(tr);
      $("#cs-swim-d").textContent = fmtKm(D.swim) + " km"; $("#cs-bike-d").textContent = fmtKm(D.bike) + " km"; $("#cs-run-d").textContent = fmtKm(D.run) + " km";
      $("#cb-swim").style.flexGrow = swim; $("#cb-bike").style.flexGrow = bike; $("#cb-run").style.flexGrow = run; $("#cb-t").style.flexGrow = tr;
      var cut = $("#c-cut");
      if (D.cutoff) {
        var ok = total <= D.cutoff;
        cut.hidden = false;
        cut.className = "cutoff " + (ok ? "is-ok" : "is-warn");
        cut.innerHTML = '<svg aria-hidden="true"><use href="#i-' + (ok ? "check" : "alert") + '"/></svg><span>' +
          (ok ? "Dentro do tempo limite habitual de " + hm(D.cutoff) + " — margem de " + hm(D.cutoff - total) + "."
              : "Acima do tempo limite habitual de " + hm(D.cutoff) + ". Um plano estruturado faz aqui toda a diferença.") + "</span>";
      } else { cut.hidden = true; }
      store.set("tc-calc", { d: dist, s: sp, b: bk, r: rn, t1: t1.value, t2: t2.value });
    };
    var setDist = function (d) {
      dist = d;
      $$("#calc-dist button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-d") === d)); });
      calc();
    };
    var saved = store.get("tc-calc");
    if (saved) {
      if (DIST[saved.d]) dist = saved.d;
      if (saved.s) rSwim.value = saved.s;
      if (saved.b) rBike.value = saved.b;
      if (saved.r) rRun.value = saved.r;
      if (saved.t1) t1.value = saved.t1;
      if (saved.t2) t2.value = saved.t2;
    }
    $$("#calc-dist button").forEach(function (b) { b.addEventListener("click", function () { setDist(b.getAttribute("data-d")); }); });
    [rSwim, rBike, rRun, t1, t2].forEach(function (i) { i.addEventListener("input", calc); });
    setDist(dist);
  }

  /* ---------------- Testimonials ---------------- */
  var tst = $("#tst");
  if (tst) {
    var cards = $$(".card", tst);
    cards.forEach(function (card) {
      var txt = $(".card__text", card);
      if (txt.scrollHeight > 170) {
        txt.classList.add("is-clamped");
        var b = document.createElement("button");
        b.type = "button"; b.className = "card__more"; b.textContent = "Ler testemunho completo";
        b.setAttribute("aria-expanded", "false");
        b.addEventListener("click", function () {
          var open = txt.classList.toggle("is-clamped") === false;
          b.textContent = open ? "Mostrar menos" : "Ler testemunho completo";
          b.setAttribute("aria-expanded", String(open));
        });
        txt.after(b);
      }
    });
    var dotsWrap = $("#tst-dots"), prevB = $("#tst-prev"), nextB = $("#tst-next");
    dotsWrap.innerHTML = cards.map(function (_, i) { return '<button type="button" aria-label="Testemunho ' + (i + 1) + '"></button>'; }).join("");
    var dots = $$("button", dotsWrap);
    var stepW = function () { return cards[0].getBoundingClientRect().width + 20; };
    var current = function () { return Math.round(tst.scrollLeft / stepW()); };
    var sync = function () {
      var c = current();
      dots.forEach(function (d, i) { d.setAttribute("aria-current", String(i === c)); });
      prevB.disabled = tst.scrollLeft < 8;
      nextB.disabled = tst.scrollLeft + tst.clientWidth >= tst.scrollWidth - 8;
    };
    var go = function (i) { tst.scrollTo({ left: i * stepW(), behavior: reduceMotion ? "auto" : "smooth" }); };
    prevB.addEventListener("click", function () { go(Math.max(0, current() - 1)); });
    nextB.addEventListener("click", function () { go(Math.min(cards.length - 1, current() + 1)); });
    dots.forEach(function (d, i) { d.addEventListener("click", function () { go(i); }); });
    tst.addEventListener("scroll", function () { requestAnimationFrame(sync); }, { passive: true });
    tst.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); nextB.click(); }
      if (e.key === "ArrowLeft") { e.preventDefault(); prevB.click(); }
    });
    window.addEventListener("resize", sync);
    sync();
  }

  /* ---------------- Media filters + video modal ---------------- */
  var mFilters = $$("#media-filters button"), mItems = $$("#media-grid .m-item");
  mFilters.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filter");
      mFilters.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      mItems.forEach(function (it) { it.hidden = !(f === "all" || it.getAttribute("data-cat") === f); });
    });
  });

  var modal = $("#modal"), frame = $("#modal-frame"), mTitle = $("#modal-title"), lastFocus = null;
  function openModal(id, title) {
    lastFocus = document.activeElement;
    frame.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0" title="' + esc(title) + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
    mTitle.textContent = title;
    modal.hidden = false;
    requestAnimationFrame(function () { modal.classList.add("is-open"); });
    document.body.style.overflow = "hidden";
    $("#modal-close").focus();
  }
  function closeModal() {
    modal.classList.remove("is-open");
    document.body.style.overflow = "";
    setTimeout(function () { modal.hidden = true; frame.innerHTML = ""; }, 300);
    if (lastFocus) lastFocus.focus();
  }
  $$("[data-yt]").forEach(function (b) { b.addEventListener("click", function () { openModal(b.getAttribute("data-yt"), b.getAttribute("data-title")); }); });
  $("#modal-close").addEventListener("click", closeModal);
  modal.addEventListener("click", function (e) { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", function (e) {
    if (modal.hidden) return;
    if (e.key === "Escape") closeModal();
    if (e.key === "Tab") { e.preventDefault(); $("#modal-close").focus(); }
  });

  /* FAQ: keep only one open at a time */
  var faqs = $$(".faq details");
  faqs.forEach(function (d) {
    d.addEventListener("toggle", function () { if (d.open) faqs.forEach(function (o) { if (o !== d) o.open = false; }); });
  });
})();
