# MedPG Module

A question-bank–style web app for practising **high-yield MCQs** for **postgraduate (PG) entrance examinations** and the **USMLE Step 2 CK**. You choose a subject first, then practise or take timed tests from its chapters.

| Subject | Chapters | Questions | Main references |
|---|---|---|---|
| **Pediatrics** | 24 | 1,559 | Nelson 21e, Ghai Essential Pediatrics, First Aid Step 2 CK, current guidelines |
| **Diseases of Ear, Nose and Throat** | 22 | 639 | Dhingra's Diseases of Ear, Nose and Throat & Head and Neck Surgery (7e); clinical methods from Wakode's *Clinical Methods in ENT* |
| **Total** | 46 | **2,198** | |

It is a static website (plain HTML, CSS and JavaScript, with no build step and no dependencies), so it runs on **GitHub Pages**, any static host, or locally by opening `index.html`.

---

## Features

| Area | What it does |
|---|---|
| **Welcome screen** | Opens with the **MEDPG MODULE** tile, which leads to subject selection. |
| **Subjects** | Pick **Pediatrics**, **Diseases of Ear, Nose and Throat**, or **Mix all subjects**. Your choice is remembered. You can switch subjects from the Modes page or from the subject switcher on the Practice and Test setup screens. |
| **Practice Mode** | Untimed tutor mode. Pick any chapters. Each answer is marked correct or incorrect at once, and the explanation panel appears below the question: explanation (with diagrams where useful), *how to approach*, *high-yield points* and references. |
| **Test Mode** | Timed at **90 seconds per question**, with **20–50 questions** per block. Questions come from the chapters you choose or at random from the current subject. There are two timer styles: **block timer** (90 s × N, move freely between questions) or **strict 90 s per question** (auto-advances, no going back). |
| **Pictorial questions** | Eardrums, audiograms, tympanograms, BERA, lateral nasal wall, Little's area, OMC, Le Fort lines, Ohngren's line, laryngoscopic views, neck X-rays, tracheostomy, neck levels, plus pediatric chest X-ray silhouettes, double bubble and growth charts. 71 original SVG diagrams in all. |
| **Results** | Score ring, correct/incorrect/omitted counts, time used, a by-chapter table and a per-question breakdown. |
| **Review** | *Review mistakes* (incorrect + omitted) or *review all*, with full explanations. Any row in the breakdown opens that question. |
| **Exam-style interface** | Navy top and bottom bars, numbered item list, mark/flag, strike-out of options, lab-values panel, font size, night mode and keyboard shortcuts. Above each question only the mode (Practice/Test) and exam style (USMLE Step 2 CK / PG Entrance) are shown, so no labels give away the answer. Chapter and topic appear in the explanation. |
| **Progress** | Per-question statistics, marked questions, block history and resume after refresh, all saved in the browser's `localStorage`. Performance is grouped by subject. |
| **Filters** | Question style (Step 2 CK / PG), question type, status (unused / incorrect / marked) and order. |

### Keyboard shortcuts (question screen)

`A`–`E` or `1`–`5` select an answer · `→` / `N` next · `←` / `P` previous · `M` mark · `Esc` closes dialogs.

---

## Content

### Pediatrics
- **24 chapters** in three sections (General Pediatrics, Neonatology, Systemic Pediatrics), with yield ratings.
- USMLE-style clinical vignettes (5 options) and PG-style one-liners (4 options).
- Guidelines cited include AHA/AAP 2025 resuscitation (NRP 9th ed.), GINA 2025, WHO 2023 wasting/nutritional oedema, ISPAD 2022 DKA, AAP 2022 hyperbilirubinemia, AAP 2021 febrile infant, AHA 2024 Kawasaki, IPNA 2020 nephrotic syndrome, ASH 2019 ITP and WHO 2022 pediatric TB.

### Diseases of Ear, Nose and Throat
- **22 chapters** in four sections (Ear; Nose and Paranasal Sinuses; Oral Cavity, Pharynx and Neck; Larynx, Airway and Operative ENT), following Dhingra's chapter structure. Yield ratings reflect how often each area appears in past PG papers.
- Covers must-know anatomy and physiology, clinical examination and its interpretation (tuning forks, otoscopy, laryngoscopy), audiological and radiological report interpretation, investigation of choice, management, complications and severity grading (House–Brackmann, Chandler, Cotton–Myer, TNM, Le Fort and others).

### Question types (both subjects, filterable)

| Type | What it asks |
|---|---|
| Diagnosis | Vignettes with distracting details; name the diagnosis |
| Next best step | What to do next in management or work-up |
| Investigation of choice | The single best test |
| Treatment of choice | Drug, dose, procedure or guideline-based therapy |
| Complications | What can go wrong, and when |
| Severity / classification | Staging, grading and classification systems |
| Etiology / pathogenesis | Cause, organism, gene or mechanism |
| High-yield facts | Rapid-recall one-liners |

All questions and diagrams are **written from scratch**. Past-paper collections were used only to see which facts are tested most often; no MCQ text is copied from any book.

> For self-assessment only. This is not a substitute for clinical judgment or for the latest local guidelines.

---

## Project structure

```
medpg-module/
├── index.html                  # entry point (loads scripts in order)
├── assets/
│   ├── css/styles.css          # all styles (light + night theme, responsive)
│   └── js/
│       ├── pmm.js              # namespace, subjects, figures, question registration, option ordering
│       ├── store.js            # localStorage persistence (with in-memory fallback)
│       ├── engine.js           # pools, sessions, scoring (no DOM)
│       ├── ui.js               # all views + event handling
│       ├── app.js              # bootstrap + hash router
│       └── data/
│           ├── chapters.js     # Pediatrics subject + 24-chapter map
│           ├── labs.js         # lab reference values panel
│           ├── figures/        # figures-ent.js, figures-peds.js (generated SVG)
│           ├── questions/      # Pediatrics question files
│           └── ent/
│               ├── chapters-ent.js   # ENT subject + 22-chapter map (ids 101–122)
│               └── questions/        # e01-… to e22-… ENT question files
├── tools/
│   ├── validate.js             # question-bank validator (Node, no dependencies)
│   └── figures/build_figures.py# regenerates the SVG figure files
├── docs/QUESTION_FORMAT.md     # how to write/add questions and figures
└── .github/workflows/pages.yml # CI: validate + deploy to GitHub Pages
```

Routes (hash-based, so they work on GitHub Pages without server configuration):
`#/` welcome · `#/subjects` · `#/modes` · `#/practice` · `#/test` · `#/session` · `#/results/:id` · `#/review/:id/:filter` · `#/performance`

---

## Run locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

Validate the question bank (Node 18+):

```bash
node tools/validate.js
```

---

## Deploy to GitHub Pages

1. Create a repository on GitHub and push this folder (keep the folder structure exactly as it is):
   ```bash
   git init
   git add .
   git commit -m "MedPG Module"
   git branch -M main
   git remote add origin https://github.com/<your-username>/medpg-module.git
   git push -u origin main
   ```
2. On GitHub, open **Settings → Pages → Build and deployment** and set **Source** to **GitHub Actions**.
3. The included workflow (`.github/workflows/pages.yml`) validates the question bank and publishes the site on every push to `main`.

(Alternatively, choose **Deploy from a branch → main / (root)**; the site needs no build.)

**Updating an existing site:** replace all files with the new ones, keeping the folders (`assets/js/data/ent/…`, `assets/js/data/figures/…`). If a file is missing, the page shows a list of the files it could not load. Saved progress in the browser is kept.

---

## Adding questions

See **[docs/QUESTION_FORMAT.md](docs/QUESTION_FORMAT.md)**. In short, append a row to the last file loaded for that chapter (compact format) and run `node tools/validate.js`.

---

## License

Code: MIT (see `LICENSE`). Question content © the author; for personal and educational use.
