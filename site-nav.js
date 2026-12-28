// Boardside Reviews: the one shared top bar for every page except the question bank.
// Put <script src="site-nav.js"></script> as the first thing inside <body>.
// Game pages do NOT load this bar: each game has its own header whose B logo goes back to games.html.
// To add or rename a page in the menu, edit LINKS below; every page updates at once.
(function () {
  var me = document.currentScript;
  if (!me || document.getElementById('bs-nav')) return;
  var game = me.getAttribute('data-mode') === 'game';
  var file = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  var onHome = file === '' || file === 'index.html';

  var LINKS = [
    { label: 'Home', href: onHome ? '#top' : 'index.html', match: ['index.html', ''] },
    { label: 'Free Material', href: onHome ? '#free' : 'index.html#free' },
    { label: 'Question Bank', href: 'qbank.html' },
    { label: 'Pricing', href: 'pricing.html', match: ['pricing.html'] },
    { label: 'Subspecialties', menu: true, match: ['subspecialty.html'] },
    { label: 'Games', href: 'games.html', match: ['games.html', 'leaderboard.html', 'abg-blitz.html', 'bug-drug.html', 'bundle-branch.html', 'fact-or-fiction.html', 'copay.html', 'crossword.html', 'endemic.html', 'hemodynamic-roulette.html', 'night-float.html', 'rhythm-rush.html', 'titrate-tonight.html', 'ecmo-lab.html', 'vent-lab.html'] }
  ];

  // Subspecialty banks. Add one here and it shows in the menu everywhere. soon: true = greyed out, not clickable.
  var SUBS = [
    { label: 'Pulmonary Medicine', href: 'subspecialty.html#pulmonary', note: 'Coming in 2028' },
    { label: 'Critical Care Medicine', href: 'subspecialty.html#critical-care', note: 'Coming in 2028' },
    { label: 'Cardiovascular Disease', href: 'subspecialty.html#cardiology', note: 'Coming in 2028' },
    { label: 'More specialties', soon: true, note: 'Coming soon' }
  ];

  var css = [
    '#bs-nav{' + (game ? 'position:relative;z-index:60;' : 'position:sticky;top:0;z-index:60;') + 'background:rgba(255,255,255,.96);-webkit-backdrop-filter:saturate(1.4) blur(10px);backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid #e3ebf3;font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:#0b2545;text-align:left;line-height:normal}',
    '#bs-nav *{box-sizing:border-box}',
    '#bs-nav [hidden]{display:none!important}',
    '#bs-nav .bsn-bar{display:flex;align-items:center;justify-content:space-between;gap:16px;max-width:1240px;margin:0 auto;padding:12px 24px;position:relative}',
    '#bs-nav .bsn-logo{display:flex;align-items:center;gap:14px;text-decoration:none;flex:0 1 auto;min-width:0}',
    '#bs-nav .bsn-logo svg{height:48px;width:48px;display:block;flex:none}',
    '#bs-nav .bsn-word{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:22px;font-weight:500;color:#0b2545;letter-spacing:-.01em;white-space:nowrap}',
    '#bs-nav .bsn-word b{font-weight:800}#bs-nav .bsn-word b span{color:#0d7070}',
    '#bs-nav .bsn-links{display:flex;align-items:center;gap:6px 22px;font-size:15px;font-weight:500;margin-left:auto}',
    '#bs-nav .bsn-links a{color:#33465f;text-decoration:none;padding:4px 0;border-bottom:2px solid transparent}',
    '#bs-nav .bsn-links a:hover{color:#0d7070}',
    '#bs-nav .bsn-links a[aria-current=page]{color:#0b2545;font-weight:600;border-bottom-color:#0d7070}',
    '#bs-nav .bsn-sub{position:relative}',
    '#bs-nav .bsn-subbtn{display:inline-flex;align-items:center;gap:6px;background:none;border:0;border-bottom:2px solid transparent;padding:4px 0;font:inherit;color:#33465f;cursor:pointer}',
    '#bs-nav .bsn-subbtn:hover,#bs-nav .bsn-subbtn[aria-expanded=true]{color:#0d7070}',
    '#bs-nav .bsn-subbtn[aria-current=page]{color:#0b2545;font-weight:600;border-bottom-color:#0d7070}',
    '#bs-nav .bsn-subbtn i{font-style:normal;font-size:10px;color:#0d7070;transition:transform .15s}',
    '#bs-nav .bsn-subbtn[aria-expanded=true] i{transform:rotate(180deg)}',
    '#bs-nav .bsn-submenu{position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + 12px);z-index:70;min-width:330px;background:#fff;border:1px solid #dce3ea;border-radius:14px;box-shadow:0 14px 34px rgba(11,37,69,.16);padding:6px;display:flex;flex-direction:column;white-space:nowrap}',
    '#bs-nav .bsn-submenu[hidden]{display:none}',
    '#bs-nav .bsn-subhead{font-size:11px;font-weight:700;letter-spacing:.08em;color:#52627a;padding:8px 12px 6px}',
    '#bs-nav .bsn-links .bsn-submenu a,#bs-nav .bsn-subsoon{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:10px 12px;border-radius:10px;border:0;font-size:14.5px;font-weight:600;color:#0b2545;text-decoration:none}',
    '#bs-nav .bsn-links .bsn-submenu a:hover{background:#f5f9fd;color:#0b2545}',
    '#bs-nav .bsn-submenu small{font-size:11.5px;font-weight:600;color:#0d7070;background:#e2f3f1;border-radius:999px;padding:3px 9px;white-space:nowrap}',
    '#bs-nav .bsn-subsoon{color:#8a97a8;cursor:default}#bs-nav .bsn-subsoon small{color:#8a97a8;background:#eef2f6}',
    '#bs-nav .bsn-right{display:flex;align-items:center;gap:10px;flex:none}',
    '#bs-nav .bsn-login{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:12px;background:#0b2545;color:#fff;font-weight:600;font-size:15px;text-decoration:none;white-space:nowrap}',
    '#bs-nav .bsn-login:hover{background:#123563;color:#fff}',
    '#bs-nav .bsn-toggle{display:none;width:44px;height:44px;border:1px solid #dce3ea;border-radius:12px;background:#fff;align-content:center;justify-items:center;gap:5px;cursor:pointer;padding:0}',
    '#bs-nav .bsn-toggle span{display:block;width:18px;height:2px;border-radius:2px;background:#0b2545;transition:transform .2s,opacity .2s}',
    '#bs-nav.open .bsn-toggle span:nth-child(1){transform:translateY(7px) rotate(45deg)}',
    '#bs-nav.open .bsn-toggle span:nth-child(2){opacity:0}',
    '#bs-nav.open .bsn-toggle span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}',
    '#bs-nav .acct{position:relative}',
    '#bs-nav .acct-btn{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid #dce3ea;border-radius:999px;padding:9px 14px 9px 16px;font:600 15px Inter,system-ui,sans-serif;color:#0b2545;cursor:pointer;white-space:nowrap;max-width:260px;min-height:44px}',
    '#bs-nav .acct-btn:hover,#bs-nav .acct-btn[aria-expanded=true]{border-color:#b9d9d6;background:#e2f3f1}',
    '#bs-nav .acct-txt{overflow:hidden;text-overflow:ellipsis}',
    '#bs-nav .acct-caret{font-size:11px;color:#0d7070}',
    '#bs-nav .acct-ini{display:none}',
    '#bs-nav .acct-menu{position:absolute;right:0;top:calc(100% + 8px);z-index:70;min-width:250px;background:#fff;border:1px solid #dce3ea;border-radius:14px;box-shadow:0 14px 34px rgba(11,37,69,.16);padding:6px;display:flex;flex-direction:column}',
    '#bs-nav .acct-menu[hidden]{display:none}',
    '#bs-nav .acct-who{font-size:12.5px;color:#52627a;padding:8px 12px 6px;border-bottom:1px solid #dce3ea;margin-bottom:4px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}',
    '#bs-nav .acct-name{display:block;font-size:14.5px;font-weight:700;color:#0b2545;margin-bottom:2px}',
    '#bs-nav .acct-item{display:flex;flex-direction:column;align-items:flex-start;gap:1px;background:none;border:0;border-radius:10px;padding:9px 12px;text-align:left;font:inherit;color:#0b2545;cursor:pointer;text-decoration:none}',
    '#bs-nav .acct-item b{font-size:14.5px;font-weight:600}#bs-nav .acct-item small{font-size:12px;color:#52627a}',
    '#bs-nav .acct-item:hover,#bs-nav .acct-item:focus-visible{background:#f5f9fd;outline:none}',
    '#bs-nav .acct-out{border-top:1px solid #dce3ea;border-radius:0 0 10px 10px;margin-top:4px}#bs-nav .acct-out b{color:#b9432c}',
    '#bs-nav a:focus-visible,#bs-nav button:focus-visible{outline:2px solid #0d7070;outline-offset:3px;border-radius:8px}',
    '@media (max-width:1180px) and (min-width:1024px){#bs-nav .bsn-links{gap:6px 16px;font-size:14.5px}}',
    // Phones and tablets: logo, then login/account and the menu button side by side. The menu holds page links only.
    '@media (max-width:1023px){#bs-nav .bsn-bar{padding:10px 16px;gap:10px}#bs-nav .bsn-toggle{display:grid}' +
      '#bs-nav .bsn-links{display:none}' +
      '#bs-nav.open .bsn-links{display:flex;position:absolute;top:100%;left:0;right:0;margin:0;background:#fff;flex-direction:column;align-items:stretch;gap:0;padding:6px 20px 16px;border-bottom:1px solid #dce3ea;box-shadow:0 18px 30px rgba(11,37,69,.12)}' +
      '#bs-nav.open .bsn-links a{display:block;padding:13px 0;font-size:16.5px;border-bottom:1px solid #dce3ea}' +
      '#bs-nav.open .bsn-links a[aria-current=page]{border-bottom-color:#dce3ea;color:#0d7070}' +
      '#bs-nav.open .bsn-sub{border-bottom:1px solid #dce3ea}#bs-nav.open .bsn-subbtn{width:100%;justify-content:space-between;padding:13px 0;font-size:16.5px;border:0}' +
      '#bs-nav.open .bsn-submenu{position:static;transform:none;box-shadow:none;border:0;padding:0 0 8px 12px;min-width:0}' +
      '#bs-nav.open .bsn-links .bsn-submenu a,#bs-nav.open .bsn-subsoon{display:flex;padding:10px 0;font-size:15.5px;border-bottom:0}#bs-nav.open .bsn-subhead{display:none}' +
      '#bs-nav .acct-btn{width:44px;height:44px;padding:0;justify-content:center;border-radius:50%;font:700 16px "Plus Jakarta Sans",Inter,sans-serif;color:#0d7070;background:#e2f3f1;border-color:#b9d9d6}' +
      '#bs-nav .acct-txt,#bs-nav .acct-caret{display:none}#bs-nav .acct-ini{display:inline}}',
    '@media (max-width:640px){#bs-nav .bsn-word{font-size:18px}#bs-nav .bsn-logo svg{height:40px;width:40px}#bs-nav .bsn-logo{gap:10px}#bs-nav .acct-menu{position:fixed;left:16px;right:16px;top:auto;min-width:0}}',
    '@media (max-width:400px){#bs-nav .bsn-bar{padding:10px 12px;gap:8px}#bs-nav .bsn-word{font-size:16px}#bs-nav .bsn-logo svg{height:34px;width:34px}#bs-nav .bsn-login{padding:0 14px}}',
    '@media (max-width:340px){#bs-nav .bsn-word{display:none}}',
    '@media print{#bs-nav{display:none}}'
  ].join('\n');
  var st = document.createElement('style'); st.id = 'bs-nav-css'; st.textContent = css;
  document.head.appendChild(st);

  function esc(t) { var d = document.createElement('div'); d.textContent = t == null ? '' : String(t); return d.innerHTML; }
  var links = LINKS.map(function (l) {
    var cur = l.match && l.match.indexOf(file) !== -1;
    if (l.menu) {
      return '<div class="bsn-sub"><button class="bsn-subbtn" type="button" aria-haspopup="true" aria-expanded="false" aria-controls="bsn-submenu"' + (cur ? ' aria-current="page"' : '') + '>' + l.label + ' <i aria-hidden="true">&#9662;</i></button>' +
        '<div class="bsn-submenu" id="bsn-submenu" hidden><div class="bsn-subhead">ADD-ON QUESTION BANKS</div>' +
        SUBS.map(function (x) {
          return x.soon ? '<span class="bsn-subsoon" aria-disabled="true">' + x.label + ' <small>' + x.note + '</small></span>'
                        : '<a href="' + x.href + '">' + x.label + ' <small>' + x.note + '</small></a>';
        }).join('') + '</div></div>';
    }
    return '<a href="' + l.href + '"' + (cur ? ' aria-current="page"' : '') + '>' + l.label + '</a>';
  }).join('');
  var logo = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="42" fill="#fff" stroke="#0B2545" stroke-width="7"/><path fill="#0B2545" d="M35.326,27.0 H51.38 A11.5,11.5 0 0 1 51.38,50 H43.008 V73.0 H35.326 Q34.59,73.0 34.59,72.264 V27.736 Q34.59,27.0 35.326,27.0 Z"/><path fill="#0D7070" d="M43.008,50 H53.91 A11.5,11.5 0 0 1 53.91,73.0 H43.008 Z"/></svg>';
  var loginHref = 'qbank.html?login' + (game || file === 'games.html' || file === 'leaderboard.html' ? '=games' : '');
  var html = '<div id="bs-nav" role="banner"><div class="bsn-bar" role="navigation" aria-label="Main">' +
    '<a class="bsn-logo" href="' + (onHome ? '#top' : 'index.html') + '" aria-label="Boardside Reviews home">' + logo +
    '<span class="bsn-word"><b>Board<span>side</span></b> Reviews</span></a>' +
    '<div class="bsn-links" id="bsn-links">' + links + '</div>' +
    '<div class="bsn-right"><a class="bsn-login" id="login-btn" href="' + loginHref + '">Login</a>' +
    '<button class="bsn-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="bsn-links"><span></span><span></span><span></span></button></div>' +
    '</div></div>';
  me.insertAdjacentHTML('afterend', html);

  var nav = document.getElementById('bs-nav');
  // Some pages pad or center their body; stretch the bar to the full window edge to edge.
  // Phones fire "resize" every time the address bar slides in or out while scrolling. Only the
  // height changes then, so skip it: re-fitting mid-scroll is what made the page jump.
  // Measure with the bar briefly un-stuck, so a stuck bar (top 0 while scrolled) is never
  // mistaken for a bar sitting lower on the page.
  var fitW = -1;
  function fit(force) {
    var w = document.documentElement.clientWidth;
    if (force !== true && w === fitW) return;
    fitW = w;
    var pos = nav.style.position;
    nav.style.position = 'relative';
    nav.style.marginLeft = ''; nav.style.marginTop = ''; nav.style.width = '';
    var r = nav.getBoundingClientRect(), top = r.top + window.scrollY;
    if (r.left > 0.5 || r.right < w - 0.5) {
      nav.style.marginLeft = (-r.left) + 'px';
      nav.style.width = w + 'px';
    }
    if (top > 0.5) nav.style.marginTop = (-top) + 'px';
    nav.style.position = pos;
  }
  fit(true);
  window.addEventListener('resize', fit);
  window.addEventListener('load', function () { fit(true); });
  var subBtn = nav.querySelector('.bsn-subbtn'), subMenu = nav.querySelector('.bsn-submenu');
  function subOpen(o) { if (!subBtn) return; subMenu.hidden = !o; subBtn.setAttribute('aria-expanded', String(o)); }
  if (subBtn) {
    subBtn.addEventListener('click', function () { subOpen(subMenu.hidden); });
    document.addEventListener('mousedown', function (e) { if (!subBtn.parentNode.contains(e.target)) subOpen(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') subOpen(false); });
  }
  var tog = nav.querySelector('.bsn-toggle');
  var login = nav.querySelector('.bsn-login');
  function setOpen(o) { nav.classList.toggle('open', o); tog.setAttribute('aria-expanded', String(o)); tog.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); if (!o) subOpen(false); }
  tog.addEventListener('click', function () { setOpen(!nav.classList.contains('open')); });
  nav.querySelectorAll('.bsn-links a').forEach(function (a) { a.addEventListener('click', function () { setOpen(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
  document.addEventListener('mousedown', function (e) { if (!nav.contains(e.target)) setOpen(false); });

  // Signed in? Swap "Login" for the account button (its own control, never inside the menu).
  var box = null;
  function storedUser() {
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        if (/^sb-.*-auth-token$/.test(k)) { var s = JSON.parse(localStorage.getItem(k)); if (s && s.user) return s.user; }
      }
    } catch (e) {}
    return null;
  }
  function render(u) {
    var md = (u && u.user_metadata) || {};
    if (box) { box.remove(); box = null; }
    if (!u || !md.account_ready) { login.hidden = false; return; }
    login.hidden = true;
    var last = String(md.last_name || '').trim();
    var ini = (last || md.first_name || u.email || '?').trim().charAt(0).toUpperCase();
    box = document.createElement('div'); box.className = 'acct';
    box.innerHTML = '<button class="acct-btn" type="button" aria-haspopup="menu" aria-expanded="false" aria-label="Account menu' + (last ? ' for Dr. ' + esc(last) : '') + '">' +
      '<span class="acct-txt">' + (last ? 'Welcome, Dr. ' + esc(last) : 'Welcome') + '</span><span class="acct-ini" aria-hidden="true">' + esc(ini) + '</span><span class="acct-caret" aria-hidden="true">&#9662;</span></button>' +
      '<div class="acct-menu" role="menu" hidden><div class="acct-who">' + (last ? '<span class="acct-name">Dr. ' + esc(last) + '</span>' : '') + esc(u.email || '') + '</div>' +
      '<a role="menuitem" class="acct-item" href="qbank.html"><b>Question Bank</b><small>Go to your questions</small></a>' +
      '<a role="menuitem" class="acct-item" href="subspecialty.html#code"><b>Early access code</b><small>Unlock a subspecialty bank</small></a>' +
      '<a role="menuitem" class="acct-item" href="qbank.html?account=profile"><b>Profile info</b><small>Name, mailing list, delete account</small></a>' +
      '<a role="menuitem" class="acct-item" href="qbank.html?account=password"><b>Change password</b></a>' +
      '<a role="menuitem" class="acct-item" href="qbank.html?account=billing"><b>Manage billing</b><small>Purchases, receipts and cards</small></a>' +
      '<button role="menuitem" type="button" class="acct-item acct-out"><b>Sign out</b></button></div>';
    login.insertAdjacentElement('afterend', box);
    var btn = box.querySelector('.acct-btn'), menu = box.querySelector('.acct-menu');
    function close() { menu.hidden = true; btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function () { setOpen(false); var o = menu.hidden; menu.hidden = !o; btn.setAttribute('aria-expanded', String(o)); if (o) { var f = menu.querySelector('[role=menuitem]'); if (f) f.focus(); } });
    document.addEventListener('mousedown', function (e) { if (box && !box.contains(e.target)) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { close(); btn.focus(); } });
    box.querySelector('.acct-out').addEventListener('click', async function () {
      close();
      if (window.BLB && BLB.signOut) { try { await BLB.signOut(); } catch (e) {} }
      else { try { Object.keys(localStorage).forEach(function (k) { if (/^sb-.*-auth-token$/.test(k)) localStorage.removeItem(k); }); } catch (e) {} }
      render(null);
    });
  }
  render(storedUser());
  var hooked = false;
  function hook() {
    if (hooked || !window.BLB || !BLB.enabled) return;
    hooked = true;
    BLB.user().then(render).catch(function () {});
    if (BLB.onAuth) BLB.onAuth(function () { BLB.user().then(render).catch(function () {}); });
  }
  document.addEventListener('DOMContentLoaded', hook);
  window.addEventListener('load', hook);
})();
