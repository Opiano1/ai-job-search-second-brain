// Lists every future event on a 12twenty careers site (INSEAD CareerGlobe and others). Run in a tab on
// https://[your school].12twenty.com/events#/events/view/1 . It only reads: it never registers.
await (async () => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms)), t0 = Date.now();
  const links = () => [...document.querySelectorAll('tr a[href*="events/"]')].filter((a) => /events\/\d{8,}/.test(a.getAttribute('href')));
  const tab = [...document.querySelectorAll('a')].find((a) => a.innerText.trim() === 'All Events'); if (tab) { tab.click(); await sleep(2500); }
  while (!links().length && Date.now() - t0 < 15000) await sleep(500);
  let last = -1;
  while (links().length !== last && Date.now() - t0 < 35000) {
    last = links().length;
    const more = [...document.querySelectorAll('a,button,div,span')].find((b) => b.children.length < 2 && /^load more results/i.test(b.innerText.trim()));
    if (more) more.click(); else window.scrollTo(0, document.body.scrollHeight);
    await sleep(2000);
  }
  const out = new Map();
  links().forEach((a) => { const id = a.getAttribute('href').match(/events\/(\d{8,})/)[1]; const l = a.closest('tr').innerText.split('\n').map((x) => x.trim()).filter(Boolean); if (l.length > 2) out.set(id, [id.slice(0, 10) + ' ' + id.slice(10), ...l].join(' ~ ')); });
  const pre = document.createElement('pre'); pre.style.cssText = 'white-space:pre-wrap;font:13px/1.4 monospace;padding:20px';
  pre.textContent = 'SCHOOL SITE EVENTS: ' + out.size + '\n' + [...out.values()].join('\n');
  document.body.innerHTML = ''; document.body.appendChild(pre);
  return 'Done: ' + out.size + ' events';
})()
