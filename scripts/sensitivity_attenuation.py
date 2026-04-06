#!/usr/bin/env python3
"""
Análise de sensibilidade: multiplicar eta_np_per_m por 0.8, 1.0 e 1.2 (transmission_table).

Escreve resultados/ sensibilidade_eta.csv e sensibilidade_eta_resumo.txt
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd

from src.analysis import anova_amplitude_by_material, coefficient_of_variation
from src.demo_interactive import transmission_table

FREQS = [500.0, 1000.0, 3000.0]
SCALES = (0.8, 1.0, 1.2)


def main() -> None:
    out_dir = ROOT / "resultados"
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    summaries = []

    for eta_scale in SCALES:
        df = transmission_table(
            mass_g=50.0,
            frontal_area_cm2=100.0,
            frequencies_hz=FREQS,
            eta_scale=eta_scale,
        )
        f_anova, p_anova = anova_amplitude_by_material(df)
        means = df.groupby("material_name", sort=False)["amplitude_pressao_norm"].mean()
        cv = coefficient_of_variation(means.values)

        for f_hz in FREQS:
            sub = df[df["freq_hz"] == f_hz].copy()
            order = sub.groupby("material_name")["amplitude_pressao_norm"].mean().sort_values(ascending=False)
            rank = 1
            for mat_name in order.index:
                rows.append(
                    {
                        "eta_scale": eta_scale,
                        "freq_hz": f_hz,
                        "rank": rank,
                        "material_name": mat_name,
                        "mean_amplitude": float(order.loc[mat_name]),
                    }
                )
                rank += 1

        summaries.append(
            {
                "eta_scale": eta_scale,
                "anova_F": f_anova,
                "anova_p": p_anova,
                "cv_mean_amp": cv,
            }
        )

    pd.DataFrame(rows).to_csv(out_dir / "sensibilidade_eta.csv", index=False)
    pd.DataFrame(summaries).to_csv(out_dir / "sensibilidade_eta_resumo.csv", index=False)

    lines = [
        "Sensibilidade: eta_np_per_m multiplicado por 0.8, 1.0, 1.2\n",
        "ANOVA e CV das amplitudes médias entre materiais (todas as freq. agregadas no CV via médias por material).\n\n",
    ]
    for s in summaries:
        lines.append(
            f"  eta_scale={s['eta_scale']}: ANOVA F={s['anova_F']:.4g}, p={s['anova_p']:.4g}, CV={s['cv_mean_amp']:.4f}\n"
        )
    lines.append(
        "\nInterpretação: se rankings e significância ANOVA permanecem qualitativamente iguais, "
        "a conclusão qualitativa é robusta a ±20% na atenuação fenomenológica.\n"
    )
    (out_dir / "sensibilidade_eta_resumo.txt").write_text("".join(lines), encoding="utf-8")
    print(f"Gravado em {out_dir}")


if __name__ == "__main__":
    main()
