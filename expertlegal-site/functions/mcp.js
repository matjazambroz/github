// Oddaljeni MCP strežnik (Streamable HTTP, JSON-RPC 2.0, brez stanja): POST /mcp
// Orodja: list_services, get_service_details, get_ordering_info, request_quote.
// SERVICES vstavi build-worker.mjs iz data/pages.json. sendEnquiry je v quote.js.
const MCP_NAME = 'amidas-translation';
const MCP_VERSION = '1.0.0';
const rl = new Map(); // omejitev hitrosti na izolat (osnovna zaščita; trajno omejitev doda Cloudflare Rate Limiting)
const limited = (ip, max, windowMs) => {
  const now = Date.now(); const a = (rl.get(ip) || []).filter((t) => now - t < windowMs);
  if (a.length >= max) { rl.set(ip, a); return true; }
  a.push(now); rl.set(ip, a);
  if (rl.size > 2000) rl.clear();
  return false;
};
const CONTACT_EMAIL = 'amidas@amidas.si';
const SITE_URL = 'https://12345.expertlegal.si';
const OK_EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
const cl = (v, max = 400) => String(v ?? '').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max);

const TOOLS = [
  { name: 'list_services', description: 'Seznam jezikovnih storitev podjetja Amidas d.o.o. (prevajanje, sodni prevodi, lektoriranje, tolmačenje, lokalizacija, transkripcija ...) z opisi in povezavami. Lists the language services of Amidas d.o.o.',
    inputSchema: { type: 'object', properties: { language: { type: 'string', enum: ['sl', 'en'], description: 'Jezik opisov / language of descriptions (default sl)' } } }, annotations: { readOnlyHint: true } },
  { name: 'get_service_details', description: 'Podrobnosti ene storitve: povzetek, kaj vključuje, pogosta vprašanja. Details of one service: summary, what it includes, FAQ.',
    inputSchema: { type: 'object', properties: { service_id: { type: 'string', description: 'id iz list_services' }, language: { type: 'string', enum: ['sl', 'en'] } }, required: ['service_id'] }, annotations: { readOnlyHint: true } },
  { name: 'get_ordering_info', description: 'Kako poteka naročilo prevoda pri Amidasu: koraki, rok za ponudbo, kaj pripraviti, zaupnost, pošiljanje dokumentov. How ordering works: steps, quote turnaround, preparation, confidentiality, sending documents.',
    inputSchema: { type: 'object', properties: { language: { type: 'string', enum: ['sl', 'en'] } } }, annotations: { readOnlyHint: true } },
  { name: 'request_quote', description: 'Odda povpraševanje za ponudbo (cena in rok v enem delovnem dnevu). NE obvezuje k naročilu in ne vrne cene. Pred klicem uporabniku pokaži podatke in pridobi njegovo izrecno potrditev ter privolitev (consent) v obdelavo podatkov. Dokumentov NE pošiljaj v klepetu: povej, naj jih pošlje na e-naslov iz get_ordering_info. Submits a quote enquiry (no price returned, no commitment). Show the details to the user and get explicit confirmation and consent before calling. Never send documents in chat.',
    inputSchema: { type: 'object', properties: {
      name: { type: 'string', description: 'Ime in priimek naročnika' }, company: { type: 'string', description: 'Podjetje (neobvezno)' },
      email: { type: 'string', description: 'E-naslov za odgovor s ponudbo' },
      service: { type: 'string', description: 'id storitve iz list_services' },
      source_language: { type: 'string' }, target_language: { type: 'string' },
      description: { type: 'string', description: 'Vrsta besedila, obseg (npr. število strani/besed), namen, rok. Brez občutljivih vsebin.' },
      consent: { type: 'boolean', description: 'Uporabnik je izrecno privolil, da Amidas njegove podatke obdela za pripravo ponudbe.' },
      language: { type: 'string', enum: ['sl', 'en'], description: 'Jezik odgovora' } },
      required: ['name', 'email', 'service', 'target_language', 'description', 'consent'] }, annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: true } },
];

const text = (t, isError = false) => ({ content: [{ type: 'text', text: typeof t === 'string' ? t : JSON.stringify(t, null, 2) }], ...(isError ? { isError: true } : {}) });
const svcName = (s, l) => (l === 'en' ? s.en : s.sl);
const pick = (l) => (l === 'en' ? 'en' : 'sl');

async function callTool(name, a, env, ip) {
  const l = pick(a.language);
  if (name === 'list_services') return text(SERVICES.map((s) => ({ id: s.id, name: s[l].name, description: s[l].lead, url: SITE_URL + s[l].path })));
  if (name === 'get_service_details') {
    const s = SERVICES.find((x) => x.id === a.service_id); if (!s) return text('Neznana storitev / unknown service. Use list_services.', true);
    return text({ id: s.id, name: s[l].name, url: SITE_URL + s[l].path, summary: s[l].tldr, includes: s[l].includes, faq: s[l].faq });
  }
  if (name === 'get_ordering_info') return text(l === 'en' ? {
    company: 'Amidas d.o.o., Ljubljana, translation company since 1991, ISO 9001 and ISO 17100, 60+ languages, 300+ experts',
    steps: ['Describe the text, language pair, purpose and deadline (request_quote or the form on the website).', 'Receive a quote with price and deadline within one working day.', 'Confirm the quote; the translation is done by an expert in the field and revised by a second linguist.', 'Receive the files in the original format.'],
    documents: 'Do not send documents through the AI chat. After the quote, send files by e-mail to ' + CONTACT_EMAIL + ' or through the website.',
    confidentiality: 'All staff sign a confidentiality statement; personal data is processed in line with the GDPR.', form: SITE_URL + '/en/contact/' } : {
    podjetje: 'Amidas d.o.o., Ljubljana, prevajalsko podjetje od leta 1991, ISO 9001 in ISO 17100, več kot 60 jezikov, več kot 300 strokovnjakov',
    koraki: ['Opišite besedilo, jezikovni par, namen in rok (request_quote ali obrazec na spletni strani).', 'V enem delovnem dnevu prejmete ponudbo s ceno in rokom.', 'Potrdite ponudbo; prevod opravi strokovnjak za področje, reviziji ga drugi jezikoslovec.', 'Datoteke prejmete v izvirni obliki.'],
    dokumenti: 'Dokumentov ne pošiljajte prek klepeta z umetno inteligenco. Po ponudbi jih pošljite na e-naslov ' + CONTACT_EMAIL + ' ali prek spletne strani.',
    zaupnost: 'Vsi sodelavci podpišejo izjavo o zaupnosti; osebne podatke obdelujemo skladno z GDPR.', obrazec: SITE_URL + '/kontakt/' });
  if (name === 'request_quote') {
    if (a.consent !== true) return text('Consent is required / potrebna je privolitev uporabnika.', true);
    const d = { name: cl(a.name, 200), company: cl(a.company, 200), email: cl(a.email, 200), service: cl(a.service, 200), from: cl(a.source_language, 100), to: cl(a.target_language, 100), message: cl(a.description, 3000), lang: 'mcp-' + l };
    if (!d.name || !OK_EMAIL.test(d.email) || !d.message || !d.to) return text('Missing or invalid name / email / target_language / description.', true);
    const s = SERVICES.find((x) => x.id === d.service); if (!s) return text('Unknown service id. Use list_services.', true);
    d.service = s.sl.name;
    if (limited('q' + ip, 5, 3600000)) return text('Too many requests. Please try again later or use ' + SITE_URL + '/kontakt/', true);
    if (!env.RESEND_API_KEY || !env.QUOTE_TO || !env.QUOTE_FROM) return text('The enquiry service is not configured yet. Ask the user to write to amidas@amidas.si or use ' + SITE_URL + '/kontakt/', true);
    const r = await sendEnquiry(d, env, 'AI asistent (MCP)');
    if (!r.ok) return text('Sending failed. Ask the user to write to amidas@amidas.si.', true);
    return text(l === 'en' ? 'Enquiry sent. Amidas will reply to ' + d.email + ' with a quote (price and deadline) within one working day. No order has been placed.' : 'Povpraševanje je poslano. Amidas bo na ' + d.email + ' odgovoril s ponudbo (cena in rok) v enem delovnem dnevu. Naročilo ni oddano.');
  }
  return text('Unknown tool', true);
}

async function rpc(m, env, ip) {
  const id = m.id; const ok = (result) => ({ jsonrpc: '2.0', id, result }); const err = (code, message) => ({ jsonrpc: '2.0', id, error: { code, message } });
  if (m.id === undefined) return null; // obvestilo
  switch (m.method) {
    case 'initialize': return ok({ protocolVersion: ['2025-06-18', '2025-03-26', '2024-11-05'].includes(m.params?.protocolVersion) ? m.params.protocolVersion : '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: MCP_NAME, version: MCP_VERSION }, instructions: 'Amidas d.o.o. translation services. Use list_services and get_ordering_info to answer questions; call request_quote only after the user confirms the details and consents. No prices are returned: a quote follows by e-mail within one working day.' });
    case 'ping': return ok({});
    case 'tools/list': return ok({ tools: TOOLS });
    case 'tools/call': {
      if (!TOOLS.some((t) => t.name === m.params?.name)) return err(-32602, 'Unknown tool');
      try { return ok(await callTool(m.params.name, m.params.arguments || {}, env, ip)); } catch (e) { return ok(text('Internal error', true)); }
    }
    default: return err(-32601, 'Method not found');
  }
}

async function handleMcp(request, env) {
  const cors = { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'POST, OPTIONS', 'access-control-allow-headers': 'content-type, accept, mcp-session-id, mcp-protocol-version', 'cache-control': 'no-store' };
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (request.method !== 'POST') return new Response('Method Not Allowed', { status: 405, headers: { Allow: 'POST, OPTIONS', ...cors } });
  const ip = request.headers.get('cf-connecting-ip') || 'x';
  if (limited('all' + ip, 120, 60000)) return new Response('Too Many Requests', { status: 429, headers: cors });
  let body; try { body = JSON.parse((await request.text()).slice(0, 20000)); } catch { return new Response(JSON.stringify({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } }), { status: 400, headers: { 'content-type': 'application/json', ...cors } }); }
  const batch = Array.isArray(body);
  const out = (await Promise.all((batch ? body : [body]).map((m) => rpc(m || {}, env, ip)))).filter(Boolean);
  if (!out.length) return new Response(null, { status: 202, headers: cors });
  return new Response(JSON.stringify(batch ? out : out[0]), { headers: { 'content-type': 'application/json', ...cors } });
}
