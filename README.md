# Simulação virtual: assimetria vibracional–gravitacional

Projeto de pesquisa que simula, em Python, o experimento descrito em `docs/Experimentos/` (**massa igual, vibração diferente**): transmissão acústica através de amostras com a mesma massa gravitacional e materiais distintos.

## Requisitos

- Python 3.10+

## Instalação

Na raiz do repositório:

```bash
pip install -r requirements.txt
```

## Uso

### Notebook (artigo científico interativo)

```bash
cd notebooks
jupyter notebook artigo_cientifico_virtual.ipynb
```

Ou, a partir da raiz:

```bash
jupyter notebook notebooks/artigo_cientifico_virtual.ipynb
```

O primeiro *cell* ajusta `sys.path` automaticamente se o diretório de trabalho for `notebooks/`.

**Exportar para PDF no Jupyter:** o `nbconvert` precisa do **Pandoc** no `PATH` e, em seguida, do **LaTeX** (`xelatex`) para gerar o PDF. Se aparecer `PandocMissing`, vê [docs/exportar-notebook.md](docs/exportar-notebook.md) (e o script `scripts/ensure_pandoc_on_path.sh`). Alternativa rápida: exportar **HTML** e imprimir para PDF no navegador.

### Uso programático

```python
from src.experiment import run_virtual_experiment
from src.analysis import verdict

df = run_virtual_experiment()
print(verdict(df)["conclusao"])
```

## Estrutura

| Caminho | Descrição |
|--------|-----------|
| `src/materials.py` | Banco de propriedades aproximadas dos materiais |
| `src/acoustics.py` | Impedância, transmissão, atenuação, onda 1D (demo) |
| `src/experiment.py` | Simulação buzzer → ar → amostra → ar → sensor |
| `src/analysis.py` | Correlações, ANOVA, testes t, texto de veredito |
| `notebooks/artigo_cientifico_virtual.ipynb` | Documento principal com figuras |

## Limitações

- Parâmetros de **atenuação** por material são **fenomenológicos**; o objetivo é coerência qualitativa com o protocolo físico e ordens de grandeza plausíveis.
- A simulação **não** mede gravidade: ela mostra que **massa igual não implica** transmissão acústica igual.

## Licença

Uso educacional / pesquisa pessoal do autor.
