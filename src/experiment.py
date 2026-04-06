"""
Simulação do experimento virtual: buzzer -> ar -> amostra (massa fixa) -> ar -> sensor.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from typing import List, Optional

from . import materials as matmod
from .materials import get_material, materials_for_experiment, sample_thickness_m
from .acoustics import (
    amplitude_through_slab_air_material_air,
    energy_proxy_amplitude_squared,
    power_transmission_coefficient,
)


def run_virtual_experiment(
    mass_g: float = 50.0,
    frontal_area_cm2: float = 100.0,
    frequencies_hz: Optional[List[float]] = None,
    n_repetitions: int = 5,
    noise_std_rel: float = 0.02,
    rng: Optional[np.random.Generator] = None,
    material_keys: Optional[List[str]] = None,
) -> pd.DataFrame:
    """
    Para cada material, calcula espessura a partir de m = rho * A * L com massa fixa.

    Gera linhas com pequeno ruído multiplicativo gaussiano para simular variabilidade experimental.
    """
    if frequencies_hz is None:
        frequencies_hz = [500.0, 1000.0, 3000.0]
    if rng is None:
        rng = np.random.default_rng(42)

    air = get_material("ar")
    Z_air = air.Z_Pa_s_m

    mats = materials_for_experiment(material_keys)
    frontal_area_m2 = frontal_area_cm2 * 1e-4
    mass_kg = mass_g * 1e-3

    table = matmod.all_materials()
    name_to_key = {v.name: k for k, v in table.items()}

    rows: List[dict] = []
    for mat in mats:
        thickness = sample_thickness_m(mass_kg, mat.rho_kg_m3, frontal_area_m2)
        Z = mat.Z_Pa_s_m
        T_power_interface = power_transmission_coefficient(Z_air, Z)
        key = name_to_key.get(mat.name, mat.name)

        for freq in frequencies_hz:
            for rep in range(1, n_repetitions + 1):
                amp = amplitude_through_slab_air_material_air(Z_air, mat, thickness, freq)
                noise = 1.0 + rng.normal(0.0, noise_std_rel)
                amp_m = max(amp * noise, 1e-12)
                energy = energy_proxy_amplitude_squared(amp_m)

                rows.append(
                    {
                        "material_key": key,
                        "material_name": mat.name,
                        "massa_g": mass_g,
                        "freq_hz": freq,
                        "repeticao": rep,
                        "espessura_mm": thickness * 1000.0,
                        "rho_kg_m3": mat.rho_kg_m3,
                        "Z_Pa_s_m": Z,
                        "T12_potencia_ar_material": T_power_interface,
                        "amplitude_pressao_norm": amp_m,
                        "energia_proxy": energy,
                    }
                )

    return pd.DataFrame(rows)
