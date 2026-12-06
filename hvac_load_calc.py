#!/usr/bin/env python3
"""
HVACLoadLab Open-Source Residential BTU, Tonnage & Quote Audit CLI (MIT License)
Interactive web calculators & visual Quote Auditor: https://hvacloadlab.com/quote-auditor/
"""

import argparse


CLIMATE_BASE_BTU = {
    1: 28,  # Zone 1 - Very Hot / Humid (FL, South TX)
    2: 26,  # Zone 2 - Hot (TX, AZ, GA, LA)
    3: 23,  # Zone 3 - Mixed-Humid (CA, NC, TN, SC)
    4: 22,  # Zone 4 - Mixed (VA, MO, OR, PA)
    5: 24,  # Zone 5 - Cool / Cold Winter (IL, OH, CO, NY)
    6: 26,  # Zone 6 - Cold (MN, WI, ME, MT)
    7: 28,  # Zone 7 - Very Cold (Northern MN, AK)
}

ROOM_MULT = {
    "bedroom": 0.95,
    "living": 1.05,
    "garage": 1.28,
    "sunroom": 1.38,
    "basement": 0.88,
    "workshop": 1.30,
    "house": 1.05,
}

INSUL_MULT = {"poor": 1.25, "average": 1.00, "good": 0.86}


def round_std_minisplit(btu: float) -> int:
    for size in (9000, 12000, 18000, 24000, 30000, 36000, 48000):
        if btu <= size * 1.06:
            return size
    return 48000


def estimate_load(sqft: float, ceiling: float, room: str, insul: str, climate: int) -> dict:
    ceil_factor = 1.0 + max(0.0, ceiling - 8.0) * 0.08
    raw_btu = sqft * CLIMATE_BASE_BTU[climate] * ROOM_MULT[room] * INSUL_MULT[insul] * ceil_factor
    std_btu = round_std_minisplit(raw_btu)
    return {
        "raw_btu": round(raw_btu),
        "recommended_minisplit_btu": std_btu,
        "nominal_tons": round(std_btu / 12000.0, 2),
        "est_cfm": round((std_btu / 12000.0) * 400),
    }


def main():
    p = argparse.ArgumentParser(description="HVACLoadLab Open-Source BTU & Mini-Split Load Estimator")
    p.add_argument("--sqft", type=float, required=True, help="Conditioned floor area in square feet")
    p.add_argument("--ceiling", type=float, default=8.0, help="Ceiling height in feet (default: 8)")
    p.add_argument("--room", choices=list(ROOM_MULT.keys()), default="garage", help="Space type")
    p.add_argument("--insul", choices=list(INSUL_MULT.keys()), default="average", help="Insulation quality")
    p.add_argument("--climate", type=int, choices=list(CLIMATE_BASE_BTU.keys()), default=3, help="IECC Climate Zone (1-7)")
    args = p.parse_args()

    res = estimate_load(args.sqft, args.ceiling, args.room, args.insul, args.climate)
    print(f"Calculated Load:        {res['raw_btu']:,} BTU/hr")
    print(f"Recommended Mini-Split: {res['recommended_minisplit_btu']:,} BTU ({res['nominal_tons']} Ton)")
    print(f"Target Airflow:         {res['est_cfm']:,} CFM (@ 400 CFM/ton)")
    print("Full interactive tools & Quote Auditor: https://hvacloadlab.com/quote-auditor/")


if __name__ == "__main__":
    main()
