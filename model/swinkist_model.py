"""
Swinkist economic model.
Run directly or import into the Jupyter notebook.

All assumptions live in parameters.py — change them there, not here.
"""

from parameters import *


def calc_revenue():
    lvt = (LVT_LAND_RENTAL_BASE_BN + LVT_BUILDING_FRACTION * LVT_BUILDING_RENTAL_BASE_BN) \
          * LVT_RATE * LVT_COMPLIANCE_FACTOR

    resource = (NORTH_SEA_BARRELS_PER_YR * OIL_PRICE_GBP / 1e9) * RESOURCE_TAX_RATE \
               + SPECTRUM_LICENCE_VALUE_BN

    congestion_gross = CONGESTION_PENCE_PER_MILE / 100 \
                       * VEHICLE_MILES_BILLION * 1e9 \
                       * (1 - CONGESTION_EXEMPT_FRACTION) / 1e9
    congestion_net = congestion_gross - CONGESTION_ROAD_COST_OFFSET_BN

    data = DATA_RENT_PER_USER_GBP * UK_USER_PLATFORM_RELATIONSHIPS_M * 1e6 \
           * (1 - DATA_RENT_ADMIN_FRACTION) / 1e9

    carbon = CARBON_PERMIT_REVENUE_BN

    total = lvt + resource + congestion_net + data + carbon
    return {
        "LVT": round(lvt, 1),
        "Resource & Spectrum": round(resource, 1),
        "Congestion (net)": round(congestion_net, 1),
        "Data Rent": round(data, 1),
        "Carbon Permits": round(carbon, 1),
        "TOTAL": round(total, 1),
    }


def calc_spending():
    health = UK_CITIZEN_POPULATION_M * 1e6 * HEALTH_ISA_EFFECTIVE_COST_GBP / 1e9
    education = SCHOOL_AGE_CITIZENS_M * 1e6 * EDUCATION_VOUCHER_GBP / 1e9
    welfare = SCB_RECIPIENTS_M * 1e6 * SCB_ANNUAL_GBP / 1e9
    defence = DEFENCE_PCT_GDP * GDP_BN
    total = (health + education + welfare + defence
             + ROADS_MAINTENANCE_BN + COURTS_BN
             + JUSTICE_POLICING_BN + LOCAL_GOVT_BN + EXECUTIVE_BN)
    return {
        "Health ISA": round(health, 1),
        "Education vouchers": round(education, 1),
        "Welfare (SCB)": round(welfare, 1),
        "Defence": round(defence, 1),
        "Roads maintenance": round(ROADS_MAINTENANCE_BN, 1),
        "Courts": round(COURTS_BN, 1),
        "Justice & policing": round(JUSTICE_POLICING_BN, 1),
        "Local government": round(LOCAL_GOVT_BN, 1),
        "Executive": round(EXECUTIVE_BN, 1),
        "TOTAL": round(total, 1),
    }


def run_swf_arc(years=120, verbose=False):
    rev = calc_revenue()["TOTAL"]
    spend = calc_spending()["TOTAL"]
    surplus = rev - spend

    if surplus <= 0:
        print(f"No surplus (revenue £{rev}bn, spending £{spend}bn). SWF arc cannot start.")
        return None

    swf = 0.0
    tax_rate = 1.0
    rows = []

    for yr in range(years):
        swf_returns = swf * SWF_RETURN_RATE
        spendable_returns = swf_returns * (1 - SWF_REINVEST_FRACTION)
        effective_revenue = rev * tax_rate + spendable_returns
        effective_surplus = effective_revenue - spend

        if effective_surplus > 0:
            swf += effective_surplus * (1 - SWF_REINVEST_FRACTION) + swf_returns * SWF_REINVEST_FRACTION
            if tax_rate > 0.01:
                tax_rate = max(0.0, tax_rate - TAX_CUT_PCT_PER_YR)
        else:
            # No cut this year
            swf += swf_returns * SWF_REINVEST_FRACTION

        rows.append({
            "year": yr,
            "tax_rate_pct": round(tax_rate * 100, 1),
            "swf_tn": round(swf / 1000, 2),
            "swf_returns_bn": round(spendable_returns, 1),
            "surplus_bn": round(effective_surplus, 1),
        })

        if tax_rate <= 0.01:
            if verbose:
                print(f"Near-zero taxation reached at year {yr}. SWF: £{swf/1000:.1f}tn")
            break

    return rows


def print_summary():
    rev = calc_revenue()
    spend = calc_spending()

    print("── REVENUE ─────────────────────────────")
    for k, v in rev.items():
        print(f"  {k:<28} £{v}bn")

    print("\n── SPENDING ────────────────────────────")
    for k, v in spend.items():
        print(f"  {k:<28} £{v}bn")

    surplus = rev["TOTAL"] - spend["TOTAL"]
    print(f"\n  Surplus:                     £{round(surplus, 1)}bn")

    print("\n── SWF ARC ─────────────────────────────")
    arc = run_swf_arc(verbose=True)
    if arc:
        milestones = [0, 10, 20, 30, 40, 50, 60, 70, 80]
        print(f"  {'Year':<8} {'Tax rate':<14} {'SWF £tn':<14} {'Surplus £bn'}")
        for row in arc:
            if row["year"] in milestones or row == arc[-1]:
                print(f"  {row['year']:<8} {row['tax_rate_pct']:<14} {row['swf_tn']:<14} {row['surplus_bn']}")


if __name__ == "__main__":
    print_summary()
