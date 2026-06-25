# Sources and Assumptions

Every parameter in `model/parameters.py` is listed here with its source and confidence level.

**Confidence:** High = directly from official data. Medium = derived estimate. Low = informed assumption.

## Revenue

| Parameter | Value | Source | Confidence |
|---|---|---|---|
| UK annual land rental value | £158bn | ONS, Land in National Accounts 2023 | High |
| Building rental value fraction | 30% included | Derived from IFS Mirrlees Review estimates | Medium |
| LVT compliance factor | 97% | Comparable to Norwegian resource rents | Medium |
| North Sea extraction | 300m barrels/yr | NSTA Production Statistics 2024 | High |
| Oil price | £70/barrel | 3-year rolling average, BEIS | High |
| North Sea decline rate | 8%/yr | NSTA decline curve projections | High |
| Spectrum licence value | £4bn | Ofcom Annual Report 2024 | High |
| Vehicle miles (all vehicles) | 270bn/yr | DfT Road Traffic Statistics 2024 | High |
| UK user-platform relationships | 281m | Derived: Ofcom Online Nation Report 2024, summed across platforms >500k users | Medium |
| UK ETS revenue (extended) | £18bn | DESNZ ETS projections extended to buildings/transport | Low |

## Spending

| Parameter | Value | Source | Confidence |
|---|---|---|---|
| UK citizen population | 52m | ONS 2024, adjusted for citizens-only definition | Medium |
| School-age citizens | 12m | DfE pupil count 2024 | High |
| Health ISA effective cost | £2,500 | Derived: Singapore Medisave effective cost, adjusted for UK | Low |
| Arizona ESA voucher | $7,200 (~£6k) | Arizona Dept of Education ESA programme, 2023 | High |
| SCB recipients (end state) | 3m | Estimate: citizens-only + 10yr lifetime cap steady state | Low |
| Defence as % GDP | 2% | NATO commitment, current UK target | High |
| Roads maintenance | £20bn | DfT roads maintenance backlog reports | Medium |
| Current total court budget | £3bn | HMCTS Annual Report 2023-24 | High |
| Total regulatory body spend | £12bn | NAO estimate across major quangos | Medium |

## SWF Arc

| Parameter | Value | Source | Confidence |
|---|---|---|---|
| SWF return rate | 5%/yr | Norway GPFG historical average 6.3%; we use conservative 5% | High |
| Reinvest fraction | 5% of returns | Conservative; Norway reinvests via oil revenues, not returns | Medium |

## Comparators Used

- **LVT:** Estonia (land tax since 1992), Pennsylvania split-rate tax, Singapore land premiums
- **Resource rents:** Norway 78% petroleum tax, £1.4tn fund
- **Congestion:** Stockholm congestion charge (2006), Singapore ERP (1975)
- **Health vouchers:** Switzerland (mandatory insurance + public subsidy), Singapore Medisave/Medishield
- **Education vouchers:** Sweden (1992), Arizona ESA (2022), Chile (1980-2015)
- **Sovereign wealth funds:** Norway GPFG, Singapore GIC/Temasek, Abu Dhabi ADIA
- **Court reform:** Singapore commercial courts, Delaware Court of Chancery
