# Code Ripple — auditing the *entire* US Internal Revenue Code with SubQ Savant

**Code Ripple hunts for drafting defects in current federal tax law that only show up when one provision is read against another, possibly hundreds of sections away.** At its core is Savant, the one model that can hold all of title 26 of the United States Code at once — 2.34 million tokens — and that confirms, for every candidate, that nothing anywhere else in the Code resolves it. Agents with keyword search propose candidates in parallel; Savant sweeps the whole Code, reads the Code and the Treasury regulations together, and certifies or kills each finding.

Run on the Code as amended through Public Law 119-154 (December 2, 2026) — the first full year after the 2025 reconciliation act (P.L. 119-21) rewrote large parts of it — Code Ripple produced **13 verified drafting defects that, as far as we can determine, nobody has published**, including:

- **Homeowners who refinance a pre-2018 mortgage lose the $1 million grandfather, as written.** The 2025 law moved the grandfather rule from §163(h)(3)(F)(i)(III) to (i)(IV) but left the refinancing rule pointing at (i)(III), now a rule about mortgage-insurance premiums. First hits 2026 returns.
- **IRA custodians face a double penalty from a stale cross-reference** (§6693(a) still cites §6724(d)(2)(X), now the tip statement; the IRA statement is (Z)).
- **Venture funds distributing small-business stock still face a 5-year rule** the same law shortened to 3 years for every other purpose (§1202(h)(2)(C)).
- **Selling a clean-energy credit sidesteps the new recapture for payments to prohibited foreign entities** (§50(a)(4)), and **a foreign-entity grandfather can never apply** because its two dates contradict each other (§7701(a)(52)).
- **Section 168 grants 100% bonus depreciation to sound recordings that the same section says it does not cover** (§168(k)(2)(A)(i)(VI) vs §168(f)(4)) — found by Savant's whole-Code sweep.

**Live demo page: https://fjnunezp75.github.io/code-ripple/**

Full evidence for each finding (official text, cross-references, consequence, proposed fix, verification trail): [`findings/FINDINGS.md`](findings/FINDINGS.md).

> These are drafting defects in the statutory text, not policy opinions. "Unpublished" means we checked the Joint Committee on Taxation's General Explanation (JCS-1-26), the US Code editors' notes, IRS/Treasury guidance, bar-association reports and the web and found nothing; it does not prove nobody noticed. Nothing here is tax advice.

---

## Why it matters

The Internal Revenue Code governs how the United States raises **$5.3 trillion a year from 271 million returns** ([IRS Data Book, FY2025](https://www.irs.gov/newsroom/irs-describes-agencys-activities-in-fiscal-year-2025-data-book)). A single wrong cross-reference or date is enough to change who owes what. In the same 2025 law, one amendment directed at the wrong subsection left the repeal of a home-energy credit scored at **$21.2 billion** open to dispute ([CRS IN12625](https://www.congress.gov/crs_external_products/IN/PDF/IN12625/IN12625.2.pdf)), with members of Congress publicly arguing the credit is still law. Drafting errors can only be fixed by new legislation, which usually takes years; until then taxpayers, the IRS and the courts work from text that says something Congress did not mean. Several of the defects below hit **2026 returns**, filed from January 2027. Finding them *before* they are relied on — across 2.34 million tokens where the conflicting provisions can be hundreds of sections apart — is exactly the kind of work no human reviewer and no 1M-token model can do exhaustively.

## Why this needs Savant (and not a 1M-token model with retrieval)

A drafting defect of this kind is a *relation* between provisions: a cross-reference renumbered in one section and left stale in another, a threshold changed here but relied on there, a definition scoped to one subsection and used in a different one. You do not know in advance which pair of provisions to compare — that is the whole problem. Code Ripple uses Savant for the three jobs that require holding the whole corpus:

1. **Whole-Code sweeps.** For each block of 2025-2026 changes, Savant gets the *complete* current Code (2.34M tokens) and is asked for defects anywhere in the Code caused by those changes. No chunking, no retrieval.
2. **Code + regulations in one request (4,000,783 tokens).** The current Code together with the current Treasury regulations (26 CFR, eCFR as of 2026-12-10) that implement the changed sections, to find regulations made obsolete or contradictory by the new law. No 1M-context model can hold both.
3. **Absence verification.** For every finalist, Savant re-reads the *entire* Code and answers one question: *is there any provision anywhere — a definition, a coordination rule, a "notwithstanding" clause, an enacted future amendment — that resolves this?* Proving a negative over 2.34M tokens is exactly what retrieval cannot guarantee: you cannot retrieve what you don't know exists.

Other models help where long context is not the point: Claude agents with `grep` generate candidates in parallel, and an adversarial reviewer (GPT, frontier tier) tries to demolish each finding. Savant does all the long-context work.

## Pipeline

```
OLRC USLM XML (title 26, release point 119-154)
  ├─ plain text + enacted-but-not-yet-effective amendments          (add_prospective.py)
  ├─ deterministic stale-cross-reference scanner, 28,684 references  (escaner_remisiones.py)
  ├─ 6 focus blocks of 2025-2026 changes (136 amended + 22 new sections)  (bloques.py)
  │
  ├─ GENERATE  Savant whole-Code sweeps (6 blocks × 2 rounds)         (barrido.mjs)
  │            Savant Code + 26 CFR in one call                       (barrido_regs.mjs)
  │            6 Claude agents with grep, same task                   (prompts/agent_task.txt)
  │
  ├─ VERIFY    quotes checked verbatim against the official text      (consolidar.py)
  │            per-finding dossier built from the official XML         (expedientes.py)
  │            adversarial legal review + prior-publication search    (prompts/adversarial_review_es.md)
  │            Savant absence check over the whole Code                (ausencia.mjs)
  │
  └─ REPORT    findings/FINDINGS.md, scoreboard
```

## Results and honest scoreboard

| Stage | Output | What survived |
|---|---:|---|
| Savant whole-Code sweeps (6 blocks, 2 rounds, 2.34M tokens per call) | 84 candidates | 14 passed adversarial review — 10 of them already documented by the JCT, the US Code editors, the NYSBA or law firms; 4 not found published |
| Claude agents with `grep` (6 blocks) | 66 candidates | 26 passed — 7 already documented, 19 not found published |
| Savant Code + 26 CFR in one request (4,000,783 tokens) | 20 regulation-statute mismatches | **20 of 20 real** (quotes verified; each later acknowledged by the IRS in forms, notices or proposed regulations) |
| Savant absence check, entire Code per finalist | 22 finalists | 22 confirmed unresolved anywhere in the Code; negative controls: 3 known non-defects were run through the same check — the two that another provision resolves were rejected with the resolving provision quoted; the third, a deliberate policy choice, was not (the absence check tests textual resolution; intent is judged by the adversarial review) |
| **Published** | | **13 verified findings** ([FINDINGS.md](findings/FINDINGS.md)) |

Cost of all 36 Savant calls in this run: $8.01 in total (≈$0.24 per whole-Code call, ≈$0.025 when the Code prefix is cached).

What the numbers say:

- Savant's sweeps re-discovered on their own ten defects that experts had already documented (JCT technical-correction notes, US Code editors' notes, NYSBA reports, law-firm alerts) — strong evidence that a single pass over the whole Code sees cross-provision defects — but as a blind discoverer it produced fewer *new* findings than agents with search, and more false alarms (precision 17% vs 39% after adversarial review).
- Where Savant is irreplaceable is where the whole corpus must be in view at once: reading statute and regulations together (4.0M tokens, 20/20 correct) and certifying for each candidate that nothing anywhere in 2.34M tokens resolves it. Agents propose; Savant confirms or kills.
- The adversarial review discarded 57% of all 150 candidates and left 16% as doubtful; enacted-but-not-yet-effective amendments were the single biggest source of model false positives until we put them in the context.

Lessons we paid for:

- **Feed the model the enacted future amendments.** The official current text omits amendments that are enacted but not yet effective. Without them, Savant flagged an "inconsistency" in the opportunity-zone rules that a 2027 amendment already fixes. We now append them to each section (`add_prospective.py`).
- **Verification is where the value is.** Most model-generated "defects" are explained somewhere (JCT, IRS guidance, an ordering rule): the adversarial review discarded 57 % of candidates. The ones left are solid.
- **One long call at a time.** The API enforces a concurrent-input-token limit; with ~2.3M-token requests, run them serially. A cancelled client request keeps running on the server.

## Reproduce

Requirements: Node ≥ 18, Python ≥ 3.10, `curl`, `unzip`, and your own key in `SUBQ_API_KEY`.

```bash
export SUBQ_API_KEY=...        # never commit it
./run_pipeline.sh              # downloads the official XML, runs every stage serially
```

Typical cost per whole-Code Savant call: ~$0.24 (2.34M input tokens at $0.10/M plus reasoning), ~$0.025 with the Code prefix cached; wall time 40 seconds to 33 minutes. The Code + regulations call (4.0M tokens) took 27.5 minutes and cost $0.46.

## Data sources

- Title 26, United States Code — Office of the Law Revision Counsel, USLM XML, release point 119-154.
- 26 CFR — eCFR versioner API, 2026-12-10.
- Prior-publication checks: JCT JCS-1-26 (May 2026), US Code editorial notes, IRS notices/IRB, NYSBA Tax Section reports, practitioner commentary.

All inputs are public-domain US government works.

## Repository layout

- `findings/FINDINGS.md` — the 13 verified findings with full evidence.
- `docs/index.html` — one-page demo of the results.
- `scripts/` — every stage of the pipeline; `run_pipeline.sh` runs them in order.
- `prompts/` — the shared agent task and the adversarial-review instructions (the review was run in Spanish).
- `results/` — raw outputs: Savant sweeps (`B*_r*.json`; `B3_r2` and `B6_r2` were skipped to free API capacity, and `B1_r2` is a degraded run after a stream retry), the 4.0M-token Code + regulations call (`REGS_r1.json`), Claude agents, the adversarial reviews, the Savant absence checks and negative controls, and the scoreboard.
- `data/regs_selection.json` — which 26 CFR sections implement the changed Code sections.

License: MIT for the code. Statutory and regulatory texts are US Government works in the public domain.
