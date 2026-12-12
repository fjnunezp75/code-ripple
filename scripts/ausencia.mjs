// Verificación de AUSENCIA con Savant: con el Título 26 vigente completo (más modificaciones aprobadas aún no
// vigentes), comprueba si ALGUNA disposición resuelve, neutraliza o contradice un defecto candidato.
// Uso: node ausencia.mjs <codeFile> <candidatosJson> <outDir> [effort] [maxTokens]
// candidatosJson: [{ "id": "...", "claim": "texto del defecto con disposiciones y citas" }, ...]
import fs from 'node:fs';
import { chatStream } from './savant_stream.mjs';

const [codeFile, candFile, outDir, effort = 'high', maxTok = '120000'] = process.argv.slice(2);
const aug = codeFile.replace(/\.txt$/, '_con_prospectivas.txt');
const code = fs.readFileSync(fs.existsSync(aug) ? aug : codeFile, 'utf8');
const cands = JSON.parse(fs.readFileSync(candFile, 'utf8'));
const SYSTEM = 'You are a senior technical-corrections reviewer for federal tax legislation. You are rigorous, you quote verbatim, and you never report policy disagreements as defects.';
const SCHEMA = { type: 'object', additionalProperties: false,
  required: ['verdict', 'resolving_provisions', 'quotes', 'reasoning', 'confirmed_defect_statement'],
  properties: {
    verdict: { type: 'string', enum: ['DEFECT_CONFIRMED', 'RESOLVED_ELSEWHERE', 'NOT_A_DEFECT', 'UNCERTAIN'] },
    resolving_provisions: { type: 'string' },
    quotes: { type: 'string' },
    reasoning: { type: 'string' },
    confirmed_defect_statement: { type: 'string' } } };

fs.mkdirSync(outDir, { recursive: true });
for (const c of cands) {
  const out = `${outDir}/${c.id}.json`;
  if (fs.existsSync(out)) continue;
  const TASK = `TASK — ABSENCE CHECK
Above is the complete CURRENT Internal Revenue Code (title 26, through Public Law 119-154, December 2, 2026). Lines marked [ENACTED AMENDMENT NOT YET IN EFFECT] are enacted amendments effective for later periods.

A reviewer claims the following drafting defect:
<claim>
${c.claim}
</claim>

Search the WHOLE Code above for ANY provision that resolves, neutralizes, overrides or contradicts this claim: general coordination or ordering rules, definitions (including ones in other sections or in section 7701), "notwithstanding" clauses, regulatory authority that expressly addresses the point, effective-date or transition rules, enacted future amendments, or another reading of the cited text that removes the problem. Also check that the cited text says what the claim says.
Answer:
- verdict: DEFECT_CONFIRMED (the text produces the claimed result and nothing in the Code resolves it), RESOLVED_ELSEWHERE, NOT_A_DEFECT (misreading or clearly intended), or UNCERTAIN;
- resolving_provisions: provisions that resolve or bear on it ("" if none);
- quotes: VERBATIM text supporting your verdict (up to 3 quotes of at most 40 words each, separated by " || ");
- reasoning: 3-6 sentences;
- confirmed_defect_statement: if DEFECT_CONFIRMED, one precise sentence stating the defect and its consequence; otherwise "".`;
  const user = `<internal_revenue_code edition="current, through Public Law 119-154 (December 2, 2026)">\n${code}\n</internal_revenue_code>\n\n${TASK}`;
  const t0 = Date.now();
  const r = await chatStream({ messages: [{ role: 'system', content: SYSTEM }, { role: 'user', content: user }],
    reasoning_effort: effort, max_tokens: Number(maxTok),
    response_format: { type: 'json_schema', json_schema: { name: 'absence', strict: true, schema: SCHEMA } } }, { retries: 2 });
  let data = null;
  try { data = r.status === 200 && r.content ? JSON.parse(r.content) : null; } catch (e) { r.error = 'bad JSON ' + e; }
  const u = r.usage ?? {}; const cached = u.prompt_tokens_details?.cached_tokens ?? 0;
  const usd = u.prompt_tokens ? ((u.prompt_tokens - cached) * 0.10 + cached * 0.01 + (u.completion_tokens ?? 0) * 0.50) / 1e6 : null;
  fs.writeFileSync(out, JSON.stringify({ id: c.id, claim: c.claim, status: r.status, wallMs: Date.now() - t0, usage: u, usd, data, error: data ? undefined : (r.error ?? 'no content') }, null, 2));
  console.log(new Date().toISOString().slice(11, 19), c.id, r.status, Math.round((Date.now() - t0) / 1000) + 's', 'cached', cached, 'usd', usd?.toFixed(3), data?.verdict ?? 'ERR');
}
