import numpy as np

from src.demo_interactive import transmission_table


def test_transmission_table_shape_and_constant_mass():
    df = transmission_table(
        mass_g=50.0,
        frontal_area_cm2=100.0,
        frequencies_hz=[500.0, 1000.0],
        material_keys=["isopor", "aluminio"],
    )
    assert len(df) == 4
    assert "material_key" in df.columns
    assert set(df["freq_hz"].unique()) == {500.0, 1000.0}
    assert (df["espessura_mm"] > 0).all()
    # Isopor mais espesso que alumínio para mesma massa
    iso = df[df["material_name"].str.contains("Isopor")]["espessura_mm"].iloc[0]
    al = df[df["material_name"].str.contains("Alum")]["espessura_mm"].iloc[0]
    assert iso > al


def test_transmission_table_amplitudes_finite():
    df = transmission_table(50.0, 100.0, [1000.0])
    assert np.all(np.isfinite(df["amplitude_pressao_norm"].values))


def test_eta_scale_changes_amplitude():
    d0 = transmission_table(50.0, 100.0, [1000.0], material_keys=["papel"], eta_scale=1.0)
    d1 = transmission_table(50.0, 100.0, [1000.0], material_keys=["papel"], eta_scale=1.2)
    assert not np.allclose(
        d0["amplitude_pressao_norm"].values,
        d1["amplitude_pressao_norm"].values,
    )
