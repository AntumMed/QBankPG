/* ------------------------------------------------------------------ *
 * Practice blocks — choose a block of 20–100 questions for practice,
 * drawn from the selected chapters or at random across all subjects.
 *
 * Self-contained add-on. It does not modify any existing file: it
 * wraps PMM.engine.pool and PMM.engine.create, and injects its panel
 * into the practice setup page when that page is on screen.
 * ------------------------------------------------------------------ */
(function () {
  'use strict';
  if (!window.PMM || !PMM.engine) return;

  var KEY = 'pmm.practiceBlock';
  var SIZES = [20, 40, 60, 80, 100];
  var MIN = 5, MAX = 200;

  var state = { size: 0, scope: 'subject' };   /* 0 = All: existing behaviour untouched until the user picks a block */
  try {
    var raw = localStorage.getItem(KEY);
    if (raw) {
      var o = JSON.parse(raw);
      if (o && typeof o === 'object') {
        var n = parseInt(o.size, 10);
        state.size = isNaN(n) ? 0 : Math.max(0, Math.min(MAX, n));
        state.scope = o.scope === 'all' ? 'all' : 'subject';
      }
    }
  } catch (e) { /* storage unavailable; defaults stand */ }

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
  }

  /* ---------------------------------------------------------------- *
   * Capture the live practice filter object.
   * ui.js renders the practice page with PMM.engine.pool(practiceState).
   * practiceState is the only filter object carrying an `order` key,
   * so that identifies it without touching ui.js internals.
   * ---------------------------------------------------------------- */
  var practiceState = null;
  var origPool = PMM.engine.pool;

  PMM.engine.pool = function (f) {
    if (f && typeof f === 'object' && Object.prototype.hasOwnProperty.call(f, 'order')) practiceState = f;
    return origPool.call(PMM.engine, f);
  };

  function allSubjectPool(st) {
    return origPool.call(PMM.engine, {
      chapters: 'all',
      style: st ? st.style : 'all',
      status: st ? st.status : 'all',
      types: st ? st.types : []
    });
  }

  /* Bank position of every question, for re-sorting a random sample. */
  var posIndex = null, posSize = -1;
  function bankPos(q) {
    if (posIndex === null || posSize !== PMM.questions.length) {
      posIndex = {}; posSize = PMM.questions.length;
      for (var i = 0; i < PMM.questions.length; i++) posIndex[PMM.questions[i].id] = i;
    }
    return posIndex[q.id];
  }

  /* ---------------------------------------------------------------- *
   * Apply the block to a new practice session.
   * ---------------------------------------------------------------- */
  var origCreate = PMM.engine.create;

  PMM.engine.create = function (opts) {
    if (!opts || opts.mode !== 'practice') return origCreate.call(PMM.engine, opts);

    var st = practiceState;
    var qs = opts.questions || [];
    var label = opts.label || '';

    if (state.scope === 'all') {
      var wide = allSubjectPool(st);
      if (wide.length) { qs = wide; label = 'All subjects'; }
    }

    if (state.size > 0 && qs.length > state.size) {
      /* Sample at random so each sitting is a different block, then put
         the sample back into chapter order unless Shuffled was chosen. */
      var picked = PMM.engine.shuffle(qs).slice(0, state.size);
      if (!st || st.order !== 'random') {
        picked.sort(function (a, b) { return bankPos(a) - bankPos(b); });
      }
      qs = picked;
    }

    var next = {};
    for (var k in opts) if (Object.prototype.hasOwnProperty.call(opts, k)) next[k] = opts[k];
    next.questions = qs;
    next.order = 'bank';     /* ordering already decided above */
    next.count = 0;
    next.label = label + (state.size > 0 ? ' · ' + qs.length + '-question block' : '');

    return origCreate.call(PMM.engine, next);
  };

  /* ---------------------------------------------------------------- *
   * Panel injected into the practice setup page
   * ---------------------------------------------------------------- */
  var CSS =
    '.pmb-panel .pmb-row{display:grid;grid-template-columns:repeat(3,1fr);gap:.4rem;margin-bottom:.4rem}' +
    '.pmb-panel .pmb-row.two{grid-template-columns:repeat(2,1fr)}' +
    '.pmb-panel .pmb-row button{padding:.42rem .3rem;font:inherit;font-size:.86rem;' +
    'cursor:pointer;border:1px solid var(--line,#c6cdda);background:var(--surface,#fff);color:inherit;border-radius:.4rem}' +
    '.pmb-panel .pmb-row button.on{background:var(--accent,#2459b8);border-color:var(--accent,#2459b8);color:#fff;font-weight:600}' +
    '.pmb-panel .pmb-custom input{width:100%;box-sizing:border-box;padding:.42rem .5rem;font:inherit;font-size:.86rem;' +
    'border:1px solid var(--line,#c6cdda);border-radius:.4rem;background:var(--surface,#fff);color:inherit}' +
    '.pmb-panel .pmb-note{margin:.5rem 0 0;font-size:.82rem;opacity:.75;line-height:1.35}';

  try {
    var s = document.createElement('style');
    s.textContent = CSS;
    document.head.appendChild(s);
  } catch (e) { /* styling is cosmetic only */ }

  function esc(t) {
    return String(t).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function onPracticeSetup() {
    return location.hash.indexOf('#/practice') === 0 &&
      !!document.querySelector('[data-action="start-practice"]');
  }

  function available() {
    var st = practiceState;
    if (state.scope === 'all') return allSubjectPool(st).length;
    if (!st || !st.chapters || !st.chapters.length) return 0;
    return origPool.call(PMM.engine, st).length;
  }

  function sizeButtons() {
    var out = '', custom = state.size > 0 && SIZES.indexOf(state.size) === -1;
    out += '<button data-pmb="size" data-v="0" class="' + (state.size === 0 ? 'on' : '') + '">All</button>';
    for (var i = 0; i < SIZES.length; i++) {
      out += '<button data-pmb="size" data-v="' + SIZES[i] + '" class="' + (state.size === SIZES[i] ? 'on' : '') + '">' + SIZES[i] + '</button>';
    }
    return '<div class="pmb-row">' + out + '</div>' +
      '<div class="pmb-custom">' +
      '<input id="pmb-n" type="number" min="' + MIN + '" max="' + MAX + '" step="5" placeholder="Custom number, e.g. 35"' +
      (custom ? ' value="' + state.size + '"' : '') + '></div>';
  }

  function panelHTML() {
    var avail = available();
    var n = state.size > 0 ? Math.min(state.size, avail) : avail;
    var note;
    if (!avail) {
      note = state.scope === 'all'
        ? 'No questions match the current filters.'
        : 'Select at least one chapter, or draw from all subjects.';
    } else if (state.size > 0) {
      note = 'This block: <strong>' + n + '</strong> of ' + avail.toLocaleString() +
        ' available, sampled at random so each sitting differs.';
    } else {
      note = 'The whole selection: <strong>' + avail.toLocaleString() + '</strong> questions.';
    }

    return '<div class="panel pmb-panel">' +
      '<h3>Block size</h3>' +
      sizeButtons() +
      '<label class="field-label">Draw from</label>' +
      '<div class="pmb-row two">' +
        '<button data-pmb="scope" data-v="subject" class="' + (state.scope === 'subject' ? 'on' : '') + '">Selected chapters</button>' +
        '<button data-pmb="scope" data-v="all" class="' + (state.scope === 'all' ? 'on' : '') + '">All subjects</button>' +
      '</div>' +
      '<p class="pmb-note">' + note + '</p>' +
    '</div>';
  }

  function startLabel() {
    var btn = document.querySelector('[data-action="start-practice"]');
    if (!btn) return;
    var avail = available();
    if (state.size > 0 && avail) {
      btn.textContent = 'Start ' + Math.min(state.size, avail) + '-question block';
    } else {
      btn.textContent = 'Start practice';
    }
    /* With All subjects the chapter picker no longer gates the start. */
    if (state.scope === 'all' && avail) btn.removeAttribute('disabled');
  }

  var injecting = false;

  function inject() {
    if (injecting || !onPracticeSetup()) return;
    if (document.querySelector('.pmb-panel')) { startLabel(); return; }
    var startPanel = document.querySelector('.start-panel');
    if (!startPanel || !startPanel.parentNode) return;
    injecting = true;
    try {
      var holder = document.createElement('div');
      holder.innerHTML = panelHTML();
      startPanel.parentNode.insertBefore(holder.firstChild, startPanel);
      startLabel();
    } finally { injecting = false; }
  }

  function refresh() {
    var old = document.querySelector('.pmb-panel');
    if (old && old.parentNode) old.parentNode.removeChild(old);
    inject();
  }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest ? ev.target.closest('[data-pmb]') : null;
    if (!b) return;
    ev.preventDefault();
    ev.stopPropagation();
    var kind = b.getAttribute('data-pmb'), v = b.getAttribute('data-v');
    if (kind === 'size') state.size = parseInt(v, 10) || 0;
    else if (kind === 'scope') state.scope = v === 'all' ? 'all' : 'subject';
    save();
    refresh();
  }, true);

  document.addEventListener('change', function (ev) {
    if (!ev.target || ev.target.id !== 'pmb-n') return;
    var n = parseInt(ev.target.value, 10);
    if (!isNaN(n)) { state.size = Math.max(MIN, Math.min(MAX, n)); save(); refresh(); }
  });

  function watch() {
    inject();
    var app = document.getElementById('app');
    if (!app || !window.MutationObserver) return;
    var pending = false;
    new MutationObserver(function () {
      if (pending) return;
      pending = true;
      setTimeout(function () { pending = false; inject(); }, 0);
    }).observe(app, { childList: true, subtree: true });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', watch);
  else watch();

  PMM.practiceBlocks = { state: state, refresh: refresh };
})();
