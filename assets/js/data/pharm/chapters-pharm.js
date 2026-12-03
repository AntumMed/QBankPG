/*
 * Pharmacology — chapter map.
 * Weighting follows the emphasis marked in Review of Pharmacology, whose
 * contents rates General Pharmacology, Cardiovascular, Endocrinology, CNS,
 * Haematology and Chemotherapy B (specific antimicrobials) as the heaviest
 * areas, with Kidney, Respiratory, GI and Miscellaneous lighter.
 * First Aid for the USMLE Step 1 decides what is treated as must-know.
 * Katzung, Basic and Clinical Pharmacology is the reference for mechanism.
 * Chapter ids start at 501 so they never clash with Pediatrics (1-24),
 * ENT (101-122), Forensic Medicine (201-222), Anaesthesiology (301-324)
 * or Pathology (401-429).
 * This file is self-contained: it adds the subject, its sections, its chapters
 * and a small icon style, without changing any other file of the site.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'pharm', title: 'Pharmacology', short: 'PHARM',
    blurb: 'Pharmacokinetics and pharmacodynamics, the autonomic nervous system, cardiovascular, renal and haematological drugs, the central nervous system, endocrine agents and the whole of chemotherapy, with original schematic diagrams of curves, cascades and drug targets.',
    refs: 'Katzung, Basic and Clinical Pharmacology · Review of Pharmacology for exam weighting · First Aid for the USMLE Step 1 for high-yield emphasis · INI-CET and USMLE Step 1 pattern'
  });

  PMM.sections.push(
    { id: 'pharm-general', subject: 'pharm', title: 'General Pharmacology' },
    { id: 'pharm-ans', subject: 'pharm', title: 'Autonomic Nervous System and Autacoids' },
    { id: 'pharm-cvs', subject: 'pharm', title: 'Cardiovascular, Renal, Blood and Visceral Systems' },
    { id: 'pharm-cns', subject: 'pharm', title: 'Central Nervous System' },
    { id: 'pharm-chemo', subject: 'pharm', title: 'Endocrine Pharmacology and Chemotherapy' }
  );

  var B = 'Katzung, Basic and Clinical Pharmacology — ';
  function ch(id, num, section, stars, title, bw) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: B + bw };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(501, 1,  'pharm-general', 5, 'Pharmacokinetics', 'Drug Biotransformation; Pharmacokinetics and Pharmacodynamics — Rational Dosing'),
    ch(502, 2,  'pharm-general', 5, 'Pharmacodynamics and Drug Receptors', 'Drug Receptors and Pharmacodynamics'),
    ch(503, 3,  'pharm-general', 3, 'Drug Development, Clinical Trials and Pharmacogenomics', 'Development and Regulation of Drugs; Pharmacogenomics'),
    ch(504, 4,  'pharm-general', 4, 'Adverse Drug Reactions, Poisoning and Antidotes', 'Management of the Poisoned Patient; Heavy Metal Intoxication'),

    ch(505, 5,  'pharm-ans', 5, 'Cholinergic Drugs and Cholinergic Antagonists', 'Introduction to Autonomic Pharmacology; Cholinoceptor-Activating and Blocking Drugs'),
    ch(506, 6,  'pharm-ans', 5, 'Adrenergic Drugs and Adrenergic Antagonists', 'Adrenoceptor Agonists and Sympathomimetic Drugs; Adrenoceptor Antagonist Drugs'),
    ch(507, 7,  'pharm-ans', 3, 'Skeletal Muscle Relaxants', 'Skeletal Muscle Relaxants'),
    ch(508, 8,  'pharm-ans', 4, 'Autacoids — Histamine, Serotonin and Eicosanoids', 'Histamine, Serotonin and the Ergot Alkaloids; The Eicosanoids'),
    ch(509, 9,  'pharm-ans', 5, 'NSAIDs, Paracetamol and Drugs for Gout', 'NSAIDs, Antirheumatic Drugs, Nonopioid Analgesics and Drugs Used in Gout'),
    ch(510, 10, 'pharm-ans', 3, 'Local Anaesthetics', 'Local Anesthetics'),

    ch(511, 11, 'pharm-cvs', 5, 'Antihypertensives and the Renin-Angiotensin System', 'Antihypertensive Agents; Vasoactive Peptides'),
    ch(512, 12, 'pharm-cvs', 5, 'Drugs for Heart Failure and Angina', 'Drugs Used in Heart Failure; Vasodilators and the Treatment of Angina Pectoris'),
    ch(513, 13, 'pharm-cvs', 4, 'Antiarrhythmic Drugs', 'Agents Used in Cardiac Arrhythmias'),
    ch(514, 14, 'pharm-cvs', 4, 'Diuretics', 'Diuretic Agents'),
    ch(515, 15, 'pharm-cvs', 4, 'Lipid-Lowering Drugs', 'Agents Used in Dyslipidemia'),
    ch(516, 16, 'pharm-cvs', 5, 'Anticoagulants, Antiplatelets and Thrombolytics', 'Drugs Used in Disorders of Coagulation'),
    ch(517, 17, 'pharm-cvs', 3, 'Haematinics and Haematopoietic Growth Factors', 'Agents Used in Anemias; Hematopoietic Growth Factors'),
    ch(518, 18, 'pharm-cvs', 4, 'Respiratory and Gastrointestinal Drugs', 'Drugs Used in Asthma; Drugs Used in Gastrointestinal Diseases'),

    ch(519, 19, 'pharm-cns', 4, 'General Anaesthetics', 'General Anesthetics'),
    ch(520, 20, 'pharm-cns', 4, 'Sedative-Hypnotics and Anxiolytics', 'Sedative-Hypnotic Drugs'),
    ch(521, 21, 'pharm-cns', 5, 'Antiepileptic Drugs', 'Antiseizure Drugs'),
    ch(522, 22, 'pharm-cns', 5, 'Antipsychotics and Mood Stabilisers', 'Antipsychotic Agents and Lithium'),
    ch(523, 23, 'pharm-cns', 5, 'Antidepressants', 'Antidepressant Agents'),
    ch(524, 24, 'pharm-cns', 5, 'Opioid Analgesics and Antagonists', 'Opioid Agonists and Antagonists'),
    ch(525, 25, 'pharm-cns', 4, 'Antiparkinsonian Drugs and Drugs of Abuse', 'Pharmacologic Management of Parkinsonism; Drugs of Abuse'),

    ch(526, 26, 'pharm-chemo', 5, 'Antidiabetic Drugs and Thyroid Pharmacology', 'Pancreatic Hormones and Antidiabetic Drugs; Thyroid and Antithyroid Drugs'),
    ch(527, 27, 'pharm-chemo', 5, 'Corticosteroids, Sex Hormones and Bone Pharmacology', 'Adrenocorticosteroids; Gonadal Hormones; Agents That Affect Bone Mineral Homeostasis'),
    ch(528, 28, 'pharm-chemo', 5, 'Antibacterials I — Cell Wall and Protein Synthesis Inhibitors', 'Beta-Lactam Antibiotics; Tetracyclines, Macrolides and Aminoglycosides'),
    ch(529, 29, 'pharm-chemo', 5, 'Antibacterials II, Antitubercular, Antifungal, Antiviral and Antiparasitic Drugs', 'Sulfonamides and Quinolones; Antimycobacterial, Antifungal, Antiviral and Antiprotozoal Drugs'),
    ch(530, 30, 'pharm-chemo', 5, 'Anticancer Drugs and Immunomodulators', 'Cancer Chemotherapy; Immunopharmacology')
  ]);

  try {
    var css = '.subject-pharm .subject-icon::before{content:"";display:block;width:100%;height:100%;' +
      'background-repeat:no-repeat;background-position:center;background-size:contain;' +
      'background-image:url(\'data:image/svg+xml;utf8,' +
      '%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"%3E' +
      '%3Crect x="2.5" y="9" width="12" height="6" rx="3"/%3E%3Cline x1="8.5" y1="9" x2="8.5" y2="15"/%3E' +
      '%3Ccircle cx="18" cy="7" r="3.2"/%3E%3Cline x1="18" y1="10.2" x2="18" y2="20"/%3E%3Cline x1="15.4" y1="17" x2="20.6" y2="17"/%3E' +
      '%3C/svg%3E\')}';
    var st = document.createElement('style');
    st.setAttribute('data-pharm', '');
    st.appendChild(document.createTextNode(css));
    (document.head || document.documentElement).appendChild(st);
  } catch (e) { /* icon is cosmetic only */ }
})();
