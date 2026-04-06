# Exportar notebook (PDF / HTML)

## Erro: `PandocMissing` / "Pandoc wasn't found"

A rota **Notebook → Exportar como PDF** usa `nbconvert`, que precisa do executável **pandoc** no `PATH` (para converter células Markdown).

1. Instala dependências Python (inclui `pypandoc-binary`):

   ```bash
   pip install -r requirements.txt
   ```

2. Garante que o `pandoc` do pacote está no `PATH`. Na raiz do projeto:

   ```bash
   bash scripts/ensure_pandoc_on_path.sh
   ```

   (O script localiza o binário em `site-packages/pypandoc/files/pandoc` ou usa `pandoc` já presente no `PATH`.)

3. **Reinicia o Jupyter** depois de alterar o `PATH`, para o servidor ver o `pandoc`.

## Erro: `xelatex not found`

Depois do Pandoc, o PDF ainda precisa de uma distribuição **LaTeX** (normalmente `xelatex`).

No Ubuntu / WSL:

```bash
sudo apt update
sudo apt install -y texlive-xetex texlive-fonts-recommended texlive-plain-generic
```

(Pode demorar e ocupar centenas de MB.)

## Alternativa sem LaTeX: HTML

Exportação **HTML** costuma funcionar sem Pandoc no PATH (dependendo da versão do `nbconvert`) e **não** precisa de LaTeX:

- No menu: **File → Save and Export Notebook As… → HTML**, ou
- Na linha de comando:

  ```bash
  jupyter nbconvert --to html notebooks/artigo_cientifico_virtual.ipynb
  ```

Depois podes imprimir para PDF a partir do navegador (**Ctrl+P** → “Guardar como PDF”).
