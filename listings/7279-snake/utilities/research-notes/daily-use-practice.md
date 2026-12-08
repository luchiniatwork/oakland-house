# Living on PG&E E-TOU-C, EV2-A and E-ELEC at 7279 Snake Rd: daily use, appliance loads, and when each plan wins

Researcher notes, December 8, 2026. Household: 2 adults, gas furnace (blower is electric) and new gas tankless water heater, electric range and oven, 240 V dryer outlet (no washer or dryer yet), new dishwasher, no AC, no solar, no battery, 150 A service, 1 or 2 EVs planned, WFH status unknown. House is 1,585 sq ft (public record) to 1,725 sq ft (MLS "measured"), built 1959 (from `listings/7279-snake/disclosure-analysis.md` in this repo).

**Rate assumptions used for every dollar figure below (labeled ASSUMPTION; another researcher is verifying them):**
- E-TOU-C: winter 39.8¢ peak / 36.8¢ off-peak; summer 52.2¢ / 39.9¢; baseline credit 8.14¢/kWh on usage up to the baseline allowance.
- EV2-A: off-peak 22.6¢ all year; peak 41.1¢ winter / 53.8¢ summer; part-peak 39.4¢ winter / 42.8¢ summer.
- E-ELEC: off-peak 28.5¢ winter / 33.4¢ summer; part-peak 29.9¢ winter / 39.0¢ summer; peak 32.1¢ winter / 55.2¢ summer (part-peak and peak values come from the June 2026 tariff figures in WattPayoff and PG&E's March 2026 chart, cited in section 1).
- Base Services Charge about $24/month on every plan. It is the same on all three plans, so it is left out of the plan comparisons.
- Summer is June 1 to September 30 (122 days). Winter is October 1 to May 31 (243 days).

---

## 1. Verification of the plan windows and prices

### Takeaway
PG&E's own March 2026 price sheet confirms the windows given in the brief. E-TOU-C has a 4–9 pm peak every day and no part-peak. EV2-A and E-ELEC share the same windows: off-peak midnight–3 pm, part-peak 3–4 pm and 9 pm–midnight, peak 4–9 pm, every day including weekends. The task's rate assumptions match PG&E's rounded March 2026 chart and the June 2026 tariff figures to within about 1¢. Oakland is in Ava Community Energy's service area, so the actual bill is PG&E delivery plus Ava generation, and the per-kWh prices can differ slightly from PG&E's bundled prices.

### Cited Findings
- PG&E "Residential rate plan pricing" sheet, "effective March 1, 2026" (rounded ¢/kWh) — [PG&E pricing PDF](https://PGE.com/assets/pge/docs/account/rate-plans/residential-electric-rate-plan-pricing.pdf):
  - E-TOU-C, "Peak Pricing 4–9 p.m. Every Day". Summer (June 1–Sept 30): 40¢ off-peak / 52¢ peak above baseline; 32¢ / 44¢ below baseline. Winter (Oct 1–May 31): 37¢ / 40¢ above baseline; 29¢ / 32¢ below baseline. The gap between the two price rows is about 8¢, which is the baseline credit.
  - E-ELEC: summer 33¢ (12 am–3 pm), 55¢ (4–9 pm), 39¢ (3–4 pm and 9 pm–12 am). Winter 28¢ / 32¢ / 30¢. Footnote: "The Electric Home Rate Plan includes a Base Services Charge and lowered kilowatt-hour (kWh) prices as of March 2026."
  - EV2-A: summer 23¢ off-peak (12 am–3 pm), 54¢ peak (4–9 pm), 43¢ part-peak. Winter 23¢ / 41¢ / 39¢.
  - E-TOU-D, "Peak Pricing 5–8 p.m. Weekdays": summer 34¢ / 48¢; winter 35¢ / 39¢. The chart shows no baseline split for E-TOU-D.
  - E-1 (tiered): 33¢ up to 100% of baseline, 41¢ above.
- Exact June 1, 2026 tariff values (Advice 7921-E), per WattPayoff: E-ELEC summer peak 55.214¢, part-peak 39.026¢, off-peak 33.358¢; winter peak 32.063¢, part-peak 29.854¢, off-peak 28.468¢. EV2-A summer peak 53.809¢, part-peak 42.760¢, off-peak 22.558¢; winter peak 41.099¢, part-peak 39.428¢, off-peak 22.558¢. Both plans: peak 4–9 pm, part-peak 3–4 pm and 9 pm–midnight, off-peak midnight–3 pm, "every day including weekends and holidays." Base Services Charge $0.79343/day (about $24/month) for most customers, $0.39688/day (middle-income tier) and $0.19713/day (lowest tier), identical on both plans. Neither plan has a baseline credit — [WattPayoff, E-ELEC vs EV2-A](https://wattpayoff.com/resources/e-elec-vs-ev2-a/)
- Eligibility, per WattPayoff (to verify in the tariff):
  - E-ELEC: a registered plug-in vehicle, energy storage, or an electric heat pump as the primary means of water heating or of space heating and cooling. No usage cap. Required for Solar Billing Plan (Net Billing Tariff) homes.
  - EV2-A: a registered plug-in vehicle, battery storage (pilot capped at 30,000 storage-only customers), or an electric heat pump. Usage over 800% of the annual baseline for 12 consecutive months moves the customer to E-TOU-D and bars an EV rate for 12 months.
  - Source: [WattPayoff](https://wattpayoff.com/resources/e-elec-vs-ev2-a/)
- PG&E's TOU page: E-TOU-C peak is "4–9 p.m., every day". The plan is best for customers "who can keep usage close to their Baseline Allowance" and conserve from 4–9 pm. E-TOU-D's peak is 5–8 pm on weekdays only, with weekends off-peak — [PG&E time-of-use rate plans](https://www.pge.com/en/account/rate-plans/find-your-best-rate-plan/time-of-use-rate-plans.html)
- Ava Community Energy, the community choice aggregator that serves Oakland, describes E-TOU-C as the default rate in its service area. It names EV2-A and E-ELEC as the recommended TOU schedules for EV owners. Its page lists summer rates of E-TOU-C 38.41¢ off-peak / 48.71¢ peak and EV2-A 34.021¢ / 42.606¢. These numbers do not match PG&E's 2026 bundled EV2-A prices (22.6¢ off-peak), so they may be out of date or computed differently. The page is undated — [Ava Community Energy](https://avaenergy.org/?p=8649)
- The March 2026 rate reform moved part of the per-kWh cost into a flat monthly charge of about $24 and lowered per-kWh prices by roughly 10%. The CARE fixed charge is about $6/month — [RMI, Sept 28, 2026](https://rmi.org/resources/how-heat-pumps-reduce-energy-bills-and-air-pollution-in-the-san-francisco-bay-area/)

### Inferences
- **The value of shifting a kWh out of 4–9 pm differs by plan.** This is the single most important number for daily habits:

  | Move 1 kWh from 4–9 pm to... | E-TOU-C | EV2-A | E-ELEC |
  |---|---|---|---|
  | off-peak, winter | 3.0¢ | 18.5¢ | 3.6¢ |
  | off-peak, summer | 12.3¢ | 31.2¢ | 21.8¢ |
  | 9 pm–midnight, winter | 3.0¢ (counts as off-peak) | 1.7¢ | 2.2¢ |
  | 9 pm–midnight, summer | 12.3¢ (counts as off-peak) | 11.0¢ | 16.2¢ |
  | Year-weighted, to off-peak | 6.1¢ | 22.7¢ | 9.7¢ |

- **On E-TOU-C and E-ELEC in winter (8 of 12 months), clock-watching is worth only about 3–4¢/kWh.** On EV2-A it is worth 18.5¢/kWh in winter, but only if the load moves past midnight. On EV2-A, 9 pm–midnight costs almost as much as peak in winter (39.4¢ vs 41.1¢).
- **"Run it after 9 pm" is a good habit on E-TOU-C, but nearly useless on EV2-A in winter.** On EV2-A, the useful habits are "after midnight" or "before 3 pm."
- The household closes escrow about December 21, 2026, so the first roughly 5 months will be on winter prices.
- Until an EV is registered (or a heat pump or battery is installed), the household can choose only from E-TOU-C (the default), E-TOU-D and E-1. EV2-A and E-ELEC are not available to them yet. This is based on the eligibility rules quoted above.

### Gaps
- Oakland's baseline territory and its daily baseline allowance (kWh/day, summer and winter) were not verified. This matters because the E-TOU-C baseline credit can be worth about $20–25/month (see section 6).
- Ava's 2026 generation rates and the PCIA were not verified. Their effect on plan ranking is probably small, but it is unconfirmed.
- PG&E's rules on how often a customer may switch plans, and what proof of EV registration it requires, were not checked.

---

## 2. Typical kWh per use or per day for each appliance

### Takeaway
The big, flexible loads are EV charging (about 0.25–0.28 kWh per mile, so about 10–11 kWh per 40 miles), a vented electric dryer (about 2–4 kWh per load) and a future heat pump (about 10–25 kWh per winter day for this house, a rough estimate). The everyday loads are small: a dishwasher cycle is about 0.5–1 kWh, dinner on the electric range and oven is about 1–2 kWh, a modern refrigerator is about 1.2–1.7 kWh/day, and a new gas furnace's ECM blower is about 0.5–1.5 kWh on a winter day. Per-day numbers for WFH electronics, the washer motor and a heat pump water heater could not be sourced directly; the estimates below are derived and labeled as such.

### Cited Findings
- **Electric range and oven:**
  - Electric range or stove: "1 kWh–2.3 kWh per hour" of use — [eLocal appliance energy use](https://elocal.com/resources/home-improvement/appliances/how-to/appliance-energy-use/)
  - Utility appliance chart: oven baking or roasting about 3.2 kWh per hour; broiling 3.6 kWh per hour; self-clean cycle about 10 kWh; large range burner 2.4 kWh per hour — [CWLP appliance chart](https://cwlp.com/ConservationHome/ConservationInformation/ApplianceChart.aspx)
  - Electric oven and range: about 290 kWh/year (2026 estimate) — [Reviewed.com](https://reviewed.com/refrigerators/features/heres-how-much-costs-run-major-appliances)
- **Dishwasher:**
  - 0.5–2.17 kWh per load — [eLocal](https://elocal.com/resources/home-improvement/appliances/how-to/appliance-energy-use/)
  - About 112–117 kWh/year (the article gives both numbers) — [Reviewed.com](https://reviewed.com/refrigerators/features/heres-how-much-costs-run-major-appliances)
- **Dryer:**
  - Electric dryer: 1.9–4 kWh per load — [eLocal](https://elocal.com/resources/home-improvement/appliances/how-to/appliance-energy-use/)
  - Dryer: 680 kWh/year — [Reviewed.com](https://reviewed.com/refrigerators/features/heres-how-much-costs-run-major-appliances)
  - Heat pump dryers use "around a third of the energy" of a vented dryer, but take longer: 233 minutes on average for a full load vs 177 minutes for vented, in Choice testing — [Choice (Australia)](https://choice.com.au/home-and-living/laundry-and-cleaning/dryers/articles/what-is-a-heat-pump-dryer)
  - ENERGY STAR's certified-dryer listings show heat pump models at about 208–266 kWh/year estimated annual use. ENERGY STAR's own framing (about 30% less energy) is a smaller gap than Choice's, so the sources conflict on how big the saving is — [ENERGY STAR certified dryers](https://www.energystar.gov/productfinder/product/certified-clothes-dryers/results)
- **Refrigerator:**
  - 2002-or-newer refrigerator about 82 kWh/month (about 2.7 kWh/day); pre-2002 frost-free about 168 kWh/month — [CWLP](https://cwlp.com/ConservationHome/ConservationInformation/ApplianceChart.aspx)
  - Refrigerator 617 kWh/year (about 1.7 kWh/day) — [Reviewed.com](https://reviewed.com/refrigerators/features/heres-how-much-costs-run-major-appliances)
- **Gas-furnace blower:**
  - The average PSC blower draws about 515 W in continuous-fan mode and 552 W in cooling mode — [ACHR News](https://achrnews.com/articles/comparing-motor-technologies)
  - ECM fans use about 400 W in cooling mode and about 80 W in continuous-fan mode — [PNNL Building America Solution Center](https://basc.pnnl.gov/resource-guides/ecm-air-handler-fans)
  - Planning factors: about 9 kWh per MMBtu of gas for a condensing furnace with a PSC motor vs about 5 kWh per MMBtu with a BPM (ECM-type) motor. 5 kWh/MMBtu is 0.5 kWh per therm burned — [NYSERDA furnace electricity use](https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Programs/MPP-Existing-Buildings/library/Furnace-Electricity-Use.pdf)
  - Listed furnaces range from 76 to 1,953 kWh/year of electricity — [LBNL, Furnace Blower Electricity](https://eta-publications.lbl.gov/publications/furnace-blower-electricity-national-and-regional-savings-potential)
  - One analysis used 2,000 run-hours a year for hot climates and about 1,500 hours nationally. Its most efficient blower (131 W) came to about 262 kWh/year and its worst (893 W) to about 1,786 kWh/year. This comes from a search summary of the [Energy Vanguard](https://www.energyvanguard.com/blog/when-high-efficiency-furnace-not) / [Green Building Advisor](https://www.greenbuildingadvisor.com/articles/dept/building-science/hidden-flaw-some-high-efficiency-furnaces) articles; I did not open either page.
- **Level 2 EV charging:**
  - 240 V × 30 A = 7.2 kW; 32 A ≈ 7.7 kW. A 32 A charger adds about 18–25 miles of range per hour per EnergySage's table — [EnergySage](https://www.energysage.com/ev-charging/best-ev-charger-amperage)
  - ChargePoint: "around 25 miles of Range Per Hour" at about 32 A — [ChargePoint](https://www.chargepoint.com/resources/how-choose-home-ev-charger)
  - Battery Tender: about 28.5 miles per hour — [Battery Tender](https://www.batterytender.com/blogs/ev/level-2-ev-charger-amperage-tiers-how-to-match-charger-speed-to-your-driving-needs-2026)
  - Ava's EV cost example ($8.38 per 100 miles at 34.021¢/kWh; $1,257/year for 15,000 miles) implies about 24.6 kWh per 100 miles (0.246 kWh/mile) — [Ava Community Energy](https://avaenergy.org/?p=8649)
- **Heat pump water heater:**
  - RMI's Bay Area model assumed a heat pump water heater of 3.45 UEF vs a gas water heater of 0.7 UEF — [RMI](https://rmi.org/resources/how-heat-pumps-reduce-energy-bills-and-air-pollution-in-the-san-francisco-bay-area/)
  - PG&E says heat pump water heaters use about 70% less energy than standard water heaters (search summary attributed to [PG&E's San Jose HPWH pilot article](https://www.pge.com/en/newsroom/currents/energy-savings/san-jose-pilot-helps-customers-make-the-switch-to-electric-water.html); I did not open the page).
- **Heat pump space heating:**
  - Climate zone 3 (Berkeley and Oakland) has about 2,900 heating degree days — [ACEEE 2026 paper on EBCE meter-based targeting](https://www.aceee.org/wp-content/uploads/2026/10/meter-based-targeting-for-beneficial-electrification-at-scale.pdf)
  - TECH Clean California metered data: for the average non-solar participant who installed heat pump HVAC, total electricity use rose about 14%; winter morning use rose because of space heating. This is a statewide figure, not broken out by climate zone — [TECH Data Webinar, Oct 2023](https://techcleanca.com/documents/2707/TECH_Data_Webinar_October_2023.pdf)
  - RMI modeled ducted heat pumps at 8 HSPF2 / 17 SEER2 and ductless at 8.5 HSPF2 / 18 SEER2 — [RMI](https://rmi.org/resources/how-heat-pumps-reduce-energy-bills-and-air-pollution-in-the-san-francisco-bay-area/)

### Inferences
Planning values. These are derived, so check them against the home's real interval data after move-in.

| Load | Planning value | Basis |
|---|---|---|
| Dinner on electric range + oven | 1–2 kWh per dinner (1.5 used in the model). A 45-minute bake (about 2.4 kWh at 3.2 kWh/h) plus 20 minutes on one burner (about 0.8 kWh) is about 3 kWh for a heavy oven night; a stovetop-only dinner is 0.5–1 kWh. | eLocal, CWLP, Reviewed (290 kWh/year ≈ 0.8 kWh/day average) |
| Dishwasher cycle | 0.5–1.0 kWh (1.0 used) | eLocal; Reviewed 112–117 kWh/year ≈ 0.5 kWh/cycle at about 215 cycles/year |
| Washer cycle (machine only; the hot water here is gas) | about 0.1–0.3 kWh (0.2 used) | **Not sourced**; engineering estimate |
| Vented electric dryer load | 2.5–4 kWh (3.0 used) | eLocal 1.9–4 |
| Heat pump dryer load | about 1–1.5 kWh (1.2 used). A full load runs about 4 hours. | Choice (one-third of vented); ENERGY STAR listings |
| Refrigerator | 1.2–1.7 kWh/day for a modern unit (1.5 used); 2.7 kWh/day for an older one | Reviewed; CWLP |
| Gas-furnace blower, winter day | A new 2026 furnace almost certainly has an ECM/BPM blower. At about 0.5 kWh per therm, a 1–3 therm/day winter day is about 0.5–1.5 kWh/day (1.1 used). With continuous fan at about 80 W, add about 1.9 kWh/day. | NYSERDA; PNNL |
| WFH: laptop + monitor + lights + lunch | about 1.5–2.5 kWh per WFH workday (2.0 used, including extra furnace-blower runtime) | **Not sourced**; estimate from about 100–150 W of electronics and lighting over 8 hours, plus a lunch on the range |
| EV | 0.25–0.30 kWh/mile at the wall, including about 10% charging loss (0.28 used). 40 miles ≈ 10–12 kWh ≈ 1.3–2.2 hours at 7.2–7.7 kW. Two EVs × 40 miles/day ≈ 22 kWh ≈ 3 hours, which fits easily in EV2-A's 15-hour off-peak window. | EnergySage, ChargePoint, Ava |
| Heat pump water heater (2 people) | About 2–3 kWh/day. Derivation: about 45 gal/day × 65°F rise ≈ 7 kWh of heat per day ÷ UEF 3.45 ≈ 2.1 kWh/day; more in winter with colder inlet water. | Derived from RMI's UEF; hot-water volume is an assumption |
| Heat pump, winter day (this house) | About 8–15 kWh on a typical Oakland winter day; about 20–25 kWh in a cold snap; about 1,800–3,400 kWh/year. Derivation: assumed heat loss of about 450 Btu/h·°F for a 1,600–1,700 sq ft 1959 house; daily average about 11°F below a 60°F balance point; COP about 3. | **Derived, not sourced**; assumptions flagged |

### Gaps
- No metered Bay Area figure was found for heat pump kWh per winter day. The CPUC/TECH End Use Metering study has not published results. The house's 2024–2026 gas history would let the report writer derive real heat demand. It may be in the disclosures; this was not checked.
- No sourced per-workday WFH electricity figure was found.
- No sourced washer (machine-only) kWh per cycle was found.
- The make of the new furnace and its blower wattage (nameplate or Eae value) are unknown.

---

## 3. What share of household use falls in 4–9 pm, and how much can realistically move

### Takeaway
In PG&E's own TOU pilot data, about 31% of an average weekday's household electricity fell in 4–9 pm across PG&E's territory, and about 26% in PG&E's cool coastal climate region. When customers were moved to a 4–9 pm TOU rate with no automation, they cut peak use by only about 5% in summer and about 3.6% in winter. In the cool region the cut was about 1.6%, and it was not statistically significant. For this household, the realistic lever is not changing habits but scheduling three big loads: EV charging, laundry and the dishwasher. Together these can be roughly 20–70% of total kWh, and they can move almost entirely out of the peak.

### Cited Findings
- CPUC Statewide Opt-in TOU Pilot, final evaluation (Nexant):
  - PG&E Rate 1 (4–9 pm peak) weekday peak-period load reductions: 5.8% summer 2016, 3.6% winter 2016/17, 5.3% summer 2017. That is about 0.06 kW in summer and 0.03 kW in winter, averaged across the 5-hour peak (about 0.3 kWh/day).
  - The average winter peak reduction across all eight pilot rates was 2.7%.
  - PG&E Rate 1 daily usage fell 2.0% (a "conservation effect").
  - Source: [CPUC/Nexant final report](https://www.cpuc.ca.gov/-/media/cpuc-website/files/legacyfiles/s/6442457172-statewide-opt-in-tou-evaluation-final-report.pdf)
- Same report, Table 3.3-1 (PG&E Rate 1, average summer 2017 weekday), reference loads (what customers would have used without the TOU rate):
  - Whole territory: 1.09 kW average during 4–9 pm vs 0.72 kW 24-hour average.
  - Cool climate region: 0.48 kW peak vs 0.38 kW daily average.
  - Cool climate region impact: 1.6% peak reduction (0.01 kW); off-peak use rose 3.1%; daily use rose 1.9%. The report shades these cells as not statistically significant.
  - Hourly reference loads for the territory: 1.05, 1.12, 1.14, 1.09, 1.04 kW for the five peak hours, against a daily total of 17.33 kWh.
  - Source: [CPUC/Nexant final report](https://www.cpuc.ca.gov/-/media/cpuc-website/files/legacyfiles/s/6442457172-statewide-opt-in-tou-evaluation-final-report.pdf)
- Automation helps. Smart-thermostat owners on SCE cut winter peak use by about 4.9% vs 1.8% for the general population. When the thermostat vendor used TOU-optimized programming, summer reductions rose from 3.1% to 8.1% — [CPUC/Nexant final report](https://www.cpuc.ca.gov/-/media/cpuc-website/files/legacyfiles/s/6442457172-statewide-opt-in-tou-evaluation-final-report.pdf)
- TECH Clean California metering: heat pump HVAC installs cut summer peak-hour use about 7.8% (cooling efficiency) but raised winter morning use — [TECH Data Webinar](https://techcleanca.com/documents/2707/TECH_Data_Webinar_October_2023.pdf)

### Inferences
- **Peak share, computed from the Nexant reference loads:**
  - PG&E territory: 1.09 kW × 5 h = 5.45 kWh of 17.3 kWh/day ≈ **31%**. The hourly table gives the same result: 5.44 / 17.33 = 31.4%.
  - Cool coastal region: 0.48 × 5 = 2.4 kWh of 0.38 × 24 = 9.1 kWh/day ≈ **26%**.
  - Over 4–9 pm the average load is about 1.5× the daily average. The 5 peak hours are 21% of the day, so a perfectly flat load would put 21% in the peak.
- **This household's illustrative model** (section 6):
  - With no EV and with the dishwasher and laundry already scheduled, about 33% of kWh fall in 4–9 pm.
  - If the dishwasher and laundry instead run in the evening, the share rises to about 56%.
  - Adding an EV charged overnight lowers the 4–9 pm share to 14–20%.
  - Charging 2 EVs at 6–10 pm would raise it to 67%. This is the worst case, and the main thing to avoid.
- **What realistically cannot move:**
  - The fridge (about 0.3 kWh in the peak window per day).
  - Always-on load (about 0.5 kWh).
  - Evening lighting and TV (about 1.5 kWh in winter).
  - Most dinner cooking (1–2 kWh).
  - The furnace blower when heat is needed (about 0.5 kWh).
  - That is about 3.5–4.5 kWh/day "stuck" in the peak.
- **What moves easily with appliance timers:**
  - Dishwasher, about 0.7 kWh/day.
  - Laundry, about 1.8 kWh/day with a vented dryer at 4 loads/week.
  - EV charging, 6–22 kWh/day. All of it moves.
  - A future heat pump water heater, about 2 kWh/day. Almost all of it can move.
  - A future heat pump, about 10 kWh/winter day. Pre-heating can move part of it; the 4–9 pm share is hard to push below about 25–35%.
- The pilot's small reductions (0.3 kWh/day) reflect customers who changed habits without automation. Timer-driven shifting of big loads is a different mechanism and gives much larger shifts. The household should not use the pilot's 5% as its own ceiling.

### Gaps
- I did not extract hourly load shapes from LBNL/NREL ResStock End-Use Load Profiles for climate zone 3, or any PG&E data published after 2017. The Nexant data are from 2016–2017, before EVs and heat pumps were common.
- E3 California electrification load-shape studies were not reviewed in this pass.

---

## 4. What moving each load out of 4–9 pm saves, in dollars

### Takeaway
On EV2-A, moving loads out of 4–9 pm pays: about 19–31¢ per kWh, which is about $2–3.50 per 40-mile EV charge and $0.60–1.00 per vented laundry load. On E-TOU-C, and on E-ELEC in winter, it pays very little: about 3–4¢/kWh, or pennies per dishwasher run. Dinner on the electric range costs at most about 28–47¢ more on EV2-A when cooked at 6 pm, and only about 5¢ more on E-TOU-C in winter. Cook dinner normally and focus on the EV, the laundry and the dishwasher.

### Cited Findings
- Per-kWh price gaps come from the task's rate assumptions, which match the [PG&E March 2026 price sheet](https://PGE.com/assets/pge/docs/account/rate-plans/residential-electric-rate-plan-pricing.pdf) and the [WattPayoff June 2026 tariff table](https://wattpayoff.com/resources/e-elec-vs-ev2-a/). Appliance kWh come from section 2.

### Inferences
Savings per use from moving a load from 4–9 pm to off-peak (winter / summer). Computed as kWh × price gap.

| Load (kWh) | E-TOU-C | EV2-A | E-ELEC |
|---|---|---|---|
| Dinner on range/oven (1.5) | 4.5¢ / 18.5¢ | 27.8¢ / 46.8¢ | 5.4¢ / 32.7¢ |
| Dishwasher cycle (1.0) | 3.0¢ / 12.3¢ | 18.5¢ / 31.2¢ | 3.6¢ / 21.8¢ |
| Washer + vented dryer load (3.2) | 9.6¢ / 39.4¢ | 59.2¢ / 99.8¢ | 11.5¢ / 69.8¢ |
| Washer + heat pump dryer load (1.4) | 4.2¢ / 17.2¢ | 25.9¢ / 43.7¢ | 5.0¢ / 30.5¢ |
| EV, 40 miles (11.2) | 34¢ / $1.38 | $2.07 / $3.49 | 40¢ / $2.44 |
| Furnace blower, peak share (0.6) | 1.8¢ / n/a | 11.1¢ / n/a | 2.2¢ / n/a |

- **Annualized** (year-weighted gap: E-TOU-C 6.1¢, EV2-A 22.7¢, E-ELEC 9.7¢ per kWh):
  - Dishwasher, 250 cycles: about $15 on E-TOU-C, $57 on EV2-A, $24 on E-ELEC.
  - Vented laundry, 200 loads: about $39 on E-TOU-C, $145 on EV2-A, $62 on E-ELEC.
  - One EV at 8,000 miles (about 2,240 kWh): about $137 on E-TOU-C, $508 on EV2-A, $217 on E-ELEC, if charged in the peak instead of off-peak.
  - Two EVs at 20,000 miles total: about $1,270/year on EV2-A.
- **EV charging cost per mile**, at 0.28 kWh/mile:
  - EV2-A off-peak: 6.3¢/mile.
  - E-ELEC off-peak: 8.0¢ (winter) to 9.4¢ (summer) per mile.
  - E-TOU-C off-peak: 10.3–11.2¢/mile.
  - EV2-A peak: 11.5–15.1¢/mile.
  - Ava's own example gives $8.38–$10.50 per 100 miles on EV2-A and $12.85 per 100 miles for gasoline, on its older or different price basis — [Ava](https://avaenergy.org/?p=8649)
- **Model check:** the illustrative model in section 6 shows that moving the dishwasher and laundry out of the evening (no EV) is worth about $57/year on E-TOU-C, $210/year on EV2-A and $90/year on E-ELEC.
- **Electric range during peak:** cooking every dinner at 4–9 pm on EV2-A costs about $125/year more than the same cooking off-peak, which is impossible anyway. Realistic batch-cooking on weekends before 3 pm might capture a third of that, about $40/year. On E-TOU-C the most it could save is about $33/year. This is not worth disrupting dinner for.

### Gaps
- Dollar figures exclude taxes, Ava-vs-PG&E generation differences and the PCIA. These change absolute bills but barely change the price gaps.

---

## 5. Working from home: how much does EV2-A's cheap daytime help vs E-TOU-C?

### Takeaway
On EV2-A, every kWh used from midnight to 3 pm costs 22.6¢. The same kWh costs 36.8–39.9¢ on E-TOU-C and 28.5–33.4¢ on E-ELEC. So a WFH adult's daytime use saves about 15¢/kWh on EV2-A vs E-TOU-C (year-weighted), and about 7.5¢ vs E-ELEC. On a WFH load of about 2 kWh per workday that is only about $75/year per WFH adult vs E-TOU-C. The bigger benefit is that someone is home to run laundry, the dishwasher and EV top-ups in the cheap midday window. With a future heat pump, it also lets heating run at 22.6¢ instead of 39–41¢ in the evening.

### Cited Findings
- EV2-A off-peak (midnight–3 pm) is 22.558¢ all year. E-ELEC off-peak is 28.468¢ in winter and 33.358¢ in summer — [WattPayoff](https://wattpayoff.com/resources/e-elec-vs-ev2-a/)
- E-TOU-C off-peak, above baseline, is 37¢ in winter and 40¢ in summer; below baseline it is 29¢ / 32¢ — [PG&E March 2026 sheet](https://PGE.com/assets/pge/docs/account/rate-plans/residential-electric-rate-plan-pricing.pdf)

### Inferences
- **Year-weighted daytime gap:**
  - EV2-A vs E-TOU-C, above baseline: 15.2¢/kWh. Daytime kWh that fall inside the E-TOU-C baseline allowance get the 8.14¢ credit, so the gap shrinks to about 7¢ for that slice.
  - EV2-A vs E-ELEC: 7.5¢/kWh.
- **Model results** (section 6): adding one WFH adult with no EV raises the annual energy cost by about:
  - $186 on E-TOU-C
  - $126 on EV2-A
  - $151 on E-ELEC
  The extra load is about 490 kWh/year. EV2-A therefore makes WFH about $60/year cheaper per WFH adult than E-TOU-C.
- **The WFH advantage on EV2-A compounds with shiftable loads.** A WFH adult can:
  - start laundry at 10 am and have even a 4-hour heat pump dryer cycle finished before 3 pm
  - run the dishwasher after lunch
  - plug in an EV at midday for a top-up
- **With a heat pump, EV2-A's cheap daytime matters more.** At about $2.77/therm, heat at 22.6¢ beats a 90% gas furnace whenever the heat pump's COP is above about 2.15. At 41.1¢ (EV2-A winter peak), the COP must be above about 3.9 (see section 9). A WFH household on EV2-A can pre-heat the house before 3 pm and coast through the evening.
- **Commuting household:** daytime use is mostly the fridge and standby, so EV2-A's daytime advantage is worth little. EV2-A's value then comes almost entirely from overnight EV charging and timer-shifted appliances.

### Gaps
- No measured data were found on WFH households' load shapes in PG&E territory after 2020.

---

## 6. When does each plan win? An illustrative annual model for this household

### Takeaway
- **Before an EV, heat pump or battery is installed:** only E-TOU-C, E-TOU-D and E-1 are available. E-TOU-C, with its baseline credit, is probably the cheapest of the three for this household.
- **With one or two EVs charged overnight:** EV2-A beats E-TOU-C by roughly $430–1,150/year. It beats E-ELEC by roughly $230–460/year.
- **E-ELEC wins only in narrower cases:**
  - most of the household's controllable load runs in the evening (EVs charged from 6–10 pm cannot be moved)
  - or a heat pump does much of its heating between 3 pm and midnight while there is little off-peak load
  - The break-even is about 39–40% of winter kWh falling between 3 pm and midnight.
- **With no heat pump and an EV charged overnight,** there is essentially no energy-cost reason to choose E-ELEC over EV2-A. The exception is a future Solar Billing Plan (NBT) solar system, which requires E-ELEC.

### Cited Findings
- WattPayoff worked examples, June 2026 rates, energy charges only — [WattPayoff](https://wattpayoff.com/resources/e-elec-vs-ev2-a/):
  - Winter, 1,000 kWh with 700 kWh off-peak: EV2-A about $278.70 vs E-ELEC about $292.15. EV2-A is about $13 cheaper.
  - Winter, evening-heavy use (400 off-peak / 250 part-peak / 350 peak): EV2-A $332.65 vs E-ELEC $300.73. E-ELEC is about $32 cheaper.
  - Same usage in summer: EV2-A $385.46 vs E-ELEC $424.25. EV2-A is about $39 cheaper.
  - WattPayoff's rule of thumb: E-ELEC comes out lower in winter "once roughly four in ten kWh or more fall between 3 pm and midnight."
- Rate guides say that households using a lot of electricity between 3 pm and midnight in winter tend to pay less on E-ELEC than on EV2-A. Their advice: charge after midnight, choose EV2-A; heat pump, EV or battery with heavy winter use, choose E-ELEC. This comes from a search summary of [RateReliefCA](https://ratereliefca.com/blog/pge-time-of-use-rates-2026) and [NRG Clean Power](https://nrgcleanpower.com/learning-center/pge-rate-plans/); I did not open either page.
- One rate summary estimated a 400 kWh summer month at about $152 on EV2-A vs $180 on E-ELEC. Its E-ELEC vs E-TOU-D comparison was $13–39 more in summer, $23–70 less in winter, and about $252/year in E-ELEC's favor at 750 kWh/month. This comes from a search summary; I could not confirm the exact page.
- PG&E describes E-TOU-C as best for customers "who can keep usage close to their Baseline Allowance" and conserve from 4–9 pm — [PG&E TOU page](https://www.pge.com/en/account/rate-plans/find-your-best-rate-plan/time-of-use-rate-plans.html)
- E-1 is 33¢ up to baseline and 41¢ above it. E-TOU-D is 35/39¢ in winter and 34/48¢ in summer, with the peak at 5–8 pm on weekdays only — [PG&E March 2026 sheet](https://PGE.com/assets/pge/docs/account/rate-plans/residential-electric-rate-plan-pricing.pdf)

### Inferences
**Model rules:**
- Annual energy charges only.
- The Base Services Charge (about $288/year on every plan) is excluded, as are taxes and Ava differences.
- E-TOU-C is shown two ways: with no baseline credit (B=0), and with an assumed 9 kWh/day baseline allowance (B=9), because Oakland's allowance was not verified.

**Base load assumptions:**
- Fridge 1.5 kWh/day; always-on load 2.4 kWh/day.
- Lighting 1.5 kWh/day in winter, 0.8 in summer, mostly in the evening.
- ECM furnace blower 1.1 kWh/winter day.
- Dinner 1.5 kWh at 5–7 pm; breakfast 0.4 kWh; evening TV and electronics 0.8 kWh.
- Dishwasher 0.7 cycles/day × 1 kWh; laundry 4 loads/week × 3.2 kWh (vented dryer).

**Scenario assumptions:**
- "Shifted" means the dishwasher runs at midnight, laundry runs at 9 am–noon and the EV charges midnight–6 am.
- Each WFH adult adds 2.0 kWh per workday.
- EV: 0.28 kWh/mile.
- Heat pump: 10 or 14 kWh per winter-season day, split 35% at 6–9 am, 10–20% midday, 35% at 4–9 pm and 15% at 9 pm–midnight.
- Heat pump water heater: 2.1 kWh/day, scheduled mostly midday.

All of these are ASSUMPTIONS. The script is at `/tmp/nix-shell.OOzrFR/claude-1177766666/-home-tiago-theoai-ai-repos-personal-oakland-house/b3610dfb-e631-4f71-a52e-c097c893cc61/scratchpad/model/bills.py`. That is a scratchpad path and may be cleared.

| Scenario | kWh/yr | % in 4–9 pm | E-TOU-C (B=0) | E-TOU-C (B=9) | EV2-A | E-ELEC |
|---|---|---|---|---|---|---|
| A. No EV, both commute, loads shifted | 4,061 | 33% | $1,608 | $1,341 | $1,312* | $1,349* |
| A2. Same, dishwasher and laundry in the evening | 4,061 | 56% | $1,665 | $1,397 | $1,522* | $1,439* |
| B. No EV, 1 WFH | 4,548 | 31% | $1,794 | $1,527 | $1,438* | $1,500* |
| B2. No EV, 2 WFH | 5,034 | 28% | $1,980 | $1,712 | $1,564* | $1,650* |
| C. 1 EV (8k mi), 1 WFH | 6,788 | 21% | $2,642 | $2,374 | **$1,944** | $2,175 |
| D. 2 EVs (20k mi), both commute | 9,661 | 14% | $3,727 | $3,460 | **$2,578** | $3,037 |
| D2. 2 EVs charged 6–10 pm (not shifted) | 9,661 | 67% | $4,040 | $3,773 | $3,994 | **$3,572** |
| E. 1 EV + heat pump (10 kWh/winter day), 1 WFH | 8,881 | 24% | $3,434 | $3,167 | **$2,609** | $2,802 |
| F. Heat pump only (10 kWh/winter day), 1 WFH | 6,641 | 32% | $2,586 | $2,319 | **$2,103** | $2,127 (≈ tie) |
| G. Heat pump 14 + heat pump water heater, no EV, 2 WFH | 8,967 | 28% | $3,467 | $3,200 | **$2,732** | $2,829 |
| H. Full electrification: 2 EVs + heat pump + heat pump water heater + heat pump dryer, 1 WFH | 12,632 | 17% | $4,853 | $4,586 | **$3,457** | $3,933 |

\* Not eligible without an EV, heat pump or battery. These figures are shown for reference only.

Results for no-EV households on the other plans with B=9: E-TOU-D $1,462, E-1 $1,402, E-TOU-C $1,341 for scenario A. For scenario B2 the results are E-TOU-D $1,800, E-1 $1,801, E-TOU-C $1,712.

**What the model says about when each plan wins:**
- **E-TOU-C (or E-1) wins:**
  - only while the household has no EV, heat pump or battery, because it cannot use EV2-A or E-ELEC yet
  - or if its usage is low and mostly within the baseline allowance
- **E-TOU-C's baseline credit:**
  - The baseline credit (8.14¢ × about 9 kWh/day ≈ $267/year) is E-TOU-C's main advantage. It makes E-TOU-C beat E-TOU-D and E-1 for the no-EV phase.
  - If Oakland's real allowance is much lower, E-TOU-D could win instead. The no-EV household's total use (about 11 kWh/day) is not far above a 9 kWh/day allowance, so the credit covers most of its usage.
  - High evening use hurts E-TOU-C less than it hurts EV2-A. In scenario A2, E-TOU-C (B=9) at $1,397 beats EV2-A at $1,522.
- **E-1 did not win in any modeled scenario.** It roughly ties E-TOU-C only when much of the usage is in 4–9 pm (A2: $1,402 vs $1,397). E-1's tier-1 price of 33¢ is above E-TOU-C's below-baseline prices of 29–32¢ in winter.
- **EV2-A wins** as soon as there is meaningful off-peak-shiftable load. Each EV kWh is 14–17¢ cheaper than on E-TOU-C and 6–11¢ cheaper than on E-ELEC. One 8,000-mile EV charged overnight makes EV2-A about $430/year cheaper than E-TOU-C and about $230/year cheaper than E-ELEC.
- **E-ELEC wins when the household cannot or will not move load out of 3 pm–midnight.** Examples:
  - EVs charged on arrival in the evening (D2: E-ELEC $422/year cheaper than EV2-A)
  - heavy evening heat pump use with little overnight load
- **Breakeven math (derived from the rates):**
  - In winter, the E-ELEC minus EV2-A price gap per kWh is +5.9¢ off-peak, −9.6¢ part-peak and −9.0¢ peak. So E-ELEC wins the winter season when more than about 39% of winter kWh fall in 3 pm–midnight. This agrees with WattPayoff's "four in ten."
  - In summer the gap is +10.8¢ off-peak, −3.7¢ part-peak and +1.4¢ peak. EV2-A almost always wins summer.
  - So over a year, E-ELEC needs well above 40% of winter use in 3 pm–midnight to win.
- **Adding a heat pump moves the household toward E-ELEC but usually not past it** when an EV is charged overnight (scenario E: EV2-A still about $190/year cheaper). With a heat pump but no EV (F), the two are tied within about $25/year. More evening heating, or no WFH, tips it to E-ELEC.
- **Lots of 9 pm–midnight use** (night owls, a late dishwasher, EV plugged in at 9 pm) favors E-ELEC. Its part-peak is 29.9¢ in winter vs 39.4¢ on EV2-A. EV2-A users should simply delay these loads to midnight.
- **Other reasons to pick E-ELEC over EV2-A with no heat pump:**
  1. Future solar under the Solar Billing Plan: E-ELEC is required (per WattPayoff).
  2. The EV2-A 800%-of-baseline cap. This is irrelevant here; it would take about 70+ kWh/day.
  3. Simplicity in winter. E-ELEC's winter prices vary only from 28.5¢ to 32.1¢, so the household can ignore the clock for 8 months.
  None of these is a cost reason for this household as described.
- **Plan sequencing:**
  1. Close in December 2026 on E-TOU-C, which is the default in Ava's area.
  2. Switch to EV2-A when the first EV is registered.
  3. Re-check E-ELEC only if a heat pump is added and the house's winter evening share turns out high.
  4. After 12 months, run PG&E's rate comparison on real interval data.

### Gaps
- The model is a synthetic load profile, not this house's metered data. The plan rankings are robust for the EV scenarios, where the gaps are hundreds of dollars. They are fragile for the no-EV and heat-pump-only scenarios, where the gaps are tens of dollars.
- The E-TOU-C baseline allowance for Oakland's territory is unverified. The credit value in B=9 is an assumption.
- Ava's generation rates were not modeled.

---

## 7. Practical scheduling tactics

### Takeaway
Automate, don't remember:
- Use delay-start on the dishwasher and washer.
- Set the EV charging schedule in the car's or charger's app to start at midnight (EV2-A or E-ELEC) or after 9 pm (E-TOU-C).
- Leave dinner cooking alone.

Pilot evidence shows that human-driven TOU response is small (about 2–6%), while automated control (TOU-programmed thermostats) more than doubles it.

### Cited Findings
- With TOU-optimized smart-thermostat programming, peak reductions rose from 3.1% to 8.1%. In winter, smart-thermostat owners cut peak use 4.9% vs 1.8% for others — [CPUC/Nexant](https://www.cpuc.ca.gov/-/media/cpuc-website/files/legacyfiles/s/6442457172-statewide-opt-in-tou-evaluation-final-report.pdf)
- A real EV2-A household's routine (anecdote, r/Frugal via The Cool Down, Oct 31, 2026): EV charged overnight, "dishwasher run after midnight, laundry in the morning." The bill was still about $500/month for 6 people — [The Cool Down](https://www.thecooldown.com/?p=818660)
- Commenter tips in that thread: monitor devices with smart plugs for 48 hours; ask the utility for 15-minute interval data; look for hidden loads such as an extra fridge or freezer, gaming PCs or a pool pump — [The Cool Down](https://www.thecooldown.com/?p=818660)
- Heat pump dryers run about 233 minutes per full load vs 177 minutes for vented — [Choice](https://choice.com.au/home-and-living/laundry-and-cleaning/dryers/articles/what-is-a-heat-pump-dryer)
- A 32 A Level 2 charger adds about 18–29 miles/hour — [EnergySage](https://www.energysage.com/ev-charging/best-ev-charger-amperage); [ChargePoint](https://www.chargepoint.com/resources/how-choose-home-ev-charger)

### Inferences
These are practical recommendations derived from the findings above.

- **Dishwasher.** Use delay-start.
  - On EV2-A or E-ELEC: load it after dinner and set it to finish after midnight (or start it before 3 pm on WFH days). A 9:30 pm start saves almost nothing in winter on EV2-A (1.7¢/kWh). Worth about $57/year on EV2-A, $15/year on E-TOU-C.
  - On E-TOU-C: any time after 9 pm is fine.
- **Washer and dryer.** When choosing machines, favor models with delay-start or end-time scheduling on both the washer and the dryer. Many dryers lack delay-start.
  - On EV2-A: run laundry midnight–3 pm. Weekend mornings work; the peak applies on weekends too on EV2-A, E-ELEC and E-TOU-C.
  - A heat pump dryer cycle of about 4 hours must start by about 11 am to finish before 3 pm.
  - A vented dryer is cheaper to buy, but at 2.5–4 kWh per load it costs about 60¢–$1.00 per load if run at peak on EV2-A. At about 200 loads/year, a heat pump dryer saves about 1.5–2 kWh per load, about $70–110/year at 22.6–33¢.
- **EV charging.**
  - Set a scheduled start of 12:00 am, or a "finish by" time before 3 pm, in the car's app or the smart charger's app. Use only one of the two schedulers to avoid conflicts.
  - Two EVs need about 22 kWh/night at 40 miles each, about 3 hours at 7.7 kW. They can share one 32–40 A circuit, alternating nights or using a power-sharing charger, which also helps on a 150 A service.
  - On E-TOU-C, start any time after 9 pm.
  - Avoid "plug in and charge immediately at 6 pm." That is the D2 scenario, which costs about $1,400/year more on EV2-A for two EVs.
- **Thermostat (gas furnace now).** Electricity at stake is tiny: an ECM blower draws about 0.5–1 kWh/day, so shifting it is worth only about 2–19¢/day.
  - Do not run the fan in continuous mode: about 80 W × 24 h ≈ 1.9 kWh/day, about $0.45–0.75/day.
  - For a future heat pump, use a smart thermostat with TOU pre-heating: heat harder from noon to 3 pm, then coast through 4–9 pm on the house's thermal mass.
- **Smart plugs.** Use them to find standby load (the model assumes about 100 W always-on, about 876 kWh/year, worth about $260–300/year). Also use them to time-shift small loads with heating elements: an e-bike or tool battery charger, a dehumidifier, an aquarium heater.
- **Cooking.**
  - On E-TOU-C, and on E-ELEC in winter, cook dinner whenever you like (about 5¢ per dinner extra in winter).
  - On EV2-A, optional tactics:
    - batch-cook soups, roasts or grains on weekend mornings and reheat in the microwave at dinner
    - use a pressure cooker or slow cooker started before 3 pm
    - avoid the self-clean cycle (about 10 kWh) at peak; run it after midnight (saves $1.85–3.10 per clean on EV2-A)
  - Expected value: at most about $40–125/year. Do not let this degrade meals.
- **Heat pump water heater (if added later).** Schedule heating for 10 am–3 pm (or after midnight), so its peak use is about 0 and its 4–9 pm draw is near zero.

### Gaps
- I did not verify specific models' delay-start features, or the app scheduling features of particular EVs or chargers.
- No published PG&E data on automated EV scheduling compliance was found.

---

## 8. Real-world anecdotes and bill comparisons from Bay Area / PG&E customers

### Takeaway
The anecdotes with specific bill numbers in 2025–2026 are thin. Reddit could not be fetched directly in this session, and the search tool returned no Reddit threads. The anecdotes found support the model: EV2-A works for overnight EV charging, but bills stay high for large families. E-ELEC's appeal is its low winter evening price for heat pump owners. Older forum threads show EV2-A costing more for some solar households.

### Cited Findings
- **ANECDOTE (2026):** South Bay family of 6 (4 children under 15) on EV2-A.
  - EV charged overnight, AC used "very rarely," dishwasher after midnight, laundry in the morning.
  - Bill "around $500" a month. PG&E agents told them the household was "pretty much efficient."
  - Commenters: one person living alone in an apartment with no EV pays about $200/month; another said "$500/month is fairly reasonable."
  - Source: [The Cool Down, Oct 31, 2026, citing r/Frugal](https://www.thecooldown.com/?p=818660)
- **ANECDOTE (2023):** Tesla Motors Club E-ELEC thread.
  - A Silicon Valley NEM1 solar owner (4 kW): PG&E's tool estimated E-ELEC about $150/year cheaper than E-TOU-C. He noted that the tool may have omitted the then-$15/month E-ELEC base charge (about $180/year), and concluded it "probably wasn't better" for him.
  - A Los Altos poster noted that E-ELEC has EV2's hours, with lower winter peak and part-peak prices and a higher summer off-peak price.
  - No one posted actual post-switch bills.
  - Source: [TMC, PG&E Electric Home Rate Plan E-ELEC](https://teslamotorsclub.com/tmc/threads/pg-e-electric-home-rate-plan-e-elec.292114/)
  - Since March 2026, every plan has the same Base Services Charge, so that $15 penalty no longer applies — [WattPayoff](https://wattpayoff.com/resources/e-elec-vs-ev2-a/)
- **ANECDOTE (about 2024):** A TMC poster: "if you need heating in the winter, have a heat pump, and not enough solar/battery to cover the peak period, then the lower winter peak price with E-ELEC is a bit better than EV2-A." This comes from a search summary — [TMC "PGE 2024 Rates" thread, p.4](https://teslamotorsclub.com/tmc/threads/pge-2024-rates.319132/page-4)
- **ANECDOTE (older, from around EV2-A's launch; probably solar households):** TMC members said a switch to EV2-A would add "$1,255 per year" or "$1500/year" vs their standard plan. Another said EV2-A showed as the highest-cost plan for their usage. This comes from a search summary — [TMC EV2-A thread](https://teslamotorsclub.com/tmc/threads/pg-e-rate-schedules-home-charging-ev2-a-goes-live-vs-others.158153/page-8); [TMC "electricity too expensive"](https://teslamotorsclub.com/tmc/threads/electricity-too-expensive-with-pge-for-evs.170211/)
- **ANECDOTE (PriusChat, undated):** a thread titled "I saved $4 switching to PG&E EV electricity rates" — [PriusChat](https://priuschat.com/goto/post?id=1811724). Only the title was seen; the page was not opened.
- **ANECDOTE (2026):** a San Jose consultant said rooftop solar roughly covered the running cost of his first heat pump, but a second unit raised his bills — [CalMatters, Feb 23, 2026](https://calmatters.org/environment/2026/02/heat-pumps-ca-electricity/)

### Inferences
- The South Bay family's $500/month on EV2-A, even with good habits, suggests total use of roughly 1,300–1,600 kWh/month. This is an inference: $500, less the $24 Base Services Charge and taxes, at a blended 30–35¢. That is a large household plus EV, and not comparable to a 2-adult household.
- Old forum complaints about EV2-A mostly come from solar/NEM customers and from the pre-2026 rate structure. They are weak evidence for a household with no solar.

### Gaps
- Reddit (r/bayarea, r/PGE, r/electricvehicles) could not be fetched (the fetch tool blocks reddit.com), and the web search returned no Reddit threads. No 2025–2026 firsthand bill comparisons of E-ELEC vs EV2-A with kWh and dollar figures were found.
- A search summary reported an installer's comparison: a heat pump + EV household at 1,200 kWh/month paying $384 on E-ELEC vs $338 on EV2-A, and an overnight-EV household at 900 kWh paying $285 vs $245. The same source reportedly had an inconsistent second table ($406 for 1,200 kWh on EV2-A). I could not confirm which page this was ([solar.com](https://www.solar.com/learn/pge-electric-rates/) or [energycompany.com](https://energycompany.com/electricity-rates/pge)), so treat it as unverified.

---

## 9. What happens to bills if the household later electrifies (2026 electricity vs gas at about $2.4–3.0/therm)

### Takeaway
At 2026 PG&E prices, electrifying this house would be roughly cost-neutral to run if the household is on EV2-A or E-ELEC and schedules smartly, and it would cost more to run on E-TOU-C.
- **Heat pump space heating:** about the same cost as the new gas furnace on E-ELEC or EV2-A. It needs a seasonal COP of about 3.
- **Heat pump water heater:** saves only about $0–80/year vs the brand-new gas tankless; it costs more on E-TOU-C.
- **Induction:** the range is already electric, so swapping to induction changes the bill by a few dollars a year.
- **Heat pump dryer:** the largest clear saving, about $70–110/year vs vented.

RMI's larger Bay Area savings ($320–420/year) compare against older 0.7-UEF tank water heaters, not a new tankless.

### Cited Findings
- **RMI, Bay Area (Sept 28, 2026):**
  - Assumptions: gas about $2.77/therm (G-1); E-ELEC "averages ~$0.36/kWh across time-of-use periods"; heat pump water heater 3.45 UEF vs gas 0.7 UEF; furnace 90% AFUE; heat pumps 8–8.5 HSPF2.
  - Water heater swap: "19 out of every 20 homes" save, averaging about $360/year ($320–430 by county).
  - Water heater + furnace: nearly 90% of homes save, averaging $320/year; $420/year for homes with existing AC.
  - Water heater + furnace + new cooling in homes without AC: nearly 3 in 4 homes save.
  - Savings depend on enrolling in an electric home rate.
  - Source: [RMI](https://rmi.org/resources/how-heat-pumps-reduce-energy-bills-and-air-pollution-in-the-san-francisco-bay-area/)
- PG&E: switching from a gas water heater to a heat pump water heater saves about $118/year on average. This comes from a search summary attributed to [PG&E's HPWH pilot article](https://www.pge.com/en/newsroom/currents/energy-savings/san-jose-pilot-helps-customers-make-the-switch-to-electric-water.html); I did not open the page.
- CalMatters (Feb 23, 2026):
  - California has the second-highest electricity premium over gas per therm, at $7.53.
  - A Harvard county-level analysis (Shafiee & Schrag) found coastal California would see modestly lower bills with a heat pump, while the Central Valley, the Sierra foothills and San Diego and Orange counties would see higher bills.
  - A CEC staffer says heat pumps can "compete with — and in some cases beat — gas on operating costs."
  - Source: [CalMatters](https://calmatters.org/environment/2026/02/heat-pumps-ca-electricity/)
- Inside Climate News (Apr 15, 2025) reports that PG&E customers may find heat pump savings "elusive" — [Inside Climate News](https://insideclimatenews.org/news/15042025/california-expensive-electricity-affects-heat-pump-savings/)
- A search summary said that in PG&E territory the electricity-to-gas price gap has narrowed by nearly a quarter since 2024 and is at a five-year low. The likely source is [RMI, "Heat pumps can lower energy bills for Californians today"](https://rmi.org/resources/heat-pumps-can-lower-energy-bills-for-californians-today/); I did not open it.
- TECH metered data: heat pump HVAC raised total household electricity use about 14% for the average non-solar participant — [TECH Data Webinar](https://techcleanca.com/documents/2707/TECH_Data_Webinar_October_2023.pdf)

### Inferences
**Break-even arithmetic, derived:**
- A therm is 29.3 kWh of heat. At $2.40 / $2.77 / $3.00 per therm, a 90% furnace delivers heat at $0.091 / $0.105 / $0.114 per kWh of heat.
- A heat pump matches gas when its COP equals the electricity price divided by that cost:

| Electricity price | Break-even COP @ $2.40 | @ $2.77 | @ $3.00 |
|---|---|---|---|
| 22.6¢ (EV2-A off-peak) | 2.5 | 2.2 | 2.0 |
| 28.5¢ (E-ELEC winter off-peak) | 3.1 | 2.7 | 2.5 |
| 32.1¢ (E-ELEC winter peak) | 3.5 | 3.1 | 2.8 |
| 36.8–39.8¢ (E-TOU-C winter) | 4.0–4.4 | 3.5–3.8 | 3.2–3.5 |
| 41.1¢ (EV2-A winter peak) | 4.5 | 3.9 | 3.6 |

**Space heating:**
- A modern heat pump in Oakland's mild winters (daily lows mostly in the 40s °F) plausibly reaches a seasonal COP of about 2.5–3.5. Its rated HSPF2 of 8 corresponds to a COP of about 2.3 under the conservative test procedure.
- So: cheaper than gas on EV2-A off-peak, about at parity on E-ELEC, and more expensive on E-TOU-C or at EV2-A's evening peak.
- For this house, at an assumed 1,800–3,400 kWh/year of heat pump use (about 180–330 therms of gas equivalent), the annual difference is likely within about ±$150 on E-ELEC or EV2-A. On E-TOU-C, heating would cost about $100–300/year more.
- **Dual-fuel option:** a heat pump added while keeping the new furnace, on EV2-A, could run the heat pump from midnight to 3 pm and let the gas furnace cover 3 pm–midnight. That captures the cheapest heat source at every hour.

**Water heating vs the new gas tankless:**
- The tankless UEF is an ASSUMPTION of about 0.93–0.96, the typical range for a condensing tankless; the actual model is unknown. At that efficiency and $2.77/therm, delivered hot-water heat costs about $0.099/kWh.
- A heat pump water heater at UEF 3.45 costs $0.066/kWh of heat at 22.6¢, $0.083 at 28.5¢ and $0.107 at 36.8¢.
- For 2 people (about 7 kWh of heat per day, an assumption):
  - gas: about $255/year
  - heat pump water heater: about $170/year on EV2-A off-peak, $215–245 on E-ELEC, about $280 on E-TOU-C
  - So the saving is $0–85/year, or a loss on E-TOU-C.
- **There is no operating-cost case for replacing a 2026 tankless.** RMI's $360/year assumes an old 0.7-UEF tank.

**Cooking:**
- The range is already electric resistance. Induction is typically more efficient, but at about 0.8 kWh/day of cooking a 10–20% saving is about 0.1–0.15 kWh/day, or about $10–20/year.
- The case for induction is speed and control, not bills. The efficiency figures are not sourced in this pass.

**Dryer:** heat pump vs vented saves about 1.5–2 kWh per load, about $70–110/year at 200 loads. Since the household is buying a dryer anyway, this is the cheapest "electrification" win.

**Overall:**
- On EV2-A with scheduling, a fully electrified house (model scenario H: 2 EVs, heat pump, heat pump water heater, heat pump dryer) costs about $3,460/year in energy charges.
- The gas it replaces is about 300–450 therms/year, roughly $800–1,300/year at $2.4–3.0. That is an assumption.
- The gasoline the EVs replace is not modeled here.
- Heating and hot water roughly break even. The EVs are where the household saves the most.

### Gaps
- Actual gas use for this house (therms/year) is unknown. The furnace and tankless model numbers and efficiencies are not in hand.
- PG&E's 2026 gas price was not verified here; the RMI figure was $2.77. Whether PG&E gas has a fixed monthly charge was not checked; that affects full gas disconnection, which is not planned anyway.
- No sourced induction vs resistance efficiency numbers.
- Panel capacity (150 A) for full electrification was not evaluated. Two EVs, a heat pump, a heat pump water heater, the existing range and a dryer may need load management or a panel upgrade. Out of scope here.
