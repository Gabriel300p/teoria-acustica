#!/usr/bin/env python3
"""
Executa a simulação completa, exporta CSV, estatísticas e figuras em `resultados/`.
Uso: na raiz do projeto, `python scripts/gerar_resultados.py`
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src import acoustics
from src.analysis import (
    anova_amplitude_by_material,
    pairwise_t_tests,
    pearson_correlations,
    summarize_by_material,
    verdict,
)
from src.experiment import run_virtual_experiment


def main() -> None:
    out = ROOT / "resultados"
    out.mkdir(parents=True, exist_ok=True)

    try:
        plt.style.use("seaborn-v0_8-whitegrid")
    except OSError:
        plt.style.use("ggplot")

    np.random.seed(42)
    df = run_virtual_experiment(
        mass_g=50.0,
        frontal_area_cm2=100.0,
        frequencies_hz=[500.0, 1000.0, 3000.0],
        n_repetitions=5,
        noise_std_rel=0.02,
    )
    df.to_csv(out / "experimentacao_virtual.csv", index=False)

    resumo = summarize_by_material(df)
    resumo.to_csv(out / "resumo_por_material.csv", index=False)

    corrs = pearson_correlations(df)
    f_anova, p_anova = anova_amplitude_by_material(df)
    pairs = pairwise_t_tests(df)
    pairs.to_csv(out / "testes_t_pareados.csv", index=False)

    v = verdict(df)
    texto = []
    texto.append("=== Correlações (Pearson) ===\n")
    for k, (r, p) in corrs.items():
        texto.append(f"  {k}: r={r}, p={p}\n")
    texto.append(f"\nANOVA: F={f_anova}, p={p_anova}\n\n")
    texto.append("=== Veredito (texto) ===\n")
    texto.append(v["texto"])
    texto.append("\n\n=== Conclusão ===\n")
    texto.append(v["conclusao"])
    (out / "analise_estatistica.txt").write_text("".join(texto), encoding="utf-8")

    fig, ax = plt.subplots(figsize=(11, 4))
    ax.bar(resumo["material_name"], resumo["media"], yerr=resumo["desvio"], capsize=3, color="steelblue", ecolor="gray")
    ax.set_ylabel("Amplitude de pressão (norm.)")
    ax.set_title("Transmissão simulada por material (massa = 50 g)")
    plt.xticks(rotation=60, ha="right")
    plt.tight_layout()
    fig.savefig(out / "fig_barras_por_material.png", dpi=150)
    plt.close(fig)

    freqs = sorted(df["freq_hz"].unique())
    fig, axes = plt.subplots(1, len(freqs), figsize=(4 * len(freqs), 4), sharey=True)
    axes = np.atleast_1d(axes)
    for ax, f in zip(axes, freqs):
        sub = df[df["freq_hz"] == f]
        order = sub.groupby("material_name")["amplitude_pressao_norm"].mean().sort_values().index
        data = [sub.loc[sub["material_name"] == m, "amplitude_pressao_norm"].values for m in order]
        ax.boxplot(data, tick_labels=order)
        ax.set_title(f"{f:.0f} Hz")
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=60, ha="right")
    plt.suptitle("Distribuição da amplitude por material e frequência")
    plt.tight_layout()
    fig.savefig(out / "fig_boxplot_por_frequencia.png", dpi=150)
    plt.close(fig)

    x, t, u_hist = acoustics.wave_equation_1d_fd(
        length_m=1.0,
        v_m_s=343.0,
        n_points=300,
        total_time_s=0.02,
        source_freq_hz=1000.0,
        source_index=20,
    )
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.plot(x, u_hist[-1])
    ax.set_xlabel("x (m)")
    ax.set_ylabel("u (arb.)")
    ax.set_title("Snapshot final — onda 1D em ar (homogêneo)")
    plt.tight_layout()
    fig.savefig(out / "fig_onda_1d_fd.png", dpi=150)
    plt.close(fig)

    print(f"Artefatos gravados em: {out}")


if __name__ == "__main__":
    main()
