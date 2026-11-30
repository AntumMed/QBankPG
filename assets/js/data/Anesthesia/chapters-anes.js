/*
 * Anaesthesiology — chapter map.
 * Chapter grouping and yield ratings follow how often each area is tested in
 * NEET PG (3-6 questions), INI-CET (drug pharmacology, airway, monitoring and
 * critical incidents) and the Nepal MEC PG entrance (anaesthesia = 7 of 200).
 * References point to Ajay Yadav, Short Textbook of Anesthesia (6th ed.);
 * values follow Indian practice, as that book does.
 * Chapter ids start at 301 so they never clash with Pediatrics (1-24),
 * ENT (101-122) or Forensic Medicine (201-222); `num` is shown to the user.
 * This file is self-contained: it adds the subject, its sections, its chapters
 * and a small icon style, without changing any other file of the site.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'anes', title: 'Anaesthesiology', short: 'ANES',
    blurb: 'Applied physiology and physics, the anaesthesia machine, airway, monitoring, inhalational and intravenous agents, muscle relaxants, regional blocks, critical incidents, intensive care and resuscitation.',
    refs: 'Ajay Yadav, Short Textbook of Anesthesia (6e) · high-yield topic framework · NEET PG, INI-CET and CEE MD/MS pattern'
  });

  PMM.sections.push(
    { id: 'anes-found', subject: 'anes', title: 'Foundations, Equipment and Assessment' },
    { id: 'anes-ga', subject: 'anes', title: 'General Anaesthesia and Its Drugs' },
    { id: 'anes-regional', subject: 'anes', title: 'Regional Anaesthesia and Pain' },
    { id: 'anes-clinical', subject: 'anes', title: 'Clinical Anaesthesia and Critical Care' }
  );

  var B = 'Ajay Yadav, Short Textbook of Anesthesia 6e — ';
  function ch(id, num, section, stars, title, bw) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: B + bw };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(301, 1,  'anes-found', 4, 'Applied Anatomy, Physiology and Physics', 'Applied Anatomy, Physiology and Physics'),
    ch(302, 2,  'anes-found', 5, 'The Anaesthesia Machine, Vaporizers and Breathing Circuits', 'Anesthesia Delivery Systems'),
    ch(303, 3,  'anes-found', 4, 'Airway Equipment and Supraglottic Devices', 'Equipment — Airway Management'),
    ch(304, 4,  'anes-found', 5, 'Monitoring in Anaesthesia', 'Monitoring in Anesthesia'),
    ch(305, 5,  'anes-found', 5, 'Preoperative Assessment, Fasting and Premedication', 'Preoperative Assessment and Premedication'),
    ch(306, 6,  'anes-ga', 5, 'Inhalational Agents and MAC', 'Inhalational Agents: General Principles and Individual Agents'),
    ch(307, 7,  'anes-ga', 4, 'Medical Gases, Cylinders and Oxygen Therapy', 'Gases Used in Anesthesia'),
    ch(308, 8,  'anes-ga', 5, 'Intravenous Anaesthetics', 'Intravenous Anesthetics'),
    ch(309, 9,  'anes-ga', 4, 'Opioids, Benzodiazepines and Adjuvants', 'Intravenous Anesthetics — Opioids and Alpha-2 Agonists'),
    ch(310, 10, 'anes-ga', 5, 'Muscle Relaxants and Neuromuscular Monitoring', 'Muscle Relaxants'),
    ch(311, 11, 'anes-ga', 5, 'Difficult Airway, Intubation and Rapid Sequence Induction', 'Difficult Airway Management'),
    ch(312, 12, 'anes-ga', 5, 'Perioperative Complications of General Anaesthesia', 'Perioperative Complications of General Anesthesia'),
    ch(313, 13, 'anes-regional', 5, 'Local Anaesthetics and Systemic Toxicity', 'Local Anesthetics'),
    ch(314, 14, 'anes-regional', 5, 'Spinal, Epidural and Caudal Anaesthesia', 'Central Neuraxial Blocks'),
    ch(315, 15, 'anes-regional', 3, 'Peripheral Nerve Blocks', 'Peripheral Nerve Blocks'),
    ch(316, 16, 'anes-regional', 3, 'Pain Management', 'Pain Management'),
    ch(317, 17, 'anes-clinical', 4, 'Fluids, Blood and Transfusion', 'Fluids and Blood Transfusion'),
    ch(318, 18, 'anes-clinical', 4, 'Anaesthesia in Cardiovascular and Respiratory Disease', 'Anesthesia for Cardiovascular Diseases; Respiratory Diseases'),
    ch(319, 19, 'anes-clinical', 4, 'Anaesthesia in Hepatic, Renal, Endocrine and Neuromuscular Disease', 'Anesthesia for Hepatic, Renal, Endocrinal and Neuromuscular Diseases'),
    ch(320, 20, 'anes-clinical', 5, 'Obstetric Anaesthesia', 'Anesthesia for Obstetrics'),
    ch(321, 21, 'anes-clinical', 4, 'Paediatric and Geriatric Anaesthesia', 'Pediatric Anesthesia; Geriatric Anesthesia'),
    ch(322, 22, 'anes-clinical', 3, 'Subspecialty Anaesthesia and Day-care Surgery', 'Neurosurgical, Laparoscopic, Ophthalmic, ENT, Trauma and Day-care Anesthesia'),
    ch(323, 23, 'anes-clinical', 4, 'Intensive Care, Ventilation and Shock', 'Intensive Care Management'),
    ch(324, 24, 'anes-clinical', 5, 'Cardiopulmonary Resuscitation and ACLS', 'Cardiopulmonary and Cerebral Resuscitation')
  ]);

  /* Subject-card icon (an endotracheal tube curving over a breathing trace),
     added by CSS so that no other file needs to change. */
  try {
    var icon = "url(\"data:image/svg+xml;utf8," + encodeURIComponent(
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#1d3c6e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">' +
      '<path d="M12 10h10a14 14 0 0 1 14 14v14"/><ellipse cx="17" cy="10" rx="5" ry="3.4"/>' +
      '<path d="M5 31h7l3-6 4 12 3-6h6"/></svg>') + "\")";
    var css = '[data-subject="anes"] .sc-icon svg{display:none}' +
      '[data-subject="anes"] .sc-icon{background-image:' + icon + ';background-position:center;background-size:62%;background-repeat:no-repeat}';
    var st = document.createElement('style');
    st.setAttribute('data-anes', '');
    st.appendChild(document.createTextNode(css));
    (document.head || document.documentElement).appendChild(st);
  } catch (e) { /* icon is cosmetic only */ }
})();
