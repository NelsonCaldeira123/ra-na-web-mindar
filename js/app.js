/* Realidade aumentada na Web com MindAR: comportamento das páginas. Código com licença MIT. */
(function () {
  'use strict';

  var PREFIXO = 'rea-webxr:';
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }

  /* ---------- memória local (pode falhar: nunca é obrigatória) ---------- */
  function ler(chave) {
    try { return JSON.parse(window.localStorage.getItem(PREFIXO + chave)) || {}; } catch (e) { return {}; }
  }
  function gravar(chave, valor) {
    try { window.localStorage.setItem(PREFIXO + chave, JSON.stringify(valor)); } catch (e) { /* sem memória: segue */ }
  }
  function scorm() {
    try { if (window.parent && window.parent !== window && window.parent.REA_SCORM) return window.parent.REA_SCORM; } catch (e) { /* outra origem */ }
    return null;
  }

  var aula = document.body.getAttribute('data-aula');

  /* ---------- página inicial: andamento de cada aula ---------- */
  $$('.modulo[data-aula]').forEach(function (m) {
    var e = ler(m.getAttribute('data-aula'));
    var feitos = e.feitos ? Object.keys(e.feitos).length : 0;
    var total = parseInt(m.getAttribute('data-total'), 10) || 0;
    var alvo = $('.andamento', m);
    if (!alvo) return;
    var partes = [];
    if (feitos) partes.push(feitos + ' de ' + total + ' passos feitos');
    if (e.quiz) partes.push('autoavaliação: ' + e.quiz.certas + ' em ' + e.quiz.total);
    alvo.textContent = partes.length ? partes.join(' · ') : 'Por começar';
  });

  /* ---------- ampliar capturas ---------- */
  var lupa = $('dialog.lupa');
  $$('button.ampliar').forEach(function (b) {
    b.addEventListener('click', function () {
      var img = $('img', b);
      if (!lupa || !lupa.showModal) { window.open(img.currentSrc || img.src, '_blank'); return; }
      var caixa = $('.lupa-img', lupa);
      caixa.innerHTML = '';
      var grande = document.createElement('img');
      grande.src = img.currentSrc || img.src;
      grande.alt = img.alt;
      caixa.appendChild(grande);
      $('p', lupa).textContent = img.alt;
      lupa.showModal();
    });
  });
  if (lupa) {
    lupa.addEventListener('click', function (ev) { if (ev.target === lupa) lupa.close(); });
  }

  /* ---------- questionário ---------- */
  $$('form.quiz').forEach(function (f) {
    var saida = $('.resultado', f);
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var perguntas = $$('fieldset', f), certas = 0, respondidas = 0;
      perguntas.forEach(function (p) {
        var escolha = $('input:checked', p), ret = $('.retorno', p);
        if (!escolha) { ret.hidden = true; return; }
        respondidas++;
        var ok = escolha.value === p.getAttribute('data-certa');
        if (ok) certas++;
        ret.hidden = false;
        ret.className = 'retorno ' + (ok ? 'certa' : 'errada');
        $('.veredicto', ret).textContent = ok ? 'Certo. ' : 'Ainda não. ';
      });
      if (respondidas < perguntas.length) {
        saida.textContent = 'Faltam ' + (perguntas.length - respondidas) + ' respostas. Responda a todas para ver o resultado.';
        return;
      }
      saida.textContent = 'Resultado: ' + certas + ' de ' + perguntas.length + ' respostas certas.';
      var chave = f.getAttribute('data-aula');
      var e = ler(chave);
      e.quiz = { certas: certas, total: perguntas.length };
      gravar(chave, e);
      var s = scorm();
      if (s) s.registar(chave, Math.round(100 * certas / perguntas.length));
    });
    f.addEventListener('reset', function () {
      $$('.retorno', f).forEach(function (r) { r.hidden = true; });
      saida.textContent = '';
    });
  });

  /* ---------- copiar o código ---------- */
  $$('figure.codigo').forEach(function (f) {
    var botao = $('.copiar', f), codigo = $('pre code', f);
    if (!botao || !codigo || !navigator.clipboard) { if (botao) botao.hidden = true; return; }
    botao.addEventListener('click', function () {
      navigator.clipboard.writeText(codigo.textContent).then(function () {
        botao.textContent = 'Copiado';
        setTimeout(function () { botao.textContent = 'Copiar'; }, 1800);
      });
    });
  });

  if (!aula) return;

  /* ---------- página de aula: passos, andamento, modo passo a passo ---------- */
  var estado = ler(aula);
  if (!estado.feitos) estado.feitos = {};
  var passos = $$('.passo[id]');
  var caixas = $$('.feito input');
  var cheio = $('.progresso .cheio'), texto = $('.progresso .texto');
  var ligacoes = {};
  $$('.indice a[href^="#"]').forEach(function (a) { ligacoes[a.getAttribute('href').slice(1)] = a; });

  function pintar() {
    var n = 0;
    caixas.forEach(function (c) {
      var id = c.getAttribute('data-passo'), feito = !!estado.feitos[id];
      c.checked = feito;
      if (feito) n++;
      var art = document.getElementById(id);
      if (art) art.classList.toggle('esta-feito', feito);
      if (ligacoes[id]) ligacoes[id].parentNode.classList.toggle('feito', feito);
    });
    if (cheio) cheio.style.width = (caixas.length ? 100 * n / caixas.length : 0) + '%';
    if (texto) texto.textContent = n + ' de ' + caixas.length + ' passos';
  }
  caixas.forEach(function (c) {
    c.addEventListener('change', function () {
      var id = c.getAttribute('data-passo');
      if (c.checked) estado.feitos[id] = 1; else delete estado.feitos[id];
      gravar(aula, estado);
      pintar();
    });
  });
  pintar();

  /* índice: secção visível e abertura em ecrãs pequenos */
  if ('IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) {
        if (!en.isIntersecting) return;
        Object.keys(ligacoes).forEach(function (id) {
          ligacoes[id].setAttribute('aria-current', id === en.target.id ? 'true' : 'false');
        });
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    passos.forEach(function (p) { obs.observe(p); });
  }
  var indice = $('.indice'), abrir = $('.abrir-indice');
  if (abrir) {
    abrir.addEventListener('click', function () {
      var aberto = indice.classList.toggle('aberto');
      abrir.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  }

  /* modo passo a passo: um passo de cada vez */
  var botaoModo = $('#modoPasso'), atual = 0;
  function mostrar(i, mover) {
    atual = Math.max(0, Math.min(passos.length - 1, i));
    passos.forEach(function (p, k) { p.classList.toggle('atual', k === atual); });
    $$('.parte').forEach(function (pt) { pt.classList.toggle('atual-parte', pt.contains(passos[atual])); });
    $$('.parte-topo').forEach(function (t) {
      var pt = t.parentNode;
      t.classList.toggle('mostrar', $('.passo[id]', pt) === passos[atual]);
    });
    $$('.navegar [data-ir]', passos[atual]).forEach(function (b) {
      var d = parseInt(b.getAttribute('data-ir'), 10);
      b.disabled = (d < 0 && atual === 0) || (d > 0 && atual === passos.length - 1);
    });
    estado.onde = passos[atual].id;
    gravar(aula, estado);
    if (mover) {
      var alvo = document.body.classList.contains('modo-passo') ? $('main') : passos[atual];
      alvo.scrollIntoView({ block: 'start' });
      var h = $('h3', passos[atual]);
      if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    }
  }
  function maisVisivel() {
    var melhor = 0, dist = Infinity;
    passos.forEach(function (p, k) {
      var d = Math.abs(p.getBoundingClientRect().top - 80);
      if (d < dist) { dist = d; melhor = k; }
    });
    return melhor;
  }
  function modo(ligado) {
    var i = ligado ? maisVisivel() : atual;
    document.body.classList.toggle('modo-passo', ligado);
    botaoModo.setAttribute('aria-pressed', ligado ? 'true' : 'false');
    estado.modo = ligado ? 1 : 0;
    mostrar(i, true);
  }
  if (botaoModo) {
    botaoModo.addEventListener('click', function () { modo(!document.body.classList.contains('modo-passo')); });
    $$('.navegar [data-ir]').forEach(function (b) {
      b.addEventListener('click', function () { mostrar(atual + parseInt(b.getAttribute('data-ir'), 10), true); });
    });
    document.addEventListener('keydown', function (ev) {
      if (!document.body.classList.contains('modo-passo') || ev.altKey || ev.ctrlKey || ev.metaKey) return;
      var t = ev.target.tagName;
      if (t === 'INPUT' || t === 'TEXTAREA' || t === 'SELECT' || (lupa && lupa.open)) return;
      if (ev.key === 'ArrowRight') { mostrar(atual + 1, true); ev.preventDefault(); }
      if (ev.key === 'ArrowLeft') { mostrar(atual - 1, true); ev.preventDefault(); }
    });
    window.addEventListener('hashchange', function () {
      var id = location.hash.slice(1);
      for (var k = 0; k < passos.length; k++) if (passos[k].id === id) { mostrar(k, false); break; }
    });
    $$('.indice a[href^="#"]').forEach(function (a) {
      a.addEventListener('click', function () {
        var id = a.getAttribute('href').slice(1);
        for (var k = 0; k < passos.length; k++) if (passos[k].id === id) { mostrar(k, false); break; }
        if (indice) indice.classList.remove('aberto');
      });
    });
    var inicial = 0, id0 = location.hash.slice(1) || estado.onde;
    for (var k = 0; k < passos.length; k++) if (passos[k].id === id0) inicial = k;
    if (estado.modo) { document.body.classList.add('modo-passo'); botaoModo.setAttribute('aria-pressed', 'true'); }
    mostrar(inicial, false);
    var continuar = $('#continuar');
    if (continuar && estado.onde && !location.hash && inicial > 0) {
      continuar.hidden = false;
      $('a', continuar).setAttribute('href', '#' + estado.onde);
      $('a', continuar).textContent = 'Continuar em “' + ($('h3', passos[inicial]) || {}).textContent + '”';
    }
  }
})();
