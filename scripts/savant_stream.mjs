// Streaming Chat Completions client for very long Savant requests (keeps the connection alive).
// Reads SUBQ_API_KEY; never logs it. Retries on network errors, 429 and 5xx.
import https from 'node:https';

const KEY = process.env.SUBQ_API_KEY;
if (!KEY) throw new Error('SUBQ_API_KEY is not set');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function once(body, onProgress) {
  return new Promise((resolve) => {
    const t0 = Date.now();
    let settled = false;
    const done = (v) => { if (!settled) { settled = true; resolve({ ...v, ms: Date.now() - t0 }); } };
    const req = https.request({
      host: 'api.subq.ai', path: '/v1/chat/completions', method: 'POST',
      headers: { Authorization: `Bearer ${KEY}`, 'Content-Type': 'application/json', Accept: 'text/event-stream', 'Content-Length': Buffer.byteLength(body) },
    }, (res) => {
      if (res.statusCode !== 200) {
        const chunks = []; res.on('data', (c) => chunks.push(c));
        res.on('end', () => done({ status: res.statusCode, error: Buffer.concat(chunks).toString('utf8').slice(0, 2000) }));
        res.on('error', (e) => done({ status: res.statusCode, error: String(e) }));
        return;
      }
      let buf = '', content = '', reasoning = '', usage = null, finish = null, sawDone = false, firstTokenMs = null;
      res.setEncoding('utf8');
      res.on('data', (chunk) => {
        buf += chunk;
        let i;
        while ((i = buf.indexOf('\n')) >= 0) {
          const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
          if (line && !line.startsWith('data:') && !line.startsWith(':')) { (globalThis.__streamEvents ??= []).push('RAW ' + line.slice(0, 500)); }
          if (!line.startsWith('data:')) continue;
          const data = line.slice(5).trim();
          if (data === '[DONE]') { sawDone = true; continue; }
          try {
            const j = JSON.parse(data);
            if (j.error || !j.choices) { (globalThis.__streamEvents ??= []).push(data.slice(0, 2000)); }
            const d = j.choices?.[0]?.delta ?? {};
            if (d.content) { content += d.content; if (firstTokenMs === null) firstTokenMs = Date.now() - t0; }
            if (d.reasoning) reasoning += d.reasoning;
            if (d.reasoning_content) reasoning += d.reasoning_content;
            if (j.choices?.[0]?.finish_reason) finish = j.choices[0].finish_reason;
            if (j.usage) usage = j.usage;
            onProgress?.(content.length, reasoning.length);
          } catch { /* ignore keep-alives */ }
        }
      });
      res.on('end', () => done({ status: 200, content, reasoning, usage, finish, sawDone, firstTokenMs, events: (globalThis.__streamEvents ?? []).slice(-20) }));
      res.on('error', (e) => done({ status: 200, content, reasoning, usage, finish, sawDone, error: String(e) }));
    });
    req.on('error', (e) => done({ status: 0, error: String(e) }));
    req.setTimeout(0);
    req.end(body);
  });
}

export async function chatStream(payload, { model = 'subq-savant-1.4', retries = 3, onProgress } = {}) {
  const body = JSON.stringify({ model, ...payload, stream: true, stream_options: { include_usage: true } });
  for (let attempt = 0; ; attempt++) {
    const r = await once(body, onProgress);
    const transient = r.status === 0 || r.status === 429 || r.status >= 500 || (r.status === 200 && !r.sawDone && !r.content);
    if (transient && attempt < retries) {
      console.error(`attempt ${attempt + 1} failed (status ${r.status}, ${r.error ?? 'stream ended without [DONE]'}); retrying`);
      await sleep(5000 * 2 ** attempt + Math.random() * 2000);
      continue;
    }
    return { ...r, attempts: attempt + 1 };
  }
}
