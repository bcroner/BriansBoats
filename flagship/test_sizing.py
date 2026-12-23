"""python3 -m pytest flagship"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, params as p, sizing as s

def test_beam_matches_closed_form_far_from_ends(monkeypatch):
    # Interior of a very long beam: M = kf*EI*k^2/(kf + EI*k^4), times the Smith factor.
    monkeypatch.setattr(p, "LWL", 20000.0)
    k = 2 * np.pi / 500; ei = p.E * s.section()["I_m4"]; kf = p.RHO * p.G * p.B_WL * 0.92
    exact = kf * np.exp(-k * p.T) * ei * k**2 / (kf + ei * k**4)
    got = s.hull_wave_response([500.0], dynamic=False, n=4001, interior=True)[0, 0]
    assert abs(got / exact - 1) < 0.02

def test_grid_converged():
    a, b = (s.hull_wave_response([275.0], n=n)[0, 0] for n in (801, 1601))
    assert abs(a / b - 1) < 0.01

def test_runway_fits_with_modest_wind_and_arrestor():
    r = s.runway()
    assert r["min_wind_over_deck_kn"] < 5 and r["landing_available_m"] > 1.5 * p.G700_LDG
    assert p.RUNWAY_L < p.LOA

def test_layout_is_on_deck_and_clear():
    assert p.RUNWAY_Y + p.RUNWAY_W / 2 < p.B_DECK / 2
    assert p.HOUSE_Y0 > -p.B_DECK / 2 and p.HOUSE_X1 < p.HELI_X < p.LOA
    assert s.runway()["wingtip_to_house_m"] > 60

def test_standoff_exceeds_regulatory_distances():
    r = s.barge()
    assert abs(r["TNT_eq_t"] - 107.2) < 0.5
    assert r["standoff_over_open_air"] > 4 and r["GM_m"] > 0
