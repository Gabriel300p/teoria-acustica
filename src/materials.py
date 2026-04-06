"""
Banco de dados de materiais com propriedades acústicas aproximadas (referência: literatura de engenharia).

Impedância acústica característica: Z = rho * v_s  (Pa·s/m).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Material:
    """Propriedades mecânicas/acústicas de um material homogêneo."""

    name: str
    rho_kg_m3: float  # densidade
    v_s_m_s: float  # velocidade do som longitudinal (aprox.)
    eta_np_per_m: float  # coeficiente de atenuação espacial (Neper/m) @ ~1 kHz (ordem de grandeza)
    notes: str = ""

    @property
    def Z_Pa_s_m(self) -> float:
        """Impedância acústica característica Z = rho * v_s."""
        return self.rho_kg_m3 * self.v_s_m_s

    @property
    def B_Pa(self) -> float:
        """Módulo de compressão aproximado B ~ rho * v_s^2 (sólidos/líquidos)."""
        return self.rho_kg_m3 * (self.v_s_m_s**2)


def _materials_table() -> Dict[str, Material]:
    """
    Valores aproximados para demonstração e comparação relativa.
    Atenuação (eta_np_per_m) é um modelo fenomenológico para ordem de grandeza.
    """
    return {
        "ar": Material(
            name="Ar (20 °C)",
            rho_kg_m3=1.225,
            v_s_m_s=343.0,
            eta_np_per_m=0.0,
            notes="Meio de referência do experimento.",
        ),
        "isopor": Material(
            name="Isopor (EPS)",
            rho_kg_m3=25.0,
            v_s_m_s=1200.0,
            eta_np_per_m=80.0,
            notes="Poliestireno expandido.",
        ),
        "borracha": Material(
            name="Borracha (NR)",
            rho_kg_m3=1100.0,
            v_s_m_s=1600.0,
            eta_np_per_m=120.0,
            notes="Borracha natural típica.",
        ),
        "madeira": Material(
            name="Madeira (pinho)",
            rho_kg_m3=500.0,
            v_s_m_s=3500.0,
            eta_np_per_m=25.0,
            notes="Longitudinal ao longo das fibras (aprox.).",
        ),
        "papel": Material(
            name="Papel compactado",
            rho_kg_m3=700.0,
            v_s_m_s=1500.0,
            eta_np_per_m=200.0,
            notes="Papel denso / cartão.",
        ),
        "plastico": Material(
            name="Plástico (PVC)",
            rho_kg_m3=1400.0,
            v_s_m_s=2300.0,
            eta_np_per_m=40.0,
            notes="PVC rígido.",
        ),
        "aluminio": Material(
            name="Alumínio",
            rho_kg_m3=2700.0,
            v_s_m_s=6420.0,
            eta_np_per_m=2.0,
            notes="Liga comum.",
        ),
        "aco": Material(
            name="Aço",
            rho_kg_m3=7800.0,
            v_s_m_s=5960.0,
            eta_np_per_m=1.5,
            notes="Aço carbono.",
        ),
        "vidro": Material(
            name="Vidro (soda-lime)",
            rho_kg_m3=2500.0,
            v_s_m_s=5640.0,
            eta_np_per_m=3.0,
            notes="Vidro comum.",
        ),
        "cobre": Material(
            name="Cobre",
            rho_kg_m3=8960.0,
            v_s_m_s=4600.0,
            eta_np_per_m=2.5,
            notes="Cobre maciço.",
        ),
        "concreto": Material(
            name="Concreto",
            rho_kg_m3=2400.0,
            v_s_m_s=4000.0,
            eta_np_per_m=15.0,
            notes="Concreto simples.",
        ),
        "cortica": Material(
            name="Cortiça",
            rho_kg_m3=240.0,
            v_s_m_s=500.0,
            eta_np_per_m=150.0,
            notes="Material poroso.",
        ),
        "chumbo": Material(
            name="Chumbo",
            rho_kg_m3=11340.0,
            v_s_m_s=2100.0,
            eta_np_per_m=8.0,
            notes="Metal pesado, v_s baixo.",
        ),
        "agua": Material(
            name="Água (20 °C)",
            rho_kg_m3=998.0,
            v_s_m_s=1480.0,
            eta_np_per_m=0.02,
            notes="Referência líquida.",
        ),
        "granito": Material(
            name="Granito",
            rho_kg_m3=2700.0,
            v_s_m_s=6200.0,
            eta_np_per_m=4.0,
            notes="Rocha ígnea.",
        ),
    }


def get_material(key: str) -> Material:
    """Retorna material por chave interna (ex.: 'isopor')."""
    table = _materials_table()
    if key not in table:
        raise KeyError(f"Material desconhecido: {key}. Opções: {sorted(table)}")
    return table[key]


def list_material_keys() -> List[str]:
    """Chaves dos materiais sólidos usados na simulação (exclui ar por padrão na lista de amostras)."""
    return [k for k in _materials_table().keys() if k != "ar"]


def all_materials() -> Dict[str, Material]:
    return _materials_table()


def sample_thickness_m(
    mass_kg: float,
    rho_kg_m3: float,
    frontal_area_m2: float,
) -> float:
    """
    Espessura da amostra para massa e área frontal fixas:
    m = rho * A * L  =>  L = m / (rho * A)
    """
    if frontal_area_m2 <= 0:
        raise ValueError("frontal_area_m2 deve ser positivo.")
    return mass_kg / (rho_kg_m3 * frontal_area_m2)


def materials_for_experiment(
    keys: Optional[List[str]] = None,
) -> List[Material]:
    """Lista de materiais para o experimento virtual (ordem estável)."""
    table = _materials_table()
    if keys is None:
        keys = [
            "isopor",
            "borracha",
            "madeira",
            "papel",
            "plastico",
            "aluminio",
            "aco",
            "vidro",
            "cobre",
            "concreto",
            "cortica",
            "chumbo",
            "granito",
        ]
    return [table[k] for k in keys if k in table and k != "ar"]
