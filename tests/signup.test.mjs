import assert from 'node:assert/strict';
import { subscribe, confirm, unsubscribe } from '../lib/signup.js';

// tiny in-memory stand-in for D1 that understands the statements used
const rows = new Map();
const DB = { prepare(sql) { return { bind(...a) { return {
  async first() { if (sql.includes('WHERE email')) return rows.get(a[0]) ?? null;
    for (const [email, r] of rows) if (r.token === a[0]) return { email, ...r }; return null; },
  async run() {
    if (sql.startsWith('INSERT')) rows.set(a[0], { token: a[1], status: a[2], created_at: a[3], confirmed_at: a[4] });
    else if (sql.startsWith('UPDATE') && sql.includes('WHERE email')) { const r = rows.get(a[2]); r.status = a[0]; r.confirmed_at = a[1]; }
    else if (sql.startsWith('UPDATE')) { for (const r of rows.values()) if (r.token === a[2]) { r.status = a[0]; r.confirmed_at = a[1]; } }
    else if (sql.startsWith('DELETE')) { for (const [e, r] of rows) if (r.token === a[0]) rows.delete(e); }
  } }; } }; } };
const sent = [];
globalThis.fetch = async (url, init) => { sent.push({ url, ...JSON.parse(init.body) }); return new Response('{}', { status: 200 }); };
const env = { DB, RESEND_API_KEY: 'k' };
const post = (email, extra = {}, json = true) => { const fd = new FormData(); fd.set('email', email); for (const [k, v] of Object.entries(extra)) fd.set(k, v);
  return new Request('https://neinainoi.com/api/subscribe', { method: 'POST', body: fd, headers: json ? { accept: 'application/json' } : {} }); };

// signing up puts the address on the list at once, and sends exactly one email: the welcome
let r = await subscribe(post(' Ana@Example.com '), env);
assert.equal(r.status, 200);
assert.equal(rows.get('ana@example.com').status, 'confirmed');
assert.ok(rows.get('ana@example.com').confirmed_at);
assert.equal(sent.length, 1);
assert.equal(sent[0].subject, 'you are on the list');
assert.equal(sent[0].from, 'neinainoi <hello@neinainoi.com>');
assert.match(sent[0].text, /signing up at neinainoi\.com/);
assert.match(sent[0].text, /instagram @nei\.nai\.noi\n/);
assert.match(sent[0].html, /instagram\.com\/nei\.nai\.noi/);
assert.ok(!/confirm/i.test(sent[0].text + sent[0].html));
const t = rows.get('ana@example.com').token;
assert.equal(sent[0].headers['List-Unsubscribe'], `<https://neinainoi.com/api/unsubscribe?t=${t}>`);

// signing up again sends nothing
await subscribe(post('ana@example.com'), env);
assert.equal(sent.length, 1); assert.equal(rows.size, 1);

// an address left pending by the old two-step flow joins the list on its next signup
rows.set('old@example.com', { token: 'oldtoken', status: 'pending', created_at: 'x' });
await subscribe(post('old@example.com'), env);
assert.equal(rows.get('old@example.com').status, 'confirmed'); assert.equal(sent.length, 2);

// old confirm links still work, and never send a second welcome
rows.set('late@example.com', { token: 'latetoken', status: 'pending', created_at: 'x' });
r = await confirm(new Request('https://neinainoi.com/api/confirm?t=latetoken'), env);
assert.equal(r.headers.get('location'), 'https://neinainoi.com/confirmed.html');
assert.equal(rows.get('late@example.com').status, 'confirmed'); assert.equal(sent.length, 3);
await confirm(new Request('https://neinainoi.com/api/confirm?t=latetoken'), env);
assert.equal(sent.length, 3);
r = await confirm(new Request('https://neinainoi.com/api/confirm?t=bogus'), env);
assert.equal(r.headers.get('location'), 'https://neinainoi.com/');

// bad input, bots, no JavaScript
r = await subscribe(post('not an email'), env); assert.equal(r.status, 400);
r = await subscribe(post('bot@spam.com', { website: 'x' }), env); assert.equal(r.status, 200); assert.ok(!rows.has('bot@spam.com'));
r = await subscribe(post('nojs@example.com', {}, false), env);
assert.equal(r.status, 303); assert.equal(r.headers.get('location'), 'https://neinainoi.com/thanks.html');

// unsubscribe deletes the address
r = await unsubscribe(new Request(`https://neinainoi.com/api/unsubscribe?t=${t}`), env);
assert.ok(!rows.has('ana@example.com'));
assert.equal(r.headers.get('location'), 'https://neinainoi.com/unsubscribed.html');

for (const m of sent) {
  assert.ok(sent.every((x) => x.from === 'neinainoi <hello@neinainoi.com>'));
  assert.ok(!/[–—]/.test(m.text + m.html));
  assert.ok(!/color:#|background/i.test(m.html)); // no forced colours: readable in dark mode
  assert.ok(!/<p[ >]/.test(m.html));               // no paragraph gaps
}
console.log('all signup checks passed,', sent.length, 'mails captured');
