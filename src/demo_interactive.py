"""
Funções leves para simulação visual interativa (notebook / Streamlit).

Sem ruído experimental por defeito — recálculo instantâneo ao mover sliders.
"""

from __future__ import annotations

from dataclasses import replace
from typing import List, Optional

import pandas as pd

from . import materials as matmod
from .acoustics import amplitude_through_slab_air_material_air
from .materials import get_material, materials_for_experiment, sample_thickness_m


def transmission_table(
    mass_g: float,
    frontal_area_cm2: float,
    frequencies_hz: List[float],
    material_keys: Optional[List[str]] = None,
    eta_scale: float = 1.0,
) -> pd.DataFrame:
    """
    Uma linha por (material, frequência): amplitude transmitida, espessura, Z, rho.

    Usa o mesmo modelo analítico que `experiment.run_virtual_experiment`, sem variabilidade.

    `eta_scale`: multiplica `eta_np_per_m` de cada material (análise de sensibilidade).
    """
    air = get_material("ar")
    z_air = air.Z_Pa_s_m
    mass_kg = mass_g * 1e-3
    area_m2 = frontal_area_cm2 * 1e-4
    mats = materials_for_experiment(material_keys)
    table = matmod.all_materials()
    name_to_key = {v.name: k for k, v in table.items()}

    rows: List[dict] = []
    for mat in mats:
        mkey = name_to_key.get(mat.name, mat.name)
        mat_eff = (
            replace(mat, eta_np_per_m=mat.eta_np_per_m * float(eta_scale))
            if eta_scale != 1.0
            else mat
        )
        thickness_m = sample_thickness_m(mass_kg, mat_eff.rho_kg_m3, area_m2)
        for f_hz in frequencies_hz:
            fh = float(f_hz)
            amp = amplitude_through_slab_air_material_air(z_air, mat_eff, thickness_m, fh)
            rows.append(
                {
                    "material_key": mkey,
                    "material_name": mat.name,
                    "freq_hz": fh,
                    "amplitude_pressao_norm": amp,
                    "espessura_mm": thickness_m * 1000.0,
                    "Z_Pa_s_m": mat.Z_Pa_s_m,
                    "rho_kg_m3": mat.rho_kg_m3,
                }
            )
    return pd.DataFrame(rows)
