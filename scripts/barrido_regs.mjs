// Código vigente + reglamentos del Tesoro vigentes (26 CFR, eCFR a 2026-12-10) en UNA llamada (~3M tokens).
// Busca reglamentos obsoletos o contradictorios con el Código vigente tras las leyes de 2025-2026.
// Uso: node barrido_regs.mjs <codeFile> <regsFile> <focusFile> <outFile> [effort] [maxTokens]
import fs from 'node:fs';
import { chatStream } from './savant_stream.mjs';

const [codeFile, regsFile, focusFile, outFile, effort = 'high', maxTok = '250000'] = process.argv.slice(2);
const code = fs.readFileSync(codeFile, 'utf8');
const regs = fs.readFileSync(regsFile, 'utf8');
const focus = fs.readFileSync(focusFile, 'utf8');
const SYSTEM = 'You are a senior technical-corrections reviewer for federal tax legislation. You are rigorous, you quote verbatim, and you never report policy disagreements as defects.';
const TASK = `TASK
Above are (1) the complete CURRENT Internal Revenue Code (title 26, United States Code, through Public Law 119-154, December 2, 2026) and (2) the CURRENT text of the Treasury regulations (26 CFR, as of December 10, 2026) that implement the Code sections changed in 2025-2026. The FOCUS BLOCK lists those changed sections and their 2025-2026 amendment history.

Find Treasury REGULATIONS that are now OBSOLETE, INCONSISTENT or UNWORKABLE under current law because of the 2025-2026 amendments: a regulation that still implements a rule, threshold, definition, cross-reference, section number, election or date that the Code no longer contains, or that contradicts the current statute, so that a taxpayer following the regulation would get a result different from the statute. Also report statutory provisions that now point to regulatory concepts that no longer fit.
Prefer issues with real-world effect (taxpayers or IRS relying on the wrong rule). Do NOT report: regulations that merely have not yet been updated for brand-new provisions with no conflict; purely stylistic issues; policy disagreements.
Report up to 20 findings, most important first. Do not return an empty list unless you are certain there are none.
For each finding give:
- provision: the 26 CFR section (e.g. "26 CFR 1.174-3(a)") or Code provision at fault;
- related_provisions: the current Code provision(s) it conflicts with;
- defect_type: obsolete_regulation, conflicting_regulation, bad_cross_reference, or other;
- quote_main: VERBATIM text of the regulation (at most 40 words);
- quote_related: VERBATIM text of the current Code provision (at most 40 words);
- explanation: 3-5 sentences with the mechanism and a concrete example of the wrong result;
- who_is_affected: which taxpayers, rough magnitude (say if it is a guess);
- suggested_fix: one sentence;
- confidence: high, medium or low.`;
const SCHEMA = { type: 'object', additionalProperties: false, required: ['findings'], properties: { findings: { type: 'array', items: {
  type: 'object', additionalProperties: false,
  required: ['provision', 'related_provisions', 'defect_type', 'quote_main', 'quote_related', 'explanation', 'who_is_affected', 'suggested_fix', 'confidence'],
  properties: {
    provision: { type: 'string' }, related_provisions: { type: 'string' },
    defect_type: { type: 'string', enum: ['obsolete_regulation', 'conflicting_regulation', 'bad_cross_reference', 'other'] },
    quote_main: { type: 'string' }, quote_related: { type: 'string' }, explanation: { type: 'string' },
    who_is_affected: { type: 'string' }, suggested_fix: { type: 'string' },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] } } } } } };

const user = `<internal_revenue_code edition="current, through Public Law 119-154 (December 2, 2026)">\n${code}\n</internal_revenue_code>\n\n<treasury_regulations source="eCFR" as_of="2026-12-10">\n${regs}\n</treasury_regulations>\n\n${focus}\n\n${TASK}`;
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
fs.writeFileSync(outFile, JSON.stringify({ effort, status: r.status, wallMs: Date.now() - t0, attempts: r.attempts, usage: u, usd, finish: r.finish,
  findings, error: findings ? undefined : (r.error ?? 'no content'), events: r.events, content: findings ? undefined : r.content?.slice(0, 3000),
  reasoning_tail: r.reasoning ? r.reasoning.slice(-4000) : undefined }, null, 2));
console.log(outFile, 'status', r.status, 'wall', Math.round((Date.now() - t0) / 1000), 's', 'tokens', JSON.stringify(u), 'usd', usd?.toFixed(3), 'findings', findings?.length ?? 'ERR', r.error ?? '');
