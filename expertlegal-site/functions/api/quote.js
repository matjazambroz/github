// Cloudflare Pages Function: POST /api/quote
// Pošlje povpraševanje prek Resend. Potrebuje skrivnosti v nastavitvah projekta:
//   RESEND_API_KEY  (skrivnost)
//   QUOTE_TO        (npr. amidas@amidas.si)
//   QUOTE_FROM      (npr. "Amidas spletna stran <povprasevanje@expertlegal.si>", domena mora biti preverjena v Resendu)
const clean = (v, max = 4000) => String(v ?? '').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max);
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json' } });

export async function onRequestPost({ request, env }) {
  let fd;
  try { fd = await request.formData(); } catch { return json({ ok: false }, 400); }
  if (clean(fd.get('website'))) return json({ ok: true }); // honeypot: tiho zavrnemo bote
  const d = Object.fromEntries(['name', 'company', 'email', 'service', 'from', 'to', 'message', 'lang'].map((k) => [k, clean(fd.get(k), k === 'message' ? 6000 : 200)]));
  if (!d.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || fd.get('consent') !== 'on') return json({ ok: false, error: 'invalid' }, 422);
  if (!env.RESEND_API_KEY || !env.QUOTE_TO || !env.QUOTE_FROM) return json({ ok: false, error: 'not-configured' }, 501);

  const r = await sendEnquiry(d, env);
  return r.ok ? json({ ok: true }) : json({ ok: false, error: 'send-failed' }, 502);
}

// Skupno pošiljanje povpraševanja (obrazec in MCP): vrne Response iz Resenda
async function sendEnquiry(d, env, source = '') {
  const rows = [['Ime', d.name], ['Podjetje', d.company], ['E-pošta', d.email], ['Storitev', d.service], ['Jezik', `${d.from} → ${d.to}`], ['Stran', d.lang], ['Sporočilo', d.message]];
  if (source) rows.push(['Vir', source]);
  const html = rows.map(([k, v]) => `<p><strong>${k}:</strong><br>${esc(v || '').replace(/\n/g, '<br>')}</p>`).join('');
  return fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({ from: env.QUOTE_FROM, to: [env.QUOTE_TO], reply_to: d.email, subject: `${source ? '[' + source + '] ' : ''}Povpraševanje: ${d.name}${d.company ? ' (' + d.company + ')' : ''}`, html }),
  });
}
