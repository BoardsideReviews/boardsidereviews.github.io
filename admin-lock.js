// Admin lock: password + emailed code before any admin page opens. The database enforces it too (supabase/admin-lock.sql).
// Needs lb-config.js, supabase-js and lb.js first.
(function () {
  var FLAG = "bsr-admin-open", last = Date.now(), timer = null;
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  function flag(v) { try { v ? sessionStorage.setItem(FLAG, "1") : sessionStorage.removeItem(FLAG); } catch (e) {} }
  function flagged() { try { return sessionStorage.getItem(FLAG) === "1"; } catch (e) { return false; } }
  function say(x) {
    var m = (x && x.message) || String(x || "");
    if (/Could not find the function/i.test(m)) return "Run supabase/admin-lock.sql in Supabase first.";
    if (/Invalid login credentials/i.test(m)) return "That email and password don't match.";
    if (/not_admin/.test(m)) return "That account doesn't have admin access.";
    if (/password_needed/.test(m)) return "That took too long. Start again with your password.";
    if (/code_needed/.test(m)) return "Enter the code from the email.";
    return BLB.friendly(x);
  }
  async function isOpen() {
    if (!flagged() || !(await BLB.user())) return false;
    try { return !!(await BLB.rpc("admin_gate_touch")); } catch (e) { return false; }
  }
  function active() { last = Date.now(); }
  // Keeps the unlock alive while someone is actually using the page
  function keepAlive() {
    ["pointerdown", "keydown", "scroll"].forEach(function (n) { window.addEventListener(n, active, { passive: true }); });   // personal.html replaces its own document, which drops listeners, so it calls this again
    if (!timer) timer = setInterval(function () { if (Date.now() - last < 15 * 60000) BLB.rpc("admin_gate_touch").catch(function () {}); }, 5 * 60000);
  }
  // Resolves once unlocked. Draws the lock screen inside `box` when needed.
  function ensure(box, title) {
    return new Promise(async function (done) {
      if (await isOpen()) { keepAlive(); return done(); }
      flag(false);
      var u = await BLB.user(), email = (u && u.email) || "";
      var fin = function () { flag(true); keepAlive(); done(); };
      var err = function (t) { box.querySelector("[data-err]").textContent = t || ""; };
      function frame(inner) { box.innerHTML = '<h1>' + esc(title) + '</h1><form class="card" style="max-width:420px" novalidate>' + inner + '<p data-err role="alert" style="margin:0;color:#b9432c;font-size:14px"></p></form>'; return box.querySelector("form"); }
      function askPassword(msg) {
        var f = frame('<span>Enter your password, then the code we email you.</span>' +
          '<label class="fld">Email<input type="email" name="e" autocomplete="username" value="' + esc(email) + '"></label>' +
          '<label class="fld">Password<input type="password" name="p" autocomplete="current-password" style="font:inherit;font-size:15px;padding:9px 11px;border:1px solid #c9d5e2;border-radius:10px"></label>' +
          '<div class="row l"><button class="btn teal">Continue</button><a class="linkbtn" style="font-size:14px" href="qbank.html?login">Forgot password?</a></div>');
        err(msg); f.elements[email ? "p" : "e"].focus();
        f.onsubmit = async function (ev) {
          ev.preventDefault(); err(""); email = f.elements.e.value.trim().toLowerCase(); var b = f.querySelector("button"); b.disabled = true;
          try {
            var r = await BLB.client.auth.signInWithPassword({ email: email, password: f.elements.p.value }); if (r.error) throw r.error;
            await BLB.rpc("admin_gate_start"); await send(); askCode();
          } catch (x) { err(say(x)); b.disabled = false; }
        };
      }
      async function send() { var r = await BLB.client.auth.signInWithOtp({ email: email, options: { shouldCreateUser: false } }); if (r.error) throw r.error; }
      function askCode() {
        var f = frame('<span>Enter the 8-digit code sent to <b>' + esc(email) + '</b>.</span>' +
          '<label class="fld">Code<input type="text" name="c" inputmode="numeric" autocomplete="one-time-code" maxlength="10"></label>' +
          '<div class="row l"><button class="btn teal">Unlock</button><button type="button" class="linkbtn" data-again style="font-size:14px">Send a new code</button></div>');
        f.elements.c.focus();
        f.querySelector("[data-again]").onclick = async function () { err(""); try { await send(); err("New code sent."); } catch (x) { err(say(x)); } };
        f.onsubmit = async function (ev) {
          ev.preventDefault(); err(""); var v = f.elements.c.value.replace(/\D/g, ""), b = f.querySelector("button"); if (v.length < 8) return err("Enter the full code from the email."); b.disabled = true;
          try { await BLB.verify(email, v); await BLB.rpc("admin_gate_finish"); fin(); }
          catch (x) { if (/password_needed/.test((x && x.message) || "")) return askPassword(say(x)); err(say(x)); b.disabled = false; }
        };
      }
      askPassword();
    });
  }
  async function lock() { flag(false); try { await BLB.rpc("admin_gate_lock"); } catch (e) {} location.reload(); }
  window.AdminLock = { ensure: ensure, keepAlive: keepAlive, lock: lock };
})();
