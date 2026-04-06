#!/usr/bin/env bash
# Coloca o pandoc do pypandoc(-binary) em ~/.local/bin para o Jupyter encontrar o executável.
set -euo pipefail
BIN_DIR="${HOME}/.local/bin"
mkdir -p "$BIN_DIR"
PANDOC="$(python3 <<'PY'
import shutil
import pathlib

import pypandoc

p = shutil.which("pandoc")
if p:
    print(pathlib.Path(p).resolve())
else:
    cand = pathlib.Path(pypandoc.__file__).parent / "files" / "pandoc"
    if cand.is_file():
        print(cand.resolve())
PY
)"
if [[ -z "$PANDOC" || ! -f "$PANDOC" ]]; then
  echo "Instale primeiro: pip install pypandoc-binary" >&2
  exit 1
fi
ln -sf "$PANDOC" "$BIN_DIR/pandoc"
echo "OK: $BIN_DIR/pandoc -> $PANDOC"
"$BIN_DIR/pandoc" --version | head -1
echo "Adicione ao PATH (ex.: em ~/.bashrc): export PATH=\"\$HOME/.local/bin:\$PATH\""
echo "Reinicie o Jupyter depois de alterar o PATH."
