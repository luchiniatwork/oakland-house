# 7279 Snake — EV charger load calculation

**Planning estimate** · December 19, 2026 · Oakland, CA

Companion: [Shopping list and installation procedure](ev-charger-installation.md)

A **48 A hardwired charger on a dedicated 60 A circuit** looks feasible from the outdoor main panel. Estimated demand is **131.3 A against a 150 A main**, leaving **18.7 A of calculated margin**. This is not a measured peak, a guarantee of capacity, or a permit-ready calculation. Verify the loads, service equipment and Oakland's accepted calculation method before buying the breaker or wire.

## Evidence and assumptions

| Item | Working basis | What remains to check |
| --- | --- | --- |
| Service | Assume 120/240 V, single-phase, three-wire. The main breaker photo shows 150 A. | Confirm service voltage, conductor capacity, bus rating and equipment limits. The breaker marking alone does not establish all of these. |
| Outdoor main panel | Photo supplied Dec 19: Square D Homeline, Type 3R; 20 numbered positions, 7 occupied, 13 apparently unused. Positions 5 and 7 are labeled “Sub Panel.” | Verify full catalog number, allowed breaker types, two usable adjacent positions on opposite legs, and any per-position limits. Blank covers alone are not proof. |
| Circuit origin | New branch circuit directly from the main, not a subpanel. | Check both subpanel directories for house loads. Do not add their breaker ratings to the appliance loads. If the EV circuit moves to a subpanel, check its feeder separately. |
| Floor area | Use **1,588 ft²** from the [appraisal](../offer/appraisal_report.pdf), not the MLS's 1,725 ft². | Verify area under the electrical code's floor-area definition before filing. |
| Heating and water | Gas furnace and owner-confirmed gas tankless water heater. Count their electrical accessories, not gas heat output. | Read electrical input ratings for blower, controls, pumps and any supplemental heat. |
| Cooling and downstairs grille | MLS and appraisal report no AC. Owner believes the [grille above the downstairs sofa](../photos/p_33.jpg) is a passive duct. Count **0 VA** of separate HVAC; the furnace blower is already included. | If powered, identify the equipment and applicable load. Do not assume a 2 kW heater from the photo. |
| Kitchen and laundry | Electric range, dishwasher and disposal. Dryer is new; the inspection noted an older three-prong receptacle, not the dryer's fuel or rating. | Assume an electric dryer for now. Confirm fuel, model and nameplate. A gas dryer's motor still uses electricity. |
| Other equipment | Owner confirmed no solar or battery. No other major loads included beyond those below. | Check for dedicated appliances, extra kitchen/laundry circuits, pumps, heaters or other omitted loads. |

House references: [MLS](../disclosure-package/1.%20MLS.pdf), [disclosure and inspection notes](../disclosure-analysis.md), [walkthrough checklist](../final-walkthrough-checklist.md). The panel photo was supplied in chat, not copied into this folder.

## Existing house load

VA means volt-amperes. The fixed-appliance numbers below are **allowances, not readings**. Replace each with the applicable nameplate or code value. For a single-phase input given in amps, use input volts × amps. Do not use breaker size as appliance demand.

| Load | Basis | VA |
| --- | --- | ---: |
| Lighting and general receptacles | 1,588 ft² × 3 VA/ft² | 4,764 |
| Kitchen small-appliance circuits | 2 × 1,500 | 3,000 |
| Laundry circuit | 1 × 1,500 | 1,500 |
| Electric range | Assumed, including oven | 12,000 |
| Dryer | Assumed electric; use at least 5,000 or higher nameplate under the example worksheet | 5,000 |
| Dishwasher | Assumed | 1,500 |
| Disposal | Assumed | 800 |
| Gas furnace blower | Assumed | 800 |
| Gas tankless heater electronics | Assumed | 200 |
| Other fixed appliances | Placeholder; replace with an itemized list, avoiding double counting | 1,200 |
| **Connected subtotal** | **Before demand factors** | **30,764** |

### Calculation and alternatives

For screening, use the existing-dwelling optional approach in CEC 220.83(A), with no new heating or AC. Follow the [City of Campbell example worksheet](https://www.campbellca.gov/DocumentCenter/View/20202) by adding the EV allowance at 125% **after** the house demand factor. This is a conservative planning convention, not a claim that Oakland mandates Campbell's form. The 125% branch-circuit sizing requirement is separate; do not multiply the EV allowance twice.

```text
First 8,000 VA at 100%                       8,000.0 VA
Remaining (30,764 − 8,000) × 40%             9,105.6 VA
House demand                               17,105.6 VA ÷ 240 V = 71.27 A
EV charging input: 48 A × 240 V             11,520.0 VA (11.52 kW nominal)
EV planning allowance: 11,520 × 125%        14,400.0 VA ÷ 240 V = 60.00 A
Combined demand                            31,505.6 VA ÷ 240 V = 131.27 A
Calculated margin: 150 − 131.27                                   18.73 A
```

| Charging setting | Nominal power at 240 V | Circuit / EV allowance | Total demand | Margin vs. 150 A |
| ---: | ---: | ---: | ---: | ---: |
| 48 A | 11.52 kW | 60 A | 131.3 A | 18.7 A |
| 40 A | 9.60 kW | 50 A | 121.3 A | 28.7 A |
| 32 A | 7.68 kW | 40 A | 111.3 A | 38.7 A |

Sensitivity check: a separate 2,000 VA load counted at 100% would add 8.33 A, bringing the 48 A option to **139.6 A** with **10.4 A** left. That allowance is **not** in the base case. Recalculate for actual equipment rather than relying on this example.

## Before committing to 48 A

- [ ] Record range and dryer models, fuel and nameplate input; photograph remaining fixed-appliance labels.
- [ ] Reconcile the main and both subpanel schedules with the table, including the actual number of kitchen and laundry circuits. Identify the downstairs grille.
- [ ] Confirm the car's maximum AC rate, charger model, connector, approved settings and installation instructions.
- [ ] Have the service and panel ratings, breaker compatibility and revised load calculation checked against the [Oakland code amendments](https://www.oaklandca.gov/Planning-Building/Building-Construction-Permits-Inspections/Building-Codes/Oakland-Amendments-to-the-California-Model-Building-Codes) and applicable California Electrical Code.
- [ ] If capacity is insufficient, consider an approved restricted installer setting with matching circuit protection or listed dynamic load management before a service upgrade. A driver-adjustable app limit is not a substitute. Recheck outdoor GFCI requirements if changing the circuit size.
