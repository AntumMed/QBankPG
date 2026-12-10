/*
 * Community Medicine — chapter map.
 * Written for the Nepal MEC CEE MD/MS (single best answer, 4 options) at the
 * INI-CET standard. Where Nepal and Indian guidance differ, the Nepal national
 * guideline is the keyed answer. Framework of topics and question framing follows
 * Review of Preventive and Social Medicine (Vivek Jain); Park's Textbook of
 * Preventive and Social Medicine is the reference; Nepal Ministry of Health and
 * Population, DoHS, NDHS 2022, National Census 2021 and current WHO guidance are
 * used for Nepal-specific and updated content.
 * Chapter ids start at 701 so they never clash with Pediatrics (1-24),
 * ENT (101-122), Forensic Medicine (201-222), Anaesthesiology (301-324),
 * Pathology (401-429), Pharmacology (501-530) or Microbiology (601-637).
 * This file is self-contained: it adds the subject, its sections, its chapters,
 * a small icon style and a question helper, without changing any other file.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'cm', title: 'Community Medicine', short: 'CM',
    blurb: 'Epidemiology, screening, vaccines, communicable and non-communicable diseases, family planning, MCH, nutrition, environment and occupational health, biostatistics, and Nepal\'s health system, policies, laws and public health data, at INI-CET standard for the CEE MD/MS.',
    refs: 'Park\'s Textbook of Preventive and Social Medicine · Review of Preventive and Social Medicine (Vivek Jain) for exam framing · Nepal MoHP/DoHS national guidelines, NDHS 2022, Census 2021 · current WHO guidance'
  });

  PMM.sections.push(
    { id: 'cm-found', subject: 'cm', title: 'Foundations of Community Medicine' },
    { id: 'cm-epi', subject: 'cm', title: 'Epidemiology, Vaccines and Screening' },
    { id: 'cm-dis', subject: 'cm', title: 'Epidemiology of Communicable and Non-Communicable Diseases' },
    { id: 'cm-rch', subject: 'cm', title: 'Demography, Family Planning, MCH and Nutrition' },
    { id: 'cm-env', subject: 'cm', title: 'Environment, Occupational Health and Disasters' },
    { id: 'cm-sys', subject: 'cm', title: 'Health Systems, Policies and Laws of Nepal, Communication and International Health' },
    { id: 'cm-stat', subject: 'cm', title: 'Biostatistics and Research Methodology' }
  );

  var P = 'Park\'s Textbook of Preventive and Social Medicine — ';
  function ch(id, num, section, stars, title, park, extra) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: P + park + (extra ? '; ' + extra : '') };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(701, 1,  'cm-found', 3, 'History of Medicine and Public Health, Including Nepal', 'Man and Medicine: Towards Health for All', 'Department of Health Services, Nepal: Annual Report'),
    ch(702, 2,  'cm-found', 4, 'Concepts of Health and Disease, Levels of Prevention and Indicators', 'Concept of Health and Disease'),

    ch(703, 3,  'cm-epi', 5, 'Epidemiology I — Measurement of Morbidity and Mortality', 'Principles of Epidemiology and Epidemiologic Methods'),
    ch(704, 4,  'cm-epi', 5, 'Epidemiology II — Study Designs, Bias, Confounding and Causation', 'Principles of Epidemiology and Epidemiologic Methods'),
    ch(705, 5,  'cm-epi', 4, 'Infectious Disease Epidemiology, Outbreak Investigation and Disinfection', 'Epidemiology of Communicable Diseases: Dynamics of Disease Transmission; Disinfection'),
    ch(706, 6,  'cm-epi', 5, 'Immunization — Vaccines, Cold Chain, AEFI and Nepal\'s National Immunization Programme', 'Principles of Epidemiology: Immunizing Agents; Cold Chain', 'National Immunization Programme, Nepal'),
    ch(707, 7,  'cm-epi', 4, 'Screening for Disease', 'Screening for Disease'),

    ch(708, 8,  'cm-dis', 5, 'Respiratory and Vaccine-Preventable Infections, Tuberculosis and Leprosy', 'Epidemiology of Communicable Diseases: Respiratory Infections', 'National Tuberculosis Control Center, Nepal: NTP guidelines; Leprosy Control and Disability Management Section'),
    ch(709, 9,  'cm-dis', 5, 'Intestinal, Arthropod-Borne and Zoonotic Infections', 'Epidemiology of Communicable Diseases: Intestinal Infections; Arthropod-borne Infections; Zoonoses', 'EDCD Nepal: National Malaria Treatment Protocol; Kala-azar, Dengue and Rabies guidelines'),
    ch(710, 10, 'cm-dis', 4, 'HIV, STIs, Surface Infections, Emerging Diseases and Hospital Infection', 'Epidemiology of Communicable Diseases: Surface Infections; Emerging and Re-emerging Diseases; Hospital Acquired Infections', 'National Centre for AIDS and STD Control, Nepal'),
    ch(711, 11, 'cm-dis', 5, 'Non-Communicable Diseases, Mental Health, Injuries and Tobacco Control', 'Epidemiology of Chronic Non-communicable Diseases and Conditions; Mental Health', 'Nepal PEN Protocol; Tobacco Product (Control and Regulation) Act 2068'),

    ch(712, 12, 'cm-rch', 5, 'Demography and Family Planning', 'Demography and Family Planning', 'National Population and Housing Census 2021; NDHS 2022; National Family Planning Guidelines, Nepal'),
    ch(713, 13, 'cm-rch', 5, 'Maternal, Newborn, Child, Adolescent and Geriatric Health', 'Preventive Medicine in Obstetrics, Paediatrics and Geriatrics', 'Safe Motherhood and Newborn Health programme, CB-IMNCI, Nepal'),
    ch(714, 14, 'cm-rch', 5, 'Nutrition and Health', 'Nutrition and Health', 'Multi-sector Nutrition Plan, Nepal; NDHS 2022'),

    ch(715, 15, 'cm-env', 5, 'Environment and Health — Water, Air, Housing, Noise, Vectors and Waste', 'Environment and Health; Hospital Waste Management', 'Health Care Waste Management Guideline, Nepal'),
    ch(716, 16, 'cm-env', 4, 'Occupational Health, Disaster Management and Genetics', 'Occupational Health; Disaster Management; Genetics and Health'),

    ch(717, 17, 'cm-sys', 3, 'Medicine and Social Science, Health Education and Communication', 'Medicine and Social Sciences; Communication for Health Education'),
    ch(718, 18, 'cm-sys', 5, 'Health Care System of Nepal, Health Planning and Management', 'Health Planning and Management; Health Care of the Community', 'Nepal Health Sector Strategic Plan 2023-2030; Public Health Service Act 2075'),
    ch(719, 19, 'cm-sys', 5, 'Nepal Health Policies, Laws, Programmes and Public Health Data', 'Health Care of the Community', 'National Health Policy 2076; Constitution of Nepal 2072; NDHS 2022; Census 2021'),
    ch(720, 20, 'cm-sys', 3, 'International Health', 'International Health'),

    ch(721, 21, 'cm-stat', 5, 'Biostatistics and Research Methodology', 'Health Information and Basic Medical Statistics', 'Research methodology: sampling, sample size and research ethics')
  ]);

  /*
   * Question helper for this subject (calls the standard PMM.addQuestions).
   * Row: [exam, type, stem, options, whyWrong, explanation, approach, highYield, concept]
   *   options:   array, the correct answer FIRST (display order is shuffled by the site)
   *   whyWrong:  array with one reason per wrong option, in the same order as options[1..]
   *   concept:   one-line note on the concept tested (shown as the educational objective)
   */
  PMM.addCM = function (chapterId, rows) {
    PMM.addQuestions(chapterId, rows.map(function (r) {
      var opts = r[3], why = r[4] || [];
      var list = opts.slice(1).map(function (o, i) {
        return '<li><b>' + o + '</b> — ' + (why[i] || '') + '</li>';
      }).join('');
      return {
        exam: { U: 'USMLE', P: 'PG', B: 'Both' }[r[0]] || r[0],
        type: r[1],
        stem: /^\s*<p>/.test(r[2]) ? r[2] : '<p>' + r[2] + '</p>',
        opts: opts.slice(),
        ans: 0,
        exp: '<p>' + r[5] + '</p><p><b>Why the other options are wrong</b></p><ul>' + list + '</ul>',
        app: r[6],
        hy: r[7],
        obj: '<b>Concept tested:</b> ' + r[8]
      };
    }));
  };

  try {
    var css = '.subject-cm .subject-icon::before{content:"";display:block;width:100%;height:100%;' +
      'background-repeat:no-repeat;background-position:center;background-size:contain;' +
      'background-image:url(\'data:image/svg+xml;utf8,' +
      '%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"%3E' +
      '%3Ccircle cx="12" cy="7" r="2.6"/%3E%3Cpath d="M7.5 19v-2.5a4.5 4.5 0 0 1 9 0V19"/%3E' +
      '%3Ccircle cx="5" cy="9.5" r="2"/%3E%3Cpath d="M1.8 19v-1.6a3.2 3.2 0 0 1 4.4-3"/%3E' +
      '%3Ccircle cx="19" cy="9.5" r="2"/%3E%3Cpath d="M22.2 19v-1.6a3.2 3.2 0 0 0-4.4-3"/%3E' +
      '%3C/svg%3E\')}';
    var st = document.createElement('style');
    st.setAttribute('data-cm', '');
    st.appendChild(document.createTextNode(css));
    (document.head || document.documentElement).appendChild(st);
  } catch (e) { /* icon is cosmetic only */ }
})();
