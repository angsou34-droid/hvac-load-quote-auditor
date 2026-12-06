# 2026 HVAC Quote Red-Flag Checklist & Open-Source Load CLI

> Field-verified open-source Python CLI + homeowner/contractor reference maintained by **[HVACLoadLab](https://hvacloadlab.com/)** — free interactive HVAC load calculators, NEC 440 breaker/wire sizers, and our free **[2026 HVAC Quote Red-Flag Auditor](https://hvacloadlab.com/quote-auditor/)**.

## Quickstart: Run the Open-Source BTU & Airflow CLI (Zero Dependencies)

```bash
python hvac_load_calc.py --sqft 600 --ceiling 10 --room garage --insul average --climate 3
```

Example output:
```text
Calculated Load:        20,490 BTU/hr
Recommended Mini-Split: 24,000 BTU (2.0 Ton)
Target Airflow:         800 CFM (@ 400 CFM/ton)
```

## Free Interactive Web Tools (Zero Login, 100% Client-Side)

| Tool | What It Solves | Direct Link |
| :--- | :--- | :--- |
| **HVAC Quote Red-Flag Auditor (2026)** | Paste a contractor bid to scan 12 critical install safeguards, check 2026 fair pricing & generate a follow-up email | [Launch Quote Auditor](https://hvacloadlab.com/quote-auditor/) |
| **Mini-Split BTU & Climate Zone Sizer** | Sizes ductless mini-splits using IECC Climate Zones 1–7, ceiling height & insulation multipliers | [Launch Mini-Split Sizer](https://hvacloadlab.com/calculators/mini-split-size-calculator/) |
| **NEC 440 Wire & Breaker Calculator** | Matches manufacturer MCA/MOP nameplate ratings with copper AWG ampacity & 3% voltage drop | [Launch NEC Wire Tool](https://hvacloadlab.com/calculators/mini-split-breaker-wire-size-calculator/) |
| **Heat Pump vs. Gas Furnace Break-Even** | Calculates exact seasonal COP break-even point using local $/kWh vs. $/Therm rates | [Launch Fuel Cost Tool](https://hvacloadlab.com/calculators/heat-pump-vs-gas-furnace-calculator/) |
| **HVAC $5,000 Rule (Repair vs. Replace)** | Evaluates Age × Repair Cost + R-22/R-410A phaseout penalties | [Launch Repair vs. Replace](https://hvacloadlab.com/calculators/hvac-repair-vs-replace-calculator/) |

---

## The 12-Point HVAC Replacement Quote Red-Flag Checklist (2026)

Before signing an $8,000–$18,000 AC, heat pump, or mini-split installation contract, verify these 12 engineering items **in writing**:

1. **ACCA Manual J Load Calculation** — Never size strictly by "500 sq ft per ton" rules of thumb.
2. **AHRI Matched Certificate Number** — Required to verify rated SEER2/HSPF2 and Federal 25C tax credit eligibility (up to $2,000).
3. **City Mechanical & Electrical Permits** — Protects homeowner insurance validity and resale inspections.
4. **Dry Nitrogen Brazing Purge** — Flows dry nitrogen during brazing to prevent internal black copper oxide scale from clogging TXV metering valves.
5. **Deep Vacuum Below 500 Microns + Decay Test** — Verified on a digital micron gauge to remove moisture that turns POE compressor oil acidic.
6. **New Insulated Copper Line Set (or Certified Rx11 Flush)** — Essential when transitioning from R-22/R-410A to 2026 A2L refrigerants (R-454B / R-32).
7. **Secondary Drain Pan & SS2 Float Safety Switch** — Prevents ceiling collapse from clogged attic/closet condensate drains.
8. **Dedicated HVAC Surge Protector** — Protects $800–$1,500 variable-speed inverter PCB control boards.
9. **Total External Static Pressure (TESP ≤ 0.50 in. wg)** — Prevents premature ECM variable-speed blower motor burnout.
10. **New Outdoor Non-Fused Disconnect Box & Whip (NEC 440.14)** — Code-compliant shutoff within sight of condenser.
11. **Explicit 2026 Refrigerant Disclosure** — Clarify whether equipment is current A2L (R-454B / R-32) or discounted legacy R-410A stock.
12. **Written Labor Warranty ≥ 2 Years (+ 10-Year Parts Registration)** — Covers early installation workmanship defects.

---

## Need Unlocked Excel / Google Sheets Spreadsheets?

- **Homeowners ($9)**: [3-Contractor Bid Comparison Matrix + 35-Point Post-Install Inspection Checklist](https://hvacloadlab.com/templates/#homeowner-checklist)
- **Contractors ($19–$29)**: [Good-Better-Best 3-Tier Proposal Pro & 2026 A2L Flat Rate Price Book](https://hvacloadlab.com/templates/#pro-estimate-sheet)

*Licensed under MIT for educational reference. Engineering estimates only — always verify final sizing and code compliance with a licensed HVAC/electrical professional.*
