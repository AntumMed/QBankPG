/*
 * Microbiology — chapter map.
 * Scope follows what is tested in INI-CET / NEET-PG (microbiology carries
 * roughly 8-12 of the 200 questions: one-liners, image identification of
 * stains, media, eggs and cysts, and recent clinically framed items) and in
 * USMLE Step 1 (clinical vignettes that ask about the organism, its virulence
 * factor, toxin mechanism, culture findings or the next diagnostic step).
 * First Aid for the USMLE Step 1 decides the depth that is tested,
 * Self Assessment and Review of Microbiology and Immunology (Jaypee) sets the
 * breadth, and LANGE Review of Medical Microbiology and Immunology 13e is the
 * reference for mechanism.
 * Chapter ids start at 601 so they never clash with Pediatrics (1-24),
 * ENT (101-122), Forensic Medicine (201-222), Anaesthesiology (301-324),
 * Pathology (401-429) or Pharmacology (501-530).
 * This file is self-contained: it adds the subject, its sections, its chapters,
 * a small icon style and a question helper, without changing any other file.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'micro', title: 'Microbiology', short: 'MICRO',
    blurb: 'General microbiology and immunology, every medically important bacterium, virus, fungus and parasite organism by organism, and clinical microbiology by organ system, with original schematic stains, eggs, cysts and culture appearances.',
    refs: 'First Aid for the USMLE Step 1 (2023) for tested depth · Self Assessment and Review of Microbiology and Immunology for breadth · LANGE Review of Medical Microbiology and Immunology 13e · INI-CET and USMLE Step 1 pattern'
  });

  PMM.sections.push(
    { id: 'micro-general', subject: 'micro', title: 'General Microbiology and Immunology' },
    { id: 'micro-bact', subject: 'micro', title: 'Systematic Bacteriology' },
    { id: 'micro-viro', subject: 'micro', title: 'Virology' },
    { id: 'micro-myco', subject: 'micro', title: 'Mycology' },
    { id: 'micro-para', subject: 'micro', title: 'Parasitology' },
    { id: 'micro-clin', subject: 'micro', title: 'Clinical and Applied Microbiology' }
  );

  var L = 'LANGE Review of Medical Microbiology and Immunology 13e — ';
  var FA = 'First Aid for the USMLE Step 1 (2023), Microbiology — ';
  function ch(id, num, section, stars, title, lange, fa) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: FA + fa + '; ' + L + lange };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(601, 1,  'micro-general', 4, 'History, Microscopy, Staining and Bacterial Structure', 'Structure of Bacterial Cells', 'Basic Bacteriology: Bacterial structures, Stains'),
    ch(602, 2,  'micro-general', 4, 'Bacterial Growth, Culture Media and Identification', 'Growth; Laboratory Diagnosis', 'Basic Bacteriology: Special culture requirements, Growth medium'),
    ch(603, 3,  'micro-general', 5, 'Sterilisation, Disinfection and Biomedical Waste', 'Sterilization and Disinfection', 'Pharmacology: Antiseptics and sterilisation'),
    ch(604, 4,  'micro-general', 4, 'Bacterial Genetics and Antimicrobial Resistance', 'Genetics; Antimicrobial Drugs: Resistance', 'Basic Bacteriology: Bacterial genetics; Antimicrobials: resistance'),
    ch(605, 5,  'micro-general', 5, 'Pathogenesis, Virulence Factors, Toxins and Normal Flora', 'Pathogenesis; Normal Flora', 'Basic Bacteriology: Virulence factors, Bacterial toxins'),
    ch(606, 6,  'micro-general', 5, 'Immunology I — Innate Immunity, Antigens, Antibodies and Complement', 'Immunity; Antibodies; Complement', 'Immunology: Lymphoid structures, Immune responses'),
    ch(607, 7,  'micro-general', 5, 'Immunology II — MHC, Hypersensitivity, Transplantation and Immunodeficiency', 'Cellular Basis; Hypersensitivity; Immunodeficiency; Transplantation', 'Immunology: Hypersensitivity, Immunodeficiencies, Transplant rejection'),
    ch(608, 8,  'micro-general', 4, 'Antigen–Antibody Reactions, Serology and Vaccines', 'Antigen–Antibody Reactions; Vaccines', 'Immunology: Vaccination, Passive vs active immunity'),

    ch(609, 9,  'micro-bact', 5, 'Staphylococcus and Micrococcus', 'Gram-Positive Cocci: Staphylococcus', 'Clinical Bacteriology: Staphylococcus aureus, S. epidermidis, S. saprophyticus'),
    ch(610, 10, 'micro-bact', 5, 'Streptococcus, Pneumococcus and Enterococcus', 'Gram-Positive Cocci: Streptococcus and Enterococcus', 'Clinical Bacteriology: Streptococcus pyogenes, agalactiae, pneumoniae, viridans, Enterococci'),
    ch(611, 11, 'micro-bact', 4, 'Neisseria and Moraxella', 'Gram-Negative Cocci', 'Clinical Bacteriology: Neisseria'),
    ch(612, 12, 'micro-bact', 5, 'Corynebacterium, Listeria and Bacillus', 'Gram-Positive Rods', 'Clinical Bacteriology: Corynebacterium diphtheriae, Listeria, Bacillus anthracis, B. cereus'),
    ch(613, 13, 'micro-bact', 5, 'Clostridium and Non-Sporing Anaerobes', 'Gram-Positive Rods: Clostridia; Anaerobic Gram-Negative Rods', 'Clinical Bacteriology: Clostridia, Bacteroides'),
    ch(614, 14, 'micro-bact', 5, 'Mycobacterium tuberculosis and Non-Tuberculous Mycobacteria', 'Mycobacteria', 'Clinical Bacteriology: Mycobacteria, Tuberculosis'),
    ch(615, 15, 'micro-bact', 4, 'Mycobacterium leprae, Actinomyces and Nocardia', 'Mycobacteria; Actinomycetes', 'Clinical Bacteriology: Leprosy, Actinomyces vs Nocardia'),
    ch(616, 16, 'micro-bact', 5, 'Enterobacterales I — E. coli, Klebsiella, Proteus and Others', 'Gram-Negative Rods Related to the Enteric Tract', 'Clinical Bacteriology: E. coli, Klebsiella, Lactose-fermenting enteric bacteria'),
    ch(617, 17, 'micro-bact', 5, 'Enterobacterales II — Salmonella, Shigella and Yersinia', 'Gram-Negative Rods Related to the Enteric Tract', 'Clinical Bacteriology: Salmonella vs Shigella, Yersinia enterocolitica'),
    ch(618, 18, 'micro-bact', 5, 'Vibrio, Campylobacter, Helicobacter and Aeromonas', 'Gram-Negative Rods Related to the Enteric Tract', 'Clinical Bacteriology: Vibrio cholerae, V. vulnificus, Campylobacter, H. pylori'),
    ch(619, 19, 'micro-bact', 4, 'Pseudomonas, Burkholderia, Acinetobacter and Other Non-Fermenters', 'Gram-Negative Rods Related to the Respiratory Tract', 'Clinical Bacteriology: Pseudomonas'),
    ch(620, 20, 'micro-bact', 4, 'Haemophilus, Bordetella, Legionella and Zoonotic Gram-Negative Bacilli', 'Gram-Negative Rods Related to the Respiratory Tract and Animal Sources', 'Clinical Bacteriology: Haemophilus, Bordetella, Legionella, Zoonotic bacteria'),
    ch(621, 21, 'micro-bact', 5, 'Spirochaetes — Treponema, Borrelia and Leptospira', 'Spirochetes', 'Clinical Bacteriology: Spirochetes, Syphilis, Lyme disease, Leptospira'),
    ch(622, 22, 'micro-bact', 5, 'Chlamydia, Rickettsiae, Mycoplasma and Other Atypical Bacteria', 'Chlamydiae; Rickettsiae; Mycoplasmas', 'Clinical Bacteriology: Chlamydiae, Rickettsial diseases, Mycoplasma'),

    ch(623, 23, 'micro-viro', 4, 'General Virology and Laboratory Diagnosis of Viral Infections', 'Structure, Replication and Genetics of Viruses; Laboratory Diagnosis', 'Virology: Viral structure, Viral genetics, Viral replication'),
    ch(624, 24, 'micro-viro', 5, 'Herpesviruses', 'DNA Enveloped Viruses: Herpesviruses', 'Virology: Herpesviruses'),
    ch(625, 25, 'micro-viro', 4, 'Pox, Adeno, Papilloma, Polyoma and Parvoviruses', 'DNA Viruses', 'Virology: DNA virus characteristics, HPV, Parvovirus, Poxvirus'),
    ch(626, 26, 'micro-viro', 4, 'Picornaviruses and Viral Gastroenteritis', 'RNA Nonenveloped Viruses', 'Virology: Picornavirus, Rotavirus, Norovirus'),
    ch(627, 27, 'micro-viro', 5, 'Orthomyxo-, Paramyxo- and Respiratory Viruses, Including Coronaviruses', 'RNA Enveloped Viruses: Respiratory', 'Virology: Influenza, Paramyxoviruses, Measles, Mumps, RSV, Coronavirus'),
    ch(628, 28, 'micro-viro', 5, 'Arboviruses, Rabies and Haemorrhagic Fever Viruses', 'RNA Enveloped Viruses: Arboviruses, Rabies, Haemorrhagic Fevers', 'Virology: Arboviruses, Rabies, Ebola, Zika, Rubella'),
    ch(629, 29, 'micro-viro', 5, 'Hepatitis Viruses', 'Hepatitis Viruses', 'Virology: Hepatitis viruses, Hepatitis serologic markers'),
    ch(630, 30, 'micro-viro', 5, 'HIV, Other Retroviruses, Oncogenic Viruses and Prions', 'HIV; Tumor Viruses; Slow Viruses and Prions', 'Virology: HIV, Diseases in HIV-positive adults, Prions'),

    ch(631, 31, 'micro-myco', 4, 'General Mycology, Superficial, Cutaneous and Subcutaneous Mycoses', 'Basic Mycology; Cutaneous and Subcutaneous Mycoses', 'Mycology: Cutaneous mycoses, Sporotrichosis'),
    ch(632, 32, 'micro-myco', 5, 'Systemic and Opportunistic Mycoses', 'Systemic Mycoses; Opportunistic Mycoses', 'Mycology: Systemic mycoses, Opportunistic fungal infections'),

    ch(633, 33, 'micro-para', 5, 'Intestinal, Urogenital and Free-Living Protozoa', 'Intestinal and Urogenital Protozoa', 'Parasitology: GI and CNS protozoa, Trichomonas'),
    ch(634, 34, 'micro-para', 5, 'Blood and Tissue Protozoa — Plasmodium, Babesia, Leishmania, Trypanosoma, Toxoplasma', 'Blood and Tissue Protozoa', 'Parasitology: Hematologic and visceral protozoa'),
    ch(635, 35, 'micro-para', 4, 'Cestodes and Trematodes', 'Cestodes; Trematodes', 'Parasitology: Cestodes, Trematodes'),
    ch(636, 36, 'micro-para', 5, 'Nematodes — Intestinal, Tissue and Filarial', 'Nematodes', 'Parasitology: Nematode routes of infection, Intestinal and tissue nematodes'),

    ch(637, 37, 'micro-clin', 5, 'Clinical Microbiology — Infections by Organ System', 'Clinical Infectious Diseases', 'Systems: Common causes of infection by site and age, STIs, TORCH, Hospital-acquired infections')
  ]);

  /*
   * Question helper for this subject (calls the standard PMM.addQuestions).
   * Row: [exam, type, stem, options, whyWrong, explanation, approach, highYield, concept]
   *   options:   array, the correct answer FIRST (display order is shuffled by the site)
   *   whyWrong:  array with one reason per wrong option, in the same order as options[1..]
   *   concept:   one-line note on the concept tested (shown as the educational objective)
   * The explanation shown = explanation + a list of why each other option is wrong.
   */
  PMM.addMicro = function (chapterId, rows) {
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
    var css = '.subject-micro .subject-icon::before{content:"";display:block;width:100%;height:100%;' +
      'background-repeat:no-repeat;background-position:center;background-size:contain;' +
      'background-image:url(\'data:image/svg+xml;utf8,' +
      '%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"%3E' +
      '%3Ccircle cx="12" cy="12" r="5"/%3E%3Cline x1="12" y1="2.5" x2="12" y2="7"/%3E%3Cline x1="12" y1="17" x2="12" y2="21.5"/%3E' +
      '%3Cline x1="2.5" y1="12" x2="7" y2="12"/%3E%3Cline x1="17" y1="12" x2="21.5" y2="12"/%3E' +
      '%3Cline x1="5.3" y1="5.3" x2="8.5" y2="8.5"/%3E%3Cline x1="15.5" y1="15.5" x2="18.7" y2="18.7"/%3E' +
      '%3Cline x1="18.7" y1="5.3" x2="15.5" y2="8.5"/%3E%3Cline x1="8.5" y1="15.5" x2="5.3" y2="18.7"/%3E' +
      '%3C/svg%3E\')}';
    var st = document.createElement('style');
    st.setAttribute('data-micro', '');
    st.appendChild(document.createTextNode(css));
    (document.head || document.documentElement).appendChild(st);
  } catch (e) { /* icon is cosmetic only */ }
})();
