/*!
 * MedPG Module — core namespace
 * Plain browser scripts (no build step) so the site runs from GitHub Pages
 * and also by double-clicking index.html.
 */
(function () {
  'use strict';

  var PMM = (window.PMM = window.PMM || {});

  PMM.version = '2.0.0';
  PMM.appName = 'MedPG Module';
  PMM.subjects = [];   // { id, title, short, blurb, refs }
  PMM.sections = [];   // { id, subject, title }
  PMM.figures = {};    // name -> SVG/HTML string, used as {{fig:name}} in question text
  PMM.chapters = [];
  PMM.questions = [];
  PMM.labs = [];

  /** Time allowed per question in Test Mode (seconds). */
  PMM.SECONDS_PER_QUESTION = 90;
  PMM.TEST_MIN = 20;
  PMM.TEST_MAX = 50;

  /* ---- deterministic option order --------------------------------------
   * Answer choices are displayed in a fixed pseudo-random order derived from
   * the question ID, so the correct letter is evenly spread across A–E and
   * never depends on how a question was typed. The order is identical on
   * every load (saved answers stay valid). Options that form a natural
   * sequence (numbers, ages, doses) keep their authored order; a question can
   * also opt out with `keepOrder: true`.
   */
  function hashString(str) {
    var h = 2166136261;
    for (var i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return h >>> 0;
  }

  function seededRandom(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function looksOrdered(opts) {
    var numeric = opts.filter(function (o) {
      return /^\s*(&lt;|&gt;|<|>|≤|≥)?\s*\d/.test(o);
    }).length;
    return numeric >= Math.ceil(opts.length * 0.75);
  }

  function arrange(q, id) {
    if (q.keepOrder || looksOrdered(q.opts)) return q;
    var rnd = seededRandom(hashString(id));
    var order = q.opts.map(function (_, i) { return i; });
    for (var i = order.length - 1; i > 0; i--) {
      var j = Math.floor(rnd() * (i + 1));
      var t = order[i]; order[i] = order[j]; order[j] = t;
    }
    var out = Object.assign({}, q);
    out.opts = order.map(function (k) { return q.opts[k]; });
    out.ans = order.indexOf(q.ans);
    return out;
  }

  PMM._arrange = arrange; // exposed for the validator

  /* ---- question types ---------------------------------------------------- */
  PMM.qtypes = [
    { id: 'dx',   label: 'Diagnosis' },
    { id: 'next', label: 'Next best step' },
    { id: 'inv',  label: 'Investigation of choice' },
    { id: 'tx',   label: 'Treatment of choice' },
    { id: 'comp', label: 'Complications' },
    { id: 'sev',  label: 'Severity / classification' },
    { id: 'etio', label: 'Etiology / pathogenesis' },
    { id: 'fact', label: 'High-yield facts' }
  ];
  PMM.qtypeLabel = function (id) {
    for (var i = 0; i < PMM.qtypes.length; i++) if (PMM.qtypes[i].id === id) return PMM.qtypes[i].label;
    return 'High-yield facts';
  };

  /** Best-guess type for questions written without an explicit one. */
  function inferType(stem) {
    // Classify from the question line only (the last paragraph, or the last sentence),
    // so words in the case description ("Tanner stage", "risk of") do not mislead.
    var paras = String(stem).split(/<\/p>\s*<p[^>]*>/i);
    var t = paras[paras.length - 1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();
    var sentences = t.split(/(?<=[.!])\s+(?=[a-z0-9])/);
    var last = sentences[sentences.length - 1];
    if (last.length < 25 && sentences.length > 1) last = sentences.slice(-2).join(' ');
    if (/next (best )?step|most appropriate (initial |immediate )?(next )?(step|action)|first step|immediate step/.test(last)) {
      return /test|diagnos|investigation|confirm|evaluation/.test(last) ? 'inv' : 'next';
    }
    if (/investigation|test (of choice|to confirm)|confirm the diagnosis|best test|diagnostic test|imaging|which test|initial test/.test(last)) return 'inv';
    if (/defined as|definition|criteria|classified|classification|stage of|grade of|severity/.test(last)) return 'sev';
    if (/treatment|therapy|management|managed|prophylaxis|drug of choice|antibiotic|should be given|dose/.test(last)) return 'tx';
    if (/complication|sequela|risk of|watch for|screened for/.test(last)) return 'comp';
    if (/classif|severity|stage|grade|categor|definition|defined as|criteria/.test(last)) return 'sev';
    if (/characteristic of which|which (lesion|condition|disorder|syndrome|disease)\b/.test(last)) return 'dx';
    if (/cause|etiolog|organism|gene|mutation|mechanism|deficien|inheritance|pathogen|lesion/.test(last)) return 'etio';
    if (/diagnosis|most likely (condition|disorder)/.test(last)) return 'dx';
    return 'fact';
  }

  var chapterCount = {};

  /* ---- figures ------------------------------------------------------------
   * Question text may contain {{fig:name}} (or {{fig:name|Caption}}); it is
   * replaced by the drawing registered in PMM.figures[name]. Figure files must
   * load before the question files that use them.
   */
  PMM.missingFigures = [];
  function expandFigures(html) {
    if (typeof html !== 'string' || html.indexOf('{{fig:') === -1) return html;
    return html.replace(/\{\{fig:([\w-]+)(?:\|([^}]*))?\}\}/g, function (_, name, cap) {
      var svg = PMM.figures[name];
      if (!svg) { PMM.missingFigures.push(name); return ''; }
      return '<figure class="qfig">' + svg + (cap ? '<figcaption>' + cap + '</figcaption>' : '') + '</figure>';
    });
  }
  PMM.expandFigures = expandFigures;

  function register(chapterId, q) {
    chapterCount[chapterId] = (chapterCount[chapterId] || 0) + 1;
    var id = 'C' + String(chapterId).padStart(2, '0') + '-' + String(chapterCount[chapterId]).padStart(3, '0');
    if (!q.type) q.type = inferType(q.stem);
    q.stem = expandFigures(q.stem);
    q.exp = expandFigures(q.exp);
    q.app = expandFigures(q.app);
    PMM.questions.push(Object.assign({ id: id, ch: chapterId }, arrange(q, id)));
  }

  /**
   * Register questions of one chapter (object format — see docs/QUESTION_FORMAT.md).
   * IDs continue across files of the same chapter ("C13-004"), in script order,
   * so always APPEND new questions (in a later file or at the end of a file).
   * Never refer to options by letter — display order is set by arrange().
   */
  PMM.addQuestions = function (chapterId, list) {
    list.forEach(function (q) { register(chapterId, q); });
  };

  /**
   * Compact (positional) format used by the larger chapter banks:
   *   [exam, type, stem, options, answerIndex, explanation, approach, highYield, ref?]
   *   exam: 'U' (Step 2 CK vignette) | 'P' (PG one-liner) | 'B' (both)
   *   options / highYield: arrays, or one string separated by '|'
   */
  var EXAM = { U: 'USMLE', P: 'PG', B: 'Both' };
  function split(v) {
    if (Array.isArray(v)) return v;
    return String(v || '').split('|').map(function (x) { return x.trim(); }).filter(Boolean);
  }
  PMM.addQ = function (chapterId, rows) {
    rows.forEach(function (r) {
      register(chapterId, {
        exam: EXAM[r[0]] || r[0], type: r[1], stem: /^\s*<p>/.test(r[2]) ? r[2] : '<p>' + r[2] + '</p>', opts: split(r[3]), ans: r[4],
        exp: r[5], app: r[6], hy: split(r[7]), ref: r[8] || ''
      });
    });
  };

  /** Reference shown when a question has none of its own. */
  PMM.defaultRef = function (chapterId) {
    var c = PMM.getChapter(chapterId);
    if (!c) return '';
    if (c.ref) return c.ref;
    return 'Nelson Textbook of Pediatrics 21e, ' + c.nelson + '; Ghai Essential Pediatrics, ' + c.ghai;
  };

  /* ---- subjects ------------------------------------------------------------ */
  PMM.getSubject = function (id) {
    for (var i = 0; i < PMM.subjects.length; i++) if (PMM.subjects[i].id === id) return PMM.subjects[i];
    return null;
  };
  /** Subject id of a chapter (via its section). */
  PMM.subjectOf = function (chapterId) {
    var c = PMM.getChapter(chapterId);
    if (!c) return null;
    for (var i = 0; i < PMM.sections.length; i++) if (PMM.sections[i].id === c.section) return PMM.sections[i].subject;
    return null;
  };
  /** Chapters of one subject ('all' = every chapter). */
  PMM.chaptersOf = function (subjectId) {
    if (!subjectId || subjectId === 'all') return PMM.chapters.slice();
    return PMM.chapters.filter(function (c) { return PMM.subjectOf(c.id) === subjectId; });
  };
  PMM.sectionsOf = function (subjectId) {
    if (!subjectId || subjectId === 'all') return PMM.sections.slice();
    return PMM.sections.filter(function (s) { return s.subject === subjectId; });
  };

  PMM.getChapter = function (id) {
    for (var i = 0; i < PMM.chapters.length; i++) {
      if (PMM.chapters[i].id === id) return PMM.chapters[i];
    }
    return null;
  };

  PMM.getQuestion = function (id) {
    if (!PMM._qIndex || PMM._qIndexSize !== PMM.questions.length) {
      PMM._qIndex = {};
      PMM.questions.forEach(function (q) { PMM._qIndex[q.id] = q; });
      PMM._qIndexSize = PMM.questions.length;
    }
    return PMM._qIndex[id] || null;
  };
})();
