# Flagship: 2 km private yacht

Concept stage, first pass. Dimensions live in `params.py`; `sizing.py` computes every figure below into
`results.json`; `general_arrangement.py` draws the layout. Nothing here has been reviewed by a naval architect,
class society or flag state, and nothing here is fit to build from.

![General arrangement](general_arrangement.png)

## Particulars

| | |
|---|---|
| Length overall / waterline | 2,000 m / 1,960 m |
| Beam, deck / waterline | 280 m / 180 m |
| Draught / depth to flight deck | 14 m / 55 m |
| Displacement | 4.15 million t (Prelude FLNG, among the largest vessels built: about 0.6 million t) |
| Steel, rough | 1.9 million t (longitudinal steel x 2.2, assumed) |
| Speed, service / maximum | 15 kn / 20 kn |
| Shaft power at 15 / 20 kn | 207 MW / 477 MW |
| Fuel at 15 kn | about 900 t LNG a day; 54,000 t for 60 days |

## Layout

- **Runway**, 1,940 x 45 m, along the port side. The G700 needs 1,827 m at maximum weight in still air.
- **Launch pad**, aft on the starboard side.
- **Residence**, starboard, starting 930 m forward of the pad.
- **Helipad**, starboard bow.
- **Below deck:** hangar, stern marina, machinery, LNG, water ballast.

Only one of runway, pad and helipad operates at a time.

## What the numbers say

1. **The hull must be one rigid piece.** Wave bending depends on the wavelength more than on ship length, so
   2 km is not ruled out. Hinging the five 400 m blocks cuts the bending moment by about two thirds but raises
   peak vertical motion from about 2.7 m to 7.2 m, which would spoil the runway. The blocks are therefore welded afloat.
2. **Hull flexing is the biggest open risk.** The two-node bending period is about 18 s, inside the range of ocean
   swell. Peak wave stress is 50% of the allowable at 15% damping, 77% at 8% and **109% (fails) at 5%**. Damping is
   an assumption. Still-water bending, fatigue, slamming, torsion and transverse bending are not included.
3. **Runway margin is thin in still air** (113 m) and there is no room for a normal end safety area. Making
   15 kn into still air gives about 300 m of margin, counting only half the wind. An arresting system is needed at both ends.
4. **The pad has a propellant limit.** The 930 m gap allows about 107 t TNT equivalent, or 766 t of
   liquid oxygen and hydrogen, under the US launch-site tables (14 CFR 420 App. E). People in the open need 1,121 m,
   so open decks aft of x = 1,231 m are cleared for a launch. This does not protect the ship itself: a pad
   explosion would still wreck the stern.
5. **The structure does not fill the displacement.** About 2.3 million t is left for fit-out, fuel and
   seawater ballast.
6. **Rolling needs work.** Natural roll period is about 12 s, close to common waves. Tuned tanks or a different
   underwater shape should be studied.

## Main assumptions

ITTC-57 friction, 15% form factor, 68% propulsive efficiency, 60 MW hotel load, 55% plant efficiency; strip theory
with constant added mass, head seas, regular waves up to 15 m high; HT36 steel at 243 MPa allowable; lift-off at
145 kn; centre of gravity 32 m above the keel.

Not yet covered: residence-induced turbulence over the runway, launch licensing and airspace, port access (no
existing dock or canal fits), evacuation, cost.

## Sources

- G700: [certified runway figures](https://www.aviationpros.com/aircraft/press-release/55001175/gulfstream-g700-earns-faa-certification), [dimensions](https://gulfstream.com/en/aircraft/gulfstream-g700)
- Explosive siting: [14 CFR 420 App. E](https://ecfr.io/Title-14/Part-420/Appendix-appendix-e-to-part-420), [420.69](https://govinfo.gov/content/pkg/CFR-2017-title14-vol4/pdf/CFR-2017-title14-vol4-sec420-69.pdf)
- [Prelude FLNG](https://en.wikipedia.org/wiki/Prelude_FLNG)
