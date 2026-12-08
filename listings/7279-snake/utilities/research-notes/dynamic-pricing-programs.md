# PG&E / Ava dynamic pricing, add-ons, demand response, EV managed charging and V2X programs for 7279 Snake Rd (as of Dec 8, 2026)

Household context used throughout: Ava Community Energy (CCA) generation, PG&E delivery; no solar, no battery, no AC; gas furnace and gas tankless water heater; electric range; 240 V dryer outlet; 150 A main; 1–2 EVs planned; escrow closes about Dec 21, 2026. Research date: Dec 8, 2026. Base tariff prices (E-TOU-C, EV2-A, E-ELEC) and Ava generation rates are covered by other researchers and are not repeated here.

Reading guide: "[secondary]" means the claim comes from news, vendor or blog sources, not a primary PG&E/CPUC/CEC/Ava page. "[snippet only]" means I saw the claim in a search-result summary of the cited document but did not open the full document.

## 1. Is PG&E offering a dynamic / hourly pricing rate or pilot to residential customers in December 2026? Eligibility, price setting, enrollment, savings, Ava availability

### Takeaway
Yes, one: PG&E's **Hourly Flex Pricing (HFP) pilot** (the expanded AgFIT/"CalFUSE"-style day-ahead hourly pilot ordered by D.24-01-032). It is open to residential customers on **E-ELEC or EV2-A**, with Ava as a participating CCA, through **Dec 31, 2027**. It is a "shadow bill" overlay with full bill protection: you pay your normal bill and get a credit after 12 months only if hourly prices would have been cheaper. No other residential dynamic or real-time rate exists in PG&E territory; California has no full residential dynamic tariff yet.

### Cited Findings
**Program identity and dates**
- HFP pilot runs **Nov 1, 2024 to Dec 31, 2027**; afterward customers stay on their current rate plan. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- ACEEE 2026 paper (co-authored by LBNL, PG&E and SCE staff) says D.24-01-032 (Jan 2024) ordered PG&E and SCE to expand their dynamic pricing pilots to all customer classes between **June 2024 and December 2027**; PG&E's AgFIT pilot was expanded to bundled and unbundled (CCA) residential, commercial and industrial customers and is marketed as HFP. It lists the HFP launch as **December 2024** (conflicts with PG&E's Nov 1, 2024). — [ACEEE Summer Study 2026, Liu/Piette et al.](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- CPUC required PG&E's vehicle-grid-integration (VGI) Phase 2 pilots to offer real-time pricing; all VGI pilot customers migrated into HFP. — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- Final pilot evaluation must be completed by **March 1, 2028** (D.24-01-032). — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)

**Eligibility**
- Residential: must have a SmartMeter and be on **Electric Home (E-ELEC) or Home Charging (EV2-A)**. PG&E names **no automaker or charger requirement**. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- NEM customers are eligible in principle, but PG&E is "not currently accepting enrollments for these rates on the Pilot." (This household has no solar, so the restriction does not apply.) — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- CCA customers can join only if their CCA participates. **Ava Community Energy is listed as a participating CCA (all segments).** — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- Dual participation is allowed with SmartRate, Peak Day Pricing, and ELRP sub-groups A1, A3, A6 (and A5 for V2X participants); it is prohibited with third-party demand response, Base Interruptible, Capacity Bidding and others. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html); [PG&E V2X page](https://www.pge.com/en/clean-energy/electric-vehicles/getting-started-with-electric-vehicles/vehicle-to-everything-v2x-pilot-programs.html)

**How prices are set and published**
- Prices are forecast seven days ahead; final prices are set **one day ahead by 4 p.m.**, with a second update **by 6 p.m. on Flex Alert days**. Prices and history are on PG&E's "View hourly prices" page; prices are generally higher June–September. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- Optiwatt says PG&E publishes rates "each day at 6PM" (conflicts with PG&E's 4 p.m.; PG&E's own page should govern). — [Optiwatt HFP page](https://get.optiwatt.com/pge-hourly-flex-pricing-pilot/)
- Price components: dynamic hourly **generation and distribution** prices plus transmission and other rate-plan-specific costs. HFP uses **locational (circuit-level)** distribution pricing and publishes prices through a public API. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html); [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- **Subscription mechanism:** a baseline "subscription" is built from the same bill period's usage in the prior year, averaged by hour for weekdays and weekends. Usage above the subscription is charged at the hourly price; usage below it is credited at the hourly price. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)

**Billing, credits and bill protection**
- You keep getting your normal PG&E bill on your current plan plus a monthly "HFP Performance Report." PG&E tracks HFP credits for **12 months**; a net credit is applied to the bill after 12 months. "You will not pay more on Hourly Flex Pricing than you would have on your current rate plan." — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- ev.energy says credits are issued as lump sums after **12 and 24 months**. — [ev.energy PG&E HFP page](https://california.ev.energy/pge-hourly-flex-pricing) [secondary]
- Residential/commercial participants get an **annual bill credit only** (no PG&E upfront incentive). Third parties are paid: CCAs **$20/kW enrolled load/yr**; automation service providers (ASPs) **$42/kW managed load/yr**. — [ACEEE 2026, Table 1](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)

**Enrollment status (Dec 2026)**
- General enrollment is **open**, with no stated cap; processing takes **3–4 weeks** "due to high volume." PG&E is still accepting applications from additional ASPs. (The agricultural automation incentive closed Mar 26, 2026 after hitting its $8M cap; that does not affect residential.) — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- ACEEE reports the 50 MW residential/commercial target was **reached by June 2025**, and HFP had **~338 MW, 2,300+ sites, 9 CCAs and 18 ASPs as of April 2026**. (Enrollment is nonetheless still shown as open on PG&E's page.) — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- Residential enrollment partners (ASPs) listed by PG&E: **ChargeScape, Elastic Energy, ev.energy, evee (REVISIT Program), Fermata Energy, Kaluza (CaliCharge), Olivine, Optiwatt, QuitCarbon.** PG&E does not describe each ASP's offer. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)

**ASP sign-up offers (vendor claims) [secondary]**
- ev.energy: **$20** one-time for onboarding plus first smart charge (>1 kWh); **+$30** one-time once PG&E approves HFP enrollment; claims "up to $200/yr" HFP savings, "up to $250" in year one. For customers not eligible for HFP, it offers "Charging Events" at up to **$4/event** instead (these do not stack with HFP). Requires E-ELEC or EV2-A; Ava customers eligible because Ava participates. — [ev.energy PG&E HFP page](https://california.ev.energy/pge-hourly-flex-pricing)
- Optiwatt: **$50** in rewards (cash or gift card) after PG&E approves the application (2–3 weeks), on top of any bill credit; requires E-ELEC or EV2-A. — [Optiwatt HFP page](https://get.optiwatt.com/pge-hourly-flex-pricing-pilot/)

**Reported savings**
- PG&E's HFP page reports **no savings figures**. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- The only residential savings number found is ev.energy's "average of **$200/year**," based on its fleet data in Northern California modeled against **2024 EV2 TOU prices** (a vendor estimate, not an evaluation). — [ev.energy PG&E HFP page](https://california.ev.energy/pge-hourly-flex-pricing) [secondary]
- No independent mid-term evaluation of HFP had been published; ACEEE says the IOUs' mid-term M&E plans "are not published yet." — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)

**Other "dynamic" options checked**
- No separate "Day-Ahead Hourly Real-Time Pricing" residential pilot or "EV hourly flex rate" exists apart from HFP; the earlier VGI real-time-pricing pilots were folded into HFP. — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- A blog summary of California policy (Apr 23, 2026) states that "California currently has no residential dynamic rates" (meaning a full tariff, not a pilot). — [Pelegri Substack](https://pelegri.substack.com/p/dynamic-prices-and-2026-california) [secondary]

### Inferences
- This household qualifies for HFP once it is on E-ELEC or EV2-A (EV2-A needs an EV; E-ELEC needs an EV, heat pump or battery; check the other researchers' tariff notes). No solar means the NEM block does not apply. Ava participates.
- Practical window is short: enrollment around January 2027 plus 3–4 weeks of processing gives about 11 months before the pilot ends on Dec 31, 2027. Under PG&E's 12-month true-up, the household might get only one credit, and possibly only a partial-year one.
- Downside risk is zero (shadow bill), so the cost is only the hassle of keeping an app or ASP connected. Realistic upside for 1–2 EVs that already charge off-peak on EV2-A is probably small (tens to low hundreds of dollars a year). ev.energy's $200/yr is a vendor ceiling-type number.
- The household has no AC, gas heat and gas water heating, so the only shiftable loads are the EVs and maybe the dryer. HFP value will come almost entirely from EV charging, via an ASP that automates charging against hourly prices.
- The prior-year "subscription" is a problem for a new owner: the premise's prior-year usage belongs to the seller, who had different appliances and no EVs. If PG&E uses premise history, the new EV load sits far above the subscription and is billed at hourly prices. The credit then depends on how cheap those hours are compared with EV2-A, not on reduced use. Bill protection still caps the downside.

### Gaps
- How PG&E builds the HFP subscription for a **new customer with no 12-month history at the premise** is not stated anywhere I found. Ask HourlyFlexPricingSupport@pge.com.
- Whether a residential customer can enroll directly with PG&E without an ASP is not clear; PG&E lists only ASP partners for residential.
- Whether a pilot extension past Dec 31, 2027, or a permanent successor tariff, has been filed (for example in PG&E's GRC Phase 2 or R.26-04-009). The V2X page says HFP "may be extended if funds remain" ([PG&E V2X page](https://www.pge.com/en/clean-energy/electric-vehicles/getting-started-with-electric-vehicles/vehicle-to-everything-v2x-pilot-programs.html)), but I found no filing.
- Whether the residential sub-cap is still taking new sites in practice, given ACEEE's "target reached by June 2025" while PG&E's page says open.
- No independent residential savings data; no PG&E-published per-household results.

## 2. Status of CPUC dynamic pricing / CalFUSE proceeding (R.22-07-005) and dates for broader residential dynamic rates

### Takeaway
R.22-07-005 is **closed**. The Aug 2025 decision (D.25-08-049) adopted a framework for optional dynamic hourly rates but left the actual rates to each utility's rate case. A rehearing decision in Jan 2026 closed the docket. Dynamic-rate questions moved to the new **California Advanced Electric Rate Design (CARD) rulemaking, R.26-04-009** (opened Apr 9, 2026), which is still at an early stage. No firm date for a broad residential dynamic tariff in PG&E territory is set. The CEC Load Management Standards target 2027 for access to hourly rates, and the 2026 bill that would have mandated dynamic tariffs by Jan 1, 2028 (AB 710) stalled.

### Cited Findings
- CPUC press release (Aug 28, 2025): the CPUC issued guidance for utilities designing **optional** dynamic hourly retail rates. This is "step one" of two; specific rates will be set in each utility's rate case. The CEC Load Management Standards "call for large utility customers to have access to these optional rates by **2027**." — [CPUC news release](https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-guidance-for-utility-dynamic-hourly-rates)
- The Aug 2025 decision (issued 8/29/2025; D.25-08-049) closed the proceeding without resolving remaining Phase 1 issues, including expansion of existing dynamic rate pilots and systems for access to dynamic rates. — [CPUC D.25-08-049 PDF](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M578/K182/578182496.PDF) [snippet only]
- **D.26-01-026 (Jan 15, 2026)** denied rehearing of D.25-08-049 and closed R.22-07-005. — [CPUC D.26-01-026 PDF](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M595/K352/595352004.PDF) [snippet only]
- **R.26-04-009, California Advanced Electric Rate Design (CARD)**, opened **Apr 9, 2026** to update residential and non-residential rate structures. One scoping question is "Should the Commission provide any additional rate design requirements for dynamic rates?" Reply comments were due May 21, 2026, and a prehearing conference has been held. No proposed decision was found. — [CPUC CARD page](https://www.cpuc.ca.gov/industries-and-topics/electrical-energy/electric-rates/california-advanced-electric-rate-design) [snippet only]; [Pelegri Substack, Apr 23, 2026](https://pelegri.substack.com/p/dynamic-prices-and-2026-california) [secondary]
- The CEC's 2022 Load Management Standards amendments (effective Apr 1, 2023) require large utilities **and CCAs** to develop and offer at least one retail rate that changes at least hourly. — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- State goal: 7 GW of load shift by 2030, ~2 GW of it from dynamic pricing (CEC, May 2023). — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- **AB 710 (Irwin)** would have required optional dynamic pricing tariffs from large IOUs by **Jan 1, 2028**. It passed the Assembly in Jan 2026 (61-2) and was "held under submission" in the Senate on **Aug 13, 2026**, so it appears dead for the 2025–26 session. — [AB 710 bill text](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB710); status per [FastDemocracy tracker](https://fastdemocracy.com/bill-search/ca/2025-2026/bills/CAB00034521/) [snippet only, secondary]
- AB 1787 (Schultz) would tie a required optional dynamic tariff to smart-meter upgrades on or after Jan 1, 2027. It passed Assembly Utilities Mar 18, 2026; its later status was not found. AB 1117 (residential dynamic tariffs by 2030) was held Aug 29, 2025. — [Pelegri Substack](https://pelegri.substack.com/p/dynamic-prices-and-2026-california) [secondary]

### Inferences
- In practice, through 2027 the only residential "dynamic" option for this household is the HFP pilot. A permanent, opt-in residential hourly rate from PG&E (and possibly an Ava hourly generation rate under the LMS) is plausible in 2027–2028 but has no confirmed launch date.
- Because the LMS obligation also binds CCAs, Ava itself may eventually offer an hourly generation rate. I found no announced Ava date.

### Gaps
- I did not open the D.25-08-049 or D.26-01-026 PDFs; the decision numbers and dates come from search summaries of CPUC documents.
- Exact CEC LMS / MIDAS compliance dates for **residential** hourly-rate offerings by PG&E and Ava were not confirmed from a CEC primary source. The CPUC release mentions only a 2027 milestone for "large utility customers."
- R.26-04-009 schedule and scoping-memo dates were not confirmed.
- PG&E's GRC Phase 2 or other filings proposing a permanent dynamic tariff were not found.

## 3. SmartRate add-on: 2026 pay/charges, event days and hours, stacking with EV2-A / E-TOU-C, availability to Ava customers

### Takeaway
SmartRate is **not available to this household**. The tariff (E-RSMART) limits it to **PG&E bundled-service** customers and excludes CCA customers, and Ava's FAQ confirms it. For bundled customers it adds **$0.60/kWh** for 4–9 p.m. use on 9–15 SmartDays a year, offset by small per-kWh credits. Since Oct 31, 2025 it can be stacked on E-1, E-ELEC, E-TOU-C, E-TOU-D and **EV2A**.

### Cited Findings
- Tariff applicability: E-RSMART "is available to a PG&E **Bundled-Service** customer served on a single family residential electric rate schedule **E-1, E-ELEC, E-TOU-C, E-TOU-D and EV2A**… A customer is not eligible… 3) **in conjunction with direct access or community choice aggregation service**." NBT (solar billing plan) customers are eligible. Sheet revised by **Advice 7747-E, effective Oct 31, 2025**. — [PG&E Schedule E-RSMART tariff](https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_E-RSMART.pdf)
- Ava FAQ: "No. SmartRate is a program offered only to PG&E generation customers." Ava points customers to third-party demand response providers on a CPUC list. — [Ava FAQ](https://avaenergy.org/about-ava/faq/)
- PG&E's SmartRate web page still says customers on "electric vehicle rates" are not eligible. This **conflicts with the current tariff**, which lists EV2A; the tariff governs. — [PG&E SmartRate page](https://www.pge.com/en/account/rate-plans/smartrate.html) vs. [E-RSMART tariff](https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_E-RSMART.pdf)
- Charges and credits: **$0.60000/kWh** SmartDay High-Price Period charge on top of regular charges. Non-High-Price credit **$0.00636/kWh** and Participation credit **$0.00167/kWh**, each multiplied by the number of SmartDays in the bill period, apply to non-event usage (non-event hours on SmartDays and all usage on non-SmartDays) only in bill periods with at least one SmartDay. — [E-RSMART tariff](https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_E-RSMART.pdf); [PG&E SmartRate page](https://www.pge.com/en/account/rate-plans/smartrate.html)
- Event rules: High-Price Period **4:00–9:00 p.m.**; minimum **9**, maximum **15** SmartDays per calendar year; can be called year-round on any day, but expected mostly on summer weekdays; day-ahead notice by **4 p.m.**; trigger based on day-ahead temperature forecast and other conditions. — [E-RSMART tariff](https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_E-RSMART.pdf)
- **2026 SmartDays called (11):** Jul 31; Aug 3, 4, 7, 26, 27; Sep 9, 10, 24; Oct 6, 7. — [PG&E SmartRate page](https://www.pge.com/en/account/rate-plans/smartrate.html)
- Bill protection for the first full summer (May–October); any net loss is credited on the November bill. SmartRate cannot be combined with SmartAC (with grandfathering) or third-party DR under Rule 24. — [PG&E SmartRate page](https://www.pge.com/en/account/rate-plans/smartrate.html)
- HFP permits dual participation with SmartRate (relevant only to bundled customers). — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)

### Inferences
- For a bundled customer, SmartRate pays off only if 4–9 p.m. usage on SmartDays is very low. With 11 SmartDays, the credit on non-event usage in a bill period with, say, 4 SmartDays is about 4 × ($0.00636 + $0.00167) ≈ $0.032/kWh. That is my reading of the tariff's multiplication rule, worth checking against a real bill. It is moot here because Ava customers cannot enroll.
- If the household ever wanted SmartRate, it would have to leave Ava for PG&E bundled generation, which is a much bigger rate decision covered elsewhere.

### Gaps
- I did not find whether Ava offers a SmartRate-like event adder of its own. None appears on Ava's FAQ or program pages reviewed.

## 4. ELRP, Power Saver Rewards and Ava's own demand-response programs: what they pay and require

### Takeaway
**Power Saver Rewards (residential ELRP sub-group A.6, $1/kWh) ended after the 2025 season** by CPUC decision. ELRP itself runs **through 2027** at **$2/kWh**, but residential households now reach it only through an aggregator: a battery VPP provider, or the V2X program's required ELRP A.5 enrollment. Ava's own demand-response offers are **SmartHome Charging** (EV managed charging, open, see Q5) and **SmartHome Battery** (requires solar plus a battery, so not available to this household as-is). The older **Resilient Home** program is closed to new enrollment.

### Cited Findings
**ELRP / Power Saver Rewards**
- CPUC ELRP page: the pilot "will continue each year through 2027," except residential Power Saver Rewards, "which will sunset at the conclusion of the **2025** ELRP program year" (per D.23-12-005, Dec 2023). Program table: non-residential 2021–2027 at **$2/kWh**; residential (Power Saver Rewards, ELRP A.6) 2022–2025 at **$1/kWh**. — [CPUC ELRP page](https://www.cpuc.ca.gov/industries-and-topics/electrical-energy/electric-costs/demand-response-dr/emergency-load-reduction-program)
- ELRP events: **May–October, 4–9 p.m.**, 7 days a week; each event 1–5 hours; cap of **60 hours/year**. Group A includes VPP aggregators (batteries across sites) and vehicle-grid aggregators (V1G/V2G managed charging). — [CPUC ELRP page](https://www.cpuc.ca.gov/industries-and-topics/electrical-energy/electric-costs/demand-response-dr/emergency-load-reduction-program)
- The powersaver.pge.com subdomain did not resolve when fetched on Dec 8, 2026 (DNS failure). I could not confirm a PG&E-side 2026 status page. — (fetch attempt, no source page)
- A 2026 vendor guide says the residential Power Saver Rewards track ended after 2025, that ELRP pays **$2/kWh** for battery discharge through aggregators (Tesla, Enphase, etc.), and that a "**D.26-10-053**" does not guarantee the $2 rate after 2027. — [NRG Clean Power VPP guide](https://nrgcleanpower.com/learning-center/virtual-power-plant-california-2/) [secondary, snippet only; **the decision number D.26-10-053 is unverified**]
- Parties in the CPUC demand-response docket have urged sunsetting ELRP at the end of 2027; I found no final 2027-and-later decision. — [CPUC party filing](https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M623/K836/623836255.PDF) [snippet only]
- PG&E's Permanent Battery Storage Rebate names ELRP battery providers **Enphase, Tesla, Sunrun CalReady and FranklinWH**, offers PG&E's **Automated Response Technology (ART) Program** as an alternative, and says "**SmartFlex Rewards Program by Uplight**" does **not** satisfy the ELRP requirement. This suggests SmartFlex Rewards is a current PG&E-affiliated residential DR offering. — [PG&E PBSR page](https://www.pge.com/en/save-energy-and-money/rebates-and-incentives/permanent-battery-storage-rebate.html)

**Ava demand response**
- **Ava SmartHome Battery** (launched Apr 9, 2026; first-come, first-served until the ~$11M budget is gone; Lunar Energy runs it):
  - Requires an Ava account, an approved battery, ownership of the battery's grid-services rights, and **a battery connected to solar** ("Does my battery need to be connected to a solar system? Yes.").
  - Upfront: **$90/kWh** of the shared portion for market-rate customers (40/60/80% share; Powerwall must share 80%; example: 10 kWh × 80% = **$720**); **$500/kWh** for CARE/FERA (paid to the installer).
  - Ongoing: **$3 per month per shared kWh** for **five years**, paid quarterly (example: 10 kWh × 80% = $24/month).
  - Obligations: event-based customers get up to **80 grid events/yr** (Tesla: up to 80 event-hours); NEM daily-dispatch customers discharge 2 h per weekday. Unenrolled if below 80% performance on 5 events in a year.
  - Excludes ELRP, DSGS, HFP, Resilient Home, Renew Home/OhmConnect and Leap. Non-CARE/FERA customers who already received SGIP are ineligible.
  - — [Ava SmartHome Battery page](https://avaenergy.org/go-electric/residential-solar-storage/smarthome-battery/residents/); launch date and $11M budget from [Ava press release](https://avaenergy.org/news/in-northern-california-ava-community-energy-debuts-smarthome-battery-a-residential-solar-storage-program/) [snippet only]
- An Ava Feb 2026 board item cited **$15M** of incentives targeting up to **21 MW**, which conflicts with the $11M in the April launch release. — [Ava board deck C6](https://avaenergy.org/wp-content/uploads/2026/02/C6.-Resilience-Hubs-SmartHome-Battery-Updates.pdf) [snippet only]
- **Ava Resilient Home** is "no longer open to new enrollments"; Ava still operates 1,200+ enrolled homes in a daily-cycling VPP. — [Ava news/VPP pages via search](https://avaenergy.org/news/virtual-power-plants-create-real-benefits/) [snippet only]
- Ava's FAQ points customers who want SmartRate-style event payments to third-party demand-response providers (CPUC-maintained list). — [Ava FAQ](https://avaenergy.org/about-ava/faq/)

### Inferences
- With no battery, no AC and gas space and water heat, this household has almost no event-based DR income available in Dec 2026. Power Saver Rewards (the no-hardware behavior program) is gone. ELRP is reachable only via a battery VPP or the V2X program. Ava SmartHome Battery needs solar plus a battery.
- The realistic "demand response" earnings for this household are EV-based: Ava SmartHome Charging rewards, HFP credits, or V2X.

### Gaps
- PG&E's own current page for Power Saver Rewards (to confirm retirement or replacement) could not be retrieved.
- Terms of PG&E's **ART Program** and the **SmartFlex Rewards (Uplight)** program (eligibility, pay, CCA availability) were not researched for budget reasons. They may be the closest current substitute for Power Saver Rewards.
- Whether third-party DR providers (for example Renew Home/OhmConnect) pay residential customers without batteries or thermostats in 2026–27 was not confirmed, and with DSGS unfunded for 2027 (see Q7) their payouts are uncertain.
- D.26-10-053 (cited by NRG) was not verified; ELRP compensation after 2027 is unknown.

## 5. EV managed-charging programs open in PG&E territory in December 2026 (automaker, charger-based, Ava/PG&E)

### Takeaway
Three routes are open to an Ava household with a new EV:
1. **Ava SmartHome Charging** (Optiwatt): **$75** sign-up per EV or charger plus **$25/yr**, works with most EVs and chargers.
2. **PG&E HFP via an ASP** (ev.energy, Optiwatt, ChargeScape, Kaluza, etc.): small sign-up bonuses plus a shadow-bill credit; needs EV2-A or E-ELEC.
3. Only if the household **buys a new GM EV at a participating dealer by Feb 2027:** the **GM + PG&E Smart Charge Bundle** (free GM charger, **$15/month** credit through PG&E's EV Charge Manager).

PG&E's standalone **EV Charge Manager** (Tesla/Wallbox/ChargePoint/Emporia, $75) is **fully subscribed**. No 2026 California reward program from BMW ChargeForward, Ford, Rivian or Tesla was confirmed.

### Cited Findings
**Ava SmartHome Charging (Ava + Optiwatt)**
- Eligibility: Ava customer who charges at least one EV/PHEV at home at least once a month. EV or charger connects through the Optiwatt app; if neither can connect, you can join by attesting in the app. Eligible vehicles are in Optiwatt's T&Cs. — [Ava SmartHome Charging page](https://avaenergy.org/go-electric/electric-vehicles/smarthome-charging/)
- Pay: **$75** per EV or charger after verification and first home charge; **$25 per EV or charger per year** while enrolled, charging at home monthly, with **>50% of home charging off-peak**. Ava estimates **$140/yr** average bill savings. Paid via Venmo/PayPal/ACH/gift card. If both an EV and a charger are enrolled, only the EV earns rewards (unless the charger serves a second EV). — [Ava SmartHome Charging page](https://avaenergy.org/go-electric/electric-vehicles/smarthome-charging/)
- Day-to-day: Optiwatt schedules charging around your "Ready By" time using CAISO price signals for PG&E's DLAP; "Charge Now" overrides at any time; you can disenroll in the app. — [Ava SmartHome Charging page](https://avaenergy.org/go-electric/electric-vehicles/smarthome-charging/)
- The page has an internal inconsistency ("$25 annually" vs. "monthly rewards"). — [Ava SmartHome Charging page](https://avaenergy.org/go-electric/electric-vehicles/smarthome-charging/)
- Status: sign-up is live with no stated deadline. An Ava CEC filing (July 2026) describes the program as in its **second year**; >2,200 devices enrolled in the first six months. — [Ava comments, CEC Prop 4 DEBA docket](https://efiling.energy.ca.gov/GetDocument.aspx?tn=271486&DocumentContentId=109030) [snippet only]

**PG&E Hourly Flex Pricing via automation providers** (see Q1 for full terms)
- Residential ASPs: ChargeScape, Elastic Energy, ev.energy, evee (REVISIT), Fermata Energy, Kaluza (CaliCharge), Olivine, Optiwatt, QuitCarbon. — [PG&E HFP page](https://www.pge.com/en/account/rate-plans/hourly-flex-pricing.html)
- ev.energy $20 + $30; Optiwatt $50; both require EV2-A or E-ELEC. — [ev.energy](https://california.ev.energy/pge-hourly-flex-pricing); [Optiwatt](https://get.optiwatt.com/pge-hourly-flex-pricing-pilot/) [secondary]
- ChargeScape is the automaker joint venture of **BMW, Ford, Honda and Nissan** (also used by other OEMs), which delivers grid signals to cars through OEM telematics. — [ChargeScape](https://chargescape.com/) [snippet only]

**GM Energy + PG&E Smart Charge Bundle / EV Charge Manager (GM only)**
- PG&E EV Smart Charge Bundle page: EV Charge Manager is "Available exclusively for GM + PG&E Smart Charge Bundle participants."
  - Eligible vehicles: 2024–2027 Chevrolet Silverado/Equinox/Blazer EV, Cadillac LYRIQ, GMC Sierra (Denali) EV, Cadillac CELESTIQ/Escalade IQ/IQL/OPTIQ/VISTIQ, GMC HUMMER EV, 2027+ Chevrolet Bolt.
  - Requirements: PG&E residential service, single-family or detached home, active **OnStar** plan with location on, at least one home charge per month.
  - Pay: **$15/month bill credit**.
  - Cannot enroll if already in another PG&E DR or EV managed-charging program.
  - The page says CCAs "may" offer similar programs but does not say whether CCA customers can enroll.
  - — [PG&E EV Smart Charge Bundle page](https://www.pge.com/en/clean-energy/electric-vehicles/ev-smart-charge-bundle.html)
- Electrek (Sept 23, 2026): the bundle comes with a **new** GM EV bought at a participating Northern/Central California GM dealer.
  - Includes a **free GM PowerShift ($1,399–$1,999) or PowerUp2 ($899)** charger. The buyer pays installation through GM's partner Electrum.
  - Pay: $15/month credit plus "up to $50/month" more from shifting (a maximum, not a guarantee).
  - Runs "until **February 2027** or until the program hits its capacity."
  - — [Electrek](https://electrek.co/2026/09/23/get-a-free-charger-get-paid-to-charge-and-save-the-grid-with-a-new-gm-ev-on-pge-in-california/) [secondary]

**PG&E EV Charge Manager (standalone), now closed**
- "The EV Charge Manager Program is **fully subscribed**" (no date given).
  - Covered Tesla Cybertruck/3/S/X/Y and BEVs on Wallbox, ChargePoint or Emporia Level 2 chargers, in Santa Clara, Contra Costa, **Alameda** and San Mateo counties.
  - Pay: **$75** Tango gift card after 3 months, connected ≥50% of the time; WeaveGrid managed charging.
  - — [PG&E EV Charge Manager page](https://www.pge.com/en/clean-energy/electric-vehicles/ev-charge-manager-program.html)

**Automaker-specific programs checked**
- **BMW ChargeForward:** PG&E phase three ran Apr 2021–Mar 2023. BMW later expanded ChargeForward nationally (free, no hardware, online enrollment) with rewards via "local Utility and National Carbon Dividend" programs. No current 2026 PG&E-specific reward amount was found. — [BMW press release (national expansion)](https://www.press.bmwgroup.com/usa/article/detail/T0438320EN_US/bmw-chargeforward-goes-all-the-way:-smart-charging-program-expands-nationally) [snippet only]
- **Ford, Honda, Nissan, Rivian:** no standalone PG&E-territory reward program found. Rivian reportedly joined ChargeScape in June 2026, but its pilots cited were outside California. — [search summary of ChargeScape coverage](https://chargescape.com/) [snippet only, secondary]
- **Tesla vehicles:** the only PG&E managed-charging program found for Tesla cars (EV Charge Manager) is full. Tesla owners can still use HFP via ev.energy/Optiwatt or Ava SmartHome Charging (Optiwatt supports Tesla telematics, per its marketing; not verified). — [PG&E EV Charge Manager page](https://www.pge.com/en/clean-energy/electric-vehicles/ev-charge-manager-program.html)

### Inferences
- Best default for this household: put each EV in **Ava SmartHome Charging** ($75 + $25/yr, no rate restriction) **or** in **HFP through an ASP** ($20–$50 sign-up plus a credit at the 12-month true-up). Stacking these two is probably **not** allowed: HFP prohibits third-party DR, Optiwatt runs both, and one app can schedule a car against only one signal. This needs confirmation.
- If they are buying a new GM EV anyway and can close the deal **before February 2027**, the GM bundle (a free $899–$1,999 charger plus $15/month) is the most valuable managed-charging offer found. It must be confirmed that **Ava (CCA) customers** qualify, and it likely excludes HFP and Ava SmartHome Charging at the same time ("cannot enroll if already in another PG&E DR or EV managed-charging program").
- On a 150 A service with an electric range and dryer, a managed or load-limited charger (or a lower-amperage circuit) may avoid a panel or service upgrade. That is an electrical question to raise with an electrician, not a program requirement.

### Gaps
- Kaluza (CaliCharge), evee (REVISIT), Elastic Energy, QuitCarbon and ChargeScape **customer-facing reward amounts** for PG&E HFP were not found.
- Whether Ava SmartHome Charging and HFP can be stacked, and whether Ava customers qualify for the GM bundle / EV Charge Manager, are unconfirmed.
- Emporia, Enphase and ChargePoint (as charger makers) had no current PG&E-specific reward program in the sources found, beyond the now-full EV Charge Manager.
- The Ava SmartHome Charging reward schedule ($25/yr vs. "monthly rewards") should be confirmed with Optiwatt (its FAQ returned HTTP 403).

## 6. PG&E or Ava vehicle-to-home (V2H) / vehicle-to-grid (V2G) programs

### Takeaway
PG&E's **Vehicle-to-Everything (V2X) Program** is open to residential customers, **including Ava (CCA) customers**, until **June 30, 2027** or until the 1,000-customer target is reached. It pays **upfront incentives up to $4,500** per PG&E (news reports: $2,500, or $3,000 in disadvantaged communities, plus $1,500 for the first 250 enrollees). An extra **CEC grant of up to $13,000** applies for certain DCBel/Wallbox combinations. It requires ELRP A.5 enrollment and Rule 21 interconnection. Eligible hardware covers Ford, GM (Chevrolet/GMC/Cadillac), Tesla Cybertruck (Powershare), Kia EV9/EV6, Nissan Leaf, Volvo EX90 and Polestar 3. Ava has no separate V2X program.

### Cited Findings
- Program structure:
  - Open to residential customers. Applicants **must enroll in ELRP customer group A.5 (Vehicle-Grid Integration)**, sign an EVITP Affidavit, and use EVITP-certified installers.
  - A change-of-service application may be needed if the panel must be upsized.
  - V2X participants with a Rule 21 interconnection and **no solar** can also join HFP (E-ELEC or EV2-A required).
  - A Backup-Power-Testing track (up to 2 test outages) is open to bundled and **unbundled (CCA)** customers and does not require E-ELEC/EV2-A.
  - Ava is listed as a participating CCA.
  - — [PG&E V2X page](https://www.pge.com/en/clean-energy/electric-vehicles/getting-started-with-electric-vehicles/vehicle-to-everything-v2x-pilot-programs.html)
- Incentives (PG&E): "upfront incentives of **up to $4,500**" (Upfront Infrastructure Incentive plus Early Adopter Incentive), paid 4–6 weeks after enrollment. Up to **$4,300** for interconnection costs and **$300** for surveys; interconnection study fees reimbursed. — [PG&E V2X page](https://www.pge.com/en/clean-energy/electric-vehicles/getting-started-with-electric-vehicles/vehicle-to-everything-v2x-pilot-programs.html)
- ACEEE's 2026 table lists the V2G incentive as "up to **$3,300** (interconnection)", which conflicts with PG&E's $4,300 / $4,500. — [ACEEE 2026](https://www.aceee.org/wp-content/uploads/2026/08/scaling-dynamic-pricing-what-can-we-squeeze.pdf)
- Electrek (Sept 3, 2026):
  - Incentives: **$2,500** upfront, **$3,000** in a disadvantaged community, **+$1,500** Early Adopter for the first 250 enrollees, and up to **$13,000** more from a **CEC grant** for DCBel and Wallbox combinations "subject to eligibility" (about $17,000 total for an early adopter).
  - New in the August 2026 expansion: Nissan Leaf (2018–2025), Volvo EX90 (2025) and Polestar 3 (2025) with the **DCBel Ara**; Kia EV9 (2024+) and EV6 (2025+) with the **Wallbox Quasar 2**; 2027 Chevrolet Bolt, Cadillac Celestiq and Escalade IQL.
  - Previously covered: Ford, Tesla (Cybertruck/Powershare, added Apr 2026), Chevrolet, GMC, Cadillac.
  - — [Electrek](https://electrek.co/2026/09/03/pge-v2x-program-expansion-kia-volvo-nissan-incentives/) [secondary]
- Enrollment: closes **June 30, 2027**; residential target **1,000** customers, first-come first-served; each technology provider is capped at 40% of the target; an application does not reserve funding. — [PG&E V2X page](https://www.pge.com/en/clean-energy/electric-vehicles/getting-started-with-electric-vehicles/vehicle-to-everything-v2x-pilot-programs.html)
- Uptake: **51** V2X customers interconnected as of July 2026. — [GCN](https://gcn.com/california-utility-bidirectional-charging-pilot-enrollment/22309) [secondary, snippet only]
- Compensation for discharge: you still pay your normal bill. Export value flows only through HFP (annual true-up) and ELRP. Systems not on HFP can export, but compensation comes only through the V2X Program and ELRP. — [PG&E V2X page](https://www.pge.com/en/clean-energy/electric-vehicles/getting-started-with-electric-vehicles/vehicle-to-everything-v2x-pilot-programs.html)
- The earlier stand-alone PG&E–Ford F-150 Lightning V2H pilot (2022) has been superseded by the V2X program. — [PG&E Currents](https://pgecurrents.com/articles/3882-pg-e-ford-accelerating-vehicle-home-technology-california) [snippet only]
- DSGS reserved **$250,000** for bidirectional-EVSE aggregations in 2026, but DSGS is unfunded for 2027 (see Q7). — [CALSSA DSGS fact sheet](https://calssa.org/demand-side-grid-support-program)

### Inferences
- If the household buys a V2X-eligible EV (for example a GM EV with a GM PowerShift bidirectional charger, a Ford Lightning, a Kia EV9/EV6 with a Wallbox Quasar 2, or a Cybertruck), V2X could cover a large share of the bidirectional charger and interconnection cost. It also adds backup power for a house with no battery and frequent Oakland Hills wildfire-safety outages.
- Day-to-day obligations: keep the car plugged in and available for ELRP A.5 events (May–Oct, 4–9 p.m., up to 60 h/yr), accept up to 2 backup-power tests, and complete surveys.
- On a 150 A service, a high-power bidirectional charger plus range and dryer may trigger a panel or service upgrade. PG&E's page flags this possibility but sets no minimum.
- Early-adopter slots (first 250) may be gone given the August 2026 expansion publicity. Check with vgipilotcommunications@pge.com.

### Gaps
- PG&E's live **Eligible Product List** for V2X did not render in the fetch, so exact vehicle and charger pairings (especially Ford Lightning, GM PowerShift and Tesla Powershare Gateway) come from news reports.
- Whether the base incentive is $2,500 (news) or part of "up to $4,500" (PG&E), and whether Oakland 94611 counts as a "disadvantaged community" (probably not, but unverified).
- Remaining Early Adopter slots and the remaining funding are not published.
- CEC grant eligibility rules for the $13,000 DCBel/Wallbox add-on were not found.
- No Ava V2H/V2G program was found.

## 7. Ava- or PG&E-run home battery incentives; SGIP and DSGS availability for this household

### Takeaway
For a household with **no battery and no solar**, nothing pays today. Any battery incentive would require buying a battery first:
- **PG&E Permanent Battery Storage Rebate (PBSR):** **$7,500**, but only for addresses with **≥5 wildfire-safety outages since Jan 1, 2024**. 2026 funds are nearly gone (~68 left on Dec 4, 2026; deadline Dec 31, 2026), and funding refreshes in 2027.
- **Ava SmartHome Battery:** $90/kWh-shared plus $3/kWh-shared/month, but it **requires solar**.
- **SGIP:** the general-market residential budget is closed; only the income-qualified RSSE waitlist remains [secondary].
- **DSGS:** paid out for the 2026 season but has **no 2027 funding**. Residential participation is via battery aggregators only.

### Cited Findings
**PG&E Permanent Battery Storage Rebate (PBSR)**
- Pay: **$7,500** for first-time battery customers. One per household; any qualifying battery on the QPL; solar **not** required.
- Requirements:
  - **Five or more Wildfire Safety outages since Jan 1, 2024** at the address (check the Wildfire Safety Progress Map, "Backup Power Solutions" tab).
  - Battery installed with PG&E Permission to Operate; on a TOU rate.
  - **Enrolled in ELRP through the battery provider** (Enphase, Tesla, Sunrun CalReady, FranklinWH; or PG&E's ART program; Uplight SmartFlex Rewards does not count).
  - Purchased on or after Jan 1, 2025.
- Funding status: "Approximately **68 rebates remain as of December 04, 2026**." Apply within 12 months of PTO or by **Dec 31, 2026**, whichever is first. "Program funding refreshes next year."
- The page does not address CCA eligibility.
- — [PG&E PBSR page](https://www.pge.com/en/save-energy-and-money/rebates-and-incentives/permanent-battery-storage-rebate.html)

**Ava SmartHome Battery** (details in Q4)
- Requires a battery connected to solar; $90/kWh-shared upfront (market rate) and $3/kWh-shared/month for 5 years. Excludes ELRP, DSGS and HFP participants. Open until budget depleted. — [Ava SmartHome Battery page](https://avaenergy.org/go-electric/residential-solar-storage/smarthome-battery/residents/)

**DSGS (CEC Demand Side Grid Support)**
- CALSSA fact sheet (updated **June 30, 2026**):
  - "DSGS does not have funding to operate after the 2026 program season," so it ends after **October 2026** without new money.
  - The Governor proposed ending it after 2026.
  - Residential participation is **Option 3 (stationary battery storage) via aggregators**, minimum aggregation 300 kW; in 2026 only storage aggregators that participated in October 2025 could enroll.
  - Option 3 pays **$80.73–$107.64/kW** capacity (2–4 h) plus **$1/kWh** event discharge, 4–9 p.m., May 1–Oct 31.
  - $250,000 is reserved for bidirectional-EVSE aggregations.
  - — [CALSSA DSGS fact sheet](https://calssa.org/demand-side-grid-support-program)
- Canary Media (**Sept 1, 2026**):
  - Lawmakers moved **$27M** to keep DSGS running through 2026, but the final budget "does not authorize money for next year." A $70M Senate proposal was dropped.
  - Moving DSGS to the CPUC was also excluded.
  - DSGS had grown to ~130,000 battery homes and ~75,000 thermostat/flexible-load homes.
  - — [Canary Media](https://www.canarymedia.com/articles/virtual-power-plants/california-guts-biggest-virtual-power-plant) [secondary, reputable]
- CEC 5th-edition guidelines: residential customers are **not eligible for Option 1**, and Option 1 was **suspended for 2026**. — [CEC DSGS Guidelines, 5th ed.](https://efiling.energy.ca.gov/GetDocument.aspx?tn=269649) [snippet only]

**SGIP (CPUC Self-Generation Incentive Program)**
- 2026 trackers report that the **general-market residential storage budget is closed** in PG&E territory (as of Sept–Oct 2026). Some say the budgets closed Dec 31, 2025, with waitlisted applications cancelled. The income-qualified **Residential Solar and Storage Equity (RSSE)** budget ($1.10/Wh storage) is fully reserved or waitlisted in PG&E territory. The last day for new and waitlist applications under the 2026 Handbook is reportedly **June 30, 2028**. — [RateReliefCA SGIP status (Sept 2026)](https://ratereliefca.com/battery/sgip-battery-rebate-california); [California Energy Initiative](https://cainitiative.com/blog/sgip-rebates-2026-who-still-qualifies-california) [secondary; **not confirmed from the SGIP administrator (selfgenca.com) or CPUC**]

### Inferences
- **Oakland Hills check:** 7279 Snake Rd is in the Oakland Hills. If PG&E's map shows ≥5 wildfire-safety (EPSS/PSPS) outages since Jan 2024 at that address, the **2027 round of PBSR ($7,500)** could cover a large share of a home battery for an Ava household, as long as Ava customers are not excluded. Combined with ELRP at $2/kWh via the battery provider, that is the strongest battery incentive path. It requires buying, installing and interconnecting a battery, and enrolling in ELRP (May–Oct event dispatch).
- Adding a battery would also unlock ELRP $2/kWh payments via Tesla, Enphase, Sunrun or FranklinWH. Ava SmartHome Battery would still be closed to them without solar, and it excludes ELRP anyway.
- DSGS should be treated as unavailable for planning in 2027.

### Gaps
- Whether **CCA (Ava) customers** qualify for PBSR, and the outage count at 7279 Snake Rd (needs a look at PG&E's Wildfire Safety Progress Map).
- 2027 PBSR budget size and reopening date.
- SGIP status from a primary source (selfgenca.com budget dashboard) was not retrieved.
- Whether any DSGS funding was restored after Sept 1, 2026 (no later reporting found).

### Cross-program summary for 7279 Snake Rd (Ava customer, no solar/battery/AC, EVs planned)
| Program | Status Dec 2026 | Available to this household? | Pays | Main day-to-day requirement |
|---|---|---|---|---|
| PG&E Hourly Flex Pricing pilot | Open, ends Dec 31, 2027 | Yes, once on E-ELEC or EV2-A (Ava participates) | Shadow-bill credit after 12 mo (no downside); ASP bonuses $20–$50 [vendor] | Automate EV charging to hourly prices via an ASP app |
| SmartRate | 2026 season over (11 SmartDays) | **No**, bundled only (CCA excluded) | n/a | n/a |
| Power Saver Rewards (ELRP A.6) | **Ended after 2025 season** | No | n/a ($1/kWh historically) | n/a |
| ELRP (via aggregator) | Through 2027, $2/kWh | Only with a battery VPP or V2X (A.5) | $2/kWh during events | Events May–Oct 4–9 p.m., up to 60 h/yr |
| Ava SmartHome Charging | Open | Yes (any EV via Optiwatt) | $75 per EV + $25/yr; ~$140/yr est. savings | Charge at home monthly, >50% off-peak, Optiwatt schedules |
| GM + PG&E Smart Charge Bundle (EV Charge Manager) | Open to ~Feb 2027 / capacity | Only if buying a new GM EV at a participating dealer; CCA eligibility unconfirmed | Free GM charger + $15/mo credit (+"up to $50/mo" claim) | OnStar on, home charge monthly, managed schedule |
| PG&E EV Charge Manager (standalone) | **Fully subscribed** (closed) | No | was $75 | n/a |
| PG&E V2X Program | Open to Jun 30, 2027 / 1,000 customers | Yes, with an eligible bidirectional EV + charger (CCA OK) | Up to $4,500 PG&E (+ up to $13,000 CEC for DCBel/Wallbox combos [secondary]) | ELRP A.5 events, Rule 21 interconnection, backup tests |
| Ava SmartHome Battery | Open until budget used | No (requires solar + battery) | $90/kWh-shared + $3/kWh-shared/mo × 5 yr | Up to 80 events/yr |
| PG&E Permanent Battery Storage Rebate | ~68 left Dec 4, 2026; refreshes 2027 | Only with a battery + ≥5 wildfire outages since 2024; CCA unconfirmed | $7,500 | ELRP enrollment via battery provider |
| SGIP residential | General market closed; RSSE waitlist [secondary] | Unlikely (not income-qualified, no battery) | n/a | n/a |
| DSGS | 2026 paid; **no 2027 funding** | No (battery aggregators only; unfunded) | n/a | n/a |
