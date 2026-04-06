# Simulação virtual: assimetria vibracional–gravitacional

Projeto de pesquisa que simula, em Python, o experimento **massa igual, vibração diferente**: transmissão acústica através de amostras com a mesma massa gravitacional e materiais distintos.

A simulação é uma **prova de conceito** (coerência interna do modelo); a validação empírica depende de dados reais do Arduino (secção 8 do notebook).

## Requisitos

- Python 3.10+

## Instalação

```bash
pip install -r requirements.txt
```

## Uso rápido

### Regenerar tudo (testes + figuras + sensibilidade + animação + HTML)

```bash
bash scripts/run_all.sh
```

### Notebook (artigo interativo)

```bash
jupyter notebook notebooks/artigo_cientifico_virtual.ipynb
```

### Demo visual (sliders + Plotly)

```bash
jupyter notebook notebooks/demo_interativo.ipynb
```

### App web (Streamlit)

```bash
streamlit run streamlit_app.py
```

### Uso programático

```python
from src.experiment import run_virtual_experiment
from src.analysis import verdict

df = run_virtual_experiment()
print(verdict(df)["conclusao"])
```

### Exportar notebook

Ver [docs/exportar-notebook.md](docs/exportar-notebook.md).

## Estrutura do projeto

```
teoria-acustica/
├── src/                        # Motor da simulação
│   ├── materials.py            # Banco de propriedades dos materiais
│   ├── acoustics.py            # Impedância, transmissão, atenuação, onda 1D
│   ├── experiment.py           # Simulação buzzer → ar → amostra → ar → sensor
│   ├── analysis.py             # Correlações, ANOVA, testes t, verdict
│   ├── validation.py           # Comparação simulação vs CSV Arduino (Spearman)
│   └── demo_interactive.py     # Cálculos leves para sliders (eta_scale)
│
├── notebooks/
│   ├── artigo_cientifico_virtual.ipynb   # Documento principal
│   └── demo_interativo.ipynb            # Demo visual (ipywidgets + Plotly)
│
├── tests/                      # pytest (29 testes)
│
├── scripts/
│   ├── run_all.sh              # Regenera todos os artefatos
│   ├── gerar_resultados.py     # CSV, figuras e estatística → resultados/
│   ├── sensitivity_attenuation.py  # Sensibilidade ±20% em η
│   ├── gerar_animacao_onda.py  # GIF da onda 1D
│   ├── coletar_arduino.py      # Coleta serial Arduino → CSV
│   └── ensure_pandoc_on_path.sh
│
├── arduino/
│   └── experimento_multifreq/  # Sketch .ino multi-frequência
│
├── data/
│   └── arduino_exemplo.csv     # Dados SINTÉTICOS (substituir por reais)
│
├── resultados/                 # Artefatos gerados (ver INDICE.md)
├── entendimentos/              # Interpretações e descobertas
├── docs/                       # Documentação teórica e protocolos
│
├── streamlit_app.py            # App web
└── requirements.txt
```

## Resultados principais

- **ANOVA** F~31, p~10⁻³⁸: transmissão **difere** significativamente entre materiais com massa fixa.
- **Inversão de ranking com frequência**: a ordem dos materiais **muda** entre 500, 1000 e 3000 Hz.
- **Sensibilidade ±20%** em atenuação: conclusão robusta nos três cenários.
- **Correlação massa × amplitude**: não aplicável (controle intencional — variância nula).

## Validação experimental (próximo passo)

O pipeline está pronto (`src/validation.py`, `scripts/coletar_arduino.py`, sketch Arduino). Falta:

1. Montar hardware (buzzer + KY-038 + Arduino + caixa vedada).
2. Pesar amostras (50 g cada).
3. Rodar `python scripts/coletar_arduino.py --porta /dev/ttyACM0`.
4. Substituir `data/arduino_exemplo.csv` pelo CSV real.
5. Executar secção 8 do notebook.

Protocolo detalhado: [docs/Experimentos/protocolo_arduino_para_validacao.md](docs/Experimentos/protocolo_arduino_para_validacao.md).

## Limitações

- Parâmetros de atenuação são **fenomenológicos** (ver [docs/referencias_normas.md](docs/referencias_normas.md)).
- O modelo ignora difração, modos de flexão e coincidência.
- A ponte com RG (E_vib/c²) é conceitualmente válida mas quantitativamente imensurável (~10⁻³⁰ kg).
- A simulação prova **coerência interna**, não substitui medição física.

## Licença

Uso educacional / pesquisa pessoal do autor.
