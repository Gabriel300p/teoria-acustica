import numpy as np
import pandas as pd

from src.experiment import run_virtual_experiment


def test_run_virtual_experiment_columns_and_rng():
    df = run_virtual_experiment(
        mass_g=50.0,
        n_repetitions=2,
        material_keys=["isopor", "aluminio"],
        rng=np.random.default_rng(123),
    )
    expected = {
        "material_key",
        "material_name",
        "massa_g",
        "freq_hz",
        "repeticao",
        "espessura_mm",
        "rho_kg_m3",
        "Z_Pa_s_m",
        "T12_potencia_ar_material",
        "amplitude_pressao_norm",
        "energia_proxy",
    }
    assert expected <= set(df.columns)
    assert len(df) == 2 * 3 * 2  # 2 mats × 3 freqs × 2 reps


def test_same_mass_across_materials():
    df = run_virtual_experiment(material_keys=["isopor", "aco"], n_repetitions=1)
    assert (df["massa_g"] == 50.0).all()
    g = df.groupby("material_name")["espessura_mm"].mean()
    assert g.iloc[0] != g.iloc[1]
