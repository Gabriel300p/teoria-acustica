# Execução de testes, scripts e interpretação

## O que foi executado

1. **Testes automatizados (`pytest`)** — testes em `tests/` (incl. `validation`, `demo_interactive`). Log completo: `resultados/pytest_output.txt`.

2. **Script `scripts/gerar_resultados.py`** — Simulação completa (massa 50 g, três frequências, cinco repetições), exportação de CSV, texto de análise estatística e figuras PNG (backend não interativo).

3. **Notebook** — `jupyter nbconvert --execute` gerou `resultados/artigo_cientifico_virtual_executado.ipynb` (mesmo fluxo do artigo interativo; gráficos Plotly no notebook dependem de ambiente com renderizador adequado; o pipeline em script usa apenas Matplotlib para arquivos estáticos).

## Correção aplicada no código

Em `pearson_correlations`, após o `groupby`, a coluna agregada de densidade chama-se `rho`, mas o código acessava `rho_kg_m3`, o que gerava `KeyError`. Foi corrigido para usar `agg["rho"]`. Isso alinha o comportamento ao `DataFrame` real do experimento virtual.

## Leitura dos resultados numéricos (`resultados/analise_estatistica.txt`)

- **Massa × amplitude:** **não aplicável** (massa fixa por desenho — variância nula); o `verdict` descreve isso como **controlo intencional**, não falha. A simulação é **coerência interna** do modelo; a **validação empírica** vem da comparação com dados reais (secção 8 do notebook, `src/validation.py`, CSV em `data/`).

- **Densidade × amplitude** e **Z × amplitude:** correlações negativas significativas nesta rodada (valores em `analise_estatistica.txt`). Com massa fixa, materiais mais densos tendem a amostras mais finas; o modelo combina espessura, interfaces e atenuação, de modo que **impedância e densidade ajudam a explicar** a variação da amplitude transmitida, sem contradizer o papel da geometria da amostra.

- **ANOVA:** p-value extremamente baixo — as distribuições de amplitude **não** podem ser tratadas como iguais entre materiais, nesta simulação.

- **CV entre materiais (amplitudes médias):** elevado (ordem ~1 na rodada salva), reforçando contraste entre grupos.

- **Conclusão automática (`verdict`):** os dados simulados sustentam a tese de que, com **massa gravitacional igual**, a **transmissão acústica ainda varia fortemente** entre materiais; a resposta vibracional não é função só da massa.

## Artefatos em `resultados/`

Índice detalhado: [`resultados/INDICE.md`](../resultados/INDICE.md). Síntese das descobertas (estatística, sensibilidade, validação): [`descobertas_consolidadas.md`](descobertas_consolidadas.md).

| Arquivo | Conteúdo |
|--------|----------|
| `experimentacao_virtual.csv` | Tabela linha a linha da simulação |
| `resumo_por_material.csv` | Média, desvio e n por material |
| `testes_t_pareados.csv` | Testes t de Welch entre pares de materiais |
| `analise_estatistica.txt` | Correlações, ANOVA e texto do veredito |
| `fig_*.png` | Barras, boxplots por frequência, onda 1D FD |
| `pytest_output.txt` | Saída do pytest |
| `artigo_cientifico_virtual_executado.ipynb` | Notebook executado de ponta a ponta |
| `sensibilidade_eta.csv` / `sensibilidade_eta_resumo.*` | Análise ±20% em `eta` (`scripts/sensitivity_attenuation.py`) |

## Normas e limites do modelo

Ver [`docs/referencias_normas.md`](../docs/referencias_normas.md) (ISO 717, ISO 10140; aviso de que o código não reproduz ensaio normativo completo).

## Como repetir

Na raiz do projeto (com dependências instaladas):

```bash
python3 -m pytest tests/ -v
MPLBACKEND=Agg python3 scripts/gerar_resultados.py
MPLBACKEND=Agg jupyter nbconvert --to notebook --execute notebooks/artigo_cientifico_virtual.ipynb --output-dir resultados --output artigo_cientifico_virtual_executado.ipynb
python3 scripts/sensitivity_attenuation.py
```

Em ambientes com Python “externally managed”, prefira um ambiente virtual (`python3 -m venv .venv`) quando `ensurepip`/pacote `python3-venv` estiver disponível.
