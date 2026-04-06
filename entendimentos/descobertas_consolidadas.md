# Descobertas consolidadas

Última atualização: após revisão crítica, implementação de sensibilidade, pipeline Arduino e reorganização completa.

---

## 1. Resultado principal da simulação

Com massa gravitacional fixa (50 g) e 13 materiais, a **transmissão acústica simulada varia fortemente** entre materiais:

- **ANOVA:** F~31, p~10⁻³⁸ — diferença altamente significativa.
- **Z × amplitude:** r = -0.51, p < 0.001 — impedância acústica é o driver da variação.
- **Massa × amplitude:** não aplicável (massa constante **por controle intencional**, não por falha).

Ver: `resultados/analise_estatistica.txt`, `resultados/fig_barras_por_material.png`.

---

## 2. Resultado mais interessante: inversão de ranking com frequência

A **ordem dos materiais muda** entre 500 Hz, 1000 Hz e 3000 Hz (visível nos boxplots). Não é óbvio que madeira supere PVC numa frequência e perca noutra. Se confirmado experimentalmente, é o resultado **publicável** deste trabalho.

Ver: `resultados/fig_boxplot_por_frequencia.png`.

---

## 3. Sensibilidade ±20% em η (atenuação fenomenológica)

| η scale | ANOVA F | p-value | CV entre materiais |
| ------- | ------- | ------- | ------------------ |
| 0.8     | ~4.1    | ~10⁻³   | ~1.15              |
| 1.0     | ~4.3    | ~10⁻³   | ~1.00              |
| 1.2     | ~5.8    | ~10⁻⁴   | ~0.95              |

A diferença entre materiais é **significativa em todos os cenários**. A conclusão qualitativa é **robusta** a ±20% nos parâmetros fenomenológicos.

Ver: `resultados/sensibilidade_eta_resumo.csv`, `resultados/sensibilidade_eta.csv`.

---

## 4. Status epistemológico (após revisão crítica)

| Camada           | Sustentável?                                       | Conteúdo                                                |
| ---------------- | -------------------------------------------------- | ------------------------------------------------------- |
| **Empírica**     | Sim (dentro do modelo; pendente validação Arduino) | Massa fixa → transmissão varia → ranking muda com freq. |
| **Especulativa** | Não por este experimento                           | E_vib/c² ~ 10⁻³⁰ kg; ponte RG imensurável               |

A simulação é **prova de conceito** (coerência interna). A **validação externa** (Arduino) é o elo que falta.

Documento detalhado: [`revisao_critica_e_caminho.md`](revisao_critica_e_caminho.md).

---

## 5. Pipeline de validação pronto

| Componente                   | Ficheiro                                                  | Status                      |
| ---------------------------- | --------------------------------------------------------- | --------------------------- |
| Sketch Arduino (multi-freq.) | `arduino/experimento_multifreq/experimento_multifreq.ino` | Pronto                      |
| Script de coleta serial      | `scripts/coletar_arduino.py`                              | Pronto                      |
| Módulo Spearman por freq.    | `src/validation.py`                                       | Pronto (29 testes)          |
| Secção 8 do notebook         | Células 19–20                                             | Pronto (fallback sintético) |
| Protocolo operacional        | `docs/Experimentos/protocolo_arduino_para_validacao.md`   | Pronto                      |

**Falta:** hardware real + medições + CSV com dados reais.

---

## 6. Artefatos em `resultados/`

| Ficheiro                                    | Conteúdo                       |
| ------------------------------------------- | ------------------------------ |
| `experimentacao_virtual.csv`                | Simulação completa             |
| `resumo_por_material.csv`                   | Médias e desvios por material  |
| `testes_t_pareados.csv`                     | Welch entre pares              |
| `analise_estatistica.txt`                   | Correlações, ANOVA, verdict    |
| `fig_barras_por_material.png`               | Barras: amplitude por material |
| `fig_boxplot_por_frequencia.png`            | Boxplots por frequência        |
| `fig_onda_1d_fd.png`                        | Onda 1D estática               |
| `onda_1d_animacao.gif`                      | Animação GIF da onda 1D        |
| `sensibilidade_eta*.csv/.txt`               | Sensibilidade ±20%             |
| `artigo_html.html`                          | Notebook exportado HTML        |
| `artigo_cientifico_virtual_executado.ipynb` | Notebook executado             |
| `pytest_output.txt`                         | 29 testes passando             |

---

## 7. Regenerar tudo

```bash
bash scripts/run_all.sh
```

---

## 8. Próximo passo (único bloqueio restante)

Montar Arduino → coletar dados → rodar `scripts/coletar_arduino.py` → substituir `data/arduino_exemplo.csv` → executar secção 8 do notebook.

Se rankings concordarem com simulação: **paper**. Se não: calibrar η → também é resultado.
