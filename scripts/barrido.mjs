// Auditoría del Título 26 VIGENTE con Savant: Código completo (prefijo idéntico, cacheable) + foco del bloque.
// Uso: node barrido.mjs <codeFile> <focusFile> <outFile> [effort] [maxTokens]
import fs from 'node:fs';
import { chatStream } from './savant_stream.mjs';

const [codeFile, focusFile, outFile, effort = 'high', maxTok = '250000'] = process.argv.slice(2);
// Si existe la versión con modificaciones aprobadas aún no vigentes, se usa (evita falsos positivos).
const aug = codeFile.replace(/\.txt$/, '_con_prospectivas.txt');
const code = fs.readFileSync(fs.existsSync(aug) ? aug : codeFile, 'utf8');
const usaProspectivas = fs.existsSync(aug);
const focus = fs.readFileSync(focusFile, 'utf8');

const SYSTEM = 'You are a senior technical-corrections reviewer for federal tax legislation. You are rigorous, you quote verbatim, and you never report policy disagreements as defects.';
const TASK = `TASK
Above is the complete CURRENT text of the Internal Revenue Code of 1986 (title 26, United States Code), as amended through Public Law 119-154 (December 2, 2026). Below the Code is a FOCUS BLOCK listing provisions added or amended in 2025-2026, with their amendment history. Lines marked [ENACTED AMENDMENT NOT YET IN EFFECT] (placed at the end of the section they amend) contain amendments already enacted but effective only for later periods (for example, for amounts invested or taxable years beginning after a future date); read the section together with them and do NOT report as a defect an inconsistency that such an enacted future amendment resolves, or that exists only because the current text has not yet been replaced.

Audit CURRENT LAW. Find DRAFTING DEFECTS in the focus provisions, or caused by them ANYWHERE in the Code, that produce a concrete wrong, unintended or legally ambiguous result today. Use the whole Code: the most valuable defects are interactions between a 2025-2026 provision and a provision elsewhere that the drafters did not look at. Look especially for:
- unintended loopholes: two provisions that combine to give a double benefit, an exclusion-plus-deduction, or an escape from a limit that the statute's own text shows was not intended;
- traps: a taxpayer loses a benefit the new provision clearly meant to give, because another provision (definition, phase-out, ordering rule, cross-reference, filing-status rule, AGI definition, information-reporting rule) was not conformed;
- missing conforming amendments: provisions anywhere that still rely on a concept, threshold, defined term, designation, date or section number that changed;
- wrong, dangling or circular cross-references; terms used but never defined for that section; definitions that conflict across related sections;
- effective-date gaps or overlaps, and inconsistent treatment across filing statuses or taxpayer types that the statute's own structure shows was not intended.

Do NOT report: policy choices or disagreements; pure typos, punctuation or headings; issues already flagged in the Code text itself; speculative issues without a concrete example.
Report up to 15 findings, most important (largest real-world effect) first. Do not return an empty list unless you are certain there are no defects; if unsure, report with confidence "low".
For each finding give:
- provision: the main provision (e.g. "26 USC 224(d)(2)");
- related_provisions: the other provisions involved (e.g. "26 USC 62(a); 26 USC 3121(q)");
- defect_type: one of loophole, trap, missing_conforming_amendment, bad_cross_reference, undefined_or_conflicting_term, effective_date, filing_status_anomaly, other;
- quote_main and quote_related: VERBATIM text from the Code above (at most 40 words each; "" if not applicable);
- explanation: 3-5 sentences: the mechanism, a concrete numeric example of the wrong result, and why the statute itself shows it is unintended;
- who_is_affected: which taxpayers and a rough order of magnitude (number of taxpayers or dollars), stating if it is a guess;
- suggested_fix: one sentence of statutory language;
- confidence: high, medium or low.`;

const SCHEMA = { type: 'object', additionalProperties: false, required: ['findings'], properties: { findings: { type: 'array', items: {
  type: 'object', additionalProperties: false,
  required: ['provision', 'related_provisions', 'defect_type', 'quote_main', 'quote_related', 'explanation', 'who_is_affected', 'suggested_fix', 'confidence'],
  properties: {
    provision: { type: 'string' }, related_provisions: { type: 'string' },
    defect_type: { type: 'string', enum: ['loophole', 'trap', 'missing_conforming_amendment', 'bad_cross_reference', 'undefined_or_conflicting_term', 'effective_date', 'filing_status_anomaly', 'other'] },
    quote_main: { type: 'string' }, quote_related: { type: 'string' }, explanation: { type: 'string' },
    who_is_affected: { type: 'string' }, suggested_fix: { type: 'string' },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] } } } } } };

// Código primero (prefijo idéntico en todas las llamadas => caché), luego el foco y la tarea.
const user = `<internal_revenue_code edition="current, through Public Law 119-154 (December 2, 2026)">\n${code}\n</internal_revenue_code>\n\n${focus}\n\n${TASK}`;
const t0 = Date.now();
let lastLog = 0;
const r = await chatStream({
  messages: [{ role: 'system', content: SYSTEM }, { role: 'user', content: user }],
  reasoning_effort: effort, max_tokens: Number(maxTok), store: false,
  response_format: { type: 'json_schema', json_schema: { name: 'findings', strict: true, schema: SCHEMA } },
}, { retries: 2, onProgress: (c, rz) => { if (Date.now() - lastLog > 300000) { lastLog = Date.now(); console.log(new Date().toISOString().slice(11, 19), outFile, 'razonamiento', rz, 'respuesta', c); } } });
let findings = null;
try { findings = r.status === 200 && r.content ? JSON.parse(r.content).findings : null; } catch (e) { r.error = 'bad JSON: ' + String(e); }
const u = r.usage ?? {};
const cached = u.prompt_tokens_details?.cached_tokens ?? 0;
const usd = u.prompt_tokens ? ((u.prompt_tokens - cached) * 0.10 + cached * 0.01 + (u.completion_tokens ?? 0) * 0.50) / 1e6 : null;
const out = { focusFile, usaProspectivas, effort, status: r.status, wallMs: Date.now() - t0, attempts: r.attempts, usage: u, usd, finish: r.finish,
  findings, error: findings ? undefined : (r.error ?? 'no content'), events: r.events, content: findings ? undefined : r.content?.slice(0, 3000),
  reasoning_tail: r.reasoning ? r.reasoning.slice(-4000) : undefined };
fs.writeFileSync(outFile, JSON.stringify(out, null, 2));
console.log(outFile, 'status', r.status, 'wall', Math.round(out.wallMs / 1000), 's', 'tokens', JSON.stringify(u), 'usd', usd?.toFixed(3), 'findings', findings?.length ?? 'ERR', out.error ?? '');
