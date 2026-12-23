"""First-pass sizing for the 2 km flagship. Run: python3 flagship/sizing.py"""
import json, math, os
import numpy as np
from scipy.sparse import diags, identity, csc_matrix
from scipy.sparse.linalg import splu
import params as p

KN = 0.514444

def hydrostatics():
    vol = p.LWL * p.B_WL * p.T * p.CB
    cw = 0.92
    bm = p.LWL * p.B_WL**3 / 12 * 0.88 / vol
    kg = 32.0                                  # assumed centre of gravity
    gm = 0.52 * p.T + bm - kg
    c44 = p.RHO * p.G * vol * gm
    kxx = 0.38 * p.B_WL
    a44 = 0.35                                 # added roll inertia fraction, assumed
    t_roll = 2 * math.pi * math.sqrt(p.RHO * vol * kxx**2 * (1 + a44) / c44)
    return dict(displacement_Mt=p.RHO * vol / 1e9, GM_m=gm, roll_period_s=t_roll,
                tonnes_per_cm=p.RHO * p.LWL * p.B_WL * cw * 0.01 / 1000)

def power(v_kn):
    v = v_kn * KN
    s = 0.93 * p.LWL * (p.B_WL + 2 * p.T)
    re = v * p.LWL / p.NU
    cf = 0.075 / (math.log10(re) - 2) ** 2     # ITTC-57
    ct = cf * 1.15 + 0.0002                    # form factor + roughness, assumed
    r = 0.5 * p.RHO * v * v * s * ct
    air = 0.5 * 1.225 * v * v * p.B_DECK * 75 * 0.9
    pe = (r + air) * v
    return dict(speed_kn=v_kn, froude=v / math.sqrt(p.G * p.LWL), resistance_MN=(r + air) / 1e6,
                shaft_MW=pe / p.ETA_PROP / 1e6)

def section():
    a = [(p.B_DECK * p.T_DECK, p.D), (p.B_WL * p.T_BOTTOM, 0.0),
         (p.N_VERTICAL * p.D * p.T_SIDE, p.D / 2)]
    at = sum(x for x, _ in a)
    zc = sum(x * z for x, z in a) / at
    i = sum(x * (z - zc) ** 2 for x, z in a) + p.N_VERTICAL * p.T_SIDE * p.D**3 / 12
    return dict(area_m2=at, neutral_axis_m=zc, I_m4=i, Z_min_m3=i / max(zc, p.D - zc))

def hull_wave_response(lams, damping=0.15, dynamic=True, joints=(), n=801, interior=False):
    """Free-free Euler beam on hydrostatic springs, regular head sea of unit amplitude.
    Strip theory with constant 2-D added mass; Smith correction on the wave.
    Returns peak bending moment per metre of wave amplitude (N.m/m) and peak heave ratio."""
    sec = section(); L = p.LWL; dx = L / (n - 1); x = np.linspace(0, L, n)
    ei = np.full(n, p.E * sec["I_m4"])
    for j in joints:
        ei[int(round(j / dx))] *= 1e-5
    kf = p.RHO * p.G * p.B_WL * 0.92
    m = p.RHO * p.B_WL * p.T * p.CB
    am = p.RHO * math.pi / 8 * p.B_WL**2
    d2 = diags([1, -2, 1], [-1, 0, 1], shape=(n, n), dtype=float).tolil() / dx**2
    d2[0, :] = 0; d2[-1, :] = 0                # zero moment at free ends
    w = np.ones(n); w[0] = w[-1] = 0.5
    d2 = csc_matrix(d2)
    K = d2.T @ diags(ei) @ d2                  # energy form gives free-end shear naturally
    out = []
    for lam in lams:
        k = 2 * math.pi / lam; om = math.sqrt(p.G * k) if dynamic else 0.0
        smith = math.exp(-k * p.T)
        c = 2 * damping * math.sqrt(kf * (m + am))
        z = smith * np.exp(1j * k * x)
        hyd = kf - om**2 * am + 1j * om * c
        A = K + diags(w * (hyd - om**2 * m))
        y = splu(csc_matrix(A, dtype=complex)).solve(w * hyd * z)
        mom = np.abs(ei * (d2 @ y))
        if interior: mom = mom[2 * n // 5:3 * n // 5]
        out.append((mom.max(), np.abs(y).max()))
    return np.array(out)

def design_wave(lam):
    """Assumed long-crested design amplitude: steepness-limited short, swell-limited long."""
    t = math.sqrt(2 * math.pi * lam / p.G)
    h = min(lam / 20, 15.0) if t <= 16 else 15.0 * math.exp(-((t - 16) / 6.5) ** 2)
    return h / 2, t

def structure():
    lams = np.arange(150, 1801, 25.0); sec = section(); res = {}
    amp = np.array([design_wave(l)[0] for l in lams])
    cases = dict(rigid_static=dict(dynamic=False), rigid_dyn=dict(),
                 rigid_dyn_damping_8pct=dict(damping=0.08), rigid_dyn_damping_5pct=dict(damping=0.05),
                 hinged_dyn=dict(joints=tuple(p.LWL * i / p.N_MODULES for i in range(1, p.N_MODULES))))
    for name, kw in cases.items():
        r = hull_wave_response(lams, **kw); mom = r[:, 0] * amp; i = int(mom.argmax())
        res[name] = dict(peak_moment_GNm=mom[i] / 1e9, wavelength_m=float(lams[i]),
                         period_s=design_wave(lams[i])[1], height_m=2 * float(amp[i]),
                         stress_MPa=mom[i] / sec["Z_min_m3"] / 1e6,
                         use_of_allowable=mom[i] / sec["Z_min_m3"] / p.SIGMA_ALLOW,
                         peak_vertical_motion_m=float((r[:, 1] * amp).max()))
    ei = p.E * sec["I_m4"]; m = p.RHO * p.B_WL * p.T * p.CB + p.RHO * math.pi / 8 * p.B_WL**2
    kf = p.RHO * p.G * p.B_WL * 0.92
    res["heave_period_s"] = 2 * math.pi * math.sqrt(m / kf)
    res["two_node_bending_period_s"] = 2 * math.pi / math.sqrt((kf + ei * (4.730 / p.LWL) ** 4) / m)
    res["section"] = sec
    return res

def runway():
    def field(d, wind_kn): return d * ((p.V_LOF_KN - wind_kn) / p.V_LOF_KN) ** 2
    rows = [dict(wind_over_deck_kn=w, takeoff_m=field(p.G700_BFL, w),
                 takeoff_half_credit_m=field(p.G700_BFL, w / 2),
                 margin_half_credit_m=p.RUNWAY_L - p.ARRESTOR_L - field(p.G700_BFL, w / 2)) for w in (0, 10, 15, 20, 25, 30)]
    clear = p.RUNWAY_Y - p.HOUSE_Y1 - p.G700_SPAN / 2
    avail = p.RUNWAY_L - p.ARRESTOR_L
    min_wind = 2 * p.V_LOF_KN * (1 - math.sqrt(avail / p.G700_BFL))
    return dict(rows=rows, takeoff_available_m=avail, min_wind_over_deck_kn=max(0.0, min_wind),
                landing_available_m=avail - p.LANDING_SETBACK, wingtip_to_house_m=clear)

def barge():
    """14 CFR 420 App. E distances for a fully fuelled vehicle on the barge, against the yacht's standoff."""
    ft = 0.3048; lb = 0.45359237
    w = p.PROPELLANT_T * 1000 / lb
    new = max(0.14 * w, 8 * w ** (2 / 3))
    if new <= 30000: d = 1250.0
    elif new <= 100000: d = 40 * new ** (1 / 3)
    elif new <= 250000: d = 2.42 * new**0.577
    else: d = 50 * new ** (1 / 3)
    open_air = 389 * math.log(new) - 1133.9
    vol = p.BARGE_L * p.BARGE_B * p.BARGE_T * p.BARGE_CB
    gm = p.BARGE_T / 2 + p.BARGE_L * p.BARGE_B**3 / 12 * 0.9 / vol - 20.0   # 20 m centre of gravity, assumed
    return dict(displacement_t=p.RHO * vol / 1000, GM_m=gm, TNT_eq_t=new * lb / 1000,
                public_distance_m=d * ft, open_air_distance_m=open_air * ft, standoff_m=p.STANDOFF_M,
                standoff_over_open_air=p.STANDOFF_M / (open_air * ft))

def energy():
    s = power(p.V_SERVICE_KN)["shaft_MW"]; x = power(p.V_MAX_KN)["shaft_MW"]
    elec = s / 0.93 + p.HOTEL_MW
    lng = elec * 1e6 / p.PLANT_EFF / p.LNG_LHV * 86400 / 1000
    return dict(service_electric_MW=elec, installed_MW=(x / 0.93 + p.HOTEL_MW) * 1.1,
                LNG_t_per_day=lng, bunkers_t=lng * p.ENDURANCE_DAYS,
                range_nm=p.V_SERVICE_KN * 24 * p.ENDURANCE_DAYS)

def steel():
    sec = section(); long_t = sec["area_m2"] * p.LWL * 7.85
    return dict(longitudinal_t=long_t, total_estimate_t=long_t * 2.2,
                ballast_and_payload_t=hydrostatics()["displacement_Mt"] * 1e6 - long_t * 2.2)

def main():
    r = dict(hydrostatics=hydrostatics(), power=[power(v) for v in (10, 15, 20, 25)], structure=structure(),
             runway=runway(), barge=barge(), energy=energy(), steel=steel())
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    json.dump(r, open(f, "w"), indent=1, default=float); print(json.dumps(r, indent=1, default=float))
if __name__ == "__main__":
    main()
