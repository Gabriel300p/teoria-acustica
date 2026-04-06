# Pasta `resultados/` — índice

Última geração: rode `scripts/gerar_resultados.py`, `scripts/sensitivity_attenuation.py` e `pytest` na raiz do projeto.

| Ficheiro | Conteúdo |
|----------|----------|
| `experimentacao_virtual.csv` | Simulação completa (ruído): todas as linhas material × freq × repetição |
| `resumo_por_material.csv` | Média, desvio e n por material |
| `testes_t_pareados.csv` | Testes t de Welch entre pares de materiais |
| `analise_estatistica.txt` | Correlações, ANOVA, texto do `verdict` (incl. massa×amplitude **não aplicável** por desenho) |
| `fig_barras_por_material.png` | Barras: amplitude média por material |
| `fig_boxplot_por_frequencia.png` | Boxplots por frequência (ordem dos materiais muda com freq.) |
| `fig_onda_1d_fd.png` | Demo numérica onda 1D em ar |
| `pytest_output.txt` | Saída completa do `pytest` (29 testes) |
| `sensibilidade_eta.csv` | Rankings por material/freq. para η×0.8, 1.0, 1.2 |
| `sensibilidade_eta_resumo.csv` | ANOVA e CV agregados por cenário de sensibilidade |
| `sensibilidade_eta_resumo.txt` | Mesmo resumo em texto + interpretação |
| `artigo_cientifico_virtual_executado.ipynb` | Se existir: notebook executado (gerado por `nbconvert`) |
| `artigo_html.html` | Notebook exportado para HTML |
| `onda_1d_animacao.gif` | Animação GIF da onda 1D em ar (demo FD) |

Dados de exemplo para validação Arduino (secção 8 do notebook): [`../data/arduino_exemplo.csv`](../data/arduino_exemplo.csv) (substituir por medições reais quando disponíveis).

Documento narrativo das descobertas: [`../entendimentos/descobertas_consolidadas.md`](../entendimentos/descobertas_consolidadas.md).

## Regenerar tudo

```bash
bash scripts/run_all.sh
```
