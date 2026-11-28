/*
 * Diseases of Ear, Nose and Throat — chapter map.
 * Chapter grouping and yield ratings follow how often each area is tested in
 * PG entrance papers; references point to Dhingra's Diseases of Ear, Nose and
 * Throat & Head and Neck Surgery (7th ed., 2017).
 * Chapter ids start at 101 so they never clash with Pediatrics (1–24);
 * `num` is the number shown to the user.
 */
(function () {
  'use strict';
  PMM.subjects.push({
    id: 'ent', title: 'Diseases of Ear, Nose and Throat', short: 'ENT',
    blurb: 'Anatomy, hearing and balance, ear, nose, sinuses, oral cavity, pharynx, larynx, head and neck, and ENT operations.',
    refs: "Dhingra's Diseases of Ear, Nose and Throat & Head and Neck Surgery (7e) · Clinical Methods in ENT · PG entrance pattern"
  });

  PMM.sections.push(
    { id: 'ent-ear', subject: 'ent', title: 'Ear' },
    { id: 'ent-nose', subject: 'ent', title: 'Nose and Paranasal Sinuses' },
    { id: 'ent-throat', subject: 'ent', title: 'Oral Cavity, Pharynx and Neck' },
    { id: 'ent-larynx', subject: 'ent', title: 'Larynx, Airway and Operative ENT' }
  );

  var D = "Dhingra's Diseases of Ear, Nose and Throat & Head and Neck Surgery 7e — ";
  function ch(id, num, section, stars, title, dh) {
    return { id: id, num: num, section: section, stars: stars, title: title, ref: D + dh };
  }

  PMM.chapters = PMM.chapters.concat([
    ch(101, 1,  'ent-ear', 5, 'Anatomy and Physiology of Ear', 'Anatomy of Ear; Physiology of Auditory and Vestibular Systems'),
    ch(102, 2,  'ent-ear', 5, 'Hearing Loss and Assessment of Hearing', 'Audiology and Acoustics; Assessment of Hearing; Hearing Loss'),
    ch(103, 3,  'ent-ear', 4, 'Vestibular System, Vertigo and Ménière’s Disease', 'Assessment of Vestibular Functions; Disorders of Vestibular System; Ménière’s Disease'),
    ch(104, 4,  'ent-ear', 3, 'Diseases of External Ear', 'Diseases of External Ear; Tumours of External Ear'),
    ch(105, 5,  'ent-ear', 5, 'Middle Ear: Otitis Media, Cholesteatoma and Eustachian Tube', 'Eustachian Tube and Its Disorders; Disorders of Middle Ear; Cholesteatoma and Chronic Otitis Media'),
    ch(106, 6,  'ent-ear', 5, 'Complications of Otitis Media', 'Complications of Suppurative Otitis Media'),
    ch(107, 7,  'ent-ear', 4, 'Otosclerosis', 'Otosclerosis (Otospongiosis)'),
    ch(108, 8,  'ent-ear', 5, 'Facial Nerve and Its Disorders', 'Facial Nerve and Its Disorders'),
    ch(109, 9,  'ent-ear', 4, 'Acoustic Neuroma, Glomus and Ear Tumours', 'Acoustic Neuroma; Tumours of Middle Ear and Mastoid'),
    ch(110, 10, 'ent-ear', 3, 'Hearing Rehabilitation, Ear Trauma and Otalgia', 'Rehabilitation of the Hearing Impaired; Otalgia; Trauma to Ear'),
    ch(111, 11, 'ent-nose', 4, 'Anatomy and Physiology of Nose and Sinuses', 'Anatomy of Nose; Anatomy and Physiology of Paranasal Sinuses'),
    ch(112, 12, 'ent-nose', 3, 'External Nose, Nasal Septum and Facial Trauma', 'Diseases of External Nose and Nasal Vestibule; Nasal Septum and Its Diseases; Trauma to the Face'),
    ch(113, 13, 'ent-nose', 4, 'Rhinitis, Granulomas, Polyps and Foreign Bodies', 'Acute and Chronic Rhinitis; Granulomatous Diseases of Nose; Allergic and Vasomotor Rhinitis; Nasal Polypi'),
    ch(114, 14, 'ent-nose', 4, 'Epistaxis', 'Epistaxis'),
    ch(115, 15, 'ent-nose', 5, 'Sinusitis, Its Complications and Sinonasal Tumours', 'Acute and Chronic Rhinosinusitis; Complications of Sinusitis; Neoplasms of Paranasal Sinuses'),
    ch(116, 16, 'ent-throat', 4, 'Oral Cavity and Salivary Glands', 'Anatomy of Oral Cavity; Disorders of Oral Cavity; Salivary Glands'),
    ch(117, 17, 'ent-throat', 5, 'Pharynx, Tonsils, Adenoids and Deep Neck Spaces', 'Anatomy and Physiology of Pharynx; Acute and Chronic Tonsillitis; Adenoids; Head and Neck Space Infections'),
    ch(118, 18, 'ent-throat', 4, 'Tumours of Nasopharynx and Hypopharynx; Dysphagia', 'Tumours of Nasopharynx; Tumours of Hypopharynx; Dysphagia; Disorders of Oesophagus'),
    ch(119, 19, 'ent-larynx', 5, 'Larynx: Anatomy, Congenital Lesions and Stridor', 'Anatomy and Physiology of Larynx; Congenital Lesions of Larynx and Stridor'),
    ch(120, 20, 'ent-larynx', 4, 'Laryngitis, Voice Disorders and Vocal Cord Paralysis', 'Acute and Chronic Inflammations of Larynx; Voice and Speech Disorders; Laryngeal Paralysis'),
    ch(121, 21, 'ent-larynx', 4, 'Laryngeal Tumours and Neck Masses', 'Benign Tumours of Larynx; Cancer Larynx; Neck Masses'),
    ch(122, 22, 'ent-larynx', 4, 'Operative ENT, Tracheostomy and Foreign Bodies', 'Tracheostomy; Foreign Bodies of Air and Food Passages; Operative Surgery')
  ]);
})();
