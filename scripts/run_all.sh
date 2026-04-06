#!/usr/bin/env bash
# Regenera todos os artefatos do projeto (resultados/, testes, notebook executado).
set -euo pipefail

cd "$(dirname "$0")/.."
ROOT="$(pwd)"
export MPLBACKEND=Agg

echo "=== 1/5 pytest ==="
python3 -m pytest tests/ -v 2>&1 | tee resultados/pytest_output.txt

echo ""
echo "=== 2/5 gerar_resultados.py ==="
python3 scripts/gerar_resultados.py

echo ""
echo "=== 3/5 sensitivity_attenuation.py ==="
python3 scripts/sensitivity_attenuation.py

echo ""
echo "=== 4/5 gerar_animacao_onda.py ==="
python3 scripts/gerar_animacao_onda.py || echo "(animação falhou — ffmpeg pode não estar instalado)"

echo ""
echo "=== 5/5 nbconvert (HTML) ==="
export PATH="$HOME/.local/bin:$PATH"
jupyter nbconvert --to html notebooks/artigo_cientifico_virtual.ipynb --output-dir resultados --output artigo_html.html 2>&1 || echo "(nbconvert falhou — ver docs/exportar-notebook.md)"

echo ""
echo "Concluído. Artefatos em: $ROOT/resultados/"
ls -lh resultados/
