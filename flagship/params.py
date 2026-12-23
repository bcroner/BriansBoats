"""Flagship principal particulars. Single source of truth; SI units, x from stern, y + to port."""
LOA = 2000.0          # m, length overall
LWL = 1960.0          # m, waterline length
B_WL = 180.0          # m, waterline beam
B_DECK = 280.0        # m, flight-deck beam (50 m flare each side)
T = 14.0              # m, design draught
D = 55.0              # m, keel to flight deck
CB = 0.82             # block coefficient
N_MODULES = 5         # 400 m hull blocks, joined afloat into one rigid hull

# Longitudinal structure (equivalent smeared thickness, stiffeners included)
T_DECK = 0.080        # m, flight deck + strength deck beneath
T_BOTTOM = 0.110      # m, double bottom
T_SIDE = 0.040        # m, per vertical plate
N_VERTICAL = 6        # side shells and longitudinal bulkheads
E = 206e9             # Pa, steel
SIGMA_ALLOW = 175e6 / 0.72   # Pa, HT36 hull-girder limit (IACS UR S11 form, k = 0.72)

# Flight deck
RUNWAY_L, RUNWAY_W = 1940.0, 45.0
ARRESTOR_L = 120.0    # m, crushable bed in the bow end of the paving; flights run stern to bow only
LANDING_SETBACK = 120.0  # m, landing threshold forward of the stern end of the paving
RUNWAY_Y = 85.0       # m, runway centreline to port of ship centreline
G700_BFL = 1827.0     # m, balanced field length: sea level, ISA, max takeoff weight, still air
G700_LDG = 960.0      # m, landing distance: sea level, ISA, max landing weight
G700_SPAN = 31.39     # m
V_LOF_KN = 145.0      # assumed lift-off speed at max takeoff weight
# Launch barge: separate, uncrewed, self-propelled. Carries the pad and all rocket propellant.
BARGE_L, BARGE_B, BARGE_D, BARGE_T, BARGE_CB = 160.0, 90.0, 12.0, 5.0, 0.90
PROPELLANT_T = 766.0      # t LOX/LH2, vehicle class carried over from the on-deck pad study
STANDOFF_M = 5000.0       # m, minimum yacht-to-barge distance from start of fuelling, assumed
HOUSE_X0, HOUSE_X1 = 1040.0, 1700.0  # superstructure
HOUSE_Y0, HOUSE_Y1 = -130.0, -10.0
HELI_X, HELI_Y = 1830.0, -70.0

# Speed and power
V_SERVICE_KN, V_MAX_KN = 15.0, 20.0
RHO, G, NU = 1025.0, 9.81, 1.19e-6
ETA_PROP = 0.68       # quasi-propulsive x shaft, assumed
HOTEL_MW = 60.0
PLANT_EFF = 0.55      # combined cycle, assumed
ENDURANCE_DAYS = 60
LNG_LHV = 49e6        # J/kg
