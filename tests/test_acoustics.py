import numpy as np
import pytest

from src.acoustics import (
    acoustic_impedance,
    amplitude_through_slab_air_material_air,
    energy_proxy_amplitude_squared,
    frequency_scale_attenuation,
    power_transmission_coefficient,
    pressure_reflection_coefficient,
    pressure_transmission_coefficient,
    wave_equation_1d_fd,
)
from src.materials import get_material


def test_acoustic_impedance_air_order_of_magnitude():
    z = acoustic_impedance(1.225, 343.0)
    assert 400 < z < 500


def test_power_transmission_symmetric():
    z = 1e6
    assert abs(power_transmission_coefficient(z, z) - 1.0) < 1e-9


def test_power_transmission_zero_if_one_Z_zero():
    assert power_transmission_coefficient(0.0, 1e6) == 0.0


def test_pressure_reflection_at_matched_impedance():
    z = 1e6
    assert abs(pressure_reflection_coefficient(z, z)) < 1e-12


def test_pressure_transmission_at_interface():
    z1, z2 = 400.0, 1.6e6
    tp = pressure_transmission_coefficient(z1, z2)
    assert 0 < tp < 2


def test_frequency_scale_attenuation_increases_with_freq():
    eta = 10.0
    assert frequency_scale_attenuation(eta, 2000.0) > frequency_scale_attenuation(eta, 1000.0)


def test_amplitude_through_slab_positive():
    air_z = get_material("ar").Z_Pa_s_m
    m = get_material("aluminio")
    a = amplitude_through_slab_air_material_air(air_z, m, thickness_m=0.001, freq_hz=1000.0)
    assert a > 0


def test_energy_proxy():
    assert energy_proxy_amplitude_squared(2.0) == 4.0


def test_wave_equation_1d_fd_shape_and_stability():
    x, t, u_hist = wave_equation_1d_fd(
        length_m=1.0,
        v_m_s=343.0,
        n_points=80,
        total_time_s=0.001,
        source_freq_hz=1000.0,
    )
    assert len(x) == 80
    assert u_hist.shape[1] == 80
    assert np.all(np.isfinite(u_hist))


def test_wave_equation_raises_if_too_few_points():
    with pytest.raises(ValueError, match="n_points"):
        wave_equation_1d_fd(1.0, 343.0, 3, 0.01, 1000.0)
