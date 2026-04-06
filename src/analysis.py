"""
Análise estatística dos resultados da simulação virtual.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy import stats


def summarize_by_material(df: pd.DataFrame, value_col: str = "amplitude_pressao_norm") -> pd.DataFrame:
    """Média e desvio por material (agregando frequências e repetições)."""
    g = df.groupby("material_name", sort=False)[value_col]
    out = g.agg(["mean", "std", "count"]).reset_index()
    out.columns = ["material_name", "media", "desvio", "n"]
    return out


def pearson_correlations(
    df: pd.DataFrame,
) -> Dict[str, Tuple[float, float]]:
    """
    Correlação de Pearson (r, p-valor) entre:
    - massa_g vs amplitude (esperado: r ~ 0 se massa constante)
    - Z_Pa_s_m vs amplitude_log ou amplitude
    """
    d = df.copy()
    # Uma linha por material x freq: média sobre repetições
    agg = d.groupby(["material_name", "freq_hz", "massa_g"], sort=False).agg(
        media_amp=("amplitude_pressao_norm", "mean"),
        media_Z=("Z_Pa_s_m", "mean"),
        rho=("rho_kg_m3", "first"),
    ).reset_index()

    if np.std(agg["massa_g"].values) < 1e-12:
        r_m, p_m = float("nan"), float("nan")
    else:
        r_m, p_m = stats.pearsonr(agg["massa_g"], agg["media_amp"])
        r_m, p_m = float(r_m), float(p_m)

    r_z, p_z = stats.pearsonr(agg["media_Z"], agg["media_amp"])
    r_z, p_z = float(r_z), float(p_z)

    r_rho, p_rho = stats.pearsonr(agg["rho"], agg["media_amp"])
    return {
        "massa_vs_amplitude": (r_m, p_m),
        "Z_vs_amplitude": (r_z, p_z),
        "rho_vs_amplitude": (float(r_rho), float(p_rho)),
    }


def coefficient_of_variation(values: np.ndarray) -> float:
    v = np.asarray(values, dtype=float)
    if len(v) == 0:
        return float("nan")
    m = np.mean(v)
    if m == 0:
        return float("nan")
    return float(np.std(v, ddof=1) / m)


def anova_amplitude_by_material(df: pd.DataFrame) -> Tuple[float, float]:
    """ANOVA one-way: amplitude difere entre materiais?"""
    groups = [g["amplitude_pressao_norm"].values for _, g in df.groupby("material_name", sort=False)]
    if len(groups) < 2:
        return float("nan"), float("nan")
    f_stat, p_val = stats.f_oneway(*groups)
    return float(f_stat), float(p_val)


def pairwise_t_tests(
    df: pd.DataFrame,
    materials: Optional[List[str]] = None,
) -> pd.DataFrame:
    """Testes t pareados (Welch) entre pares de materiais (média da amplitude)."""
    if materials is None:
        materials = list(df["material_name"].unique())
    per_mat = (
        df.groupby("material_name", sort=False)["amplitude_pressao_norm"]
        .mean()
        .reindex(materials)
    )
    rows = []
    for i, a in enumerate(materials):
        for b in materials[i + 1 :]:
            ga = df.loc[df["material_name"] == a, "amplitude_pressao_norm"]
            gb = df.loc[df["material_name"] == b, "amplitude_pressao_norm"]
            if len(ga) < 2 or len(gb) < 2:
                t_stat, p_val = float("nan"), float("nan")
            else:
                t_stat, p_val = stats.ttest_ind(ga, gb, equal_var=False)
            rows.append(
                {
                    "material_a": a,
                    "material_b": b,
                    "mean_a": float(per_mat.get(a, np.nan)),
                    "mean_b": float(per_mat.get(b, np.nan)),
                    "t_statistic": float(t_stat),
                    "p_value": float(p_val),
                }
            )
    return pd.DataFrame(rows)


def verdict(
    df: pd.DataFrame,
    alpha: float = 0.05,
) -> Dict[str, Any]:
    """
    Gera texto de conclusão automática com base em ANOVA e correlações.
    """
    corrs = pearson_correlations(df)
    r_mass, p_mass = corrs["massa_vs_amplitude"]
    r_z, p_z = corrs["Z_vs_amplitude"]
    r_rho, p_rho = corrs["rho_vs_amplitude"]
    f_anova, p_anova = anova_amplitude_by_material(df)

    means = df.groupby("material_name", sort=False)["amplitude_pressao_norm"].mean()
    cv = coefficient_of_variation(means.values)

    lines = []
    if np.isnan(r_mass):
        lines.append(
            "Correlação massa × amplitude: não aplicável (massa constante por desenho experimental — variância nula; "
            "controle intencional para isolar material/impedância, não uma falha de dados)."
        )
    else:
        lines.append(
            f"Correlação massa × amplitude: r = {r_mass:.4f}, p = {p_mass:.4g}."
        )
    lines.append(
        f"Correlação densidade × amplitude: r = {r_rho:.4f}, p = {p_rho:.4g} "
        "(massa fixa implica espessura diferente; densidade ainda varia entre materiais)."
    )
    lines.append(
        f"Correlação Z × amplitude: r = {r_z:.4f}, p = {p_z:.4g} "
        "(impedância acústica explica parte da variação da transmissão)."
    )
    lines.append(
        f"ANOVA entre materiais: F = {f_anova:.4f}, p = {p_anova:.4g}."
    )
    lines.append(
        f"Coeficiente de variação das amplitudes médias entre materiais: CV = {cv:.4f}."
    )

    if p_anova < alpha and cv > 0.05:
        conclusion = (
            "Os dados simulados sustentam que, com massa gravitacional igual entre amostras, "
            "a transmissão acústica varia significativamente entre materiais — "
            "a resposta vibracional não é determinada apenas pela massa."
        )
    else:
        conclusion = (
            "Revise parâmetros ou aumente o efeito de contraste entre materiais; "
            "a evidência de diferença entre grupos não foi forte nesta rodada."
        )

    return {
        "texto": "\n".join(lines),
        "conclusao": conclusion,
        "correlacoes": corrs,
        "anova_F": f_anova,
        "anova_p": p_anova,
        "cv": cv,
        "rho_vs_amplitude": (r_rho, p_rho),
    }
