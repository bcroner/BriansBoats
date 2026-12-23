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
| Displacement | 4.15 million t; the 3D hull form as drawn gives 4.38 million t, not yet reconciled (Prelude FLNG, among the largest vessels built: about 0.6 million t) |
| Steel, rough | 1.9 million t (longitudinal steel x 2.2, assumed) |
| Speed, service / maximum | 15 kn / 20 kn |
| Shaft power at 15 / 20 kn | 207 MW / 477 MW |
| Fuel at 15 kn | about 900 t LNG a day; 54,000 t for 60 days |

## Layout

- **Runway**, 1,940 x 45 m, along the port side. The G700 needs 1,827 m at maximum weight in still air.
- **Open guest deck**, aft on the starboard side.
- **Residence**, starboard, from 1,040 m to 1,700 m forward of the stern.
- **Launch barge**, a separate uncrewed vessel (below).
- **Helipad**, starboard bow.
- **Below deck:** hangar, stern marina, machinery, LNG, water ballast.

Only one of runway and helipad operates at a time, and neither during a launch. The 3D model is the reference for later detail.

## What the numbers say

1. **The hull must be one rigid piece.** Wave bending depends on the wavelength more than on ship length, so
   2 km is not ruled out. Hinging the five 400 m blocks cuts the bending moment by about two thirds but raises
   peak vertical motion from about 2.7 m to 7.2 m, which would spoil the runway. The blocks are therefore welded afloat.
2. **Hull flexing is the biggest open risk.** The two-node bending period is about 18 s, inside the range of ocean
   swell. Peak wave stress is 50% of the allowable at 15% damping, 77% at 8% and **109% (fails) at 5%**. Damping is
   an assumption. Still-water bending, fatigue, slamming, torsion and transverse bending are not included.
3. **The runway needs wind over the deck.** Flights run stern to bow only. A 120 m arrestor bed takes the bow end
   of the paving, leaving 1,820 m for takeoff against the 1,827 m a fully loaded G700 needs in still air. At 15 kn of
   ship speed the margin is about 177 m, counting only half the wind. Landings start 120 m in from the stern.
   The arrestor bed's stopping distance has not been calculated.
   The residence breaks the usual clearance slope beside a runway, so an airfield specialist must accept or reject it.
4. **Launches happen from a separate barge.** It is 160 x 90 m, displaces about 66,000 t, is uncrewed, and carries the pad and
   all rocket propellant; none is stored on the yacht. A 766 t oxygen/hydrogen vehicle counts as about 107 t TNT under
   the US launch-site tables (14 CFR 420 App. E), which set 930 m to the public and 1,121 m to people in the open. The
   yacht stands off at least 5 km from the start of fuelling until the rocket has gone or been drained, so the barge is
   fuelled from a supply vessel only once it is on station. That covers an explosion on
   the pad, not a rocket that strays in flight: a flight-safety analysis must set the real distance and direction.
5. **The structure does not fill the displacement.** About 2.3 million t is left for fit-out, fuel and
   seawater ballast.
6. **Rolling needs work.** Natural roll period is about 12 s, close to common waves. Tuned tanks or a different
   underwater shape should be studied.

## Main assumptions

ITTC-57 friction, 15% form factor, 68% propulsive efficiency, 60 MW hotel load, 55% plant efficiency; strip theory
with constant added mass, head seas, regular waves up to 15 m high; HT36 steel at 243 MPa allowable; lift-off at
145 kn; centre of gravity 32 m above the keel.

Not yet covered: barge station-keeping, how it is fuelled, fire zones, flooding, residence-induced turbulence over the runway, launch licensing and airspace, port access (no
existing dock or canal fits), evacuation, cost.

## Sources

- G700: [certified runway figures](https://www.aviationpros.com/aircraft/press-release/55001175/gulfstream-g700-earns-faa-certification), [dimensions](https://gulfstream.com/en/aircraft/gulfstream-g700)
- Explosive siting: [14 CFR 420 App. E](https://ecfr.io/Title-14/Part-420/Appendix-appendix-e-to-part-420), [420.69](https://govinfo.gov/content/pkg/CFR-2017-title14-vol4/pdf/CFR-2017-title14-vol4-sec420-69.pdf)
- [Prelude FLNG](https://en.wikipedia.org/wiki/Prelude_FLNG)
