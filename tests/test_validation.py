import numpy as np
import pandas as pd

from src.experiment import run_virtual_experiment
from src.validation import (
    aggregate_simulated,
    load_arduino_csv,
    spearman_ranks_by_frequency,
)


def test_aggregate_simulated_matches_groupby():
    df = run_virtual_experiment(
        material_keys=["isopor", "aluminio"],
        n_repetitions=2,
        rng=np.random.default_rng(0),
    )
    a = aggregate_simulated(df)
    manual = (
        df.groupby(["material_key", "freq_hz"])["amplitude_pressao_norm"]
        .mean()
        .reset_index()
        .rename(columns={"amplitude_pressao_norm": "amplitude_sim"})
    )
    pd.testing.assert_frame_equal(
        a.sort_values(["material_key", "freq_hz"]).reset_index(drop=True),
        manual.sort_values(["material_key", "freq_hz"]).reset_index(drop=True),
    )


def test_spearman_perfect_correlation():
    sim = pd.DataFrame(
        {
            "material_key": ["a", "b", "c"],
            "freq_hz": [1000.0, 1000.0, 1000.0],
            "amplitude_sim": [0.1, 0.2, 0.3],
        }
    )
    real = pd.DataFrame(
        {
            "material_key": ["a", "b", "c"],
            "freq_hz": [1000.0, 1000.0, 1000.0],
            "media_adc": [1.0, 2.0, 3.0],
        }
    )
    tbl, long = spearman_ranks_by_frequency(sim, real)
    assert len(tbl) == 1
    assert tbl.iloc[0]["spearman_rho"] > 0.99


def test_load_arduino_csv_roundtrip(tmp_path):
    p = tmp_path / "t.csv"
    p.write_text(
        "material_key,freq_hz,media_adc\n"
        "isopor,1000,100\n"
        "isopor,1000,200\n"
        "aluminio,1000,300\n",
        encoding="utf-8",
    )
    d = load_arduino_csv(p)
    assert len(d) == 2
    assert d[d["material_key"] == "isopor"]["media_adc"].iloc[0] == 150.0
