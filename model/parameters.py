# All model parameters in one place.
# Change these and rerun the notebook. Every value has a source in docs/sources.md.

# ── REVENUE PARAMETERS ────────────────────────────────────────────────────────

# Land Value Tax
LVT_LAND_RENTAL_BASE_BN = 158          # ONS: total annual land rental value, UK
LVT_BUILDING_FRACTION = 0.30           # portion of building rental value included (not pure LGT)
LVT_BUILDING_RENTAL_BASE_BN = 82       # ONS: total annual building rental value estimate
LVT_RATE = 0.95                        # 95% of annual rental value
LVT_COMPLIANCE_FACTOR = 0.97           # avoidance/admin haircut

# Resource and Spectrum Rents
NORTH_SEA_BARRELS_PER_YR = 300e6      # NSTA: current extraction
OIL_PRICE_GBP = 70                    # $/barrel converted, rolling average
RESOURCE_TAX_RATE = 0.80
SPECTRUM_LICENCE_VALUE_BN = 4.0        # Ofcom annual spectrum revenue
RESOURCE_DECLINE_PCT_PER_YR = 0.08    # North Sea declining ~8%/yr

# Congestion Pricing
CONGESTION_PENCE_PER_MILE = 70        # applies to A-roads and motorways
VEHICLE_MILES_BILLION = 270           # DfT: total UK vehicle miles/yr
CONGESTION_EXEMPT_FRACTION = 0.30     # rural, emergency, goods exemptions
CONGESTION_ROAD_COST_OFFSET_BN = 20   # maintenance cost funded directly from this

# Data Rent
DATA_RENT_PER_USER_GBP = 75           # annual levy per UK user-platform relationship
UK_USER_PLATFORM_RELATIONSHIPS_M = 281 # platforms >500k UK users, all relationships summed
DATA_RENT_ADMIN_FRACTION = 0.05

# Carbon and Pollution Permits
CARBON_PERMIT_REVENUE_BN = 18         # UK ETS extended to buildings/transport

# ── SPENDING PARAMETERS ───────────────────────────────────────────────────────

# Population
UK_CITIZEN_POPULATION_M = 52          # citizens only (born here, 1 UK-born parent)
SCHOOL_AGE_CITIZENS_M = 12            # 5-18, citizen children

# Health ISA
HEALTH_ISA_VOUCHER_MAX_GBP = 8_000   # maximum annual voucher per citizen
HEALTH_ISA_EFFECTIVE_COST_GBP = 2_500 # competitive private market brings actual cost down
# Use effective cost for modelling — max is the entitlement ceiling

# Education
EDUCATION_VOUCHER_GBP = 6_000         # per child per year (Arizona ESA model)

# Pension ISA (mandatory investment — net cost to state is zero)
PENSION_CONTRIBUTION_RATE = 0.15      # % of earnings, mandatory
PENSION_STATE_COST_BN = 0             # self-funded; state pension abolished over 10 years

# Welfare (Single Citizen Benefit)
SCB_ANNUAL_GBP = 6_000               # flat rate
SCB_LIFETIME_CAP_YRS = 10            # lifetime cap per person
SCB_RECIPIENTS_M = 3.0               # end-state estimate (cap + citizens-only reduces rolls)

# Defence
DEFENCE_PCT_GDP = 0.02
GDP_BN = 2_200                        # current UK GDP estimate

# Roads (maintenance only — new infrastructure funded by congestion surpluses)
ROADS_MAINTENANCE_BN = 20

# Courts (expanded super-court system — see courts/ directory)
COURTS_BN = 8

# Justice and policing
JUSTICE_POLICING_BN = 27

# Local government (planning, waste, parks — stripped back)
LOCAL_GOVT_BN = 12

# Executive (PM office, Parliament 60 days/yr, embassies, borders)
EXECUTIVE_BN = 5

# ── SWF ARC PARAMETERS ────────────────────────────────────────────────────────

SWF_RETURN_RATE = 0.05                # 5%/yr (Norway historical: 6.3%)
SWF_REINVEST_FRACTION = 0.05          # 5% of returns permanently reinvested
TAX_CUT_PCT_PER_YR = 0.01            # 1%/yr constitutional cut
TAX_CUT_CONDITION = "surplus_only"    # cut only when budget is in surplus

TRANSITION_YEARS = 10                 # years to phase in LVT, phase out old taxes
