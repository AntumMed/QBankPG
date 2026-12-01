/*
 * Pathology — chapter map.
 * Scope and weighting follow what is actually tested in INI-CET (pathology
 * carries roughly 10-18 of the 200 questions, drawn from General Pathology,
 * Haematopathology and Systemic Pathology, with histopathology image
 * identification, tumour markers and haematological malignancy classification
 * among the commonest item types) and USMLE Step 1.
 * References point to Robbins and Cotran, Pathologic Basis of Disease (10e),
 * with Pathoma and First Aid used to decide what is high yield.
 * Chapter ids start at 401 so they never clash with Pediatrics (1-24),
 * ENT (101-122), Forensic Medicine (201-222) or Anaesthesiology (301-324).
 * This file is self-contained: it adds the subject, its sections, its chapters
 * and a small icon style, without changing any other file of the site.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'path', title: 'Pathology', short: 'PATH',
    blurb: 'General pathology from cell injury to neoplasia, haematopathology including the leukaemias and lymphomas, and systemic pathology of every organ system, with original schematic histology.',
    refs: 'Robbins and Cotran, Pathologic Basis of Disease 10e · Pathoma and First Aid for high-yield emphasis · INI-CET and USMLE Step 1 pattern'
  });

  PMM.sections.push(
    { id: 'path-general', subject: 'path', title: 'General Pathology' },
    { id: 'path-haem', subject: 'path', title: 'Haematopathology' },
    { id: 'path-sys1', subject: 'path', title: 'Systemic Pathology I — Thorax, Abdomen and Kidney' },
    { id: 'path-sys2', subject: 'path', title: 'Systemic Pathology II — Endocrine, Reproductive and Other Systems' }
  );

  var B = 'Robbins and Cotran, Pathologic Basis of Disease 10e — ';
  function ch(id, num, section, stars, title, bw) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: B + bw };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(401, 1,  'path-general', 5, 'Cell Injury, Adaptation and Cell Death', 'The Cell as a Unit of Health and Disease; Cell Injury, Cell Death and Adaptations'),
    ch(402, 2,  'path-general', 5, 'Acute and Chronic Inflammation', 'Inflammation and Repair'),
    ch(403, 3,  'path-general', 4, 'Tissue Repair, Regeneration and Wound Healing', 'Inflammation and Repair — Tissue Repair'),
    ch(404, 4,  'path-general', 5, 'Haemodynamic Disorders, Thrombosis and Shock', 'Hemodynamic Disorders, Thromboembolic Disease and Shock'),
    ch(405, 5,  'path-general', 5, 'Genetic and Paediatric Disorders', 'Genetic Disorders; Diseases of Infancy and Childhood'),
    ch(406, 6,  'path-general', 5, 'Immunopathology, Amyloidosis and Transplantation', 'Diseases of the Immune System'),
    ch(407, 7,  'path-general', 5, 'Neoplasia and Carcinogenesis', 'Neoplasia'),
    ch(408, 8,  'path-general', 3, 'Environmental and Nutritional Pathology', 'Environmental and Nutritional Diseases'),
    ch(409, 9,  'path-general', 3, 'General Pathology of Infectious Disease', 'Infectious Diseases'),

    ch(410, 10, 'path-haem', 5, 'Nutritional and Microcytic Anaemias', 'Hematopoietic and Lymphoid Systems — Red Cell Disorders'),
    ch(411, 11, 'path-haem', 5, 'Haemolytic Anaemias', 'Red Cell Disorders — Hemolytic Anemias'),
    ch(412, 12, 'path-haem', 4, 'Marrow Failure, Aplastic Anaemia and Myelodysplasia', 'Red Cell and White Cell Disorders'),
    ch(413, 13, 'path-haem', 5, 'Acute and Chronic Leukaemias', 'White Cell Disorders — Leukemias'),
    ch(414, 14, 'path-haem', 5, 'Hodgkin and Non-Hodgkin Lymphomas', 'White Cell Disorders — Lymphomas'),
    ch(415, 15, 'path-haem', 5, 'Plasma Cell Disorders and Myeloproliferative Neoplasms', 'Plasma Cell Neoplasms; Myeloproliferative Disorders'),
    ch(416, 16, 'path-haem', 5, 'Haemostasis, Bleeding and Thrombotic Disorders', 'Hemodynamic Disorders — Hemostasis; Bleeding Disorders'),
    ch(417, 17, 'path-haem', 3, 'Transfusion Medicine and Blood Banking', 'Red Cell Disorders — Transfusion Medicine'),

    ch(418, 18, 'path-sys1', 5, 'Cardiovascular Pathology', 'Blood Vessels; The Heart'),
    ch(419, 19, 'path-sys1', 5, 'Respiratory Pathology', 'The Lung'),
    ch(420, 20, 'path-sys1', 5, 'Gastrointestinal Pathology', 'The Oral Cavity and Gastrointestinal Tract'),
    ch(421, 21, 'path-sys1', 5, 'Liver, Gallbladder and Pancreas', 'Liver and Gallbladder; The Pancreas'),
    ch(422, 22, 'path-sys1', 5, 'Renal and Urinary Tract Pathology', 'The Kidney; The Lower Urinary Tract'),

    ch(423, 23, 'path-sys2', 4, 'Male and Female Genital Tract', 'The Male Genital Tract; The Female Genital Tract'),
    ch(424, 24, 'path-sys2', 4, 'Breast Pathology', 'The Breast'),
    ch(425, 25, 'path-sys2', 5, 'Endocrine Pathology', 'The Endocrine System'),
    ch(426, 26, 'path-sys2', 3, 'Bone, Joints and Soft Tissue Tumours', 'Bones, Joints and Soft Tissue Tumors'),
    ch(427, 27, 'path-sys2', 3, 'Skin Pathology', 'The Skin'),
    ch(428, 28, 'path-sys2', 4, 'Nervous System Pathology', 'The Central Nervous System; Peripheral Nerve and Muscle'),
    ch(429, 29, 'path-sys2', 3, 'Eye, Head and Neck and Miscellaneous', 'The Eye; The Head and Neck')
  ]);

  /* Subject-card icon (a microscope), added by CSS so no other file changes. */
  try {
    var icon = "url(\"data:image/svg+xml;utf8," + encodeURIComponent(
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#1d3c6e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">' +
      '<path d="M18 8h8v14h-8z"/><path d="M22 22a11 11 0 0 0 0 18"/><path d="M10 40h28"/><path d="M28 40a10 10 0 0 0 6-18"/><path d="M14 14h-4"/></svg>') + "\")";
    var css = '[data-subject="path"] .sc-icon svg{display:none}' +
      '[data-subject="path"] .sc-icon{background-image:' + icon + ';background-position:center;background-size:62%;background-repeat:no-repeat}';
    var st = document.createElement('style');
    st.setAttribute('data-path', '');
    st.appendChild(document.createTextNode(css));
    (document.head || document.documentElement).appendChild(st);
  } catch (e) { /* icon is cosmetic only */ }
})();
