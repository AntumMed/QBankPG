/* ------------------------------------------------------------------ *
 * APPROVED USERS
 *
 * One line per approved person. Each entry is the SHA-256 hash of the
 * person's full name, lowercased with spaces collapsed. The request
 * email you receive contains the exact line to paste here.
 *
 * To APPROVE someone : paste their line into the list below, commit.
 * To REMOVE someone  : delete their line, commit. They lose access on
 *                      their next page load, even if already signed in.
 *
 * Names are hashed rather than written in clear so that this public
 * file does not publish anybody's name or email address.
 * ------------------------------------------------------------------ */
(function () {
  'use strict';
  window.PMM = window.PMM || {};
  PMM.approved = [

    /* Abhishek Kharel (owner) */
    '0a064e556891d47c1231d99ae3a4e862037ad1d5ee1b12801f5cc2cfffb24054',

    /* Daji (owner, alternate name) */
    '08cac71578dcd5fd62a7e25db567338cf6a304a86ecbfc014fa5d7071b78a8f1'

    /* --- paste approved users below this line, each ending with a comma
           on the line above it ---------------------------------------- */

  ];
})();
