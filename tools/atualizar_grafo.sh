#!/usr/bin/env bash
# Atualiza o grafo do código (Graphify) sem IA: espelha .gs/.html em .js e reextrai.
set -e
cd "$(dirname "$0")/.."
command -v graphify >/dev/null || pip install --break-system-packages -q graphifyy
python3 tools/espelho_grafo.py
graphify extract .grafo/fontes --code-only --out . >/dev/null
graphify cluster-only . --no-label >/dev/null   # reaproveita os nomes de graphify-out/.graphify_labels.json
rm -rf graphify-out/20??-??-??                  # backups automáticos do graphify
echo "grafo atualizado: $(python3 -c "import json;g=json.load(open('graphify-out/graph.json'));print(len(g['nodes']),'nós')")"
