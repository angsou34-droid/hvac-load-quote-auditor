# 2026 HVAC Quote Red-Flag Checklist & Open-Source Load CLI

> Field-verified open-source Python CLI + homeowner/contractor reference maintained by **[HVACLoadLab](https://hvacloadlab.com/)** — free interactive HVAC load calculators, NEC 440 & NEC 424.3(B) breaker/wire sizers, and our free **[2026 HVAC Quote Red-Flag Auditor](https://hvacloadlab.com/quote-auditor/)**.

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

---

## Live Free Browser Tools (Zero Login, 100% Client-Side)

- **[HVAC Quote Red-Flag Auditor (12 Field Checks & 2026 Fair Prices)](https://hvacloadlab.com/quote-auditor/)** — Scan contractor bids against 12 critical installation safeguards, check 2026 fair pricing ranges, and generate a technical follow-up email.
- **[Mini-Split & Ductless AC Cost Calculator](https://hvacloadlab.com/costs/mini-split-installation-cost/)** — Estimate single-zone and multi-zone ductless equipment, line-set, electrical whip, and licensed installation costs.
- **[NEC 440 Mini-Split Amps, Wire & Breaker Calculator](https://hvacloadlab.com/calculators/mini-split-breaker-wire-size-calculator/)** — Match manufacturer MCA/MOP nameplate ratings with NEC-compliant copper AWG ampacity, breaker sizing, and 3% voltage drop limits.
- **[240V Garage Heater Size & NEC 424 Breaker Calculator](https://hvacloadlab.com/calculators/garage-heater-size-breaker-calculator/)** — Size garage heating wattage by square footage, insulation, and climate zone with NEC Article 424.3(B) 125% continuous-load wire and breaker calculations.
- **[Electric Tankless Water Heater GPM & Multi-40A Panel Calculator](https://hvacloadlab.com/calculators/tankless-water-heater-size-breaker-calculator/)** — Calculate simultaneous fixture GPM, temperature-rise kW demand, and multi-pole 40A breaker / 200A panel capacity requirements.
- **[DIY Mini-Split Vacuum, Micron & Flare Tool Checklist](https://hvacloadlab.com/guides/diy-mini-split-install-tool-kit/)** — Field checklist covering torque-wrench flare specs, dry nitrogen pressure testing, and sub-500 micron vacuum decay verification.
- **[Mini-Split BTU & Climate Zone Sizer](https://hvacloadlab.com/calculators/mini-split-size-calculator/)** — Size ductless mini-splits using IECC Climate Zones 1–7, ceiling height, and envelope insulation multipliers.
- **[Heat Pump vs. Gas Furnace Break-Even Calculator](https://hvacloadlab.com/calculators/heat-pump-vs-gas-furnace-calculator/)** — Compare seasonal COP break-even cost using local $/kWh vs. $/Therm utility rates.
- **[HVAC $5,000 Rule (Repair vs. Replace) Calculator](https://hvacloadlab.com/calculators/hvac-repair-vs-replace-calculator/)** — Evaluate Equipment Age × Repair Cost alongside R-22 / R-410A refrigerant phaseout economics.

---

## Engineering Standards Referenced

- **ACCA Manual J (8th Edition)** — Room-by-room residential sensible and latent heat gain/loss load methodology (replacing outdated "500 sq ft per ton" rules of thumb).
- **NEC Article 440 (Air-Conditioning and Refrigerating Equipment)** — Hermetic refrigerant motor-compressor branch-circuit selection using nameplate Minimum Circuit Ampacity (MCA), Maximum Overcurrent Protection (MOP), and NEC 440.14 disconnect sightline rules.
- **NEC Article 424.3(B) (Fixed Electric Space-Heating Equipment)** — 125% continuous-load branch-circuit conductor and overcurrent device sizing for 240V electric garage and space heaters.
- **DOE SEER2 / HSPF2 (M1 Testing Standard)** — Regional minimum efficiency ratings and total external static pressure (TESP) testing conditions for residential split systems and heat pumps.
- **AHRI Directory & Federal Section 25C** — AHRI matched-system certification verification for heat pump and central AC efficiency credits.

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
