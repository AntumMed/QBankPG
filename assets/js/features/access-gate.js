/* ------------------------------------------------------------------ *
 * Access gate — first visit asks for full name and email and sends an
 * access request to the owner; later visits ask for the name only.
 *
 * Self-contained add-on. It does not modify any existing file.
 *
 * IMPORTANT, PLEASE READ
 * This runs in the visitor's browser. It hides the application until a
 * name is recognised, which keeps casual visitors out, but it is a
 * deterrent and not real security: anyone who opens the browser's
 * developer tools can bypass it, and the question files stay reachable
 * by their direct URL. For genuine protection the site itself has to be
 * closed off at the hosting layer — see HOW-TO-UPLOAD-FEATURES.txt.
 * ------------------------------------------------------------------ */
(function () {
  'use strict';

  /* ================================================================ *
   *  CONFIGURATION — edit these three values
   * ================================================================ */
  var CONFIG = {

    /* 'allowlist' : no backend. Requests are emailed to you by a form
     *               service; you approve by pasting one line into
     *               assets/js/data/access/approved.js and committing.
     * 'endpoint'  : Google Apps Script backend. Requests are emailed to
     *               you with working Approve and Refuse links, and the
     *               approved list lives in your Google Sheet, not in
     *               this public repository.
     */
    MODE: 'allowlist',

    /* MODE 'allowlist' — your FormSubmit endpoint. Create one free at
     * formsubmit.co, use the ALIAS form so your address is not
     * published in this file. Looks like:
     *   https://formsubmit.co/ajax/a1b2c3d4e5f6...
     */
    FORM_ENDPOINT: 'https://formsubmit.co/ajax/REPLACE_WITH_YOUR_FORMSUBMIT_ALIAS',

    /* MODE 'endpoint' — your deployed Apps Script web app URL, ending
     * in /exec. Ignored when MODE is 'allowlist'.
     */
    ENDPOINT: ''
  };
  /* ================================================================ */

  var SESSION_KEY = 'pmm.access.session';
  var PENDING_KEY = 'pmm.access.pending';
  var SITE = 'MedPG Module';

  /* ---------------------------------------------------------------- *
   * Hide the application immediately, before it paints.
   * ---------------------------------------------------------------- */
  var hider = document.createElement('style');
  hider.id = 'pmm-gate-hide';
  hider.textContent = '#app,#modal-root{display:none!important}';
  (document.head || document.documentElement).appendChild(hider);

  function reveal() {
    var h = document.getElementById('pmm-gate-hide');
    if (h && h.parentNode) h.parentNode.removeChild(h);
    var g = document.getElementById('pmm-gate');
    if (g && g.parentNode) g.parentNode.removeChild(g);
    document.documentElement.style.overflow = '';
  }

  /* ---------------------------------------------------------------- *
   * Helpers
   * ---------------------------------------------------------------- */
  function normName(s) {
    return String(s || '').replace(/\s+/g, ' ').trim().toLowerCase();
  }

  function sha256(text) {
    if (!window.crypto || !crypto.subtle || !crypto.subtle.digest) {
      return Promise.reject(new Error('insecure-context'));
    }
    var bytes = new TextEncoder().encode(text);
    return crypto.subtle.digest('SHA-256', bytes).then(function (buf) {
      var a = Array.prototype.slice.call(new Uint8Array(buf));
      return a.map(function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
    });
  }

  function validEmail(e) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(e || '').trim());
  }

  function readJSON(key) {
    try { var r = localStorage.getItem(key); return r ? JSON.parse(r) : null; }
    catch (e) { return null; }
  }
  function writeJSON(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
  }
  function drop(key) {
    try { localStorage.removeItem(key); } catch (e) {}
  }

  function esc(t) {
    return String(t).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function inAllowlist(hash) {
    var list = (window.PMM && PMM.approved) || null;
    if (!list) return null;                    /* list failed to load */
    return list.indexOf(hash) !== -1;
  }

  /* ---------------------------------------------------------------- *
   * Styles
   * ---------------------------------------------------------------- */
  var CSS =
    '#pmm-gate{position:fixed;inset:0;z-index:99999;display:flex;align-items:center;justify-content:center;' +
    'padding:1.25rem;background:#0d1117;color:#e6edf3;overflow:auto;' +
    'font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}' +
    '#pmm-gate .gbox{width:100%;max-width:27rem;background:#161b22;border:1px solid #30363d;border-radius:.8rem;padding:1.6rem 1.5rem}' +
    '#pmm-gate h2{margin:0 0 .3rem;font-size:1.22rem;letter-spacing:-.01em}' +
    '#pmm-gate .sub{margin:0 0 1.15rem;font-size:.9rem;color:#9aa7b4}' +
    '#pmm-gate label{display:block;margin:.85rem 0 .3rem;font-size:.82rem;font-weight:600;color:#c3ccd6}' +
    '#pmm-gate input{width:100%;box-sizing:border-box;padding:.6rem .7rem;font:inherit;font-size:.95rem;' +
    'background:#0d1117;color:#e6edf3;border:1px solid #30363d;border-radius:.45rem}' +
    '#pmm-gate input:focus{outline:none;border-color:#4b8bf4;box-shadow:0 0 0 3px rgba(75,139,244,.22)}' +
    '#pmm-gate button.go{width:100%;margin-top:1.15rem;padding:.65rem;font:inherit;font-size:.95rem;font-weight:600;' +
    'cursor:pointer;background:#2459b8;color:#fff;border:0;border-radius:.45rem}' +
    '#pmm-gate button.go:hover{background:#2d68d2}' +
    '#pmm-gate button.go[disabled]{opacity:.55;cursor:default}' +
    '#pmm-gate .alt{margin:1rem 0 0;font-size:.85rem;text-align:center;color:#9aa7b4}' +
    '#pmm-gate .alt a{color:#79b0ff;cursor:pointer;text-decoration:underline}' +
    '#pmm-gate .msg{margin:.95rem 0 0;padding:.6rem .7rem;font-size:.86rem;border-radius:.45rem;line-height:1.45}' +
    '#pmm-gate .msg.bad{background:#3d1d1f;border:1px solid #6e2b2e;color:#ffc9cb}' +
    '#pmm-gate .msg.ok{background:#12301f;border:1px solid #1f6135;color:#a9e8bf}' +
    '#pmm-gate .msg.wait{background:#302a12;border:1px solid #6b5a1f;color:#ecdba3}' +
    '#pmm-gate .foot{margin:1.2rem 0 0;padding-top:.9rem;border-top:1px solid #30363d;font-size:.76rem;color:#71808f;text-align:center}';

  var st = document.createElement('style');
  st.textContent = CSS;
  (document.head || document.documentElement).appendChild(st);

  /* ---------------------------------------------------------------- *
   * Gate UI
   * ---------------------------------------------------------------- */
  var gate = null, view = 'signin', busy = false;

  function host() {
    if (!gate) {
      gate = document.createElement('div');
      gate.id = 'pmm-gate';
      document.body.appendChild(gate);
      document.documentElement.style.overflow = 'hidden';
    }
    return gate;
  }

  function render(msg, kind) {
    var pend = readJSON(PENDING_KEY);
    var body;

    if (view === 'request') {
      body =
        '<h2>Request access</h2>' +
        '<p class="sub">' + SITE + ' is a private study site. Enter your details and the owner will be asked to approve you.</p>' +
        '<label for="g-name">Full name</label>' +
        '<input id="g-name" type="text" autocomplete="name" placeholder="e.g. Sita Sharma" spellcheck="false">' +
        '<label for="g-mail">Email address</label>' +
        '<input id="g-mail" type="email" autocomplete="email" placeholder="you@example.com" spellcheck="false">' +
        '<button class="go" id="g-send">Send request</button>' +
        '<p class="alt">Already approved? <a id="g-to-signin">Sign in with your name</a></p>';
    } else {
      body =
        '<h2>Sign in</h2>' +
        '<p class="sub">Enter the full name you were approved under.</p>' +
        '<label for="g-name">Full name</label>' +
        '<input id="g-name" type="text" autocomplete="name" placeholder="Your full name" spellcheck="false">' +
        '<button class="go" id="g-in">Continue</button>' +
        '<p class="alt">First time here? <a id="g-to-request">Request access</a></p>';
    }

    if (!msg && pend && view === 'signin') {
      msg = 'Your request for <strong>' + esc(pend.name) + '</strong> was sent on ' +
        esc(new Date(pend.at).toLocaleDateString()) +
        '. You will be able to sign in with your name once it is approved.';
      kind = 'wait';
    }

    host().innerHTML =
      '<div class="gbox">' + body +
        (msg ? '<p class="msg ' + (kind || 'bad') + '">' + msg + '</p>' : '') +
        '<p class="foot">' + SITE + ' · private study site</p>' +
      '</div>';

    var first = gate.querySelector('input');
    if (first) try { first.focus(); } catch (e) {}
    wire();
  }

  function wire() {
    var g = gate;
    function on(id, fn) { var el = g.querySelector('#' + id); if (el) el.addEventListener('click', fn); }

    on('g-to-request', function () { view = 'request'; render(); });
    on('g-to-signin', function () { view = 'signin'; render(); });
    on('g-in', doSignIn);
    on('g-send', doRequest);

    g.querySelectorAll('input').forEach(function (el) {
      el.addEventListener('keydown', function (ev) {
        if (ev.key === 'Enter') {
          ev.preventDefault();
          if (view === 'request') doRequest(); else doSignIn();
        }
      });
    });
  }

  function setBusy(on, label) {
    busy = on;
    var b = gate && (gate.querySelector('#g-in') || gate.querySelector('#g-send'));
    if (b) { b.disabled = on; if (on && label) b.textContent = label; }
  }

  /* ---------------------------------------------------------------- *
   * Sign in
   * ---------------------------------------------------------------- */
  function doSignIn() {
    if (busy) return;
    var el = gate.querySelector('#g-name');
    var name = el ? el.value : '';
    if (normName(name).length < 3) {
      render('Please type your full name as it was approved.', 'bad');
      return;
    }
    setBusy(true, 'Checking…');

    sha256(normName(name)).then(function (hash) {
      if (CONFIG.MODE === 'endpoint') return remoteCheck(name, hash);

      var ok = inAllowlist(hash);
      if (ok === null) {
        render('The approved-user list could not be loaded, so access cannot be checked. ' +
          'Please tell the site owner that <code>approved.js</code> is missing.', 'bad');
        setBusy(false);
        return;
      }
      if (!ok) {
        setBusy(false);
        var pend = readJSON(PENDING_KEY);
        if (pend && pend.hash === hash) {
          render('This name is not approved yet. Your request was already sent — ' +
            'you will be able to sign in once the owner approves it.', 'wait');
        } else {
          render('This name is not on the approved list. If you have not asked for ' +
            'access yet, use <strong>Request access</strong> below.', 'bad');
        }
        return;
      }
      grant(name, hash);
    }).catch(function (err) {
      setBusy(false);
      render(err && err.message === 'insecure-context'
        ? 'This page must be opened over <strong>https</strong> for sign-in to work.'
        : 'Sign-in could not be completed. Please check your connection and try again.', 'bad');
    });
  }

  function remoteCheck(name, hash) {
    return post({ action: 'check', name: normName(name) }).then(function (r) {
      setBusy(false);
      if (r && r.status === 'approved') { grant(name, hash); return; }
      if (r && r.status === 'pending') {
        render('Your request is still waiting for approval.', 'wait');
        return;
      }
      if (r && r.status === 'denied') {
        render('Access for this name was declined.', 'bad');
        return;
      }
      render('This name is not approved. Use <strong>Request access</strong> below.', 'bad');
    });
  }

  function grant(name, hash) {
    writeJSON(SESSION_KEY, {
      name: String(name).replace(/\s+/g, ' ').trim(),
      hash: hash,
      at: Date.now()
    });
    drop(PENDING_KEY);
    reveal();
  }

  /* ---------------------------------------------------------------- *
   * Request access
   * ---------------------------------------------------------------- */
  function doRequest() {
    if (busy) return;
    var n = gate.querySelector('#g-name'), m = gate.querySelector('#g-mail');
    var name = n ? n.value : '', mail = m ? m.value : '';

    if (normName(name).length < 3) { render('Please enter your full name.', 'bad'); return; }
    if (!validEmail(mail)) { render('Please enter a valid email address.', 'bad'); return; }

    setBusy(true, 'Sending…');

    sha256(normName(name)).then(function (hash) {
      var clean = String(name).replace(/\s+/g, ' ').trim();
      var payload = {
        action: 'request',
        site: SITE,
        name: clean,
        email: String(mail).trim(),
        name_hash: hash,
        approve_line: "    /* " + clean + " — " + String(mail).trim() + " */\n    '" + hash + "',",
        requested_at: new Date().toISOString(),
        _subject: SITE + ' — access request from ' + clean
      };

      var url = CONFIG.MODE === 'endpoint' ? CONFIG.ENDPOINT : CONFIG.FORM_ENDPOINT;
      if (!url || url.indexOf('REPLACE_WITH') !== -1) {
        setBusy(false);
        render('This site is not finished being set up: the owner has not yet connected ' +
          'the access-request address. Please contact them directly.', 'bad');
        return;
      }

      return post(payload).then(function () {
        writeJSON(PENDING_KEY, { name: clean, hash: hash, at: Date.now() });
        setBusy(false);
        view = 'signin';
        render('Request sent. The owner has been emailed. Once approved, come back and ' +
          'sign in with the name <strong>' + esc(clean) + '</strong> — you will not need ' +
          'your email address again.', 'ok');
      });
    }).catch(function (err) {
      setBusy(false);
      render(err && err.message === 'insecure-context'
        ? 'This page must be opened over <strong>https</strong> for requests to work.'
        : 'The request could not be sent. Please check your connection and try again.', 'bad');
    });
  }

  function post(payload) {
    var url = CONFIG.MODE === 'endpoint' ? CONFIG.ENDPOINT : CONFIG.FORM_ENDPOINT;
    return fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(payload)
    }).then(function (res) {
      return res.json().catch(function () { return {}; });
    });
  }

  /* ---------------------------------------------------------------- *
   * Boot
   * ---------------------------------------------------------------- */
  function boot() {
    var sess = readJSON(SESSION_KEY);

    if (sess && sess.hash) {
      if (CONFIG.MODE === 'allowlist') {
        var ok = inAllowlist(sess.hash);
        /* If the list failed to load, keep the existing session rather
           than locking out someone who was already approved. */
        if (ok === null || ok) { reveal(); return; }
        drop(SESSION_KEY);           /* access was withdrawn */
      } else {
        reveal();                     /* endpoint mode re-checks on sign-in */
        return;
      }
    }

    view = readJSON(PENDING_KEY) ? 'signin' : 'signin';
    render();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  /* ---------------------------------------------------------------- *
   * Owner helpers, available in the browser console
   * ---------------------------------------------------------------- */
  PMM.access = {
    whoami: function () { var s = readJSON(SESSION_KEY); return s ? s.name : null; },
    signOut: function () { drop(SESSION_KEY); drop(PENDING_KEY); location.reload(); },
    hashOf: function (name) { return sha256(normName(name)); }
  };
})();
