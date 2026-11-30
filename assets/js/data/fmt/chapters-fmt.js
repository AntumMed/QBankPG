/*
 * Forensic Medicine and Toxicology — chapter map.
 * Chapter grouping and yield ratings follow how often each area is tested in
 * NEET PG, INI-CET and CEE MD/MS papers. References point to Gautam Biswas,
 * Review of Forensic Medicine and Toxicology (3rd ed., 2015), updated for the
 * Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS) and
 * Bharatiya Sakshya Adhiniyam (BSA), in force from 1 July 2024.
 * Chapter ids start at 201 so they never clash with Pediatrics (1–24) or ENT
 * (101–122); `num` is the number shown to the user.
 * This file is self-contained: it adds the subject, its sections, its chapters
 * and a small icon style, without changing any other file of the site.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'fmt', title: 'Forensic Medicine and Toxicology', short: 'FMT',
    blurb: 'Legal procedure and ethics, thanatology, identification, injuries, asphyxia, sexual jurisprudence, forensic psychiatry and toxicology.',
    refs: 'Gautam Biswas, Review of Forensic Medicine and Toxicology (3e) · BNS, BNSS and BSA 2023 · NEET PG, INI-CET and CEE MD/MS pattern'
  });

  PMM.sections.push(
    { id: 'fmt-legal', subject: 'fmt', title: 'Legal Procedure and Medical Ethics' },
    { id: 'fmt-path', subject: 'fmt', title: 'Forensic Pathology and Identification' },
    { id: 'fmt-clinical', subject: 'fmt', title: 'Clinical Forensic Medicine' },
    { id: 'fmt-tox', subject: 'fmt', title: 'Toxicology' }
  );

  var B = 'Gautam Biswas, Review of Forensic Medicine and Toxicology 3e — ';
  function ch(id, num, section, stars, title, bw) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: B + bw };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(201, 1,  'fmt-legal', 5, 'Legal Procedure, Courts, Inquest and Evidence', 'Legal Procedure; Medico-legal Aspects of Injuries'),
    ch(202, 2,  'fmt-legal', 5, 'Medical Ethics, Consent, Negligence and Medical Laws', 'Medical Jurisprudence and Ethics; Acts Related to Medical Practice'),
    ch(203, 3,  'fmt-path', 5, 'Death and Early Postmortem Changes', 'Thanatology; Signs of Death'),
    ch(204, 4,  'fmt-path', 4, 'Decomposition and Time Since Death', 'Signs of Death — Decomposition, Adipocere, Mummification'),
    ch(205, 5,  'fmt-path', 4, 'Autopsy, Exhumation and Postmortem Artefacts', 'Medico-legal Autopsy; Autopsy Room Hazards; Postmortem Artifacts'),
    ch(206, 6,  'fmt-path', 5, 'Identification: Age, Sex, Race and Stature', 'Identification I'),
    ch(207, 7,  'fmt-path', 4, 'Identification: Dactylography, DNA and Odontology', 'Identification II; DNA Fingerprinting'),
    ch(208, 8,  'fmt-path', 5, 'Mechanical Injuries and Hurt', 'Injuries; Medico-legal Aspects of Injuries'),
    ch(209, 9,  'fmt-path', 5, 'Regional Injuries, Head Injury and Transportation Injuries', 'Regional Injuries; Transportation Injuries'),
    ch(210, 10, 'fmt-path', 5, 'Firearm, Ballistics and Explosion Injuries', 'Firearm Injuries; Explosion Injuries'),
    ch(211, 11, 'fmt-path', 4, 'Thermal, Electrical, Lightning and Cold Injuries', 'Thermal Injuries; Electrical Injuries'),
    ch(212, 12, 'fmt-path', 5, 'Mechanical Asphyxia: Hanging, Strangulation and Others', 'Asphyxia'),
    ch(213, 13, 'fmt-path', 3, 'Drowning, Starvation and Sudden Natural Death', 'Asphyxia — Drowning; Starvation Deaths; Thanatology'),
    ch(214, 14, 'fmt-clinical', 5, 'Sexual Jurisprudence, Sexual Offences and POCSO', 'Impotence and Sterility; Virginity; Sexual Offences I–III'),
    ch(215, 15, 'fmt-clinical', 4, 'Pregnancy, Delivery, Abortion, Infanticide and Child Abuse', 'Virginity, Pregnancy and Delivery; Abortion; Infanticide and Child Abuse'),
    ch(216, 16, 'fmt-clinical', 4, 'Forensic Psychiatry, Stains, Trace Evidence and Deception Detection', 'Forensic Psychiatry; Bloodstain Analysis; Biological Samples; Torture and Custodial Deaths'),
    ch(217, 17, 'fmt-tox', 5, 'General Toxicology: Laws, Diagnosis, Management and Analysis', 'General Toxicology'),
    ch(218, 18, 'fmt-tox', 5, 'Corrosives, Metallic and Non-metallic Poisons', 'Corrosive Poisons; Inorganic Metallic Irritants; Non-Metallic Irritants'),
    ch(219, 19, 'fmt-tox', 4, 'Vegetable Irritants and Cardiac Poisons', 'Organic Irritants — Plant; Cardiac Poisons'),
    ch(220, 20, 'fmt-tox', 5, 'Neurotoxic Poisons and Drugs of Abuse', 'Opium; Sedative-hypnotics; Deliriants; Spinal Poisons'),
    ch(221, 21, 'fmt-tox', 4, 'Alcohols, Asphyxiants and War Gases', 'Inebriants — Alcohol; Hydrocyanic Acid; Asphyxiants; War Gases'),
    ch(222, 22, 'fmt-tox', 5, 'Agrochemicals, Animal Poisons and Food Poisoning', 'Agricultural Poisons; Alphos; Organic Irritants — Animal; Food Poisoning')
  ]);

  /* Subject-card icon (magnifying glass over a vial), added by CSS so that no
     other file needs to change. */
  try {
    var icon = "url(\"data:image/svg+xml;utf8," + encodeURIComponent(
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#1d3c6e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">' +
      '<circle cx="20" cy="20" r="11"/><path d="M28 28l12 12"/><path d="M17 14v6a3 3 0 0 0 6 0v-6M15.5 14h9"/></svg>') + "\")";
    var css = '[data-subject="fmt"] .sc-icon svg{display:none}' +
      '[data-subject="fmt"] .sc-icon{background-image:' + icon + ';background-position:center;background-size:62%;background-repeat:no-repeat}';
    var st = document.createElement('style');
    st.setAttribute('data-fmt', '');
    st.appendChild(document.createTextNode(css));
    (document.head || document.documentElement).appendChild(st);
  } catch (e) { /* icon is cosmetic only */ }
})();
