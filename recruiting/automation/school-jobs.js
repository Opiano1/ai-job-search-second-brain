// Reads the job listings of a 12twenty careers site (INSEAD CareerGlobe and others) already on screen, loading more until it reaches older postings.
// Run in a tab on https://[your school].12twenty.com/jobPostings#/jobPostings/index . It only reads: it never applies.
// It replaces the page with a plain list. Read the page text after it returns "Done".
// DAYS: how far back to go. Nothing is sent anywhere.
await (async () => {
  const DAYS = 4, LIMIT_MS = 40000, start = Date.now();
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const links = () => [...document.querySelectorAll('tr a[href*="jobPostings/"]')].filter((a) => /\/\d{8,}/.test(a.getAttribute('href')));
  const age = (t) => { const m = t.match(/(\d+|an?) (minute|hour|day|week|month)s? ago/); if (!m) return /today|just now/i.test(t) ? 0 : null; const n = +m[1] || 1; return { minute: 0, hour: 0, day: n, week: n * 7, month: n * 30 }[m[2]]; };
  const jobs = new Map();
  const take = () => links().forEach((a) => {
    const id = a.getAttribute('href').match(/\/(\d{8,})/)[1], row = a.closest('tr');
    const l = row.innerText.split('\n').map((x) => x.trim()).filter(Boolean);
    if (l.length < 3 || jobs.has(id)) return;
    jobs.set(id, { id, title: l[0], company: l[1], place: l[2].replace(/\s*(Full Time Role|Internship|Part Time Role|Contract).*$/i, '').trim(), age: age(row.innerText), promoted: /Recommended for you|FEATURED/i.test(row.innerText) });
  });
  const reset = [...document.querySelectorAll('a,button')].find((b) => /^reset filters$/i.test(b.innerText.trim()) && b.offsetParent);
  if (reset) { reset.click(); await sleep(4000); }
  while (!links().length && Date.now() - start < 15000) await sleep(500);
  let why = 'time limit', stuck = 0;
  while (Date.now() - start < LIMIT_MS) {
    const before = jobs.size; take();
    const dated = [...jobs.values()].filter((j) => !j.promoted && j.age !== null);
    if (dated.slice(-8).length === 8 && dated.slice(-8).every((j) => j.age > DAYS)) { why = 'reached older postings'; break; }
    stuck = jobs.size === before ? stuck + 1 : 0;
    if (stuck > 12) { why = 'no more loaded'; break; }
    const more = [...document.querySelectorAll('a,button,div,span')].find((b) => b.children.length < 2 && /^load more results/i.test(b.innerText.trim()));
    if (more) more.click(); else window.scrollTo(0, document.body.scrollHeight);
    await sleep(900);
  }
  const all = [...jobs.values()], keep = all.filter((j) => j.age === null || j.age <= DAYS);
  const pre = document.createElement('pre');
  pre.style.cssText = 'white-space:pre-wrap;font:13px/1.4 monospace;padding:20px';
  const place = (p) => p.replace(/^Remote\/Telecommute$/i, 'Remote').replace(/ - ([A-Z]{2})$/, ', $1, United States');
  // the job number is shown in two parts: page readers mistake some 14-digit numbers for card numbers
  pre.textContent = 'SCHOOL SITE JOBS: ' + keep.length + ' from the last ' + DAYS + ' days, ' + all.length + ' read, stopped because: ' + why + '\n' + keep.map((j) => [j.id.slice(0, 8) + ' ' + j.id.slice(8), j.company, j.title, place(j.place), j.age + 'd'].join(' ~ ')).join('\n');
  document.body.innerHTML = ''; document.body.appendChild(pre);
  return 'Done: ' + keep.length + ' kept, ' + all.length + ' read, ' + why + ', ' + Math.round((Date.now() - start) / 1000) + 's';
})()
