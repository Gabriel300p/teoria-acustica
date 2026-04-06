import pytest

from src.materials import (
    get_material,
    list_material_keys,
    materials_for_experiment,
    sample_thickness_m,
)


def test_get_material_air():
    a = get_material("ar")
    assert "Ar" in a.name
    assert a.rho_kg_m3 > 0


def test_unknown_material_raises():
    with pytest.raises(KeyError, match="desconhecido"):
        get_material("nao_existe")


def test_sample_thickness_inverse_density():
    m = 0.05
    a = 0.01
    t_dense = sample_thickness_m(m, 7800.0, a)
    t_light = sample_thickness_m(m, 500.0, a)
    assert t_dense < t_light


def test_sample_thickness_invalid_area():
    with pytest.raises(ValueError):
        sample_thickness_m(1.0, 1000.0, 0.0)


def test_materials_for_experiment_default_order():
    mats = materials_for_experiment()
    assert len(mats) >= 5
    names = [m.name for m in mats]
    assert len(names) == len(set(names))


def test_list_material_keys_excludes_air():
    assert "ar" not in list_material_keys()
