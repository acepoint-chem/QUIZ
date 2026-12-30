/* ===== ANSWER CHECKING: edit here (used by answer-check.html and the student login in index.html) =====
   After ANY edit here, raise the number in "answer-check.js?v=N" in answer-check.html and index.html, or visitors keep seeing the old list for a while.
   FORM_URL: upload form for the FREE check. A separate form for paid students is typed in the teacher dashboard, not here (this file is public).
   FORM_PAPER_ENTRY: the form's entry id for "Paper number", e.g. "entry.123"; fills it in for the student.
   PAPERS: free:1 = Test 1 papers (free check, and both paid plans); test:1 = other 25-mark tests (paid plans); basic:1 = mock included in Basic; Premium gets all.
   PAY: Instamojo links; "" shows "Tell me when it opens".
   PAY_MODE: "whatsapp" = the page shows img/pay-basic.png / pay-premium.png (UPI QR with the amount; remake them if prices change), the student sends the screenshot on WhatsApp, Gunjan unlocks by hand; "" = the Instamojo links in PAY.
   AUTO_URL: only for Instamojo; the payment helper (Google Apps Script web app, ends in /exec); "" = Gunjan unlocks by hand in the dashboard.
   SEATS: change by hand as seats fill; 0 shows "Full".  DAYS: how long one payment lasts.  WA: WhatsApp number (same as notes.html). */
window.ACHECK = {
  WA: "918168901598",
  FORM_URL: "https://docs.google.com/forms/d/e/1FAIpQLSfdvLLW7FRye-j8TbsVFmo_f1MIxRc61KVz2TjAWgUBrKfq3w/viewform", FORM_PAPER_ENTRY: "",
  PAY_MODE: "whatsapp",
  AUTO_URL: "",
  DAYS: 30,
  PAY: { basic:"https://www.instamojo.com/@acepoint/lf3ff86f99a3b4b4a9c0afe1c31be9d44/", premium:"https://www.instamojo.com/@acepoint/ld7ed1d9b91664dac80205f409600a472/" },
  SEATS: { free:10, basic:10, premium:5 },
  PAPERS: [
  { no:"CBSE12-T01P", name:"Test 1 · Physical", free:1, subject:"Physical", info:"Solutions, Electrochemistry, Chemical Kinetics", file:"papers/CBSE12-T01P.pdf" },
  { no:"CBSE12-T01I", name:"Test 1 · Inorganic", free:1, subject:"Inorganic", info:"d- and f-Block, Coordination Compounds", file:"papers/CBSE12-T01I.pdf" },
  { no:"CBSE12-T01O", name:"Test 1 · Organic", free:1, subject:"Organic", info:"Haloalkanes to Amines, Biomolecules", file:"papers/CBSE12-T01O.pdf" },
  { no:"CBSE12-T02PI", name:"Test 2 · Physical + Inorganic", test:1, info:"25 marks · 1 hour · Solutions, Electrochemistry, Chemical Kinetics; d- and f-Block, Coordination Compounds", plan:"Basic or Premium", basic:1, file:"papers/CBSE12-T02PI.pdf" },
  { no:"CBSE12-T02IO", name:"Test 2 · Inorganic + Organic", test:1, info:"25 marks · 1 hour · d- and f-Block, Coordination Compounds; Haloalkanes to Biomolecules", plan:"Basic or Premium", basic:1, file:"papers/CBSE12-T02IO.pdf" },
  { no:"CBSE12-T02OP", name:"Test 2 · Organic + Physical", test:1, info:"25 marks · 1 hour · Haloalkanes to Biomolecules; Solutions, Electrochemistry, Chemical Kinetics", plan:"Basic or Premium", basic:1, file:"papers/CBSE12-T02OP.pdf" },
  { no:"CBSE12-M01", name:"Full mock 1", info:"70 marks · 3 hours · full syllabus", plan:"Basic or Premium", basic:1, file:"papers/CBSE12-M01.pdf" },
  { no:"CBSE12-M02", name:"Full mock 2", info:"70 marks · 3 hours · full syllabus", plan:"Premium", file:"papers/CBSE12-M02.pdf" },
  { no:"CBSE12-M03", name:"Full mock 3", info:"70 marks · 3 hours · full syllabus", plan:"Premium", file:"papers/CBSE12-M03.pdf" }
],
  PLANS: [
  { id:"free", name:"Free check", price:"₹0", per:"one time", pts:["One 25-mark test: Physical, Inorganic or Organic","AI-marked, then checked by Gunjan","Red-pen PDF and top 3 mistakes"], left:"free seats" },
  { id:"basic", name:"Basic", price:"₹199", per:"a month", pts:["Any four 25-mark tests","1 full 70-mark mock","AI-marked against the marking scheme","Red-pen PDF and top 3 mistakes"], left:"seats" },
  { id:"premium", name:"Premium", price:"₹499", per:"a month", pts:["Any four 25-mark tests","3 full 70-mark mocks","Every paper also checked by Gunjan, IIT Madras alumna","Red-pen PDF, top 3 mistakes and her comment"], left:"seats", top:1 }
]
};
