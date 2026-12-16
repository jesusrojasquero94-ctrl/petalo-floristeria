/* Pétalo · tienda: carrito en la barra de arriba, panel lateral con fecha de entrega y tarjeta, y pago en Qiu OS.
   El catálogo (precios, fotos, horarios, WhatsApp) lo publica Qiu Store en Supabase (tienda_catalogo_de('petalo'),
   ver supabase/tiendas.sql en el repo qiu-agency); si no responde, se usa data/tienda.json. «Pagar» abre el pago de
   Qiu OS (/tienda/pagar?t=petalo&c=SKU*1), que vuelve a calcular precios y fechas, crea el pedido PT-0000 y cobra.
   Los precios de esta página son informativos. La clave publicable de Supabase es pública por diseño.
   Uso en el HTML: botones con data-add="pasion", precios con data-price="pasion", y data-open-cart para abrir el panel. */
(function () {
  'use strict';
  var CFG = Object.assign({
    tienda: 'petalo',
    supabaseUrl: 'https://yzrhuwxfjfxzvybajyoc.supabase.co',
    supabaseKey: 'sb_publishable_mU7mmS_DopRoNy4Io9sEMA_49jZzVi2',
    pagar: 'https://qiuos.page.gd/tienda/pagar',
    respaldo: (document.querySelector('script[src*="assets/tienda.js"]') || {}).src
      ? new URL('../data/tienda.json', document.querySelector('script[src*="assets/tienda.js"]').src).href : '/data/tienda.json',
  }, window.PETALO_TIENDA || {});
  var KEY = 'petalo-carrito-v1';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  var products = [], settings = {}, ready = false, queue = [];
  var cart = load();
  var extra = loadExtra(); // fecha y tarjeta elegidas en el panel

  // ---------- utilidades ----------
  function load() { try { var c = JSON.parse(localStorage.getItem(KEY) || '{}'); return c && typeof c === 'object' ? c : {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(cart)); } catch (e) { /* modo privado */ } }
  function loadExtra() { try { return JSON.parse(sessionStorage.getItem(KEY + ':x') || '{}') || {}; } catch (e) { return {}; } }
  function saveExtra() { try { sessionStorage.setItem(KEY + ':x', JSON.stringify(extra)); } catch (e) { /* modo privado */ } }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function safeUrl(u) { return typeof u === 'string' && /^https:\/\/[^\s"<>]+$/.test(u) ? u : ''; }
  function money(v) { v = Number(v) || 0; return '$' + (v % 1 ? v.toFixed(2).replace('.', ',') : v.toFixed(0)); }
  function moneyLong(v) { return 'US$ ' + (Number(v) || 0).toLocaleString('es-VE', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function byId(id) { for (var i = 0; i < products.length; i++) if (products[i].id === id) return products[i]; return null; }
  function bySku(sku) { for (var i = 0; i < products.length; i++) { var vs = products[i].variantes || []; for (var j = 0; j < vs.length; j++) if (vs[j].sku === sku) return [products[i], vs[j]]; } return [null, null]; }
  function firstVariant(p) { var vs = (p && p.variantes) || []; for (var i = 0; i < vs.length; i++) if (vs[i].disponible) return vs[i]; return null; }
  function count() { var n = 0; for (var k in cart) n += cart[k]; return n; }
  function subtotal() { var s = 0; for (var k in cart) { var pv = bySku(k); if (pv[1]) s += pv[1].precio * cart[k]; } return s; }
  function cookie(n) { var m = document.cookie.match(new RegExp('(?:^|; )' + n + '=([^;]*)')); return m ? m[1] : ''; }
  function wa() { return String(settings.whatsapp || '').replace(/\D+/g, ''); }

  // ---------- fechas de entrega (las mismas reglas que Qiu OS; Qiu OS vuelve a comprobarlas) ----------
  var DAYS = ['dom', 'lun', 'mar', 'mié', 'jue', 'vie', 'sáb'], MONTHS = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
  function ymd(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function cutoff() { var m = String(settings.corte || '14:00').match(/^(\d{1,2}):(\d{2})$/); return m ? [+m[1], +m[2]] : [14, 0]; }
  // Hora de Caracas (UTC−4, sin horario de verano), sea cual sea la zona del navegador.
  function nowVe() { var d = new Date(); return new Date(d.getTime() + d.getTimezoneOffset() * 60000 - 4 * 3600000); }
  function dates(n) {
    var closed = String(settings.cerrado == null ? '0' : settings.cerrado).split(',').map(function (x) { return x.trim(); }).filter(Boolean);
    var now = nowVe(), c = cutoff(), out = [];
    for (var i = 0; out.length < n && i < 60; i++) {
      var d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + i, 12);
      if (i === 0 && (now.getHours() * 60 + now.getMinutes()) >= c[0] * 60 + c[1]) continue;
      if (closed.indexOf(String(d.getDay())) !== -1) continue;
      out.push({ v: ymd(d), top: i === 0 ? 'Hoy' : i === 1 ? 'Mañana' : DAYS[d.getDay()], day: d.getDate(), mon: MONTHS[d.getMonth()] });
    }
    return out;
  }
  function untilCutoff() {
    var now = nowVe(), c = cutoff(), left = c[0] * 60 + c[1] - (now.getHours() * 60 + now.getMinutes());
    var closed = String(settings.cerrado == null ? '0' : settings.cerrado).split(',').map(function (x) { return x.trim(); });
    if (left <= 0 || closed.indexOf(String(now.getDay())) !== -1) return '';
    return left >= 60 ? Math.floor(left / 60) + ' h ' + (left % 60 ? left % 60 + ' min' : '') : left + ' min';
  }
  function cutoffLabel() { var c = cutoff(), h = c[0] % 12 || 12; return h + ':' + String(c[1]).padStart(2, '0') + (c[0] < 12 ? ' a. m.' : ' p. m.'); }

  // ---------- catálogo ----------
  function fetchCatalog() {
    var url = CFG.supabaseUrl.replace(/\/$/, '') + '/rest/v1/rpc/tienda_catalogo_de';
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 6000);
    return fetch(url, { method: 'POST', signal: ctl ? ctl.signal : undefined, headers: { apikey: CFG.supabaseKey, Authorization: 'Bearer ' + CFG.supabaseKey, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_tienda: CFG.tienda }) })
      .then(function (r) { clearTimeout(timer); return r.ok ? r.json() : null; })
      .then(function (d) { if (d && Array.isArray(d.productos) && d.productos.length) return d; throw new Error('vacio'); })
      .catch(function () { return fetch(CFG.respaldo, { cache: 'no-store' }).then(function (r) { return r.json(); }); })
      .catch(function () { return { productos: [], ajustes: {} }; });
  }

  // ---------- interfaz ----------
  var ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8h12l-1 12H7L6 8Z"/><path d="M9 8a3 3 0 0 1 6 0"/></svg>';
  var bagBtn, mobileBar, drawer, overlay, toastEl, lastFocus;

  function css() {
    var s = document.createElement('style');
    s.textContent = [
      '.pt-bag{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;border:0;background:rgba(255,255,255,.72);color:var(--navc,#2b1b24);box-shadow:inset 0 0 0 1px rgba(43,27,36,.14);font:700 14px Manrope,sans-serif;cursor:pointer;backdrop-filter:blur(8px);transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s}',
      '.pt-bag:hover{transform:translateY(-1px);box-shadow:inset 0 0 0 1px #c4507a}',
      '.pt-bag b{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 6px;border-radius:999px;background:#c4507a;color:#fff;font-size:12px}',
      '.pt-bag b[hidden]{display:none}',
      '.pt-bag.bump{animation:ptbump .6s cubic-bezier(.2,.8,.2,1)}@keyframes ptbump{30%{transform:scale(1.14)}60%{transform:scale(.96)}}',
      '.pt-mbar{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:60;display:none;align-items:center;justify-content:space-between;gap:12px;padding:10px 10px 10px 18px;border-radius:999px;background:#2b1b24;color:#fff;box-shadow:0 18px 40px -16px rgba(43,27,36,.6);font:600 15px Manrope,sans-serif}',
      '.pt-mbar button{min-height:44px;padding:0 18px;border-radius:999px;border:0;background:#fff;color:#2b1b24;font:700 14px Manrope,sans-serif;cursor:pointer}',
      '@media(max-width:860px){.pt-mbar.on{display:flex}.nav .pt-bag span{display:none}.nav .pt-bag{padding:0 12px;margin-left:auto;margin-right:8px}}',
      '.pt-ov{position:fixed;inset:0;z-index:80;background:rgba(43,27,36,.34);backdrop-filter:blur(3px);opacity:0;pointer-events:none;transition:opacity .35s}',
      '.pt-ov.on{opacity:1;pointer-events:auto}',
      '.pt-dr{position:fixed;top:0;right:0;bottom:0;z-index:81;width:min(460px,100vw);display:flex;flex-direction:column;background:#fffaf9;color:#2b1b24;box-shadow:-30px 0 80px -40px rgba(43,27,36,.5);transform:translateX(104%);transition:transform .5s cubic-bezier(.2,.8,.2,1);font:15px/1.5 Manrope,system-ui,sans-serif}',
      '.pt-dr.on{transform:none}',
      '.pt-dr header{display:flex;align-items:center;justify-content:space-between;padding:22px 24px 14px;border-bottom:1px solid rgba(43,27,36,.1)}',
      '.pt-dr h2{margin:0;font:400 34px/1 "Cormorant Garamond",Georgia,serif}',
      '.pt-x{width:44px;height:44px;border-radius:50%;border:0;background:transparent;font-size:26px;line-height:1;cursor:pointer;color:inherit}',
      '.pt-x:hover{background:rgba(43,27,36,.06)}',
      '.pt-body{flex:1;overflow:auto;padding:8px 24px 18px;overscroll-behavior:contain}',
      '.pt-it{display:grid;grid-template-columns:76px minmax(0,1fr) auto;gap:14px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(43,27,36,.08)}',
      '.pt-it img{width:76px;height:90px;object-fit:contain;border-radius:14px;background:#f6ebee}',
      '.pt-it b{display:block;font:400 24px/1.05 "Cormorant Garamond",Georgia,serif}',
      '.pt-it small{display:block;color:#76616b;font-size:13px;margin-top:2px}',
      '.pt-q{display:inline-flex;align-items:center;margin-top:8px;border-radius:999px;box-shadow:inset 0 0 0 1px rgba(43,27,36,.16)}',
      '.pt-q button{width:36px;height:36px;border:0;background:none;font-size:18px;cursor:pointer;color:inherit;border-radius:50%}',
      '.pt-q span{min-width:22px;text-align:center;font-weight:700}',
      '.pt-it em{font-style:normal;font-weight:700;align-self:start;margin-top:4px}',
      '.pt-h{margin:20px 0 8px;font-size:12px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#76616b}',
      '.pt-days{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}',
      '.pt-days button{display:grid;justify-items:center;gap:0;padding:8px 2px;border-radius:14px;border:0;background:#fff;box-shadow:inset 0 0 0 1px rgba(43,27,36,.14);cursor:pointer;color:inherit;font:inherit}',
      '.pt-days button small{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#76616b}',
      '.pt-days button b{font:400 26px/1.05 "Cormorant Garamond",Georgia,serif}',
      '.pt-days button[aria-pressed=true]{background:#2b1b24;color:#fff;box-shadow:none}.pt-days button[aria-pressed=true] small{color:rgba(255,255,255,.75)}',
      '.pt-note{margin:8px 0 0;font-size:13px;color:#76616b}.pt-note b{color:#c4507a}',
      '.pt-dr textarea{width:100%;min-height:84px;padding:12px 14px;border-radius:14px;border:1px solid rgba(43,27,36,.16);background:#fff;font:italic 18px/1.35 "Cormorant Garamond",Georgia,serif;color:inherit;resize:vertical}',
      '.pt-dr textarea:focus{outline:none;border-color:#c4507a}',
      '.pt-ft{padding:16px 24px calc(18px + env(safe-area-inset-bottom));border-top:1px solid rgba(43,27,36,.1);background:#fff;display:grid;gap:10px}',
      '.pt-row{display:flex;justify-content:space-between;gap:12px;font-size:14px;color:#76616b}.pt-row.t{font-size:17px;color:#2b1b24;font-weight:700}',
      '.pt-pay,.pt-wa{display:flex;align-items:center;justify-content:center;gap:8px;min-height:52px;border-radius:999px;border:0;font:700 16px Manrope,sans-serif;text-decoration:none;cursor:pointer}',
      '.pt-pay{background:#2b1b24;color:#fff}.pt-pay:hover{background:#41283a}',
      '.pt-wa{background:transparent;color:#2b1b24;box-shadow:inset 0 0 0 1px rgba(43,27,36,.18);min-height:46px;font-size:14px}',
      '.pt-safe{margin:0;text-align:center;font-size:12px;color:#76616b}',
      '.pt-empty{text-align:center;padding:30px 0 10px}.pt-empty p{color:#76616b}',
      '.pt-sug{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:14px;text-align:left}',
      '.pt-sug button{display:grid;gap:4px;padding:12px;border-radius:18px;border:0;background:#fff;box-shadow:inset 0 0 0 1px rgba(43,27,36,.1);cursor:pointer;font:inherit;color:inherit}',
      '.pt-sug img{width:100%;height:110px;object-fit:contain}.pt-sug b{font:400 22px/1 "Cormorant Garamond",Georgia,serif}',
      '.pt-toast{position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom));z-index:90;translate:-50% 20px;display:flex;align-items:center;gap:14px;padding:10px 10px 10px 18px;border-radius:999px;background:#2b1b24;color:#fff;font:600 14px Manrope,sans-serif;box-shadow:0 20px 40px -18px rgba(43,27,36,.6);opacity:0;pointer-events:none;transition:opacity .3s,translate .4s cubic-bezier(.2,.8,.2,1);white-space:nowrap;max-width:calc(100vw - 24px)}',
      '.pt-toast.on{opacity:1;translate:-50% 0;pointer-events:auto}',
      '.pt-toast button{min-height:36px;padding:0 14px;border-radius:999px;border:0;background:#fff;color:#2b1b24;font:700 13px Manrope,sans-serif;cursor:pointer}',
      '.pt-fly{position:fixed;z-index:95;pointer-events:none;width:90px;height:auto;filter:drop-shadow(0 14px 18px rgba(0,0,0,.25))}',
      '[data-add][disabled]{opacity:.5;cursor:not-allowed}',
      '@media (prefers-reduced-motion:reduce){.pt-dr,.pt-ov,.pt-toast{transition:none}}'
    ].join('\n');
    document.head.appendChild(s);
  }

  function build() {
    css();
    var nav = document.querySelector('header.nav');
    bagBtn = document.createElement('button');
    bagBtn.type = 'button'; bagBtn.className = 'pt-bag'; bagBtn.setAttribute('aria-haspopup', 'dialog');
    bagBtn.innerHTML = ICON + '<span>Tu pedido</span><b hidden>0</b>';
    bagBtn.addEventListener('click', open);
    if (nav) { var cta = nav.querySelector('.cta'); nav.insertBefore(bagBtn, cta || nav.querySelector('.menu')); }

    mobileBar = document.createElement('div');
    mobileBar.className = 'pt-mbar';
    mobileBar.innerHTML = '<span data-mtext></span><button type="button">Ver pedido</button>';
    mobileBar.querySelector('button').addEventListener('click', open);
    document.body.appendChild(mobileBar);

    overlay = document.createElement('div'); overlay.className = 'pt-ov'; overlay.addEventListener('click', close);
    drawer = document.createElement('aside');
    drawer.className = 'pt-dr'; drawer.setAttribute('role', 'dialog'); drawer.setAttribute('aria-modal', 'true'); drawer.setAttribute('aria-labelledby', 'ptTitle'); drawer.setAttribute('aria-hidden', 'true');
    drawer.innerHTML = '<header><h2 id="ptTitle">Tu pedido</h2><button type="button" class="pt-x" aria-label="Cerrar">×</button></header><div class="pt-body" data-body></div><div class="pt-ft" data-foot></div>';
    drawer.querySelector('.pt-x').addEventListener('click', close);
    document.body.appendChild(overlay); document.body.appendChild(drawer);

    toastEl = document.createElement('div'); toastEl.className = 'pt-toast'; toastEl.setAttribute('role', 'status');
    document.body.appendChild(toastEl);

    document.addEventListener('keydown', function (e) {
      if (!drawer.classList.contains('on')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'Tab') { // foco dentro del panel
        var f = [].slice.call(drawer.querySelectorAll('button,a[href],textarea,input')).filter(function (x) { return !x.disabled && x.offsetParent; });
        if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    });

    // Botones y precios de la página (también los que se dibujan después, como las escenas del inicio).
    document.addEventListener('click', function (e) {
      var b = e.target.closest('[data-add]');
      if (b) { e.preventDefault(); if (!b.disabled) add(b.getAttribute('data-add'), b); return; }
      var o = e.target.closest('[data-open-cart]');
      if (o) { e.preventDefault(); open(); }
    });
    if (window.MutationObserver) new MutationObserver(function () { if (ready) paintPage(); }).observe(document.body, { childList: true, subtree: true });
  }

  function paintCount() {
    var n = count();
    var b = bagBtn && bagBtn.querySelector('b');
    if (b) { b.textContent = n; b.hidden = !n; }
    if (bagBtn) bagBtn.setAttribute('aria-label', n ? 'Tu pedido: ' + n + (n === 1 ? ' ramo' : ' productos') : 'Tu pedido está vacío');
    if (mobileBar) { mobileBar.classList.toggle('on', n > 0 && !drawer.classList.contains('on')); mobileBar.querySelector('[data-mtext]').textContent = n + (n === 1 ? ' ramo · ' : ' productos · ') + money(subtotal()); }
  }

  var painting = false;
  function paintPage() {
    if (painting) return; painting = true;
    document.querySelectorAll('[data-price]').forEach(function (el) {
      var p = byId(el.getAttribute('data-price')); if (!p) return;
      var t = money(p.precio); if (el.textContent !== t) el.textContent = t;
    });
    document.querySelectorAll('[data-add]').forEach(function (el) {
      var p = byId(el.getAttribute('data-add'));
      var off = ready && (!p || p.agotado || !firstVariant(p));
      if (el.disabled !== off) el.disabled = off;
      if (off && el.getAttribute('data-off') !== '1') { el.setAttribute('data-off', '1'); el.setAttribute('data-label', el.textContent); el.textContent = p ? 'Agotado hoy' : 'No disponible'; }
      if (!off && el.getAttribute('data-off') === '1') { el.removeAttribute('data-off'); el.textContent = el.getAttribute('data-label') || 'Agregar'; }
    });
    painting = false;
  }

  function line(sku) {
    var pv = bySku(sku), p = pv[0], v = pv[1]; if (!p) return '';
    var img = safeUrl((p.fotos || [])[0]);
    return '<div class="pt-it"><img src="' + esc(img) + '" alt="" width="76" height="90" loading="lazy"><div><b>' + esc(p.nombre) + '</b><small>' + esc(p.resumen || '') + '</small>' +
      '<div class="pt-q" role="group" aria-label="Cantidad de ' + esc(p.nombre) + '"><button type="button" data-q="-1" data-sku="' + esc(sku) + '" aria-label="Quitar uno">−</button><span>' + cart[sku] + '</span><button type="button" data-q="1" data-sku="' + esc(sku) + '" aria-label="Agregar uno">+</button></div></div>' +
      '<em>' + money(v.precio * cart[sku]) + '</em></div>';
  }

  function render() {
    if (!drawer) return;
    var body = drawer.querySelector('[data-body]'), foot = drawer.querySelector('[data-foot]');
    var skus = Object.keys(cart);
    if (!skus.length) {
      var sug = products.filter(function (p) { return firstVariant(p); }).slice(0, 4);
      body.innerHTML = '<div class="pt-empty"><p>Todavía no elegiste flores.</p><div class="pt-sug">' + sug.map(function (p) {
        return '<button type="button" data-add="' + esc(p.id) + '"><img src="' + esc(safeUrl((p.fotos || [])[0])) + '" alt="" loading="lazy"><b>' + esc(p.nombre) + '</b><span>' + money(p.precio) + '</span></button>';
      }).join('') + '</div></div>';
      foot.innerHTML = '<a class="pt-wa" href="' + esc(base() + 'coleccion/') + '">Ver la colección</a>';
      paintCount(); return;
    }
    var ds = dates(5);
    if (!extra.fecha || !ds.some(function (d) { return d.v === extra.fecha; })) extra.fecha = ds.length ? ds[0].v : '';
    var left = untilCutoff();
    var fee = Number(settings.delivery || 0);
    body.innerHTML = skus.map(line).join('') +
      '<p class="pt-h">¿Para cuándo?</p><div class="pt-days" role="radiogroup" aria-label="Fecha de entrega">' + ds.map(function (d) {
        return '<button type="button" role="radio" data-day="' + d.v + '" aria-pressed="' + (extra.fecha === d.v) + '" aria-checked="' + (extra.fecha === d.v) + '"><small>' + d.top + '</small><b>' + d.day + '</b><small>' + d.mon + '</small></button>';
      }).join('') + '</div>' +
      '<p class="pt-note">' + (left ? 'Pide en las próximas <b>' + left + '</b> y llega hoy.' : 'Los pedidos de hoy cerraron a las ' + cutoffLabel() + '. Elige la fecha que quieras.') + ' El horario lo eliges al pagar.</p>' +
      '<p class="pt-h"><label for="ptCard">Mensaje para la tarjeta</label></p><textarea id="ptCard" maxlength="300" placeholder="Feliz aniversario, mi amor.">' + esc(extra.tarjeta || '') + '</textarea>';
    foot.innerHTML = '<div class="pt-row"><span>Subtotal</span><span>' + moneyLong(subtotal()) + '</span></div>' +
      '<div class="pt-row"><span>Delivery' + (settings.zona ? ' · ' + esc(settings.zona) : '') + '</span><span>' + (fee > 0 ? moneyLong(fee) : 'Gratis') + ' <small>(o retiro gratis)</small></span></div>' +
      '<div class="pt-row t"><span>Total con delivery</span><span>' + moneyLong(subtotal() + fee) + '</span></div>' +
      '<button type="button" class="pt-pay" data-pay>Pagar ' + moneyLong(subtotal() + fee) + '</button>' +
      (wa() ? '<a class="pt-wa" data-wa target="_blank" rel="noopener" href="#">Prefiero pedir por WhatsApp</a>' : '') +
      '<p class="pt-safe">Tarjeta, PayPal, Zelle, Pago Móvil o Binance · pago seguro</p>';
    body.querySelectorAll('[data-q]').forEach(function (b) { b.addEventListener('click', function () { setQty(b.getAttribute('data-sku'), cart[b.getAttribute('data-sku')] + Number(b.getAttribute('data-q'))); }); });
    body.querySelectorAll('[data-day]').forEach(function (b) { b.addEventListener('click', function () { extra.fecha = b.getAttribute('data-day'); saveExtra(); render(); var x = drawer.querySelector('[data-day="' + extra.fecha + '"]'); if (x) x.focus(); }); });
    var ta = body.querySelector('#ptCard'); ta.addEventListener('input', function () { extra.tarjeta = ta.value.slice(0, 300); saveExtra(); });
    foot.querySelector('[data-pay]').addEventListener('click', pay);
    var w = foot.querySelector('[data-wa]'); if (w) w.addEventListener('click', function () { w.href = waLink(); });
    paintCount();
  }

  function base() { var s = document.querySelector('script[src*="assets/tienda.js"]'); return s ? new URL('../', s.src).href : '/'; }

  function waLink() {
    var lines = Object.keys(cart).map(function (sku) { var pv = bySku(sku); return '• ' + cart[sku] + ' × ' + (pv[0] ? pv[0].nombre + ' (' + money(pv[1].precio) + ')' : sku); });
    var d = dates(30).filter(function (x) { return x.v === extra.fecha; })[0];
    var t = 'Hola ' + (settings.nombre || 'Pétalo') + ', quiero pedir:\n' + lines.join('\n') + '\nTotal: ' + moneyLong(subtotal()) + ' + delivery' +
      (d ? '\nEntrega: ' + d.top + ' ' + d.day + ' ' + d.mon : '') + (extra.tarjeta ? '\nTarjeta: «' + extra.tarjeta + '»' : '');
    return 'https://wa.me/' + wa() + '?text=' + encodeURIComponent(t);
  }

  function pay() {
    var parts = Object.keys(cart).map(function (sku) { return sku + '*' + cart[sku]; });
    if (!parts.length) return;
    var u = new URL((window.PETALO_TIENDA && window.PETALO_TIENDA.pagar) || settings.pagar || CFG.pagar);
    u.searchParams.set('t', CFG.tienda);
    u.searchParams.set('c', parts.join(','));
    if (extra.fecha) u.searchParams.set('fecha', extra.fecha);
    if (extra.tarjeta) u.searchParams.set('tarjeta', extra.tarjeta.slice(0, 300));
    var fbp = cookie('_fbp'), q = new URLSearchParams(location.search), fbc = cookie('_fbc') || (q.get('fbclid') ? 'fb.1.' + Date.now() + '.' + q.get('fbclid') : '');
    if (fbp) u.searchParams.set('fbp', decodeURIComponent(fbp));
    if (fbc) u.searchParams.set('fbc', decodeURIComponent(fbc));
    location.href = u.href;
  }

  function setQty(sku, q) {
    var pv = bySku(sku);
    if (!pv[1] || q <= 0) delete cart[sku];
    else cart[sku] = Math.min(q, pv[1].max || 20);
    save(); render();
  }

  function add(id, from) {
    if (!ready) { queue.push([id, from]); return; }
    var p = byId(id), v = firstVariant(p);
    if (!p || !v) { toast('Ese ramo no está disponible hoy.'); return; }
    cart[v.sku] = Math.min((cart[v.sku] || 0) + 1, v.max || 20);
    save(); render(); fly(p, from);
    if (bagBtn) { bagBtn.classList.remove('bump'); void bagBtn.offsetWidth; bagBtn.classList.add('bump'); }
    toast(esc(p.nombre) + ' está en tu pedido', true);
  }

  function fly(p, from) {
    var img = safeUrl((p.fotos || [])[0]);
    if (reduce || !img || !from || !bagBtn || !bagBtn.offsetParent) return;
    var a = from.getBoundingClientRect(), b = bagBtn.getBoundingClientRect();
    var el = document.createElement('img'); el.className = 'pt-fly'; el.src = img; el.alt = '';
    el.style.left = (a.left + a.width / 2 - 45) + 'px'; el.style.top = (a.top - 60) + 'px';
    document.body.appendChild(el);
    var dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top - 20);
    el.animate([{ transform: 'translate(0,0) scale(1) rotate(0)', opacity: 1 }, { transform: 'translate(' + dx * .5 + 'px,' + (dy * .5 - 120) + 'px) scale(.7) rotate(-20deg)', opacity: 1, offset: .5 }, { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(.15) rotate(-40deg)', opacity: .2 }],
      { duration: 850, easing: 'cubic-bezier(.5,0,.3,1)' }).onfinish = function () { el.remove(); };
  }

  var toastTimer;
  function toast(html, withBtn) {
    toastEl.innerHTML = '<span>' + html + '</span>' + (withBtn ? '<button type="button">Ver pedido</button>' : '');
    var b = toastEl.querySelector('button'); if (b) b.addEventListener('click', function () { hideToast(); open(); });
    toastEl.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(hideToast, 3800);
  }
  function hideToast() { toastEl.classList.remove('on'); }

  function open() {
    lastFocus = document.activeElement; hideToast(); render();
    drawer.classList.add('on'); overlay.classList.add('on'); drawer.setAttribute('aria-hidden', 'false');
    document.documentElement.style.overflow = 'hidden'; paintCount();
    setTimeout(function () { var x = drawer.querySelector('.pt-x'); if (x) x.focus(); }, 60);
  }
  function close() {
    drawer.classList.remove('on'); overlay.classList.remove('on'); drawer.setAttribute('aria-hidden', 'true');
    document.documentElement.style.overflow = ''; paintCount();
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  // Otra pestaña cambió el carrito.
  addEventListener('storage', function (e) { if (e.key === KEY) { cart = load(); render(); } });

  // ---------- arranque ----------
  function start() {
    build(); paintCount();
    fetchCatalog().then(function (d) {
      products = (d.productos || []).filter(function (p) { return p && p.id; });
      settings = d.ajustes || {};
      if (settings.activa === false) products = [];
      // Limpia lo que ya no existe o se agotó.
      var clean = {}; for (var k in cart) { var pv = bySku(k); if (pv[1] && pv[1].disponible) clean[k] = Math.max(1, Math.min(+cart[k] || 1, pv[1].max || 20)); }
      cart = clean; save();
      ready = true; paintPage(); render();
      queue.splice(0).forEach(function (a) { add(a[0], a[1]); });
      var q = new URLSearchParams(location.search);
      if (q.get('agregar')) { add(q.get('agregar')); open(); }
      else if (q.get('pedido') === '1' && count()) open();
      document.dispatchEvent(new CustomEvent('petalo:tienda', { detail: { productos: products, ajustes: settings } }));
    });
  }

  window.Petalo = {
    add: add, open: open, close: close,
    product: function (id) { return byId(id); },
    settings: function () { return settings; },
    whatsapp: function (text) { return wa() ? 'https://wa.me/' + wa() + '?text=' + encodeURIComponent(text) : ''; },
    trackUrl: function () { return String(settings.seguir || '').replace(/\/$/, ''); },
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
