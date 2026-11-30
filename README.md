# Budget Impact Analysis: HPV Vaccination in India

## Overview
This repository contains a budget impact analysis (BIA) estimating the
financial consequences of introducing HPV vaccination for 14-year-old girls
in India, from the government (payer) perspective. It follows the ISPOR
Principles of Good Practice for Budget Impact Analysis (Mauskopf et al.,
2007; Sullivan et al., 2014) and reflects the parameters of India's National
HPV Vaccination Campaign launched in February 2026.

## Study Question
What is the annual budget impact of the national single-dose HPV vaccination
programme over a 5-year time horizon?

## Methods
- **Type**: Static cost-calculator model (no disease simulation)
- **Perspective**: Government / payer
- **Time horizon**: 5 years (undiscounted, per BIA convention)
- **Target population**: ~1.2 crore (12 million) girls aged 14 years per year,
  per Registrar General of India 2021 estimates used by MoHFW (PIB, 2026)
- **Intervention**: Single-dose quadrivalent HPV vaccine (Gardasil) as in
  India's National HPV Vaccination Campaign launched February 2026
- **Scenarios compared**:
  1. *Status quo*: no HPV vaccination
  2. *With vaccination*: uptake ramping from 60% (Year 1) to the 87%
     coverage achieved by the national campaign (PIB, 2026)
- **Costs included**: vaccine acquisition (Gavi/UNICEF procurement price of
  INR 395 per dose), administration and delivery costs (INR 235 per girl,
  derived from published cost-utility analysis). Disease-related costs
  averted are reported separately as an offset.

## Results

### Annual net budget impact (base case)
![Bar chart of annual net budget impact of HPV vaccination over a 5-year horizon, rising from about 151 to 219 crore INR](figures/annual_budget_impact.png)

In the base case, the programme costs about INR 210 per girl vaccinated,
with a net budget impact rising from INR 151 crore (Year 1) to INR 219
crore (Year 5) as uptake reaches the observed 87% campaign coverage.

### Sensitivity analysis (tornado chart)
![Tornado chart showing one-way sensitivity of Year-5 net budget impact to vaccine price, uptake, administration cost, and disease-cost offset](figures/sensitivity_tornado.png)

Vaccine price is the dominant driver of budget impact: at the UNICEF low
price of INR 240 per dose the Year-5 net impact falls to about INR 57
crore, while at an international tender price of INR 1,120 per dose it
rises to about INR 976 crore. At a high disease-cost offset (INR 700 per
girl), the programme would appear cost-saving.

## Data Sources
All input assumptions are stored in `data/inputs.csv` with the source for
each value cited in the `source` column. Key sources:

- PIB / Ministry of Health and Family Welfare (2026): National HPV
  Vaccination Campaign - cohort size (~1.2 crore 14-year-old girls),
  single-dose Gardasil schedule, and 87% first-year coverage.
- Gavi/UNICEF procurement price of US$4.5 (INR 395) per dose, as used in
  published Indian cost-utility analyses (PMC12870112, 2026).
- Cervical cancer treatment costs in India: health-system costs of INR
  19,494-41,388 per patient plus out-of-pocket expenditure (PMC7779435).
- ISPOR Budget Impact Analysis Good Practice guidelines (Mauskopf 2007;
  Sullivan 2014).

## Repository Structure
```
bia-hpv-vaccination-india/
├── README.md
├── code/
│   ├── bia_model.py           # Base-case cost-calculator model
│   └── scenario_analysis.py   # Vaccine price and uptake scenarios
├── data/
│   └── inputs.csv             # All model inputs with sources
└── figures/
    ├── annual_budget_impact.png
    └── sensitivity_tornado.png
```

## How to Run
Requires Python 3.8+ with pandas and matplotlib:
```
pip install pandas matplotlib
python code/bia_model.py           # base case
python code/scenario_analysis.py   # scenario and sensitivity analysis
```

## Key Assumptions
- Single-dose schedule (no completion attrition), matching India's 2026
  national campaign
- Uptake ramps from 60% in Year 1 to the observed 87% campaign coverage
  from Year 3 onward
- Expected disease-cost offset per vaccinated girl (~INR 420) is derived
  as: lifetime cervical cancer risk (~1%) x fraction preventable by HPV
  16/18 vaccination (~70%) x treatment cost per case (~INR 60,000,
  combining health-system and out-of-pocket costs; PMC7779435)
- Costs are in INR, undiscounted

## Limitations
- Static model does not capture herd immunity effects
- The disease-cost offset is a simplified derived estimate; a full model
  would track cervical cancer cases averted over the vaccinated cohort's
  lifetime
- Actual government procurement prices for Gardasil under the Gavi-supported
  mechanism are not publicly disclosed; the Gavi/UNICEF international price
  benchmark is used as a proxy

## References
1. Mauskopf JA, et al. Principles of Good Practice for Budget Impact
   Analysis I. Value Health. 2007;10(5):336-347.
2. Sullivan SD, et al. Budget Impact Analysis - Principles of Good
   Practice II. Value Health. 2014;17(1):5-14.
3. PIB/MoHFW (2026). National HPV Vaccination Campaign press releases.
4. GOV.UK. Budget impact analysis: health economic studies (2021).

## Contact
Shreya Narayan - [add email / ORCID]
