"""
Motor acústico: impedância, coeficientes de interface, atenuação e propagação 1D (diferenças finitas).
"""

from __future__ import annotations

import numpy as np
from typing import Optional, Tuple

from .materials import Material, get_material


def acoustic_impedance(rho_kg_m3: float, v_s_m_s: float) -> float:
    """Z = rho * v_s  (Pa·s/m)."""
    return rho_kg_m3 * v_s_m_s


def power_transmission_coefficient(Z1: float, Z2: float) -> float:
    """Coeficiente de transmissão de potência em incidência normal: T = 4 Z1 Z2 / (Z1+Z2)^2."""
    denom = (Z1 + Z2) ** 2
    if denom == 0:
        return 0.0
    return 4.0 * Z1 * Z2 / denom


def pressure_reflection_coefficient(Z1: float, Z2: float) -> float:
    """Coeficiente de reflexão de pressão: R = (Z2 - Z1) / (Z2 + Z1)."""
    return (Z2 - Z1) / (Z2 + Z1)


def pressure_transmission_coefficient(Z_incident_medium: float, Z_transmitted_medium: float) -> float:
    """
    Onda incidente no meio 1, transmitida para o meio 2 (pressão):
    T_p = 2 Z2 / (Z1 + Z2)
    """
    return 2.0 * Z_transmitted_medium / (Z_incident_medium + Z_transmitted_medium)


def frequency_scale_attenuation(eta_base_np_m: float, freq_hz: float, ref_freq_hz: float = 1000.0) -> float:
    """
    Escala heurística da atenuação com a frequência (materiais reais são complexos).
    eta(f) ~ eta_ref * (f/f_ref)^0.5
    """
    if ref_freq_hz <= 0:
        return eta_base_np_m
    return float(eta_base_np_m * np.sqrt(max(freq_hz, 1e-6) / ref_freq_hz))


def amplitude_through_slab_air_material_air(
    Z_air: float,
    material: Material,
    thickness_m: float,
    freq_hz: float,
) -> float:
    """
    Modelo em estado estacionário (harmônico): pressão normalizada na saída após
    ar -> material (com atenuação) -> ar.

    Usa coeficientes de transmissão de pressão nas duas interfaces e exp(-alpha * L)
    com alpha obtido de eta_np_per_m escalado pela frequência.
    """
    Zm = material.Z_Pa_s_m
    eta = frequency_scale_attenuation(material.eta_np_per_m, freq_hz)
    # alpha em Np/m
    alpha = max(eta, 1e-12)

    t_in = pressure_transmission_coefficient(Z_air, Zm)
    t_out = pressure_transmission_coefficient(Zm, Z_air)
    att = float(np.exp(-alpha * thickness_m))
    return abs(t_in * att * t_out)


def energy_proxy_amplitude_squared(amplitude_pressure: float) -> float:
    """Proxy de energia proporcional a |p|^2."""
    return amplitude_pressure**2


def wave_equation_1d_fd(
    length_m: float,
    v_m_s: float,
    n_points: int,
    total_time_s: float,
    source_freq_hz: float,
    source_index: Optional[int] = None,
    cfl: float = 0.45,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Onda 1D homogênea: u_tt = v^2 u_xx, u=0 nas fronteiras, fonte senoidal em source_index.

    Esquema explícito estável (leapfrog): u^{n+1} = 2 u^n - u^{n-1} + (v dt/dx)^2 * lap(u^n) + dt^2 f^n.
    """
    if n_points < 5:
        raise ValueError("n_points deve ser >= 5.")
    dx = length_m / (n_points - 1)
    dt = cfl * dx / v_m_s
    n_steps = max(int(np.ceil(total_time_s / dt)), 3)
    dt = total_time_s / n_steps

    r = (v_m_s * dt / dx) ** 2
    if r > 1.0:
        raise ValueError("Instável: aumente n_points ou reduza cfl.")

    x = np.linspace(0.0, length_m, n_points)
    if source_index is None:
        source_index = max(1, n_points // 8)
    src_idx = int(np.clip(source_index, 1, n_points - 2))
    omega = 2.0 * np.pi * source_freq_hz

    u_nm1 = np.zeros(n_points)
    u_n = np.zeros(n_points)
    u_hist = np.zeros((n_steps, n_points))

    # Primeiro passo (velocidade inicial nula)
    lap0 = np.zeros(n_points)
    lap0[1:-1] = u_n[2:] - 2 * u_n[1:-1] + u_n[:-2]
    f0 = np.zeros(n_points)
    f0[src_idx] = np.sin(0.0)
    u_np1 = u_n + 0.5 * r * lap0 + (dt**2) * 0.01 * f0
    u_np1[0] = 0.0
    u_np1[-1] = 0.0
    u_nm1, u_n = u_n.copy(), u_np1.copy()
    u_hist[0] = u_n

    for n in range(1, n_steps):
        lap = np.zeros(n_points)
        lap[1:-1] = u_n[2:] - 2 * u_n[1:-1] + u_n[:-2]
        f = np.zeros(n_points)
        f[src_idx] = 0.01 * np.sin(omega * n * dt)
        u_np1 = 2 * u_n - u_nm1 + r * lap + (dt**2) * f
        u_np1[0] = 0.0
        u_np1[-1] = 0.0
        u_nm1, u_n = u_n.copy(), u_np1.copy()
        u_hist[n] = u_n

    t = np.linspace(0.0, total_time_s, n_steps)
    return x, t, u_hist


def layered_1d_snapshot(
    slab: Material,
    thickness_m: float,
    freq_hz: float,
    n_points: int = 400,
    air_length_each_side_m: float = 0.05,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Ilustração 1D: mesma geometria (ar + placa + ar), usando apenas o modelo analítico
    de amplitude no final do domínio (últimos pontos = região do sensor).
    """
    L = 2 * air_length_each_side_m + thickness_m
    x = np.linspace(0.0, L, n_points)
    Z_air = get_material("ar").Z_Pa_s_m
    amp = amplitude_through_slab_air_material_air(Z_air, slab, thickness_m, freq_hz)
    # Perfil visual: constante no ar, transição suave na placa (proxy)
    slab_start = air_length_each_side_m
    slab_end = air_length_each_side_m + thickness_m
    u = np.zeros(n_points)
    for i, xi in enumerate(x):
        if xi < slab_start:
            u[i] = 0.5 * np.sin(2 * np.pi * freq_hz * xi / 343.0)
        elif xi <= slab_end:
            u[i] = amp * np.sin(2 * np.pi * freq_hz * (xi - slab_start) / max(slab.v_s_m_s, 1e-6))
        else:
            u[i] = amp * 0.3 * np.sin(2 * np.pi * freq_hz * (xi - slab_end) / 343.0)
    return x, u
