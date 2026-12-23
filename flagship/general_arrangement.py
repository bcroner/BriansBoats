"""Draws general_arrangement.png from params.py (plan and starboard profile, true scale)."""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Circle, Polygon
import params as p
f, (a, b) = plt.subplots(2, 1, figsize=(20, 7.2), height_ratios=[330, 270], constrained_layout=True)
h = p.B_DECK / 2; w = p.B_WL / 2
a.add_patch(Polygon([(0, -h), (1800, -h), (2000, 20), (2000, h), (0, h)], fc="#e9dcc3", ec="#333"))
a.add_patch(Polygon([(20, -w), (1700, -w), (1980, 0), (1700, w), (20, w)], fill=False, ec="#2b6ca3", ls="--"))
x0 = (p.LOA - p.RUNWAY_L) / 2
a.add_patch(R((x0, p.RUNWAY_Y - p.RUNWAY_W / 2), p.RUNWAY_L, p.RUNWAY_W, fc="#555"))
a.add_patch(R((x0 + p.RUNWAY_L - p.ARRESTOR_L, p.RUNWAY_Y - p.RUNWAY_W / 2), p.ARRESTOR_L, p.RUNWAY_W, fc="#e0b040", ec="#333"))
a.annotate("Arrestor bed", (x0 + p.RUNWAY_L - 60, p.RUNWAY_Y), color="k", ha="center", va="center", fontsize=9)
a.plot([x0 + 40, x0 + p.RUNWAY_L - p.ARRESTOR_L - 20], [p.RUNWAY_Y] * 2, "w--", lw=1)
a.add_patch(R((p.HOUSE_X0, p.HOUSE_Y0), p.HOUSE_X1 - p.HOUSE_X0, p.HOUSE_Y1 - p.HOUSE_Y0, fc="white", ec="#333"))
a.add_patch(Circle((p.PAD_X, p.PAD_Y), 40, fc="#c9c9c9", ec="#333"))
a.add_patch(Circle((p.HELI_X, p.HELI_Y), 20, fc="#8fb996", ec="#333"))
for i in range(1, p.N_MODULES):
    a.axvline(p.LOA * i / p.N_MODULES, color="#b33", lw=1.4, ls=":")
for x, y, t, c in [(700, p.RUNWAY_Y, "Runway 1,940 x 45 m, one-way toward the bow", "w"), ((p.HOUSE_X0 + p.HOUSE_X1) / 2, -70, "Residence and guest terraces", "k"),
                   (p.PAD_X + 50, p.PAD_Y, "Launch pad", "k"), (600, -70, "Clear deck: 930 m pad to residence", "k")]:
    a.text(x, y, t, color=c, va="center", bbox=dict(fc="#555", ec="none", pad=3) if c == "w" else None, ha="left" if t == "Launch pad" else "center", fontsize=12)
a.text(p.HELI_X, p.HELI_Y + 30, "Helipad", ha="center", fontsize=12)
a.set_title("Plan: bow to the right, port up. Red dots: hull block joints. Blue dashes: waterline outline (indicative)", loc="left")
b.add_patch(Polygon([(20, 0), (1880, 0), (1980, p.T), (2000, p.D), (0, p.D)], fc="#1f3b57"))
for i in range(5):
    b.add_patch(R((p.HOUSE_X0 + 45 * i, p.D + 14 * i), p.HOUSE_X1 - p.HOUSE_X0 - 80 * i, 14, fc="white", ec="#333"))
b.axhline(p.T, color="#2b6ca3"); b.text(-15, p.T + 4, "waterline", ha="right", va="bottom", color="#2b6ca3")
b.add_patch(R((p.PAD_X - 3, p.D), 6, 70, fc="#bbb", ec="#333"))
b.set_title("Starboard profile", loc="left")
for q, y in ((a, (-190, 160)), (b, (-10, 145))):
    q.set_xlim(-130, 2040); q.set_ylim(*y); q.set_aspect("equal"); q.spines[["top", "right"]].set_visible(False); q.set_ylabel("m")
b.set_xlabel("Metres forward of stern")
f.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "general_arrangement.png"), dpi=110)
