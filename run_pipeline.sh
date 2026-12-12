#!/usr/bin/env bash
# Code Ripple — full pipeline. Requires Node >= 18, Python >= 3.10, curl, unzip, and SUBQ_API_KEY in the environment.
# Savant calls run ONE AT A TIME: the API enforces a concurrent-input-token limit and each call carries the whole Code
# (~2.34M tokens; ~4.0M for Code + regulations). A cancelled client request keeps running on the server.
set -euo pipefail
cd "$(dirname "$0")"
: "${SUBQ_API_KEY:?Set SUBQ_API_KEY first}"
RP="${RELEASE_POINT:-119/154}"     # OLRC release point: current law through Public Law 119-154
W=work
mkdir -p $W/raw $W/salidas/focos $W/salidas/barrido $W/salidas/claude $W/regs/txt $W/conocidos $W/verificacion/ausencia $W/revision
CODE=$W/salidas/titulo26_vigente_119-154.txt

# 1. Official current text of title 26 (OLRC USLM XML), plain text, plus enacted-but-not-yet-effective amendments
[ -f $W/raw/usc26.xml ] || { curl -sL -o $W/raw/t26.zip "https://uscode.house.gov/download/releasepoints/us/pl/${RP}/xml_usc26@${RP/\//-}.zip"; unzip -o -q $W/raw/t26.zip -d $W/raw; }
python3 -I scripts/usc_to_text_nofn.py $W/raw/usc26.xml $CODE
python3 -I scripts/add_prospective.py $W/raw/usc26.xml $CODE ${CODE%.txt}_con_prospectivas.txt

# 2. Deterministic stale-cross-reference scanner (no model)
python3 -I scripts/escaner_remisiones.py $W/raw/usc26.xml $W/salidas/stale_references.json

# 3. Focus blocks: provisions added or amended in 2025-2026, with their amendment history
python3 -I scripts/bloques.py $W/raw/usc26.xml $W/salidas/focos

# 4. Savant whole-Code sweeps (one block per call; barrido.mjs uses the *_con_prospectivas.txt version)
for f in $W/salidas/focos/B*.txt; do
  node scripts/barrido.mjs $CODE "$f" "$W/salidas/barrido/$(basename "$f" .txt)_r1.json" high 250000
done

# 5. Savant: Code + current Treasury regulations in ONE request (~4.0M tokens)
python3 -I scripts/fetch_regs_xml.py data/regs_selection.json $W/regs/txt "$(date +%F)"
python3 -I scripts/build_regs_corpus.py data/regs_selection.json $W/regs/txt ${CODE%.txt}_con_prospectivas.txt $W/regs/regs.txt
cat $W/salidas/focos/B*.txt > $W/salidas/focus_all.txt
node scripts/barrido_regs.mjs ${CODE%.txt}_con_prospectivas.txt $W/regs/regs.txt $W/salidas/focus_all.txt $W/salidas/barrido/REGS_r1.json high 250000

# 6. Optional second generator: run the Claude-agent task in prompts/agent_task.txt per focus block and save
#    {"findings": [...]} to $W/salidas/claude/<block>.json (any agent with file search can do it).

# 7. Verification: quotes vs official text and grouping; per-finding dossiers from the official XML
[ -f $W/conocidos/conocidos.json ] || echo '[]' > $W/conocidos/conocidos.json
python3 -I scripts/consolidar.py $W
python3 -I scripts/expedientes.py $W
#    Adversarial review: give prompts/adversarial_review_es.md plus the candidate list to a frontier reviewer model.
#    Then list finalists in $W/verificacion/finalistas.json as [{"id": ..., "fuente_original": ..., "claim": ...}].

# 8. Savant absence check: is the defect resolved ANYWHERE in the Code?
node scripts/ausencia.mjs $CODE $W/verificacion/finalistas.json $W/verificacion/ausencia high 120000

# 9. Scoreboard and report
python3 -I scripts/marcador.py $W
python3 -I scripts/informe_findings.py $W $W/verificacion/seleccion_final.json findings/FINDINGS.md
