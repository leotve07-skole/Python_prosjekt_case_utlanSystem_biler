from logikk import Bil, Elbil, Varebil, valider_reg_nr, lag_dato
from datetime import date
import pytest
bil = Bil("AB 12345", 10000)
varebil = Varebil("AB 12345", 10000)
elbil = Elbil("AB 12345", 10000)

def test_elbil_100_km_gir_900():
    assert elbil.beregn_kostnad(100) == 900

def test_varebil_100_km_gir_2500():
    assert varebil.beregn_kostnad(100) == 2500

def test_null_km_gir_0_km():
    assert bil.beregn_kostnad(0) == 0
def test_1_km_gir_22_km():
    assert bil.beregn_kostnad(1) == 22

def test_negativ_km_raises_value_error_bil():
    with pytest.raises(ValueError):
         bil.beregn_kostnad(-1)
def test_negativ_km_raises_value_error_elbil():
    with  pytest.raises(ValueError): 
        elbil.beregn_kostnad(-1)
def test_valider_reg_nr():
    assert valider_reg_nr("AB 12345") == "AB12345"
def test_valider_reg_nr_error():
    with pytest.raises(ValueError):
        valider_reg_nr("123")
def test_lag_dato():
    assert lag_dato("2026.12.11") == date(2026, 12, 11)
def test_lag_dato_invalid():
    with pytest.raises(ValueError):
        lag_dato("2026.13.40")
