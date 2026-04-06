"""
Comparação entre predições simuladas e medições experimentais (ex.: Arduino).

Formato de CSV esperado: colunas `material_key`, `freq_hz`, `media_adc` (média do ADC ou proxy de amplitude).
Opcional: `repeticao` (será agregada por média).
"""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

import numpy as np
import pandas as pd
from scipy import stats


def aggregate_simulated(
    df: pd.DataFrame,
    value_col: str = "amplitude_pressao_norm",
) -> pd.DataFrame:
    """Média por material_key e freq_hz (agrega repetições e qualquer dispersão simulada)."""
    g = (
        df.groupby(["material_key", "freq_hz"], sort=False)[value_col]
        .mean()
        .reset_index()
    )
    g.columns = ["material_key", "freq_hz", "amplitude_sim"]
    return g


def load_arduino_csv(path: str | Path) -> pd.DataFrame:
    """
    Carrega CSV experimental. Colunas obrigatórias: `material_key`, `freq_hz`, `media_adc`.
    """
    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError(str(p))
    d = pd.read_csv(p)
    required = {"material_key", "freq_hz", "media_adc"}
    missing = required - set(d.columns)
    if missing:
        raise ValueError(f"CSV em falta colunas: {sorted(missing)}")
    out = d[list(required)].copy()
    out["freq_hz"] = pd.to_numeric(out["freq_hz"], errors="coerce")
    out["media_adc"] = pd.to_numeric(out["media_adc"], errors="coerce")
    out = out.dropna(subset=["freq_hz", "media_adc"])
    return (
        out.groupby(["material_key", "freq_hz"], sort=False)["media_adc"]
        .mean()
        .reset_index()
    )


def spearman_ranks_by_frequency(
    sim_agg: pd.DataFrame,
    real_agg: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Para cada frequência comum, calcula Spearman entre amplitude simulada e `media_adc`,
    alinhando por `material_key`.

    Retorna (tabela por frequência com rho, p, n) e DataFrame longo com ranks para gráficos.
    """
    sim = sim_agg.rename(columns={"amplitude_sim": "sim_val"})
    real = real_agg.rename(columns={"media_adc": "real_val"})
    freqs = sorted(set(sim["freq_hz"].unique()) & set(real["freq_hz"].unique()))
    rows = []
    rank_rows = []

    for f in freqs:
        s = sim[sim["freq_hz"] == f].set_index("material_key")["sim_val"]
        r = real[real["freq_hz"] == f].set_index("material_key")["real_val"]
        common = s.index.intersection(r.index)
        n = len(common)
        if n < 3:
            rows.append(
                {
                    "freq_hz": f,
                    "spearman_rho": np.nan,
                    "p_value": np.nan,
                    "n_materials": n,
                }
            )
            continue
        sv = s.loc[common].astype(float)
        rv = r.loc[common].astype(float)
        rho, p = stats.spearmanr(sv.values, rv.values)
        rows.append(
            {
                "freq_hz": f,
                "spearman_rho": float(rho),
                "p_value": float(p),
                "n_materials": n,
            }
        )
        # ranks para scatter
        rk_s = sv.rank(ascending=False, method="average")
        rk_r = rv.rank(ascending=False, method="average")
        for mk in common:
            rank_rows.append(
                {
                    "freq_hz": f,
                    "material_key": mk,
                    "rank_sim": float(rk_s.loc[mk]),
                    "rank_medido": float(rk_r.loc[mk]),
                    "amplitude_sim": float(sv.loc[mk]),
                    "media_adc": float(rv.loc[mk]),
                }
            )

    return pd.DataFrame(rows), pd.DataFrame(rank_rows)


def compare_simulation_to_arduino(
    df_sim: pd.DataFrame,
    arduino_path: str | Path,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Agrega simulação, carrega CSV real e devolve (tabela Spearman por freq, ranks longos).
    """
    sim_agg = aggregate_simulated(df_sim)
    real_agg = load_arduino_csv(arduino_path)
    return spearman_ranks_by_frequency(sim_agg, real_agg)
