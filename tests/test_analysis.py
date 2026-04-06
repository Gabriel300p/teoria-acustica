import numpy as np
import pandas as pd

from src.analysis import (
    anova_amplitude_by_material,
    coefficient_of_variation,
    pearson_correlations,
    summarize_by_material,
    verdict,
)


def _tiny_df():
    rng = np.random.default_rng(0)
    rows = []
    for mat, amp_base in [("A", 0.1), ("B", 0.5)]:
        for _ in range(10):
            rows.append(
                {
                    "material_name": mat,
                    "massa_g": 50.0,
                    "freq_hz": 1000.0,
                    "amplitude_pressao_norm": float(amp_base + rng.normal(0, 0.01)),
                    "Z_Pa_s_m": 1e6 if mat == "A" else 2e6,
                    "rho_kg_m3": 1000.0 if mat == "A" else 2000.0,
                }
            )
    return pd.DataFrame(rows)


def test_summarize_by_material():
    df = _tiny_df()
    s = summarize_by_material(df)
    assert set(s.columns) == {"material_name", "media", "desvio", "n"}
    assert len(s) == 2


def test_anova_detects_difference():
    df = _tiny_df()
    f, p = anova_amplitude_by_material(df)
    assert f > 0
    assert p < 0.05


def test_verdict_structure():
    df = _tiny_df()
    v = verdict(df)
    assert "texto" in v and "conclusao" in v
    assert "correlacoes" in v


def test_coefficient_of_variation():
    assert abs(coefficient_of_variation(np.array([1.0, 2.0, 3.0])) - (np.std([1, 2, 3], ddof=1) / 2.0)) < 1e-9


def test_pearson_mass_nan_when_constant():
    df = pd.DataFrame(
        {
            "material_name": ["X", "Y"],
            "massa_g": [50.0, 50.0],
            "freq_hz": [1000.0, 1000.0],
            "amplitude_pressao_norm": [0.2, 0.4],
            "Z_Pa_s_m": [1e6, 2e6],
            "rho_kg_m3": [1000.0, 2000.0],
        }
    )
    c = pearson_correlations(df)
    r_m, p_m = c["massa_vs_amplitude"]
    assert np.isnan(r_m) and np.isnan(p_m)
