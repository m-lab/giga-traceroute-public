# Honduras School Traceroute Analysis Results

**Country:** Honduras (HN)  
**Analysis date:** 2026-12-04  
**Periods:** January 2025, February 2025, March 2025, April 2025, May 2025, June 2025, July 2025, August 2025, September 2025, October 2025, November 2025, December 2025, January 2026, February 2026, March 2026, April 2026, May 2026, June 2026, July 2026, August 2026, September 2026, October 2026, November 2026
---

## How to Read This Report

- **Direction.** Every path is a traceroute from an M-Lab server towards the school. Routing is often asymmetric, so these findings need not hold for traffic leaving the school.
- **Source ASN.** The AS announcing the school's IP — in practice the ISP holding the connectivity contract.
- **Loss is not reachability.** Loss is end-to-end from the NDT transfer; reachability is whether traceroute probes arrived. A transfer can show zero loss while its traceroute stops short.
- **Thresholds are relative.** "Underserved", "high" and "low" are cut from this country's own distribution, so they do not compare across countries.

---

## Dataset Overview

Coverage of the measurement dataset: school IPs that contributed tests, M-Lab destination servers selected by NDT clients, and source ASNs. These figures set the context for downstream analyses. Interpret a period with very few tests or schools cautiously.

| Metric | January 2025 | February 2025 | March 2025 | April 2025 | May 2025 | June 2025 | July 2025 | August 2025 | September 2025 | October 2025 | November 2025 | December 2025 | January 2026 | February 2026 | March 2026 | April 2026 | May 2026 | June 2026 | July 2026 | August 2026 | September 2026 | October 2026 | November 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| School measurements | 0 | 199 | 177 | 766 | 965 | 694 | 474 | 289 | 719 | 1,153 | 1,053 | 196 | 544 | 1,169 | 979 | 596 | 903 | 616 | 991 | 1,062 | 2,776 | 7,031 | 8,702 |
| …with a usable traceroute | 0 | 199 (100.0%) | 177 (100.0%) | 766 (100.0%) | 965 (100.0%) | 694 (100.0%) | 474 (100.0%) | 289 (100.0%) | 719 (100.0%) | 1,153 (100.0%) | 1,053 (100.0%) | 196 (100.0%) | 544 (100.0%) | 1,169 (100.0%) | 979 (100.0%) | 596 (100.0%) | 903 (100.0%) | 616 (100.0%) | 991 (100.0%) | 1,062 (100.0%) | 2,776 (100.0%) | 7,031 (100.0%) | 8,702 (100.0%) |
| Total rows | 0 | 278 | 322 | 835 | 999 | 725 | 522 | 322 | 738 | 1,175 | 1,079 | 208 | 545 | 1,178 | 1,001 | 608 | 906 | 616 | 991 | 1,062 | 2,776 | 7,031 | 8,702 |
| Unique school IPs | 0 | 2 | 2 | 27 | 23 | 14 | 16 | 23 | 62 | 128 | 119 | 30 | 97 | 206 | 176 | 133 | 156 | 124 | 171 | 185 | 429 | 1,177 | 1,513 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 18 | 57 | 37 | 20 | 29 | 44 | 46 | 47 | 336 | 1,178 | 1,444 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| …not run by the Giga Meter app | 0 | 199 | 177 | 766 | 965 | 694 | 474 | 289 | 719 | 1,153 | 872 | 112 | 307 | 609 | 435 | 265 | 332 | 189 | 436 | 413 | 357 | 471 | 439 |
| Date range | nan to nan | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-30 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2025-04. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2025-04. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2025-04. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bog02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bog05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| chs02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mex01 | -- | 110 | 96 | 415 | 450 | 346 | 257 | 116 | 308 | 475 | 422 | 64 | 212 | 433 | 352 | 247 | 380 | 230 | 356 | 420 | 1,149 | 2,617 | 3,252 | -- | 55.3% | 54.2% | 54.2% | 46.6% | 49.9% | 54.2% | 40.1% | 42.8% | 41.2% | 40.1% | 32.7% | 39.0% | 37.0% | 36.0% | 41.4% | 42.1% | 37.3% | 35.9% | 39.5% | 41.4% | 37.2% | 37.4% |
| mex04 | -- | 89 | 81 | 351 | 515 | 348 | 217 | 158 | 324 | 488 | 398 | 80 | 199 | 437 | 416 | 232 | 335 | 182 | 356 | 406 | 1,174 | 2,795 | 3,240 | -- | 44.7% | 45.8% | 45.8% | 53.4% | 50.1% | 45.8% | 54.7% | 45.1% | 42.3% | 37.8% | 40.8% | 36.6% | 37.4% | 42.5% | 38.9% | 37.1% | 29.5% | 35.9% | 38.2% | 42.3% | 39.8% | 37.2% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | 5 | 27 | 60 | 83 | 13 | 44 | 100 | 85 | 35 | 66 | 72 | 113 | 90 | 141 | 553 | 747 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.7% | 3.8% | 5.2% | 7.9% | 6.6% | 8.1% | 8.6% | 8.7% | 5.9% | 7.3% | 11.7% | 11.4% | 8.5% | 5.1% | 7.9% | 8.6% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | 3 | 29 | 66 | 77 | 24 | 49 | 95 | 65 | 39 | 63 | 70 | 83 | 82 | 158 | 514 | 710 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 4.0% | 5.7% | 7.3% | 12.2% | 9.0% | 8.1% | 6.6% | 6.5% | 7.0% | 11.4% | 8.4% | 7.7% | 5.7% | 7.3% | 8.2% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | 7 | 31 | 62 | 73 | 15 | 40 | 102 | 61 | 43 | 59 | 62 | 83 | 64 | 154 | 552 | 732 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 4.3% | 5.4% | 6.9% | 7.7% | 7.4% | 8.7% | 6.2% | 7.2% | 6.5% | 10.1% | 8.4% | 6.0% | 5.5% | 7.9% | 8.4% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | -- | -- | 199 | 2 | 177 | 2 | 391 | 6 | 515 | 2 | 388 | 3 | 253 | 5 | 134 | 6 | 314 | 13 | 391 | 16 | 292 | 17 | 23 | 4 | 117 | 25 | 335 | 59 | 291 | 49 | 241 | 32 | 289 | 32 | 139 | 21 | 225 | 32 | 218 | 26 | 891 | 67 | 2,503 | 169 | 2,582 | 222 |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 8 | 2 | 1 | 1 | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 81 | 9 | 612 | 18 | 1,068 | 27 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 8 | 3 | 5 | 2 | -- | -- | 16 | 3 | 11 | 7 | 3 | 1 | -- | -- | 6 | 4 | -- | -- | 44 | 26 | 21 | 15 | 119 | 48 | 913 | 333 | 994 | 403 |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | -- | -- | -- | -- | -- | -- | -- | -- | 17 | 4 | 10 | 2 | 2 | 1 | 12 | 5 | 22 | 11 | 119 | 52 | 98 | 37 | 22 | 8 | 58 | 18 | 130 | 44 | 86 | 32 | 81 | 33 | 88 | 27 | 46 | 21 | 100 | 28 | 213 | 56 | 249 | 74 | 687 | 259 | 967 | 324 |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | 1 | 64 | 5 | 95 | 4 | 3 | 1 | 45 | 3 | 113 | 3 | 29 | 5 | 39 | 5 | 59 | 2 | 61 | 3 | 130 | 6 | 93 | 4 | 125 | 12 | 559 | 32 | 606 | 30 |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | -- | -- | -- | -- | -- | -- | 50 | 1 | 92 | 4 | 48 | 2 | 36 | 1 | 44 | 4 | 38 | 6 | 37 | 7 | 54 | 14 | 2 | 1 | 26 | 6 | 93 | 17 | 103 | 22 | 74 | 18 | 95 | 20 | 97 | 28 | 61 | 15 | 92 | 22 | 178 | 35 | 270 | 51 | 550 | 86 |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | -- | -- | -- | -- | -- | -- | 8 | 1 | 71 | 1 | 30 | 1 | 52 | 1 | 9 | 1 | 43 | 8 | 109 | 13 | 87 | 12 | 17 | 4 | 14 | 7 | 58 | 12 | 8 | 7 | 11 | 2 | 18 | 5 | -- | -- | 67 | 8 | 52 | 6 | 217 | 56 | 339 | 81 | 383 | 85 |
| [AS20299](https://asrank.caida.org/asns/20299) | Newcom Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 70 | 20 | 200 | 89 | 375 | 159 |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 2 | 38 | 2 | 63 | 6 | 109 | 11 | 49 | 3 | 81 | 13 | 152 | 47 | 169 | 50 | 74 | 30 | 120 | 48 | 102 | 43 | 136 | 41 | 103 | 38 | 105 | 36 | 247 | 56 | 316 | 68 |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOCIEDAD. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 224 | 10 | 302 | 10 | 185 | 8 | 63 | 3 | 120 | 6 | 147 | 3 | 265 | 6 | 62 | 5 | 127 | 5 | 94 | 4 | 111 | 5 | 102 | 4 | 87 | 4 | 127 | 4 | 137 | 6 |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET S. D. | -- | -- | -- | -- | -- | -- | 250 | 5 | 196 | 3 | 185 | 2 | 102 | 3 | 71 | 2 | 13 | 3 | 10 | 3 | 72 | 3 | 12 | 2 | 3 | 2 | 32 | 3 | 11 | 1 | 1 | 1 | 32 | 3 | -- | -- | 16 | 2 | 5 | 1 | 148 | 20 | 80 | 17 | 55 | 17 |
| [AS7727](https://asrank.caida.org/asns/7727) | Hondutel | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 222 | 6 | 167 | 6 | 93 | 8 |
| [AS267761](https://asrank.caida.org/asns/267761) | Onda Network S de R.L | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 3 | 28 | 7 | 116 | 13 |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | 2 | 1 | 9 | 2 | 2 | 1 | -- | -- | 8 | 1 | 33 | 3 | 7 | 2 | 4 | 1 | 33 | 3 | 32 | 2 | 42 | 4 | 52 | 4 | 48 | 5 | 63 | 18 | 81 | 25 |
| [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras S. de R.L. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- | 46 | 5 | 56 | 3 | 76 | 4 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### February 2025

The AS-level graph for this period contains 4 autonomous systems connected by 4 observed edges, built from 110 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 4 | 110 |
| AS-city | 25 | 30 | 199 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 4 autonomous systems connected by 4 observed edges, built from 96 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 4 | 96 |
| AS-city | 28 | 38 | 177 |
- IXP nodes in AS-city graph: **0**

### April 2025

The AS-level graph for this period contains 21 autonomous systems connected by 26 observed edges, built from 607 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 26 | 607 |
| AS-city | 69 | 100 | 766 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 18 autonomous systems connected by 21 observed edges, built from 664 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 72 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 21 | 664 |
| AS-city | 72 | 127 | 965 |
- IXP nodes in AS-city graph: **1**

### June 2025

The AS-level graph for this period contains 21 autonomous systems connected by 27 observed edges, built from 505 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 72 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 27 | 505 |
| AS-city | 72 | 104 | 694 |
- IXP nodes in AS-city graph: **1**

### July 2025

The AS-level graph for this period contains 20 autonomous systems connected by 29 observed edges, built from 369 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 29 | 369 |
| AS-city | 73 | 108 | 474 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 22 autonomous systems connected by 31 observed edges, built from 216 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 87 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 31 | 216 |
| AS-city | 87 | 138 | 289 |
- IXP nodes in AS-city graph: **1**

### September 2025

The AS-level graph for this period contains 29 autonomous systems connected by 46 observed edges, built from 547 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 90 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 29 | 46 | 547 |
| AS-city | 90 | 137 | 719 |
- IXP nodes in AS-city graph: **1**

### October 2025

The AS-level graph for this period contains 36 autonomous systems connected by 54 observed edges, built from 879 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 118 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 36 | 54 | 879 |
| AS-city | 118 | 186 | 1,153 |
- IXP nodes in AS-city graph: **1**

### November 2025

The AS-level graph for this period contains 35 autonomous systems connected by 57 observed edges, built from 833 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 127 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 35 | 57 | 833 |
| AS-city | 127 | 206 | 1,052 |
- IXP nodes in AS-city graph: **1**

### December 2025

The AS-level graph for this period contains 27 autonomous systems connected by 41 observed edges, built from 171 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 41 | 171 |
| AS-city | 86 | 126 | 196 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 33 autonomous systems connected by 59 observed edges, built from 392 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 184 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 59 | 392 |
| AS-city | 184 | 329 | 544 |
- IXP nodes in AS-city graph: **2**

### February 2026

The AS-level graph for this period contains 31 autonomous systems connected by 61 observed edges, built from 752 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 207 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 61 | 752 |
| AS-city | 207 | 402 | 1,169 |
- IXP nodes in AS-city graph: **2**

### March 2026

The AS-level graph for this period contains 26 autonomous systems connected by 47 observed edges, built from 621 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 168 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 47 | 621 |
| AS-city | 168 | 313 | 958 |
- IXP nodes in AS-city graph: **2**

### April 2026

The AS-level graph for this period contains 28 autonomous systems connected by 50 observed edges, built from 425 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 99 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 50 | 425 |
| AS-city | 99 | 169 | 596 |
- IXP nodes in AS-city graph: **1**

### May 2026

The AS-level graph for this period contains 29 autonomous systems connected by 63 observed edges, built from 688 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 108 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 29 | 63 | 688 |
| AS-city | 108 | 209 | 903 |
- IXP nodes in AS-city graph: **2**

### June 2026

The AS-level graph for this period contains 23 autonomous systems connected by 46 observed edges, built from 416 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 85 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 46 | 416 |
| AS-city | 85 | 169 | 616 |
- IXP nodes in AS-city graph: **2**

### July 2026

The AS-level graph for this period contains 28 autonomous systems connected by 41 observed edges, built from 441 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 151 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 41 | 441 |
| AS-city | 151 | 274 | 975 |
- IXP nodes in AS-city graph: **2**

### August 2026

The AS-level graph for this period contains 30 autonomous systems connected by 45 observed edges, built from 433 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 122 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 45 | 433 |
| AS-city | 122 | 205 | 710 |
- IXP nodes in AS-city graph: **2**

### September 2026

The AS-level graph for this period contains 40 autonomous systems connected by 83 observed edges, built from 1,223 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 177 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 40 | 83 | 1,223 |
| AS-city | 177 | 383 | 2,680 |
- IXP nodes in AS-city graph: **3**

### October 2026

The AS-level graph for this period contains 46 autonomous systems connected by 101 observed edges, built from 2,932 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 220 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 46 | 101 | 2,932 |
| AS-city | 220 | 465 | 6,083 |
- IXP nodes in AS-city graph: **2**

### November 2026

The AS-level graph for this period contains 48 autonomous systems connected by 101 observed edges, built from 4,206 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 238 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 48 | 101 | 4,206 |
| AS-city | 238 | 439 | 5,861 |
- IXP nodes in AS-city graph: **2**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **19.4 IP hops** and cross **1.6 autonomous systems** on average. The mean geographic path distance is 7,592 km (median 9,713 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 19.4 / 18.0 | 19.4 / 18.0 |
| **AS Path Length** | 1.6 / 2.0 | 1.6 / 2.0 |
| **Geographic Distance (km)** | 7591.5 / 9713.1 | 7591.5 / 9713.1 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **18.9 IP hops** and cross **1.5 autonomous systems** on average. The mean geographic path distance is 7,624 km (median 9,402 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 18.9 / 18.0 | 18.9 / 18.0 |
| **AS Path Length** | 1.5 / 2.0 | 1.5 / 2.0 |
| **Geographic Distance (km)** | 7624.5 / 9401.9 | 7624.5 / 9401.9 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **19.1 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 9,556 km (median 9,394 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 19.1 / 18.0 | 19.1 / 18.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 9556.4 / 9393.5 | 9556.4 / 9393.5 |
| **Countries Traversed** | 3.9 / 4.0 | 3.9 / 4.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **17.6 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 10,754 km (median 7,122 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 17.6 / 17.0 | 17.6 / 17.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 10753.7 / 7121.7 | 10753.7 / 7121.7 |
| **Countries Traversed** | 4.2 / 4.0 | 4.2 / 4.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **16.8 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 7,835 km (median 6,158 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.8 / 17.0 | 16.8 / 17.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 7834.9 / 6158.0 | 7834.9 / 6158.0 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **16.2 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 7,752 km (median 5,528 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.2 / 16.0 | 16.2 / 16.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 7752.0 / 5527.8 | 7752.0 / 5527.8 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **15.8 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 6,929 km (median 4,880 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.8 / 15.0 | 15.8 / 15.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 6928.6 / 4880.4 | 6928.6 / 4880.4 |
| **Countries Traversed** | 3.6 / 3.0 | 3.6 / 3.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **15.7 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 5,181 km (median 4,762 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.7 / 15.0 | 15.7 / 15.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 5181.4 / 4761.7 | 5181.4 / 4761.7 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **16.5 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 4,668 km (median 4,737 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.5 / 15.0 | 16.5 / 15.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 4668.2 / 4736.6 | 4668.2 / 4736.6 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **16.7 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 5,473 km (median 4,711 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.7 / 17.0 | 16.7 / 17.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 5472.6 / 4711.4 | 5472.6 / 4711.4 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **15.5 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 6,603 km (median 5,013 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.5 / 17.0 | 15.5 / 17.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 6602.6 / 5012.9 | 6602.6 / 5012.9 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **14.1 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 4,654 km (median 4,718 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.1 / 14.0 | 14.1 / 14.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.5 / 3.0 |
| **Geographic Distance (km)** | 4654.3 / 4718.4 | 4654.3 / 4718.4 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **12.6 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 3,856 km (median 4,541 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.6 / 12.0 | 12.6 / 12.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 3855.8 / 4541.4 | 3855.8 / 4541.4 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **12.6 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 3,557 km (median 4,559 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.6 / 13.0 | 12.6 / 13.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 3556.7 / 4559.3 | 3556.7 / 4559.3 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **16.9 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 5,113 km (median 4,714 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.9 / 17.0 | 16.9 / 17.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 5112.9 / 4714.1 | 5112.9 / 4714.1 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **16.0 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 5,008 km (median 4,714 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.0 / 17.0 | 16.0 / 17.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 5007.5 / 4714.1 | 5007.5 / 4714.1 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **12.6 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 3,518 km (median 1,693 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.6 / 11.0 | 12.6 / 11.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 3517.9 / 1692.6 | 3517.9 / 1692.6 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **9.6 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 3,591 km (median 1,408 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.6 / 6.0 | 9.6 / 6.0 |
| **AS Path Length** | 1.7 / 1.0 | 1.7 / 1.0 |
| **Geographic Distance (km)** | 3591.3 / 1408.1 | 3591.3 / 1408.1 |
| **Countries Traversed** | 1.7 / 1.0 | 1.7 / 1.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 3,324 km (median 1,638 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 8.0 | 10.0 / 8.0 |
| **AS Path Length** | 1.7 / 1.0 | 1.7 / 1.0 |
| **Geographic Distance (km)** | 3324.2 / 1638.4 | 3324.2 / 1638.4 |
| **Countries Traversed** | 1.8 / 2.0 | 1.8 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,312 km (median 5,069 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 10.0 | 10.0 / 10.0 |
| **AS Path Length** | 1.8 / 1.0 | 1.8 / 1.0 |
| **Geographic Distance (km)** | 5311.8 / 5069.4 | 5311.8 / 5069.4 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,845 km (median 4,648 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 9.0 | 9.5 / 9.0 |
| **AS Path Length** | 1.8 / 1.0 | 1.8 / 1.0 |
| **Geographic Distance (km)** | 5845.1 / 4648.5 | 5845.1 / 4648.5 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 3,721 km (median 1,643 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 9.5 | 10.0 / 9.5 |
| **AS Path Length** | 2.0 / 1.0 | 2.0 / 1.0 |
| **Geographic Distance (km)** | 3720.7 / 1642.6 | 3720.7 / 1642.6 |
| **Countries Traversed** | 1.8 / 2.0 | 1.8 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 199 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 199)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 110 |
| mex04 | 0.0% | 0.00 | 89 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 199 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 177 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 177)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 96 |
| mex04 | 0.0% | 0.00 | 81 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 177 | -- |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 766 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 766)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 415 |
| mex04 | 0.0% | 0.00 | 351 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 391 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 8 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 250 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 50 | -- |
| [AS265767](https://asrank.caida.org/asns/265767) | GRUPO INMA S.A | 0.0% | 5 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 10 | -- |
| [AS269934](https://asrank.caida.org/asns/269934) | AIR NETWORK S. DE R. L. DE C.V. | 0.0% | 21 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 31 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 3 / 965 = 0.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.3% of tests cross at least one IXP (3 / 965)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.7% | 0.01 | 450 |
| mex04 | 0.0% | 0.00 | 515 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 17.6% | 17 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (17.6%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 515 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 71 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 196 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 92 | -- |
| [AS269934](https://asrank.caida.org/asns/269934) | AIR NETWORK S. DE R. L. DE C.V. | 0.0% | 52 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 22 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 3 | US | mex01 |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 4 / 694 = 0.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.6% of tests cross at least one IXP (4 / 694)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 1.2% | 0.01 | 346 |
| mex04 | 0.0% | 0.00 | 348 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 40.0% | 10 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (40.0%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 388 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 30 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 185 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 48 | -- |
| [AS269934](https://asrank.caida.org/asns/269934) | AIR NETWORK S. DE R. L. DE C.V. | 0.0% | 23 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 10 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 4 | US | mex01 |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 474 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 474)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 257 |
| mex04 | 0.0% | 0.00 | 217 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 253 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 52 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 2 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 102 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 36 | -- |
| [AS269934](https://asrank.caida.org/asns/269934) | AIR NETWORK S. DE R. L. DE C.V. | 0.0% | 21 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 8 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 5 / 289 = 1.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.7% of tests cross at least one IXP (5 / 289)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 4.3% | 0.04 | 116 |
| mex04 | 0.0% | 0.00 | 158 |
| mia02 | 0.0% | 0.00 | 5 |
| mia04 | 0.0% | 0.00 | 3 |
| mia05 | 0.0% | 0.00 | 7 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 41.7% | 12 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (41.7%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 134 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 9 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 2 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 71 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 44 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 15 | -- |
| [AS269934](https://asrank.caida.org/asns/269934) | AIR NETWORK S. DE R. L. DE C.V. | 0.0% | 1 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 5 | US | mex01 |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 4 / 719 = 0.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.6% of tests cross at least one IXP (4 / 719)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 1.3% | 0.01 | 308 |
| mex04 | 0.0% | 0.00 | 324 |
| mia02 | 0.0% | 0.00 | 27 |
| mia04 | 0.0% | 0.00 | 29 |
| mia05 | 0.0% | 0.00 | 31 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 18.2% | 22 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (18.2%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 314 | -- |
| [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras S. d. | 0.0% | 2 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 43 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 12 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 2 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 13 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 1 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 38 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 38 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 6 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 224 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 4 | US | mex01 |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 10 / 1,153 = 0.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.9% of tests cross at least one IXP (10 / 1,153)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| chs02 | 0.0% | 0.00 | 2 |
| mex01 | 2.1% | 0.02 | 475 |
| mex04 | 0.0% | 0.00 | 488 |
| mia02 | 0.0% | 0.00 | 60 |
| mia04 | 0.0% | 0.00 | 66 |
| mia05 | 0.0% | 0.00 | 62 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 8.4% | 119 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (8.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 8 | -- |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 391 | -- |
| [AS20115](https://asrank.caida.org/asns/20115) | Charter Communications | 0.0% | 2 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 109 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 64 | -- |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | 0.0% | 8 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 9 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 10 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 37 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 63 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 15 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 7 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 302 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 5 | -- |
| [AS273189](https://asrank.caida.org/asns/273189) | CA NETWORK S.A. DE C.V. | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 10 | US | mex01 |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 3 / 1,053 = 0.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.3% of tests cross at least one IXP (3 / 1,053)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.7% | 0.01 | 422 |
| mex04 | 0.0% | 0.00 | 398 |
| mia02 | 0.0% | 0.00 | 83 |
| mia04 | 0.0% | 0.00 | 77 |
| mia05 | 0.0% | 0.00 | 73 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 3.1% | 98 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (3.1%) |
| [AS7727](https://asrank.caida.org/asns/7727) | Hondutel | 0.0% | 4 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 5 | -- |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 292 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 87 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 95 | -- |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | 0.0% | 1 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 2 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 72 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 54 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 109 | -- |
| [AS269729](https://asrank.caida.org/asns/269729) | GRUPO MULTICABLES DE CORTES S.R.L . | 0.0% | 1 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 40 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 7 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 185 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 3 | US | mex01 |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 196 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 196)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 64 |
| mex04 | 0.0% | 0.00 | 80 |
| mia02 | 0.0% | 0.00 | 13 |
| mia04 | 0.0% | 0.00 | 24 |
| mia05 | 0.0% | 0.00 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 23 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 17 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 3 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 22 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 12 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 1 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 2 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 49 | -- |
| [AS269729](https://asrank.caida.org/asns/269729) | GRUPO MULTICABLES DE CORTES S.R.L . | 0.0% | 1 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 3 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 63 | -- |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 9 / 544 = 1.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.7% of tests cross at least one IXP (9 / 544)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 4.2% | 0.04 | 212 |
| mex04 | 0.0% | 0.00 | 199 |
| mia02 | 0.0% | 0.00 | 44 |
| mia04 | 0.0% | 0.00 | 49 |
| mia05 | 0.0% | 0.00 | 40 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 5.2% | 58 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (5.2%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 5.1% | 117 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (5.1%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 16 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 14 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 45 | -- |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | 0.0% | 2 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 8 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 3 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 3 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 26 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 81 | -- |
| [AS269729](https://asrank.caida.org/asns/269729) | GRUPO MULTICABLES DE CORTES S.R.L . | 0.0% | 36 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 8 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 7 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 120 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 6 | US | mex01 |
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 3 | US | mex01 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 30 / 1,169 = 2.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 2.6% of tests cross at least one IXP (30 / 1,169)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 1 |
| bog05 | 0.0% | 0.00 | 1 |
| mex01 | 6.9% | 0.07 | 433 |
| mex04 | 0.0% | 0.00 | 437 |
| mia02 | 0.0% | 0.00 | 100 |
| mia04 | 0.0% | 0.00 | 95 |
| mia05 | 0.0% | 0.00 | 102 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 6.9% | 335 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (6.9%) |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 5.4% | 130 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (5.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 11 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 58 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 113 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 33 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 32 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 2 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 93 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 152 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 43 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 18 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 147 | -- |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 23 | US | mex01 |
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 7 | US | mex01 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 15 / 979 = 1.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.5% of tests cross at least one IXP (15 / 979)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 4.3% | 0.04 | 352 |
| mex04 | 0.0% | 0.00 | 416 |
| mia02 | 0.0% | 0.00 | 85 |
| mia04 | 0.0% | 0.00 | 65 |
| mia05 | 0.0% | 0.00 | 61 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 4.8% | 291 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (4.8%) |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 1.2% | 86 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (1.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 3 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 8 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 29 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 7 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 11 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 103 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 169 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 7 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 265 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 14 | US | mex01 |
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 1 | US | mex01 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 7 / 596 = 1.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.2% of tests cross at least one IXP (7 / 596)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 2.8% | 0.03 | 247 |
| mex04 | 0.0% | 0.00 | 232 |
| mia02 | 0.0% | 0.00 | 35 |
| mia04 | 0.0% | 0.00 | 39 |
| mia05 | 0.0% | 0.00 | 43 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 8.6% | 81 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (8.6%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 241 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 11 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 39 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 4 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 1 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 74 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 74 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 2 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 7 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 62 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 7 | US | mex01 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 19 / 903 = 2.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 2.1% of tests cross at least one IXP (19 / 903)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 5.0% | 0.05 | 380 |
| mex04 | 0.0% | 0.00 | 335 |
| mia02 | 0.0% | 0.00 | 66 |
| mia04 | 0.0% | 0.00 | 63 |
| mia05 | 0.0% | 0.00 | 59 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 18.2% | 88 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (18.2%) |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 3.2% | 95 | [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (3.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 6 | -- |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.0% | 289 | -- |
| [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras S. d. | 0.0% | 1 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 18 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 59 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 33 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 32 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 120 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 24 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 11 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 127 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 16 | US | mex01 |
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 3 | US | mex01 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 5 / 616 = 0.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.8% of tests cross at least one IXP (5 / 616)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 2.2% | 0.02 | 230 |
| mex04 | 0.0% | 0.00 | 182 |
| mia02 | 0.0% | 0.00 | 72 |
| mia04 | 0.0% | 0.00 | 70 |
| mia05 | 0.0% | 0.00 | 62 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 6.5% | 46 | [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) (6.5%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 1.4% | 139 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (1.4%) |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 61 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 32 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 97 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 102 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 45 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 94 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAP of the Americas](https://www.peeringdb.com/search?q=NAP%20of%20the%20Americas) | 3 | US | mex01 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 2 | US | mex01 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 15 / 991 = 1.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.5% of tests cross at least one IXP (15 / 991)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 4.2% | 0.04 | 356 |
| mex04 | 0.0% | 0.00 | 356 |
| mia02 | 0.0% | 0.00 | 113 |
| mia04 | 0.0% | 0.00 | 83 |
| mia05 | 0.0% | 0.00 | 83 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 22.7% | 44 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (22.7%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 2.2% | 225 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (1.3%), [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (0.9%) |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 67 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 130 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 100 | -- |
| [AS64150](https://asrank.caida.org/asns/64150) | PIT HONDURAS S. DE R.L. DE C.V. | 0.0% | 9 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 42 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 16 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 61 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 136 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 44 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 6 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 111 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 13 | US | mex01 |
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 2 | US | mex01 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 8 / 1,062 = 0.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.8% of tests cross at least one IXP (8 / 1,062)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 1.9% | 0.02 | 420 |
| mex04 | 0.0% | 0.00 | 406 |
| mia02 | 0.0% | 0.00 | 90 |
| mia04 | 0.0% | 0.00 | 82 |
| mia05 | 0.0% | 0.00 | 64 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 28.6% | 21 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (23.8%), [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (4.8%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 0.9% | 218 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (0.9%) |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 52 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 93 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 213 | -- |
| [AS64150](https://asrank.caida.org/asns/64150) | PIT HONDURAS S. DE R.L. DE C.V. | 0.0% | 29 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 52 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 5 | -- |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 0.0% | 92 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 103 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 36 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 18 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 102 | -- |
| [AS273189](https://asrank.caida.org/asns/273189) | CA NETWORK S.A. DE C.V. | 0.0% | 28 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 7 | US | mex01 |
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 | US | mex01 |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 148 / 2,776 = 5.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 5.3% of tests cross at least one IXP (148 / 2,776)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 12.9% | 0.13 | 1,149 |
| mex04 | 0.0% | 0.00 | 1,174 |
| mia02 | 0.0% | 0.00 | 141 |
| mia04 | 0.0% | 0.00 | 158 |
| mia05 | 0.0% | 0.00 | 154 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS272916](https://asrank.caida.org/asns/272916) | CAVISAR S. DE R.L. | 50.0% | 2 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (50.0%) |
| [AS20299](https://asrank.caida.org/asns/20299) | Newcom Limited | 44.3% | 70 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (44.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 38.7% | 119 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (38.7%) |
| [AS267761](https://asrank.caida.org/asns/267761) | Onda Network S de R.L | 10.0% | 10 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (10.0%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 6.8% | 891 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (6.7%), [Any2West](https://www.peeringdb.com/search?q=Any2West) (0.1%) |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 4.5% | 178 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (4.5%), [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (2.8%) |
| [AS7727](https://asrank.caida.org/asns/7727) | Hondutel | 0.0% | 222 | -- |
| [AS23383](https://asrank.caida.org/asns/23383) | METRORED S.A. DE C.V. | 0.0% | 2 | -- |
| [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras S. d. | 0.0% | 46 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 217 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 125 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 249 | -- |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | 0.0% | 81 | -- |
| [AS64150](https://asrank.caida.org/asns/64150) | PIT HONDURAS S. DE R.L. DE C.V. | 0.0% | 12 | -- |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 0.0% | 48 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 148 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 18 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 105 | -- |
| [AS265735](https://asrank.caida.org/asns/265735) | Max.TV Cable Service Inc. S.A. | 0.0% | 15 | -- |
| [AS265767](https://asrank.caida.org/asns/265767) | GRUPO INMA S.A | 0.0% | 12 | -- |
| [AS267803](https://asrank.caida.org/asns/267803) | TEVISAT TELA S.A. | 0.0% | 1 | -- |
| [AS269729](https://asrank.caida.org/asns/269729) | GRUPO MULTICABLES DE CORTES S.R.L . | 0.0% | 1 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 38 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 15 | -- |
| [AS269960](https://asrank.caida.org/asns/269960) | INNOVA SOLUTIONS S.A. DE C.V. | 0.0% | 1 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 87 | -- |
| [AS273189](https://asrank.caida.org/asns/273189) | CA NETWORK S.A. DE C.V. | 0.0% | 63 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 147 | US | mex01 |
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 5 | US | mex01 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 1 | US | mex01 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 524 / 7,031 = 7.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 7.5% of tests cross at least one IXP (524 / 7,031)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 20.0% | 0.20 | 2,617 |
| mex04 | 0.0% | 0.00 | 2,795 |
| mia02 | 0.0% | 0.00 | 553 |
| mia04 | 0.0% | 0.00 | 514 |
| mia05 | 0.0% | 0.00 | 552 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS272916](https://asrank.caida.org/asns/272916) | CAVISAR S. DE R.L. | **64.7%** | 17 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (64.7%) |
| [AS20299](https://asrank.caida.org/asns/20299) | Newcom Limited | 42.5% | 200 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (42.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 34.3% | 913 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (34.3%) |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 15.9% | 63 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (15.9%) |
| [AS267761](https://asrank.caida.org/asns/267761) | Onda Network S de R.L | 10.7% | 28 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (10.7%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 4.0% | 2,503 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (4.0%) |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 1.1% | 270 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (1.1%), [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (0.7%) |
| [AS7727](https://asrank.caida.org/asns/7727) | Hondutel | 0.0% | 167 | -- |
| [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras S. d. | 0.0% | 56 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 339 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 559 | -- |
| [AS28088](https://asrank.caida.org/asns/28088) | Inversiones Apolo S.A. de C.V. | 0.0% | 6 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 687 | -- |
| [AS52422](https://asrank.caida.org/asns/52422) | Velco Globalnetwork | 0.0% | 5 | -- |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | 0.0% | 612 | -- |
| [AS64150](https://asrank.caida.org/asns/64150) | PIT HONDURAS S. DE R.L. DE C.V. | 0.0% | 6 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 80 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 7 | -- |
| [AS263686](https://asrank.caida.org/asns/263686) | INET Communication | 0.0% | 6 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 247 | -- |
| [AS265735](https://asrank.caida.org/asns/265735) | Max.TV Cable Service Inc. S.A. | 0.0% | 20 | -- |
| [AS267803](https://asrank.caida.org/asns/267803) | TEVISAT TELA S.A. | 0.0% | 24 | -- |
| [AS269729](https://asrank.caida.org/asns/269729) | GRUPO MULTICABLES DE CORTES S.R.L . | 0.0% | 4 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 33 | -- |
| [AS269919](https://asrank.caida.org/asns/269919) | HONDUVISION SRL | 0.0% | 7 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 127 | -- |
| [AS272056](https://asrank.caida.org/asns/272056) | PALNETS S. de R.L | 0.0% | 21 | -- |
| [AS273189](https://asrank.caida.org/asns/273189) | CA NETWORK S.A. DE C.V. | 0.0% | 24 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 524 | US | mex01 |
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 2 | US | mex01 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 670 / 8,702 = 7.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 7.7% of tests cross at least one IXP (670 / 8,702)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dfw02 | 0.0% | 0.00 | 4 |
| dfw03 | 0.0% | 0.00 | 4 |
| dfw08 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 2 |
| dfw396982 | 0.0% | 0.00 | 1 |
| lga04 | 0.0% | 0.00 | 2 |
| lga05 | 0.0% | 0.00 | 1 |
| lga06 | 0.0% | 0.00 | 4 |
| lga08 | 0.0% | 0.00 | 2 |
| mex01 | 20.6% | 0.21 | 3,252 |
| mex04 | 0.0% | 0.00 | 3,240 |
| mia02 | 0.0% | 0.00 | 747 |
| mia04 | 0.0% | 0.00 | 710 |
| mia05 | 0.0% | 0.00 | 732 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 39.6% | 994 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (39.6%) |
| [AS271971](https://asrank.caida.org/asns/271971) | CABLE SATELITE S.DE R.L. DE C.V. | 33.3% | 3 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (33.3%) |
| [AS20299](https://asrank.caida.org/asns/20299) | Newcom Limited | 32.8% | 375 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (32.8%) |
| [AS262146](https://asrank.caida.org/asns/262146) | Datos | 16.0% | 81 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (16.0%) |
| [AS263725](https://asrank.caida.org/asns/263725) | MULTICABLE DE HONDURAS | 4.5% | 550 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (4.5%), [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (4.5%) |
| [AS14754](https://asrank.caida.org/asns/14754) | Telgua | 4.4% | 2,582 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (4.4%) |
| [AS7727](https://asrank.caida.org/asns/7727) | Hondutel | 0.0% | 93 | -- |
| [AS23383](https://asrank.caida.org/asns/23383) | METRORED S.A. DE C.V. | 0.0% | 13 | -- |
| [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras S. d. | 0.0% | 76 | -- |
| [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | 0.0% | 383 | -- |
| [AS27923](https://asrank.caida.org/asns/27923) | TEVISAT, S.A. | 0.0% | 606 | -- |
| [AS28088](https://asrank.caida.org/asns/28088) | Inversiones Apolo S.A. de C.V. | 0.0% | 8 | -- |
| [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | 0.0% | 967 | -- |
| [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | 0.0% | 1,068 | -- |
| [AS64150](https://asrank.caida.org/asns/64150) | PIT HONDURAS S. DE R.L. DE C.V. | 0.0% | 10 | -- |
| [AS262234](https://asrank.caida.org/asns/262234) | ASOCIACION DE SERVICIO DE INTERNET. | 0.0% | 55 | -- |
| [AS262262](https://asrank.caida.org/asns/262262) | METRONET | 0.0% | 20 | -- |
| [AS263686](https://asrank.caida.org/asns/263686) | INET Communication | 0.0% | 65 | -- |
| [AS264847](https://asrank.caida.org/asns/264847) | ENRED S.DE.R.L | 0.0% | 316 | -- |
| [AS265735](https://asrank.caida.org/asns/265735) | Max.TV Cable Service Inc. S.A. | 0.0% | 32 | -- |
| [AS265767](https://asrank.caida.org/asns/265767) | GRUPO INMA S.A | 0.0% | 2 | -- |
| [AS267761](https://asrank.caida.org/asns/267761) | Onda Network S de R.L | 0.0% | 116 | -- |
| [AS267803](https://asrank.caida.org/asns/267803) | TEVISAT TELA S.A. | 0.0% | 16 | -- |
| [AS269780](https://asrank.caida.org/asns/269780) | INTESA S. DE R.L. | 0.0% | 42 | -- |
| [AS269973](https://asrank.caida.org/asns/269973) | OLANCHO NET S.R.L. DE C.V. | 0.0% | 14 | -- |
| [AS271781](https://asrank.caida.org/asns/271781) | TELECOMUNICACIONES DE MARCALA, SOC. | 0.0% | 137 | -- |
| [AS272056](https://asrank.caida.org/asns/272056) | PALNETS S. de R.L | 0.0% | 34 | -- |
| [AS272916](https://asrank.caida.org/asns/272916) | CAVISAR S. DE R.L. | 0.0% | 4 | -- |
| [AS273189](https://asrank.caida.org/asns/273189) | CA NETWORK S.A. DE C.V. | 0.0% | 40 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 670 | US | mex01 |
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 25 | US | mex01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025


### February 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 199 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 199 |

### March 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 177 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 177 |

### April 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 766 |
| GT | 20.8% | 159 |
| SV | 11.2% | 86 |
| ES | 7.0% | 54 |
| RU | 6.9% | 53 |
| CA | 1.7% | 13 |
| PA | 1.6% | 12 |
| AT | 0.7% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 766 |
| ES | 12.0% | 92 |
| SE | 8.5% | 65 |
| FR | 1.3% | 10 |
| PA | 0.7% | 5 |

### May 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 965 |
| RU | 11.2% | 108 |
| GT | 11.1% | 107 |
| SV | 8.7% | 84 |
| ES | 6.6% | 64 |
| CA | 3.3% | 32 |
| IT | 2.8% | 27 |
| AT | 1.9% | 18 |
| PA | 1.2% | 12 |
| SG | 1.0% | 10 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 965 |
| ES | 14.4% | 139 |
| SE | 8.7% | 84 |

### June 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 694 |
| GT | 29.4% | 204 |
| ES | 8.5% | 59 |
| JM | 1.4% | 10 |
| PA | 1.0% | 7 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 694 |
| ES | 15.1% | 105 |
| SE | 6.1% | 42 |
| IT | 2.3% | 16 |
| PA | 2.3% | 16 |

### July 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 474 |
| GT | 14.1% | 67 |
| ES | 11.2% | 53 |
| PA | 1.7% | 8 |
| CA | 0.8% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 474 |
| ES | 16.2% | 77 |
| SE | 7.6% | 36 |
| IT | 1.7% | 8 |
| PA | 1.7% | 8 |

### August 2025

By IP geolocation, **US** is the dominant transit country, appearing in 94.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.8% **DOMINANT** | 274 |
| GT | 16.6% | 48 |
| ES | 11.4% | 33 |
| GB | 0.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.8% **DOMINANT** | 274 |
| SE | 18.7% | 54 |
| ES | 11.4% | 33 |
| NL | 1.0% | 3 |

### September 2025

By IP geolocation, **US** is the dominant transit country, appearing in 87.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 87.9% **DOMINANT** | 632 |
| ES | 1.9% | 14 |
| GT | 1.8% | 13 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 87.9% **DOMINANT** | 632 |
| IT | 16.7% | 120 |
| SE | 8.2% | 59 |
| NL | 2.1% | 15 |
| ES | 1.9% | 14 |
| GT | 0.4% | 3 |

### October 2025

By IP geolocation, **US** is the dominant transit country, appearing in 83.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 83.4% **DOMINANT** | 962 |
| GT | 3.8% | 44 |
| ES | 1.6% | 18 |
| DE | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 83.5% **DOMINANT** | 963 |
| IT | 13.4% | 154 |
| SE | 10.7% | 123 |
| ES | 3.4% | 39 |
| PA | 1.0% | 12 |
| NL | 0.9% | 10 |
| GT | 0.6% | 7 |

### November 2025

By IP geolocation, **US** is the dominant transit country, appearing in 77.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 77.9% **DOMINANT** | 820 |
| ES | 5.7% | 60 |
| GT | 5.5% | 58 |
| SE | 0.3% | 3 |
| DE | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 77.9% **DOMINANT** | 820 |
| SE | 18.5% | 195 |
| IT | 8.9% | 94 |
| ES | 6.3% | 66 |
| NL | 1.9% | 20 |
| GT | 0.7% | 7 |
| FR | 0.2% | 2 |
| PA | 0.2% | 2 |

### December 2025

By IP geolocation, **US** is the dominant transit country, appearing in 73.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 73.5% **DOMINANT** | 144 |
| GT | 5.6% | 11 |
| ES | 4.6% | 9 |
| DE | 1.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 73.5% **DOMINANT** | 144 |
| IT | 20.4% | 40 |
| SE | 13.8% | 27 |
| NL | 12.2% | 24 |
| ES | 8.7% | 17 |
| PA | 0.5% | 1 |

### January 2026

By IP geolocation, **US** is the dominant transit country, appearing in 62.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 62.1% **DOMINANT** | 338 |
| GT | 2.0% | 11 |
| ES | 1.8% | 10 |
| SV | 0.4% | 2 |
| DE | 0.4% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 75.6% **DOMINANT** | 411 |
| SE | 18.0% | 98 |
| IT | 10.5% | 57 |
| PA | 8.8% | 48 |
| GT | 3.3% | 18 |
| NL | 2.4% | 13 |
| ES | 2.0% | 11 |

### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 54.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 54.7% **DOMINANT** | 640 |
| GT | 3.8% | 44 |
| ES | 1.5% | 18 |
| CO | 0.3% | 3 |
| DE | 0.2% | 2 |
| PA | 0.2% | 2 |
| MX | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 74.4% **DOMINANT** | 870 |
| SE | 20.0% | 234 |
| IT | 5.8% | 68 |
| GT | 3.9% | 46 |
| ES | 2.3% | 27 |
| PA | 1.0% | 12 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 56.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 56.8% **DOMINANT** | 556 |
| CO | 0.8% | 8 |
| GT | 0.3% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 78.4% **DOMINANT** | 768 |
| SE | 19.6% | 192 |
| IT | 6.0% | 59 |
| GT | 2.3% | 23 |
| PA | 0.2% | 2 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 79.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 79.9% **DOMINANT** | 476 |
| GT | 1.5% | 9 |
| ES | 1.5% | 9 |
| DE | 0.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 80.4% **DOMINANT** | 479 |
| SE | 21.3% | 127 |
| IT | 11.7% | 70 |
| GT | 2.2% | 13 |
| ES | 1.5% | 9 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 79.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 79.1% **DOMINANT** | 714 |
| GT | 2.3% | 21 |
| ES | 2.1% | 19 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 79.2% **DOMINANT** | 715 |
| SE | 20.0% | 181 |
| IT | 9.3% | 84 |
| ES | 2.1% | 19 |
| GT | 0.2% | 2 |
| PA | 0.1% | 1 |

### June 2026

By IP geolocation, **US** is the most common transit country (48.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 48.1% | 296 |
| GT | 2.1% | 13 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 66.9% **DOMINANT** | 412 |
| SE | 23.9% | 147 |
| IT | 3.1% | 19 |
| GT | 1.0% | 6 |
| HK | 0.2% | 1 |

### July 2026

By IP geolocation, **US** is the most common transit country (37.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 37.7% | 374 |
| GT | 5.4% | 54 |
| NI | 2.1% | 21 |
| SG | 1.5% | 15 |
| SV | 1.4% | 14 |
| ES | 0.4% | 4 |
| PA | 0.3% | 3 |
| SE | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 71.8% **DOMINANT** | 712 |
| SE | 11.0% | 109 |
| ES | 6.6% | 65 |
| NL | 3.4% | 34 |
| GT | 1.2% | 12 |
| IT | 1.0% | 10 |

### August 2026

By IP geolocation, **US** is the most common transit country (39.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 39.2% | 416 |
| GT | 5.2% | 55 |
| PA | 1.0% | 11 |
| SV | 0.6% | 6 |
| SG | 0.5% | 5 |
| NI | 0.3% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 77.8% **DOMINANT** | 826 |
| SE | 6.9% | 73 |
| NL | 4.0% | 42 |
| ES | 3.5% | 37 |
| IT | 3.0% | 32 |
| GT | 0.5% | 5 |
| PA | 0.4% | 4 |

### September 2026

By IP geolocation, **US** is the most common transit country (47.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 47.7% | 1,323 |
| ES | 3.0% | 84 |
| GT | 3.0% | 82 |
| PA | 1.1% | 30 |
| SG | 0.4% | 10 |
| SV | 0.1% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 83.7% **DOMINANT** | 2,323 |
| IT | 7.7% | 215 |
| ES | 6.2% | 171 |
| SE | 5.7% | 157 |
| GT | 4.8% | 132 |
| PA | 3.7% | 104 |
| NL | 1.5% | 42 |

### October 2026

By IP geolocation, **US** is the most common transit country (47.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 47.7% | 3,357 |
| ES | 10.0% | 703 |
| GT | 4.5% | 313 |
| SV | 0.8% | 57 |
| PA | 0.2% | 11 |
| DE | 0.0% | 3 |
| IT | 0.0% | 1 |
| PE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 77.0% **DOMINANT** | 5,412 |
| ES | 14.2% | 1,000 |
| IT | 8.0% | 561 |
| PA | 7.3% | 512 |
| SE | 5.0% | 352 |
| NL | 1.4% | 99 |
| GT | 1.2% | 87 |
| GB | 0.0% | 2 |
| FR | 0.0% | 1 |

### November 2026

By IP geolocation, **US** is the most common transit country (44.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 44.9% | 3,911 |
| GT | 4.7% | 410 |
| BS | 0.2% | 19 |
| PA | 0.2% | 16 |
| DE | 0.1% | 8 |
| CR | 0.1% | 5 |
| SV | 0.0% | 2 |
| CA | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 74.6% **DOMINANT** | 6,492 |
| ES | 13.1% | 1,136 |
| PA | 10.9% | 945 |
| IT | 10.4% | 902 |
| SE | 5.6% | 485 |
| GT | 3.9% | 338 |
| NL | 1.0% | 88 |
| GB | 0.4% | 35 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from HN is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### February 2025

199 of 199 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 100.0% | 199 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 100.0% | 199 |
| US → MX | 100.0% | 199 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 199 | 1 | HN (100%) *(first hop)* | -- |
| MX | 199 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

177 of 177 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 100.0% | 177 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 100.0% | 177 |
| US → MX | 100.0% | 177 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 177 | 1 | HN (100%) *(first hop)* | -- |
| MX | 177 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

766 of 766 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 59.4% | 455 |
| `HN -> GT -> US -> MX` | 19.1% | 146 |
| `HN -> SV -> ES -> US -> MX` | 6.7% | 51 |
| `HN -> RU -> US -> MX` | 5.6% | 43 |
| `HN -> SV -> US -> MX` | 4.6% | 35 |
| `HN -> PA -> US -> MX` | 1.6% | 12 |
| `HN -> US -> CA -> MX` | 1.0% | 8 |
| `HN -> GT -> RU -> US -> MX` | 0.7% | 5 |
| `HN -> GT -> US -> ES -> MX` | 0.4% | 3 |
| `HN -> GT -> US -> RU -> MX` | 0.4% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 97.5% | 747 |
| HN → US | 60.6% | 464 |
| HN → GT | 20.8% | 159 |
| GT → US | 20.1% | 154 |
| HN → SV | 11.2% | 86 |
| SV → ES | 6.7% | 51 |
| ES → US | 6.7% | 51 |
| RU → US | 6.5% | 50 |
| HN → RU | 5.9% | 45 |
| SV → US | 4.6% | 35 |
| CA → MX | 1.7% | 13 |
| HN → PA | 1.6% | 12 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 766 | 6 | HN (61%) *(first hop)* | -- |
| MX | 766 | 4 | US (98%) **gated** | US |
| GT | 159 | 1 | HN (100%) *(first hop)* | -- |
| SV | 86 | 1 | HN (100%) *(first hop)* | -- |
| ES | 54 | 2 | SV (94%) **gated** | -- |
| RU | 53 | 3 | HN (85%) *(first hop)* | -- |
| CA | 13 | 2 | US (62%) | US |
| PA | 12 | 1 | HN (100%) *(first hop)* | -- |
| AT | 5 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (98%), **ES** behind **SV** (94%), **AT** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

965 of 965 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 63.5% | 613 |
| `HN -> RU -> US -> MX` | 7.8% | 75 |
| `HN -> SV -> US -> MX` | 5.6% | 54 |
| `HN -> GT -> US -> MX` | 4.8% | 46 |
| `HN -> SV -> ES -> US -> MX` | 3.1% | 30 |
| `HN -> IT -> US -> MX` | 2.8% | 27 |
| `HN -> GT -> US -> ES -> MX` | 2.8% | 27 |
| `HN -> GT -> US -> RU -> MX` | 1.6% | 15 |
| `HN -> US -> CA -> MX` | 1.3% | 13 |
| `HN -> US -> AT -> CA -> MX` | 1.2% | 12 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 90.4% | 872 |
| HN → US | 68.1% | 657 |
| HN → GT | 11.1% | 107 |
| GT → US | 9.5% | 92 |
| RU → US | 8.7% | 84 |
| HN → SV | 8.7% | 84 |
| HN → RU | 8.1% | 78 |
| SV → US | 5.6% | 54 |
| ES → US | 3.8% | 37 |
| CA → MX | 3.3% | 32 |
| SV → ES | 3.1% | 30 |
| HN → IT | 2.8% | 27 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 965 | 8 | HN (68%) *(first hop)* | -- |
| MX | 965 | 5 | US (90%) **gated** | US |
| RU | 108 | 3 | HN (72%) *(first hop)* | -- |
| GT | 107 | 1 | HN (100%) *(first hop)* | -- |
| SV | 84 | 1 | HN (100%) *(first hop)* | -- |
| ES | 64 | 3 | SV (47%) | -- |
| CA | 32 | 2 | US (53%) | US |
| IT | 27 | 1 | HN (100%) *(first hop)* | -- |
| AT | 18 | 1 | US (100%) **gated** | US |
| PA | 12 | 1 | HN (100%) *(first hop)* | -- |
| SG | 10 | 2 | US (70%) | US |
| JM | 2 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **MX** behind **US** (90%), **AT** behind **US** (100%), **JM** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

694 of 694 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 69.6% | 483 |
| `HN -> GT -> US -> MX` | 19.5% | 135 |
| `HN -> GT -> ES -> US -> MX` | 7.3% | 51 |
| `HN -> GT -> JM -> US -> MX` | 1.4% | 10 |
| `HN -> GT -> US -> ES -> MX` | 1.2% | 8 |
| `HN -> PA -> US -> MX` | 1.0% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 98.8% | 686 |
| HN → US | 69.6% | 483 |
| HN → GT | 29.4% | 204 |
| GT → US | 20.6% | 143 |
| GT → ES | 7.3% | 51 |
| ES → US | 7.3% | 51 |
| GT → JM | 1.4% | 10 |
| JM → US | 1.4% | 10 |
| US → ES | 1.2% | 8 |
| ES → MX | 1.2% | 8 |
| HN → PA | 1.0% | 7 |
| PA → US | 1.0% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 694 | 5 | HN (70%) *(first hop)* | -- |
| MX | 694 | 2 | US (99%) **gated** | US |
| GT | 204 | 1 | HN (100%) *(first hop)* | -- |
| ES | 59 | 2 | GT (86%) **gated** | GT |
| JM | 10 | 1 | GT (100%) **gated** | GT |
| PA | 7 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%), **ES** behind **GT** (86%), **JM** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

474 of 474 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 79.3% | 376 |
| `HN -> GT -> US -> MX` | 7.0% | 33 |
| `HN -> GT -> ES -> US -> MX` | 5.1% | 24 |
| `HN -> US -> ES -> MX` | 3.2% | 15 |
| `HN -> GT -> US -> ES -> MX` | 1.9% | 9 |
| `HN -> PA -> US -> MX` | 1.7% | 8 |
| `HN -> ES -> US -> MX` | 0.8% | 4 |
| `HN -> US -> CA -> MX` | 0.8% | 4 |
| `HN -> ES -> GT -> US -> MX` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 94.1% | 446 |
| HN → US | 83.3% | 395 |
| HN → GT | 13.9% | 66 |
| GT → US | 9.1% | 43 |
| ES → US | 5.9% | 28 |
| GT → ES | 5.1% | 24 |
| US → ES | 5.1% | 24 |
| ES → MX | 5.1% | 24 |
| HN → PA | 1.7% | 8 |
| PA → US | 1.7% | 8 |
| HN → ES | 1.1% | 5 |
| US → CA | 0.8% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 474 | 4 | HN (83%) *(first hop)* | -- |
| MX | 474 | 3 | US (94%) **gated** | US |
| GT | 67 | 2 | HN (99%) *(first hop)* | -- |
| ES | 53 | 3 | GT (45%) | -- |
| PA | 8 | 1 | HN (100%) *(first hop)* | -- |
| CA | 4 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (94%), **CA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

289 of 289 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 77.2% | 223 |
| `HN -> GT -> ES -> US -> MX` | 10.4% | 30 |
| `HN -> GT -> US -> MX` | 5.9% | 17 |
| `HN -> US` | 4.8% | 14 |
| `HN -> ES -> US -> MX` | 1.0% | 3 |
| `HN -> US -> GB -> MX` | 0.3% | 1 |
| `HN -> GT -> US` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 94.5% | 273 |
| HN → US | 82.4% | 238 |
| HN → GT | 16.6% | 48 |
| ES → US | 11.4% | 33 |
| GT → ES | 10.4% | 30 |
| GT → US | 6.2% | 18 |
| HN → ES | 1.0% | 3 |
| US → GB | 0.3% | 1 |
| GB → MX | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 289 | 3 | HN (82%) *(first hop)* | -- |
| MX | 274 | 2 | US (100%) **gated** | US |
| GT | 48 | 1 | HN (100%) *(first hop)* | -- |
| ES | 33 | 2 | GT (91%) **gated** | -- |
| GB | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (100%), **ES** behind **GT** (91%), **GB** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

719 of 719 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 85.0% | 611 |
| `HN -> US` | 12.1% | 87 |
| `HN -> US -> ES -> MX` | 1.1% | 8 |
| `HN -> GT -> US -> MX` | 1.0% | 7 |
| `HN -> GT -> ES -> US -> MX` | 0.8% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 98.2% | 706 |
| US → MX | 86.8% | 624 |
| HN → GT | 1.8% | 13 |
| US → ES | 1.1% | 8 |
| ES → MX | 1.1% | 8 |
| GT → US | 1.0% | 7 |
| GT → ES | 0.8% | 6 |
| ES → US | 0.8% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 719 | 3 | HN (98%) *(first hop)* | -- |
| MX | 632 | 2 | US (99%) **gated** | US |
| ES | 14 | 2 | US (57%) | -- |
| GT | 13 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

1,153 of 1,153 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 79.5% | 917 |
| `HN -> US` | 16.5% | 190 |
| `HN -> GT -> US -> MX` | 2.3% | 26 |
| `HN -> GT -> ES -> US -> MX` | 1.6% | 18 |
| `HN -> MX` | 0.1% | 1 |
| `HN -> DE -> US -> MX` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 96.0% | 1,107 |
| US → MX | 83.4% | 962 |
| HN → GT | 3.8% | 44 |
| GT → US | 2.3% | 26 |
| GT → ES | 1.6% | 18 |
| ES → US | 1.6% | 18 |
| HN → MX | 0.1% | 1 |
| HN → DE | 0.1% | 1 |
| DE → US | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,152 | 4 | HN (96%) *(first hop)* | -- |
| MX | 963 | 2 | US (100%) **gated** | -- |
| GT | 44 | 1 | HN (100%) *(first hop)* | -- |
| ES | 18 | 1 | GT (100%) **gated** | GT |
| DE | 1 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (100%), **ES** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

1,053 of 1,053 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 71.4% | 752 |
| `HN -> US` | 21.9% | 231 |
| `HN -> GT -> ES -> US -> MX` | 2.7% | 28 |
| `HN -> ES -> GT -> US -> MX` | 2.2% | 23 |
| `HN -> GT -> US -> MX` | 0.5% | 5 |
| `HN -> US -> ES -> MX` | 0.5% | 5 |
| `HN -> SE -> US -> MX` | 0.3% | 3 |
| `HN -> ES -> US -> MX` | 0.3% | 3 |
| `HN -> GT -> US` | 0.1% | 1 |
| `HN -> ES -> GT -> US` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 93.8% | 988 |
| US → MX | 77.4% | 815 |
| HN → GT | 3.2% | 34 |
| ES → US | 2.9% | 31 |
| GT → US | 2.8% | 30 |
| GT → ES | 2.7% | 28 |
| HN → ES | 2.6% | 27 |
| ES → GT | 2.3% | 24 |
| US → ES | 0.5% | 5 |
| ES → MX | 0.5% | 5 |
| HN → SE | 0.3% | 3 |
| SE → US | 0.3% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,053 | 5 | HN (94%) *(first hop)* | -- |
| MX | 820 | 2 | US (99%) **gated** | US |
| ES | 60 | 3 | GT (47%) | -- |
| GT | 58 | 2 | HN (59%) *(first hop)* | -- |
| SE | 3 | 1 | HN (100%) *(first hop)* | -- |
| DE | 1 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

196 of 196 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 63.8% | 125 |
| `HN -> US` | 26.5% | 52 |
| `HN -> GT -> US -> MX` | 4.1% | 8 |
| `HN -> ES -> US -> MX` | 3.1% | 6 |
| `HN -> GT -> ES -> US -> MX` | 1.0% | 2 |
| `HN -> DE -> US -> MX` | 1.0% | 2 |
| `HN -> ES -> GT -> US -> MX` | 0.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 90.3% | 177 |
| US → MX | 73.5% | 144 |
| HN → GT | 5.1% | 10 |
| GT → US | 4.6% | 9 |
| ES → US | 4.1% | 8 |
| HN → ES | 3.6% | 7 |
| GT → ES | 1.0% | 2 |
| HN → DE | 1.0% | 2 |
| DE → US | 1.0% | 2 |
| ES → GT | 0.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 196 | 4 | HN (90%) *(first hop)* | -- |
| MX | 144 | 1 | US (100%) **gated** | US |
| GT | 11 | 2 | HN (91%) *(first hop)* | -- |
| ES | 9 | 2 | HN (78%) *(first hop)* | -- |
| DE | 2 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

544 of 544 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 58.5% | 318 |
| `HN -> US` | 24.4% | 133 |
| `HN -> MX` | 13.4% | 73 |
| `HN -> GT -> US -> MX` | 1.1% | 6 |
| `HN -> US -> ES -> MX` | 1.1% | 6 |
| `HN -> SV -> GT -> US -> MX` | 0.4% | 2 |
| `HN -> ES -> GT -> US -> MX` | 0.4% | 2 |
| `HN -> DE -> US -> MX` | 0.4% | 2 |
| `HN -> GT -> ES -> US -> MX` | 0.2% | 1 |
| `HN -> ES -> US -> MX` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 84.0% | 457 |
| US → MX | 61.0% | 332 |
| HN → MX | 13.4% | 73 |
| GT → US | 1.8% | 10 |
| HN → GT | 1.3% | 7 |
| US → ES | 1.1% | 6 |
| ES → MX | 1.1% | 6 |
| HN → ES | 0.6% | 3 |
| HN → SV | 0.4% | 2 |
| SV → GT | 0.4% | 2 |
| ES → US | 0.4% | 2 |
| ES → GT | 0.4% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 471 | 4 | HN (97%) *(first hop)* | -- |
| MX | 411 | 3 | US (81%) **gated** | -- |
| GT | 11 | 3 | HN (64%) *(first hop)* | -- |
| ES | 10 | 3 | US (60%) | -- |
| SV | 2 | 1 | HN (100%) *(first hop)* | -- |
| DE | 2 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (81%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

1,169 of 1,169 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 50.3% | 588 |
| `HN -> US` | 25.4% | 297 |
| `HN -> MX` | 19.8% | 232 |
| `HN -> GT -> US -> MX` | 2.1% | 25 |
| `HN -> GT -> ES -> US -> MX` | 1.0% | 12 |
| `HN -> ES -> GT -> US -> MX` | 0.5% | 6 |
| `HN -> US -> CO -> MX` | 0.3% | 3 |
| `HN -> DE -> US -> MX` | 0.2% | 2 |
| `HN -> PA -> US -> MX` | 0.2% | 2 |
| `HN -> GT -> US -> CO` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 76.0% | 888 |
| US → MX | 54.3% | 635 |
| HN → MX | 19.9% | 233 |
| HN → GT | 3.3% | 38 |
| GT → US | 2.7% | 32 |
| GT → ES | 1.0% | 12 |
| ES → US | 1.0% | 12 |
| HN → ES | 0.5% | 6 |
| ES → GT | 0.5% | 6 |
| US → CO | 0.4% | 5 |
| CO → MX | 0.3% | 3 |
| HN → DE | 0.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 937 | 6 | HN (95%) *(first hop)* | -- |
| MX | 871 | 3 | US (73%) | -- |
| GT | 44 | 2 | HN (86%) *(first hop)* | -- |
| ES | 18 | 2 | GT (67%) | -- |
| CO | 5 | 1 | US (100%) **gated** | US |
| DE | 2 | 1 | HN (100%) *(first hop)* | -- |
| PA | 2 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

979 of 979 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 55.7% | 545 |
| `HN -> MX` | 21.7% | 212 |
| `HN -> US` | 21.6% | 211 |
| `HN -> US -> CO -> MX` | 0.5% | 5 |
| `HN -> CO -> US -> MX` | 0.3% | 3 |
| `HN -> GT -> US -> MX` | 0.3% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 77.7% | 761 |
| US → MX | 56.3% | 551 |
| HN → MX | 21.7% | 212 |
| US → CO | 0.5% | 5 |
| CO → MX | 0.5% | 5 |
| HN → CO | 0.3% | 3 |
| CO → US | 0.3% | 3 |
| HN → GT | 0.3% | 3 |
| GT → US | 0.3% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 768 | 3 | US (72%) | -- |
| US | 767 | 3 | HN (99%) *(first hop)* | -- |
| CO | 8 | 2 | US (62%) | -- |
| GT | 3 | 1 | HN (100%) *(first hop)* | -- |


### April 2026

596 of 596 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 78.2% | 466 |
| `HN -> US` | 18.8% | 112 |
| `HN -> GT -> US -> MX` | 0.8% | 5 |
| `HN -> ES -> US` | 0.8% | 5 |
| `HN -> GT -> ES -> US -> MX` | 0.7% | 4 |
| `HN -> MX` | 0.5% | 3 |
| `HN -> DE -> US -> MX` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 97.0% | 578 |
| US → MX | 79.9% | 476 |
| HN → GT | 1.5% | 9 |
| ES → US | 1.5% | 9 |
| GT → US | 0.8% | 5 |
| HN → ES | 0.8% | 5 |
| GT → ES | 0.7% | 4 |
| HN → MX | 0.5% | 3 |
| HN → DE | 0.2% | 1 |
| DE → US | 0.2% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 593 | 4 | HN (97%) *(first hop)* | -- |
| MX | 479 | 2 | US (99%) **gated** | -- |
| GT | 9 | 1 | HN (100%) *(first hop)* | -- |
| ES | 9 | 2 | HN (56%) *(first hop)* | -- |
| DE | 1 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

903 of 903 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 76.7% | 693 |
| `HN -> US` | 20.8% | 188 |
| `HN -> GT -> ES -> US -> MX` | 2.1% | 19 |
| `HN -> GT -> US -> MX` | 0.2% | 2 |
| `HN -> MX` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 97.6% | 881 |
| US → MX | 79.1% | 714 |
| HN → GT | 2.3% | 21 |
| GT → ES | 2.1% | 19 |
| ES → US | 2.1% | 19 |
| GT → US | 0.2% | 2 |
| HN → MX | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 902 | 3 | HN (98%) *(first hop)* | -- |
| MX | 715 | 2 | US (100%) **gated** | -- |
| GT | 21 | 1 | HN (100%) *(first hop)* | -- |
| ES | 19 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **MX** behind **US** (100%), **ES** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

616 of 616 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 45.9% | 283 |
| `HN -> US` | 33.1% | 204 |
| `HN -> MX` | 18.8% | 116 |
| `HN -> GT -> US -> MX` | 2.1% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 79.1% | 487 |
| US → MX | 48.1% | 296 |
| HN → MX | 18.8% | 116 |
| HN → GT | 2.1% | 13 |
| GT → US | 2.1% | 13 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 500 | 2 | HN (97%) *(first hop)* | -- |
| MX | 412 | 2 | US (72%) | -- |
| GT | 13 | 1 | HN (100%) *(first hop)* | -- |


### July 2026

991 of 991 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> MX` | 34.1% | 338 |
| `HN -> US -> MX` | 28.3% | 280 |
| `HN -> US` | 27.5% | 273 |
| `HN -> GT -> US -> MX` | 4.5% | 45 |
| `HN -> SV -> US -> MX` | 1.4% | 14 |
| `HN -> US -> SG -> MX` | 1.2% | 12 |
| `HN -> NI -> US` | 0.6% | 6 |
| `HN -> NI -> US -> MX` | 0.6% | 6 |
| `HN -> GT -> NI -> US -> MX` | 0.3% | 3 |
| `HN -> GT -> US -> SG -> MX` | 0.3% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 57.7% | 572 |
| US → MX | 35.4% | 351 |
| HN → MX | 34.1% | 338 |
| HN → GT | 5.3% | 53 |
| GT → US | 4.9% | 49 |
| NI → US | 1.5% | 15 |
| US → SG | 1.5% | 15 |
| SG → MX | 1.5% | 15 |
| HN → SV | 1.4% | 14 |
| SV → US | 1.4% | 14 |
| HN → NI | 1.4% | 14 |
| GT → NI | 0.4% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 712 | 8 | US (49%) | -- |
| US | 653 | 5 | HN (88%) *(first hop)* | -- |
| GT | 54 | 2 | HN (98%) *(first hop)* | -- |
| NI | 21 | 3 | HN (67%) *(first hop)* | -- |
| SG | 15 | 1 | US (100%) **gated** | US |
| SV | 14 | 1 | HN (100%) *(first hop)* | -- |
| ES | 4 | 1 | NI (100%) **gated** | NI |
| PA | 3 | 1 | US (100%) **gated** | US |
| SE | 1 | 1 | US (100%) **gated** | GT, US |

Gated relationships found: **SG** behind **US** (100%), **ES** behind **NI** (100%), **PA** behind **US** (100%), **SE** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

1,062 of 1,062 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> MX` | 38.6% | 410 |
| `HN -> US -> MX` | 32.8% | 348 |
| `HN -> US` | 22.2% | 236 |
| `HN -> GT -> US -> MX` | 4.0% | 43 |
| `HN -> US -> PA -> MX` | 1.0% | 11 |
| `HN -> GT -> SV -> US -> MX` | 0.6% | 6 |
| `HN -> GT -> US -> SG -> MX` | 0.3% | 3 |
| `HN -> GT -> NI -> US -> MX` | 0.3% | 3 |
| `HN -> US -> SG -> MX` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 56.2% | 597 |
| HN → MX | 38.6% | 410 |
| US → MX | 37.7% | 400 |
| HN → GT | 5.2% | 55 |
| GT → US | 4.3% | 46 |
| US → PA | 1.0% | 11 |
| PA → MX | 1.0% | 11 |
| GT → SV | 0.6% | 6 |
| SV → US | 0.6% | 6 |
| US → SG | 0.5% | 5 |
| SG → MX | 0.5% | 5 |
| GT → NI | 0.3% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 826 | 4 | HN (50%) *(first hop)* | -- |
| US | 652 | 4 | HN (92%) *(first hop)* | -- |
| GT | 55 | 1 | HN (100%) *(first hop)* | -- |
| PA | 11 | 1 | US (100%) **gated** | US |
| SV | 6 | 1 | GT (100%) **gated** | GT |
| SG | 5 | 1 | US (100%) **gated** | US |
| NI | 3 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **PA** behind **US** (100%), **SV** behind **GT** (100%), **SG** behind **US** (100%), **NI** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

2,776 of 2,776 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 42.1% | 1,169 |
| `HN -> MX` | 36.0% | 1,000 |
| `HN -> US` | 14.9% | 415 |
| `HN -> US -> ES -> MX` | 2.3% | 64 |
| `HN -> GT -> US` | 1.3% | 36 |
| `HN -> GT -> US -> MX` | 1.0% | 29 |
| `HN -> PA -> US -> MX` | 0.9% | 25 |
| `HN -> GT -> ES -> US -> MX` | 0.5% | 13 |
| `HN -> US -> SG -> MX` | 0.4% | 10 |
| `HN -> US -> PA -> MX` | 0.2% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 60.1% | 1,667 |
| US → MX | 44.7% | 1,240 |
| HN → MX | 36.0% | 1,000 |
| HN → GT | 2.8% | 78 |
| ES → MX | 2.4% | 68 |
| GT → US | 2.3% | 65 |
| US → ES | 2.3% | 64 |
| HN → PA | 0.9% | 25 |
| PA → US | 0.9% | 25 |
| GT → ES | 0.6% | 17 |
| ES → US | 0.6% | 16 |
| US → SG | 0.4% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 2,323 | 5 | US (53%) | -- |
| US | 1,776 | 5 | HN (94%) *(first hop)* | -- |
| ES | 84 | 3 | US (76%) | -- |
| GT | 82 | 2 | HN (95%) *(first hop)* | -- |
| PA | 30 | 2 | HN (83%) *(first hop)* | -- |
| SG | 10 | 1 | US (100%) **gated** | US |
| SV | 3 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **SG** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

7,031 of 7,031 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 35.7% | 2,513 |
| `HN -> MX` | 29.2% | 2,055 |
| `HN -> US` | 21.2% | 1,488 |
| `HN -> US -> ES -> MX` | 8.2% | 580 |
| `HN -> GT -> US -> MX` | 1.5% | 106 |
| `HN -> GT -> US` | 1.3% | 93 |
| `HN -> GT -> ES -> US -> MX` | 1.3% | 89 |
| `HN -> SV -> US` | 0.5% | 37 |
| `HN -> US -> GT -> ES -> MX` | 0.3% | 23 |
| `HN -> SV -> US -> MX` | 0.3% | 20 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 65.5% | 4,607 |
| US → MX | 39.1% | 2,750 |
| HN → MX | 29.2% | 2,055 |
| ES → MX | 8.6% | 604 |
| US → ES | 8.3% | 581 |
| HN → GT | 4.1% | 289 |
| GT → US | 2.8% | 199 |
| GT → ES | 1.6% | 112 |
| ES → US | 1.4% | 99 |
| HN → SV | 0.8% | 57 |
| SV → US | 0.8% | 57 |
| US → GT | 0.3% | 24 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 5,412 | 5 | US (51%) | -- |
| US | 4,976 | 8 | HN (93%) *(first hop)* | -- |
| ES | 703 | 3 | US (83%) **gated** | -- |
| GT | 313 | 2 | HN (92%) *(first hop)* | -- |
| SV | 57 | 1 | HN (100%) *(first hop)* | -- |
| PA | 11 | 2 | HN (82%) *(first hop)* | -- |
| DE | 3 | 1 | HN (100%) *(first hop)* | -- |
| IT | 1 | 1 | HN (100%) *(first hop)* | -- |
| PE | 1 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **ES** behind **US** (83%), **PE** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

8,702 of 8,702 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `HN -> US -> MX` | 41.1% | 3,573 |
| `HN -> MX` | 29.7% | 2,581 |
| `HN -> US` | 24.0% | 2,087 |
| `HN -> GT -> US -> MX` | 3.3% | 284 |
| `HN -> GT -> US` | 1.4% | 120 |
| `HN -> US -> BS -> MX` | 0.2% | 19 |
| `HN -> PA -> US -> MX` | 0.2% | 16 |
| `HN -> DE -> US -> MX` | 0.1% | 8 |
| `HN -> US -> GT -> MX` | 0.1% | 6 |
| `HN -> CR -> US -> MX` | 0.1% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HN → US | 65.3% | 5,685 |
| US → MX | 44.7% | 3,886 |
| HN → MX | 29.7% | 2,581 |
| HN → GT | 4.6% | 404 |
| GT → US | 4.6% | 404 |
| US → BS | 0.2% | 19 |
| BS → MX | 0.2% | 19 |
| HN → PA | 0.2% | 16 |
| PA → US | 0.2% | 16 |
| HN → DE | 0.1% | 8 |
| DE → US | 0.1% | 8 |
| US → GT | 0.1% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 6,492 | 4 | US (60%) | -- |
| US | 6,121 | 7 | HN (93%) *(first hop)* | -- |
| GT | 410 | 2 | HN (99%) *(first hop)* | -- |
| BS | 19 | 1 | US (100%) **gated** | US |
| PA | 16 | 1 | HN (100%) *(first hop)* | -- |
| DE | 8 | 1 | HN (100%) *(first hop)* | -- |
| CR | 5 | 1 | HN (100%) *(first hop)* | -- |
| SV | 2 | 1 | HN (100%) *(first hop)* | -- |
| CA | 1 | 1 | HN (100%) *(first hop)* | -- |

Gated relationships found: **BS** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### February 2025

Chokepoint coverage: **36.2%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.548$, top operator AS174 carries 65.5% of tests (89 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.548$, top operator AS174 carries 65.5% of tests (89 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.548$, top operator AS174 carries 65.5% of tests (89 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 72 | 36.2% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 38 | 19.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 199 | 0.55 | [AS174](https://asrank.caida.org/asns/174) (36%) |


### March 2025

Chokepoint coverage: **28.2%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.501$, top operator AS174 carries 52.1% of tests (81 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.501$, top operator AS174 carries 52.1% of tests (81 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.501$, top operator AS174 carries 52.1% of tests (81 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 50 | 28.2% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 46 | 26.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 177 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (28%) |


### April 2025

Chokepoint coverage: **39.3%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.322$, top operator AS174 carries 49.6% of tests (159 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.322$, top operator AS174 carries 49.6% of tests (159 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.322$, top operator AS174 carries 49.6% of tests (159 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 301 | 39.3% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 208 | 27.2% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 92 | 12.0% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 70 | 9.1% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 65 | 8.5% |
| 6 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 50 | 6.5% |
| 7 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 32 | 4.2% |
| 8 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 31 | 4.0% |
| 9 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 12 | 1.6% |
| 10 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 10 | 1.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 391 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (59%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 8 | 0.62 | [AS2914](https://asrank.caida.org/asns/2914) (75%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 250 | 0.35 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 50 | 0.70 | [AS1299](https://asrank.caida.org/asns/1299) (82%) |
| [AS265767](https://asrank.caida.org/asns/265767) (GRUPO INMA S.A) | 5 | 0.52 | [AS3257](https://asrank.caida.org/asns/3257) (60%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 10 | 1.00 | [AS6453](https://asrank.caida.org/asns/6453) (100%) |
| [AS269934](https://asrank.caida.org/asns/269934) (AIR NETWORK S. DE R. L. .) | 21 | 0.42 | [AS1299](https://asrank.caida.org/asns/1299) (57%) |
| [AS271971](https://asrank.caida.org/asns/271971) (CABLE SATELITE) | 31 | 0.69 | [AS174](https://asrank.caida.org/asns/174) (81%) |


### May 2025

Chokepoint coverage: **31.3%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.292$, top operator AS174 carries 45.5% of tests (301 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.292$, top operator AS174 carries 45.5% of tests (301 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.292$, top operator AS174 carries 45.5% of tests (301 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 302 | 31.3% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 210 | 21.8% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 139 | 14.4% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 105 | 10.9% |
| 5 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 92 | 9.5% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 84 | 8.7% |
| 7 | [AS22869](https://asrank.caida.org/asns/22869) | CABLECOLOR | HN | 41 | 4.2% |
| 8 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 34 | 3.5% |
| 9 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 22 | 2.3% |
| 10 | [AS32550](https://asrank.caida.org/asns/32550) | Equinix | US | 3 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 515 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (44%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 71 | 0.51 | [AS2914](https://asrank.caida.org/asns/2914) (58%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 17 | 1.00 | [AS32550](https://asrank.caida.org/asns/32550) (18%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 196 | 0.37 | [AS23520](https://asrank.caida.org/asns/23520) (48%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 92 | 0.84 | [AS1299](https://asrank.caida.org/asns/1299) (91%) |
| [AS269934](https://asrank.caida.org/asns/269934) (AIR NETWORK S. DE R. L. .) | 52 | 0.80 | [AS174](https://asrank.caida.org/asns/174) (88%) |
| [AS271971](https://asrank.caida.org/asns/271971) (CABLE SATELITE) | 22 | 0.70 | [AS174](https://asrank.caida.org/asns/174) (82%) |


### June 2025

Chokepoint coverage: **31.0%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.274$, top operator AS174 carries 42.6% of tests (189 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.274$, top operator AS174 carries 42.6% of tests (189 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.274$, top operator AS174 carries 42.6% of tests (189 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 215 | 31.0% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 133 | 19.2% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 105 | 15.1% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 65 | 9.4% |
| 5 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 44 | 6.3% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 42 | 6.1% |
| 7 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 40 | 5.8% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 16 | 2.3% |
| 9 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 16 | 2.3% |
| 10 | [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | PA | 16 | 2.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 388 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (53%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 30 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 10 | 1.00 | [AS32550](https://asrank.caida.org/asns/32550) (40%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 185 | 0.37 | [AS23520](https://asrank.caida.org/asns/23520) (49%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 48 | 0.65 | [AS1299](https://asrank.caida.org/asns/1299) (79%) |
| [AS269934](https://asrank.caida.org/asns/269934) (AIR NETWORK S. DE R. L. .) | 23 | 0.53 | [AS3257](https://asrank.caida.org/asns/3257) (70%) |
| [AS271971](https://asrank.caida.org/asns/271971) (CABLE SATELITE) | 10 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (100%) |


### July 2025

Chokepoint coverage: **25.3%** of international tests traverse the single most-used transit AS (AS6453), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.219$, top operator AS6453 carries 32.5% of tests (105 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.219$, top operator AS6453 carries 32.5% of tests (105 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.219$, top operator AS6453 carries 32.5% of tests (105 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 120 | 25.3% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 98 | 20.7% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 77 | 16.2% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 70 | 14.8% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 61 | 12.9% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 36 | 7.6% |
| 7 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 31 | 6.5% |
| 8 | [AS22869](https://asrank.caida.org/asns/22869) | CABLECOLOR | HN | 9 | 1.9% |
| 9 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 8 | 1.7% |
| 10 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 8 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 253 | 0.57 | [AS6453](https://asrank.caida.org/asns/6453) (41%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 52 | 0.52 | [AS2914](https://asrank.caida.org/asns/2914) (63%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 102 | 0.35 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 36 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (100%) |
| [AS269934](https://asrank.caida.org/asns/269934) (AIR NETWORK S. DE R. L. .) | 21 | 0.37 | [AS174](https://asrank.caida.org/asns/174) (43%) |
| [AS271971](https://asrank.caida.org/asns/271971) (CABLE SATELITE) | 8 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (62%) |


### August 2025

Chokepoint coverage: **23.5%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.215$, top operator AS6453 carries 28.7% of tests (73 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.215$, top operator AS6453 carries 28.7% of tests (73 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.215$, top operator AS6453 carries 28.7% of tests (73 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 68 | 23.5% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 62 | 21.5% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 54 | 18.7% |
| 4 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 41 | 14.2% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 33 | 11.4% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 31 | 10.7% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 13 | 4.5% |
| 8 | [AS32550](https://asrank.caida.org/asns/32550) | Equinix | US | 5 | 1.7% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 3 | 1.0% |
| 10 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 2 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 134 | 0.79 | [AS6453](https://asrank.caida.org/asns/6453) (45%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 9 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 12 | 1.00 | [AS32550](https://asrank.caida.org/asns/32550) (42%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 71 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (58%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 44 | 0.83 | [AS1299](https://asrank.caida.org/asns/1299) (91%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 15 | 0.68 | [AS1299](https://asrank.caida.org/asns/1299) (80%) |


### September 2025

Chokepoint coverage: **30.6%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.220$, top operator AS23520 carries 29.3% of tests (173 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.220$, top operator AS23520 carries 29.3% of tests (173 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.220$, top operator AS23520 carries 29.3% of tests (173 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 220 | 30.6% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 145 | 20.2% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 120 | 16.7% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 120 | 16.7% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 59 | 8.2% |
| 6 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 28 | 3.9% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 24 | 3.3% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 19 | 2.6% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 15 | 2.1% |
| 10 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 14 | 1.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 314 | 0.81 | [AS6453](https://asrank.caida.org/asns/6453) (45%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 43 | 0.35 | [AS23520](https://asrank.caida.org/asns/23520) (53%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 12 | 0.56 | [AS1299](https://asrank.caida.org/asns/1299) (67%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 22 | 0.51 | [AS32550](https://asrank.caida.org/asns/32550) (18%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 13 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (54%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 38 | 0.42 | [AS1299](https://asrank.caida.org/asns/1299) (55%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 38 | 0.67 | [AS1299](https://asrank.caida.org/asns/1299) (79%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 6 | 0.72 | [AS3257](https://asrank.caida.org/asns/3257) (83%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 224 | 0.50 | [AS3257](https://asrank.caida.org/asns/3257) (51%) |


### October 2025

Chokepoint coverage: **32.0%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.209$, top operator AS23520 carries 31.0% of tests (281 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.209$, top operator AS23520 carries 31.0% of tests (281 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.209$, top operator AS23520 carries 31.0% of tests (281 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 369 | 32.0% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 204 | 17.7% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 160 | 13.9% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 154 | 13.4% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 123 | 10.7% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 59 | 5.1% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 39 | 3.4% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 35 | 3.0% |
| 9 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 20 | 1.7% |
| 10 | [AS27932](https://asrank.caida.org/asns/27932) | Reytel | HN | 18 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 8 | 0.47 | [AS2914](https://asrank.caida.org/asns/2914) (62%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 391 | 0.94 | [AS6453](https://asrank.caida.org/asns/6453) (52%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 109 | 0.37 | [AS23520](https://asrank.caida.org/asns/23520) (52%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 64 | 0.60 | [AS1299](https://asrank.caida.org/asns/1299) (72%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 119 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (11%) |
| [AS52468](https://asrank.caida.org/asns/52468) (UFINET PANAMA S.A.) | 8 | 0.78 | [AS23520](https://asrank.caida.org/asns/23520) (88%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 9 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 10 | 0.36 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 37 | 0.53 | [AS1299](https://asrank.caida.org/asns/1299) (70%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 63 | 0.55 | [AS1299](https://asrank.caida.org/asns/1299) (71%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 15 | 0.56 | [AS174](https://asrank.caida.org/asns/174) (67%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 7 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 302 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |
| [AS271971](https://asrank.caida.org/asns/271971) (CABLE SATELITE) | 5 | 0.68 | [AS174](https://asrank.caida.org/asns/174) (80%) |


### November 2025

Chokepoint coverage: **36.6%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.184$, top operator AS23520 carries 27.5% of tests (224 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.184$, top operator AS23520 carries 27.5% of tests (224 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.184$, top operator AS23520 carries 27.5% of tests (224 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 385 | 36.6% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 195 | 18.5% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 140 | 13.3% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 111 | 10.5% |
| 5 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 94 | 8.9% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 74 | 7.0% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 69 | 6.6% |
| 8 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 66 | 6.3% |
| 9 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 41 | 3.9% |
| 10 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 31 | 2.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 5 | 0.52 | [AS2914](https://asrank.caida.org/asns/2914) (60%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 292 | 0.82 | [AS6453](https://asrank.caida.org/asns/6453) (47%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 87 | 0.33 | [AS23520](https://asrank.caida.org/asns/23520) (45%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 95 | 0.57 | [AS1299](https://asrank.caida.org/asns/1299) (67%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 98 | 0.70 | [AS174](https://asrank.caida.org/asns/174) (13%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 72 | 0.38 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 54 | 0.44 | [AS1299](https://asrank.caida.org/asns/1299) (59%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 109 | 0.57 | [AS1299](https://asrank.caida.org/asns/1299) (72%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 40 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (52%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 7 | 0.76 | [AS3257](https://asrank.caida.org/asns/3257) (86%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 185 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |


### December 2025

Chokepoint coverage: **49.5%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.170$, top operator AS23520 carries 25.7% of tests (25 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.170$, top operator AS23520 carries 25.7% of tests (25 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.170$, top operator AS23520 carries 25.7% of tests (25 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 97 | 49.5% |
| 2 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 40 | 20.4% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 38 | 19.4% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 27 | 13.8% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 24 | 12.2% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 17 | 8.7% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8 | 4.1% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 7 | 3.6% |
| 9 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 6 | 3.1% |
| 10 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 5 | 2.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 23 | 0.43 | [AS6453](https://asrank.caida.org/asns/6453) (26%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 17 | 0.42 | [AS12956](https://asrank.caida.org/asns/12956) (59%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 22 | 0.51 | [AS6762](https://asrank.caida.org/asns/6762) (27%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 12 | 0.40 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 49 | 0.50 | [AS1299](https://asrank.caida.org/asns/1299) (51%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 63 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |


### January 2026

Chokepoint coverage: **37.3%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.206$, top operator AS23520 carries 33.2% of tests (158 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.206$, top operator AS23520 carries 33.2% of tests (158 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.206$, top operator AS23520 carries 33.2% of tests (158 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 203 | 37.3% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 98 | 18.0% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 57 | 10.5% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 51 | 9.4% |
| 5 | [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | PA | 46 | 8.5% |
| 6 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 44 | 8.1% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 23 | 4.2% |
| 8 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 13 | 2.4% |
| 9 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 13 | 2.4% |
| 10 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 11 | 2.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 16 | 0.38 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 117 | 0.57 | [AS6453](https://asrank.caida.org/asns/6453) (34%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 14 | 0.54 | [AS23520](https://asrank.caida.org/asns/23520) (71%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 45 | 0.57 | [AS1299](https://asrank.caida.org/asns/1299) (69%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 58 | 0.45 | [AS6762](https://asrank.caida.org/asns/6762) (19%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 8 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 26 | 0.40 | [AS1299](https://asrank.caida.org/asns/1299) (54%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 81 | 0.44 | [AS1299](https://asrank.caida.org/asns/1299) (59%) |
| [AS269729](https://asrank.caida.org/asns/269729) (GRUPO MULTICABLES DE COR.) | 36 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 8 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (62%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 7 | 0.52 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 120 | 0.49 | [AS23520](https://asrank.caida.org/asns/23520) (32%) |


### February 2026

Chokepoint coverage: **31.3%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.239$, top operator AS23520 carries 36.3% of tests (417 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.239$, top operator AS23520 carries 36.3% of tests (417 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.239$, top operator AS23520 carries 36.3% of tests (417 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 366 | 31.3% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 234 | 20.0% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 85 | 7.3% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 67 | 5.7% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 44 | 3.8% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 35 | 3.0% |
| 7 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 34 | 2.9% |
| 8 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 31 | 2.7% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 27 | 2.3% |
| 10 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 26 | 2.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 11 | 0.62 | [AS23520](https://asrank.caida.org/asns/23520) (55%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 335 | 0.51 | [AS6453](https://asrank.caida.org/asns/6453) (25%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 58 | 0.34 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 113 | 0.54 | [AS1299](https://asrank.caida.org/asns/1299) (65%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 130 | 0.74 | [AS6762](https://asrank.caida.org/asns/6762) (30%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 33 | 0.60 | [AS23520](https://asrank.caida.org/asns/23520) (55%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 32 | 0.59 | [AS23520](https://asrank.caida.org/asns/23520) (53%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 93 | 0.57 | [AS1299](https://asrank.caida.org/asns/1299) (51%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 152 | 0.53 | [AS1299](https://asrank.caida.org/asns/1299) (62%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 43 | 0.74 | [AS23520](https://asrank.caida.org/asns/23520) (65%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 18 | 0.53 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 147 | 0.64 | [AS23520](https://asrank.caida.org/asns/23520) (49%) |


### March 2026

Chokepoint coverage: **32.9%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.273$, top operator AS23520 carries 40.4% of tests (358 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.273$, top operator AS23520 carries 40.4% of tests (358 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.273$, top operator AS23520 carries 40.4% of tests (358 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 322 | 32.9% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 192 | 19.6% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 94 | 9.6% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 59 | 6.0% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 34 | 3.5% |
| 6 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 30 | 3.1% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 14 | 1.4% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 13 | 1.3% |
| 9 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 11 | 1.1% |
| 10 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 5 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 291 | 0.67 | [AS6453](https://asrank.caida.org/asns/6453) (31%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 8 | 0.59 | [AS174](https://asrank.caida.org/asns/174) (62%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 29 | 0.57 | [AS23520](https://asrank.caida.org/asns/23520) (69%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 86 | 0.95 | [AS6762](https://asrank.caida.org/asns/6762) (45%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 7 | 0.52 | [AS174](https://asrank.caida.org/asns/174) (43%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 11 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (27%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 103 | 0.46 | [AS1299](https://asrank.caida.org/asns/1299) (50%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 169 | 0.56 | [AS1299](https://asrank.caida.org/asns/1299) (67%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 7 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (71%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 265 | 0.80 | [AS23520](https://asrank.caida.org/asns/23520) (57%) |


### April 2026

Chokepoint coverage: **21.3%** of international tests traverse the single most-used transit AS (AS1299), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.180$, top operator AS6453 carries 22.4% of tests (171 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.179$, top operator AS6453 carries 22.4% of tests (171 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.180$, top operator AS6453 carries 22.4% of tests (171 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 127 | 21.3% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 111 | 18.6% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 95 | 15.9% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 76 | 12.8% |
| 5 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 70 | 11.7% |
| 6 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 50 | 8.4% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 18 | 3.0% |
| 8 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 12 | 2.0% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 9 | 1.5% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 8 | 1.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 241 | 0.66 | [AS6453](https://asrank.caida.org/asns/6453) (39%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 11 | 0.34 | [AS174](https://asrank.caida.org/asns/174) (36%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 39 | 0.59 | [AS23520](https://asrank.caida.org/asns/23520) (74%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 81 | 0.67 | [AS6762](https://asrank.caida.org/asns/6762) (33%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 74 | 0.44 | [AS1299](https://asrank.caida.org/asns/1299) (49%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 74 | 0.55 | [AS1299](https://asrank.caida.org/asns/1299) (66%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 7 | 0.39 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 62 | 0.55 | [AS3257](https://asrank.caida.org/asns/3257) (66%) |


### May 2026

Chokepoint coverage: **22.5%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.179$, top operator AS23520 carries 23.4% of tests (216 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.176$, top operator AS6453 carries 21.8% of tests (242 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.179$, top operator AS23520 carries 23.4% of tests (216 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 203 | 22.5% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 181 | 20.0% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 147 | 16.3% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 103 | 11.4% |
| 5 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 84 | 9.3% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 77 | 8.5% |
| 7 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 57 | 6.3% |
| 8 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 31 | 3.4% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 19 | 2.1% |
| 10 | [AS32550](https://asrank.caida.org/asns/32550) | Equinix | US | 16 | 1.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 6 | 0.50 | [AS2914](https://asrank.caida.org/asns/2914) (67%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 289 | 0.78 | [AS6453](https://asrank.caida.org/asns/6453) (48%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 18 | 0.30 | [AS12956](https://asrank.caida.org/asns/12956) (39%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 59 | 0.34 | [AS174](https://asrank.caida.org/asns/174) (36%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 88 | 0.50 | [AS32550](https://asrank.caida.org/asns/32550) (18%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 33 | 0.49 | [AS174](https://asrank.caida.org/asns/174) (58%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 32 | 0.79 | [AS174](https://asrank.caida.org/asns/174) (47%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 95 | 0.33 | [AS1299](https://asrank.caida.org/asns/1299) (39%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 120 | 0.62 | [AS1299](https://asrank.caida.org/asns/1299) (74%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 24 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 11 | 0.83 | [AS3257](https://asrank.caida.org/asns/3257) (91%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 127 | 0.44 | [AS23520](https://asrank.caida.org/asns/23520) (52%) |


### June 2026

Chokepoint coverage: **32.3%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.274$, top operator AS23520 carries 40.6% of tests (200 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.248$, top operator AS1299 carries 33.5% of tests (246 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.274$, top operator AS23520 carries 40.6% of tests (200 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 199 | 32.3% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 147 | 23.9% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 38 | 6.2% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 37 | 6.0% |
| 5 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 27 | 4.4% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 24 | 3.9% |
| 7 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 23 | 3.7% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 19 | 3.1% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 14 | 2.3% |
| 10 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 4 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 139 | 0.46 | [AS6453](https://asrank.caida.org/asns/6453) (24%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 61 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 46 | 0.56 | [AS6762](https://asrank.caida.org/asns/6762) (13%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 32 | 0.52 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 97 | 0.33 | [AS1299](https://asrank.caida.org/asns/1299) (39%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 102 | 0.50 | [AS1299](https://asrank.caida.org/asns/1299) (57%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 45 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 94 | 0.65 | [AS23520](https://asrank.caida.org/asns/23520) (49%) |


### July 2026

Chokepoint coverage: **24.5%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.303$, top operator AS23520 carries 46.7% of tests (550 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.263$, top operator AS23520 carries 39.1% of tests (607 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.303$, top operator AS23520 carries 46.7% of tests (550 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 243 | 24.5% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 109 | 11.0% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 65 | 6.6% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 34 | 3.4% |
| 5 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 19 | 1.9% |
| 6 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 17 | 1.7% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 15 | 1.5% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 10 | 1.0% |
| 9 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 8 | 0.8% |
| 10 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 5 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 44 | 0.58 | [AS12956](https://asrank.caida.org/asns/12956) (55%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 225 | 0.40 | [AS6453](https://asrank.caida.org/asns/6453) (4%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 67 | 0.72 | [AS12956](https://asrank.caida.org/asns/12956) (37%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 130 | 0.46 | [AS23520](https://asrank.caida.org/asns/23520) (41%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 100 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (8%) |
| [AS64150](https://asrank.caida.org/asns/64150) (PIT Honduras) | 9 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (22%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 42 | 0.81 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 16 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (6%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 61 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 136 | 0.36 | [AS1299](https://asrank.caida.org/asns/1299) (38%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 44 | 0.90 | [AS23520](https://asrank.caida.org/asns/23520) (39%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 6 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 111 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (53%) |


### August 2026

Chokepoint coverage: **32.2%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.354$, top operator AS23520 carries 55.2% of tests (629 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.310$, top operator AS23520 carries 49.6% of tests (683 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.354$, top operator AS23520 carries 55.2% of tests (629 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 342 | 32.2% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 73 | 6.9% |
| 3 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 42 | 4.0% |
| 4 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 37 | 3.5% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 37 | 3.5% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 32 | 3.0% |
| 7 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 24 | 2.3% |
| 8 | [AS21928](https://asrank.caida.org/asns/21928) | T-Mobile USA | US | 11 | 1.0% |
| 9 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 8 | 0.8% |
| 10 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 4 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 21 | 0.52 | [AS12956](https://asrank.caida.org/asns/12956) (43%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 218 | 0.56 | [AS6453](https://asrank.caida.org/asns/6453) (2%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 52 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (42%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 93 | 0.59 | [AS23520](https://asrank.caida.org/asns/23520) (68%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 213 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (6%) |
| [AS64150](https://asrank.caida.org/asns/64150) (PIT Honduras) | 29 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (62%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 52 | 0.69 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 5 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (20%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 92 | 0.57 | [AS23520](https://asrank.caida.org/asns/23520) (49%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 103 | 0.38 | [AS6830](https://asrank.caida.org/asns/6830) (38%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 36 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (47%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 18 | 0.60 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 102 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (53%) |
| [AS273189](https://asrank.caida.org/asns/273189) (CA NETWORK S.A. DE C.V.) | 28 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (46%) |


### September 2026

Chokepoint coverage: **18.6%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.198$, top operator AS23520 carries 35.7% of tests (1,573 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.186$, top operator AS23520 carries 31.1% of tests (1,721 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.211$, top operator AS23520 carries 36.9% of tests (1,612 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 515 | 18.6% |
| 2 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 215 | 7.7% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 171 | 6.2% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 157 | 5.7% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 148 | 5.3% |
| 6 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 147 | 5.3% |
| 7 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 95 | 3.4% |
| 8 | [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | HN | 71 | 2.6% |
| 9 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 52 | 1.9% |
| 10 | [AS52468](https://asrank.caida.org/asns/52468) | UFINET PANAMA S.A. | PA | 48 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7727](https://asrank.caida.org/asns/7727) (Hondutel) | 222 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (57%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 119 | 0.51 | [AS12956](https://asrank.caida.org/asns/12956) (49%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 891 | 0.28 | [AS6939](https://asrank.caida.org/asns/6939) (7%) |
| [AS20299](https://asrank.caida.org/asns/20299) (Newcom Limited) | 70 | 0.51 | [AS52262](https://asrank.caida.org/asns/52262) (56%) |
| [AS27696](https://asrank.caida.org/asns/27696) (Columbus Networks de Hon.) | 46 | 0.50 | [AS1299](https://asrank.caida.org/asns/1299) (15%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 217 | 0.50 | [AS12956](https://asrank.caida.org/asns/12956) (28%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 125 | 0.50 | [AS1299](https://asrank.caida.org/asns/1299) (34%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 249 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (14%) |
| [AS52468](https://asrank.caida.org/asns/52468) (UFINET PANAMA S.A.) | 81 | 0.73 | [AS6762](https://asrank.caida.org/asns/6762) (54%) |
| [AS64150](https://asrank.caida.org/asns/64150) (PIT Honduras) | 12 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (67%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 48 | 0.84 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 148 | 0.57 | [AS6762](https://asrank.caida.org/asns/6762) (35%) |
| [AS262262](https://asrank.caida.org/asns/262262) (METRONET) | 18 | 0.52 | [AS6762](https://asrank.caida.org/asns/6762) (33%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 178 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 105 | 0.38 | [AS6830](https://asrank.caida.org/asns/6830) (35%) |
| [AS265735](https://asrank.caida.org/asns/265735) (Max.TV Cable Service Inc.) | 15 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS265767](https://asrank.caida.org/asns/265767) (GRUPO INMA S.A) | 12 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (25%) |
| [AS267761](https://asrank.caida.org/asns/267761) (Onda Network S de R.L) | 10 | 0.33 | [AS6762](https://asrank.caida.org/asns/6762) (30%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 38 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (55%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 15 | 0.72 | [AS6830](https://asrank.caida.org/asns/6830) (33%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 87 | 0.52 | [AS6762](https://asrank.caida.org/asns/6762) (30%) |
| [AS273189](https://asrank.caida.org/asns/273189) (CA NETWORK S.A. DE C.V.) | 63 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (49%) |


### October 2026

Chokepoint coverage: **14.2%** of international tests traverse the single most-used transit AS (AS12956), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.167$, top operator AS12956 carries 24.9% of tests (4,275 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.188$, top operator AS12956 carries 26.7% of tests (4,498 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.185$, top operator AS12956 carries 26.3% of tests (4,425 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 1,000 | 14.2% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 591 | 8.4% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 561 | 8.0% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 530 | 7.5% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 352 | 5.0% |
| 6 | [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | HN | 171 | 2.4% |
| 7 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 116 | 1.6% |
| 8 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 105 | 1.5% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 99 | 1.4% |
| 10 | [AS27884](https://asrank.caida.org/asns/27884) | CABLECOLOR S.A. | HN | 82 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7727](https://asrank.caida.org/asns/7727) (Hondutel) | 167 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (46%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 913 | 0.53 | [AS12956](https://asrank.caida.org/asns/12956) (57%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 2,503 | 0.39 | [AS6939](https://asrank.caida.org/asns/6939) (4%) |
| [AS20299](https://asrank.caida.org/asns/20299) (Newcom Limited) | 200 | 0.50 | [AS6939](https://asrank.caida.org/asns/6939) (44%) |
| [AS27696](https://asrank.caida.org/asns/27696) (Columbus Networks de Hon.) | 56 | 0.64 | [AS1299](https://asrank.caida.org/asns/1299) (46%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 339 | 0.52 | [AS12956](https://asrank.caida.org/asns/12956) (36%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 559 | 0.44 | [AS27932](https://asrank.caida.org/asns/27932) (12%) |
| [AS28088](https://asrank.caida.org/asns/28088) (Inversiones Apolo S.A. d.) | 6 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (33%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 687 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (9%) |
| [AS52422](https://asrank.caida.org/asns/52422) (Velco Globalnetwork) | 5 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (20%) |
| [AS52468](https://asrank.caida.org/asns/52468) (UFINET PANAMA S.A.) | 612 | 0.72 | [AS6762](https://asrank.caida.org/asns/6762) (53%) |
| [AS64150](https://asrank.caida.org/asns/64150) (PIT Honduras) | 6 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (83%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 63 | 0.32 | [AS6939](https://asrank.caida.org/asns/6939) (16%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 80 | 0.91 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS262262](https://asrank.caida.org/asns/262262) (METRONET) | 7 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (14%) |
| [AS263686](https://asrank.caida.org/asns/263686) (INET Communication) | 6 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 270 | 0.49 | [AS1299](https://asrank.caida.org/asns/1299) (41%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 247 | 0.38 | [AS6830](https://asrank.caida.org/asns/6830) (39%) |
| [AS265735](https://asrank.caida.org/asns/265735) (Max.TV Cable Service Inc.) | 20 | 0.62 | [AS23520](https://asrank.caida.org/asns/23520) (75%) |
| [AS267761](https://asrank.caida.org/asns/267761) (Onda Network S de R.L) | 28 | 0.53 | [AS6762](https://asrank.caida.org/asns/6762) (57%) |
| [AS267803](https://asrank.caida.org/asns/267803) (TEVISAT TELA S.A.) | 24 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (21%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 33 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (39%) |
| [AS269919](https://asrank.caida.org/asns/269919) (HONDUVISION SRL) | 7 | 1.00 | [AS6830](https://asrank.caida.org/asns/6830) (29%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 127 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (50%) |
| [AS272056](https://asrank.caida.org/asns/272056) (Palnets) | 21 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (62%) |
| [AS272916](https://asrank.caida.org/asns/272916) (CAVISAR) | 17 | 0.51 | [AS6939](https://asrank.caida.org/asns/6939) (65%) |
| [AS273189](https://asrank.caida.org/asns/273189) (CA NETWORK S.A. DE C.V.) | 24 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (46%) |


### November 2026

Chokepoint coverage: **13.1%** of international tests traverse the single most-used transit AS (AS12956), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.156$, top operator AS6762 carries 20.3% of tests (4,866 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.182$, top operator AS6762 carries 22.9% of tests (5,308 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.180$, top operator AS6762 carries 21.9% of tests (5,160 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 1,136 | 13.1% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,058 | 12.2% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 902 | 10.4% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 671 | 7.7% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 485 | 5.6% |
| 6 | [AS54082](https://asrank.caida.org/asns/54082) | MULTICABLE NETWORK | US | 337 | 3.9% |
| 7 | [AS52262](https://asrank.caida.org/asns/52262) | Telefónica Celular S.A | HN | 328 | 3.8% |
| 8 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 135 | 1.6% |
| 9 | [AS27696](https://asrank.caida.org/asns/27696) | Columbus Networks de Honduras. | HN | 116 | 1.3% |
| 10 | [AS27932](https://asrank.caida.org/asns/27932) | Reytel | HN | 99 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7727](https://asrank.caida.org/asns/7727) (Hondutel) | 93 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (52%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 994 | 0.51 | [AS12956](https://asrank.caida.org/asns/12956) (50%) |
| [AS14754](https://asrank.caida.org/asns/14754) (Telgua) | 2,582 | 0.44 | [AS6939](https://asrank.caida.org/asns/6939) (4%) |
| [AS20299](https://asrank.caida.org/asns/20299) (Newcom Limited) | 375 | 0.53 | [AS52262](https://asrank.caida.org/asns/52262) (52%) |
| [AS23383](https://asrank.caida.org/asns/23383) (METRORED S.A. DE C.V.) | 13 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (62%) |
| [AS27696](https://asrank.caida.org/asns/27696) (Columbus Networks de Hon.) | 76 | 0.77 | [AS1299](https://asrank.caida.org/asns/1299) (43%) |
| [AS27884](https://asrank.caida.org/asns/27884) (CABLECOLOR S.A.) | 383 | 0.52 | [AS12956](https://asrank.caida.org/asns/12956) (42%) |
| [AS27923](https://asrank.caida.org/asns/27923) (TEVISAT, S.A.) | 606 | 0.26 | [AS27932](https://asrank.caida.org/asns/27932) (16%) |
| [AS28088](https://asrank.caida.org/asns/28088) (Inversiones Apolo S.A. d.) | 8 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |
| [AS52262](https://asrank.caida.org/asns/52262) (Telefónica Celular S.A) | 967 | 0.74 | [AS6762](https://asrank.caida.org/asns/6762) (7%) |
| [AS52468](https://asrank.caida.org/asns/52468) (UFINET PANAMA S.A.) | 1,068 | 0.67 | [AS6762](https://asrank.caida.org/asns/6762) (49%) |
| [AS64150](https://asrank.caida.org/asns/64150) (PIT Honduras) | 10 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (40%) |
| [AS262146](https://asrank.caida.org/asns/262146) (Datos) | 81 | 0.54 | [AS23520](https://asrank.caida.org/asns/23520) (47%) |
| [AS262234](https://asrank.caida.org/asns/262234) (ASOCIACION DE SERVICIO D.) | 55 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (35%) |
| [AS262262](https://asrank.caida.org/asns/262262) (METRONET) | 20 | 0.70 | [AS6762](https://asrank.caida.org/asns/6762) (45%) |
| [AS263686](https://asrank.caida.org/asns/263686) (INET Communication) | 65 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (42%) |
| [AS263725](https://asrank.caida.org/asns/263725) (MULTICABLE DE HONDURAS) | 550 | 0.45 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS264847](https://asrank.caida.org/asns/264847) (ENRED S.DE.R.L) | 316 | 0.35 | [AS1299](https://asrank.caida.org/asns/1299) (37%) |
| [AS265735](https://asrank.caida.org/asns/265735) (Max.TV Cable Service Inc.) | 32 | 0.55 | [AS23520](https://asrank.caida.org/asns/23520) (66%) |
| [AS267761](https://asrank.caida.org/asns/267761) (Onda Network S de R.L) | 116 | 0.79 | [AS6762](https://asrank.caida.org/asns/6762) (53%) |
| [AS267803](https://asrank.caida.org/asns/267803) (TEVISAT TELA S.A.) | 16 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS269780](https://asrank.caida.org/asns/269780) (INTESA S. DE R.L.) | 42 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS269973](https://asrank.caida.org/asns/269973) (OLANCHO NET S.R.L. DE C..) | 14 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (100%) |
| [AS271781](https://asrank.caida.org/asns/271781) (TELECOMUNICACIONES DE MA.) | 137 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (54%) |
| [AS272056](https://asrank.caida.org/asns/272056) (Palnets) | 34 | 0.85 | [AS6762](https://asrank.caida.org/asns/6762) (32%) |
| [AS273189](https://asrank.caida.org/asns/273189) (CA NETWORK S.A. DE C.V.) | 40 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


### February 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1667), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 89 | 4,413 | 0.0896 | 0.1146 |
| $>5{,}000$ km | 110 | 9,728 | 0.1726 | 0.1667 |

### March 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1892), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 81 | 4,490 | 0.0539 | 0.1892 |
| $>5{,}000$ km | 96 | 9,728 | 0.0064 | 0.1539 |

### April 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2415), and lowest for **4 AS hops** (mean loss 0.1417). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 50 | 0.1522 | 0.1417 | [0.1326, 0.1662] |
| 5 | 9 | 0.3553 | 0.2415 | [0.0992, 0.3553] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1026), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 164 | 4,609 | 0.0061 | 0.0929 |
| $>5{,}000$ km | 591 | 9,402 | 0.0919 | 0.1026 |

### May 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1650), and lowest for **5 AS hops** (mean loss 0.0786). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 86 | 0.1683 | 0.1650 | [0.1359, 0.1948] |
| 5 | 6 | 0.0786 | 0.0786 | [0.0318, 0.1254] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1327), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 303 | 4,622 | 0.0469 | 0.1327 |
| $>5{,}000$ km | 626 | 9,414 | 0.0836 | 0.1124 |

### June 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2509), and lowest for **5 AS hops** (mean loss 0.0377). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4 | 0.2509 | 0.2509 | [0.2509, 0.2509] |
| 4 | 37 | 0.1704 | 0.1359 | [0.1133, 0.1789] |
| 5 | 7 | 0.0046 | 0.0377 | [0.0046, 0.0819] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1087), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 251 | 4,622 | 0.0244 | 0.1087 |
| $>5{,}000$ km | 443 | 8,985 | 0.0733 | 0.1064 |

### July 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1674), and lowest for **3 AS hops** (mean loss 0.1243). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 5 | 0.1243 | 0.1243 | [0.1243, 0.1243] |
| 4 | 31 | 0.1571 | 0.1674 | [0.1441, 0.2120] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1280), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 216 | 4,622 | 0.0906 | 0.1280 |
| $>5{,}000$ km | 258 | 7,122 | 0.0761 | 0.1215 |

### August 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1529), and lowest for **4 AS hops** (mean loss 0.1027). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 2 | 0.1529 | 0.1529 | [0.1463, 0.1596] |
| 4 | 53 | 0.1376 | 0.1027 | [0.0000, 0.1692] |
| 5 | 3 | 0.1650 | 0.1250 | [0.1004, 0.1695] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1248), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 156 | 4,623 | 0.0490 | 0.1073 |
| $>5{,}000$ km | 133 | 6,691 | 0.1277 | 0.1248 |

### September 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1358), and lowest for **2 AS hops** (mean loss 0.0459). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0459 | 0.0459 | [0.0459, 0.0459] |
| 3 | 8 | 0.1120 | 0.1358 | [0.0681, 0.1641] |
| 4 | 75 | 0.0000 | 0.0502 | [0.0000, 0.1050] |
| 5 | 9 | 0.1016 | 0.1010 | [0.0048, 0.1169] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1117), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 478 | 4,662 | 0.0557 | 0.1065 |
| $>5{,}000$ km | 241 | 6,565 | 0.0728 | 0.1117 |

### October 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1136), and lowest for **2 AS hops** (mean loss 0.0191). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7 | 0.0102 | 0.0191 | [0.0051, 0.0281] |
| 3 | 73 | 0.1242 | 0.1057 | [0.0297, 0.1574] |
| 4 | 121 | 0.0236 | 0.0721 | [0.0000, 0.1504] |
| 5 | 15 | 0.0846 | 0.1136 | [0.0387, 0.1516] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1045), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 979 | 4,711 | 0.0237 | 0.0865 |
| $>5{,}000$ km | 174 | 6,642 | 0.0804 | 0.1045 |

### November 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1070), and lowest for **2 AS hops** (mean loss 0.0090). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 4 | 0.0099 | 0.0090 | [0.0039, 0.0151] |
| 3 | 144 | 0.1202 | 0.1070 | [0.0150, 0.1656] |
| 4 | 243 | 0.0148 | 0.0720 | [0.0000, 0.1462] |
| 5 | 15 | 0.0933 | 0.1029 | [0.0184, 0.1744] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0919), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 788 | 4,637 | 0.0241 | 0.0810 |
| $>5{,}000$ km | 265 | 8,043 | 0.0701 | 0.0919 |

### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0273), and lowest for **5 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 32 | 0.0004 | 0.0273 | [0.0000, 0.0176] |
| 4 | 84 | 0.0000 | 0.0224 | [0.0000, 0.0006] |
| 5 | 1 | 0.0001 | 0.0001 | [0.0001, 0.0001] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0295), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 77 | 1,665 | 0.0000 | 0.0284 |
| $>5{,}000$ km | 119 | 8,934 | 0.0009 | 0.0295 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1318), and lowest for **4 AS hops** (mean loss 0.0646). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6 | 0.1730 | 0.1318 | [0.1085, 0.1767] |
| 3 | 82 | 0.0122 | 0.0673 | [0.0000, 0.1339] |
| 4 | 125 | 0.0045 | 0.0646 | [0.0000, 0.1243] |
| 5 | 5 | 0.0908 | 0.1038 | [0.0859, 0.1166] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0725), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 381 | 1,807 | 0.0110 | 0.0635 |
| $>5{,}000$ km | 163 | 6,443 | 0.0269 | 0.0725 |

### February 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0721), and lowest for **5 AS hops** (mean loss 0.0622). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 187 | 0.0277 | 0.0721 | [0.0007, 0.1302] |
| 4 | 140 | 0.0031 | 0.0624 | [0.0000, 0.1425] |
| 5 | 23 | 0.0016 | 0.0622 | [0.0004, 0.1287] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0620), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 965 | 1,665 | 0.0043 | 0.0593 |
| $>5{,}000$ km | 204 | 7,252 | 0.0034 | 0.0620 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1002), and lowest for **4 AS hops** (mean loss 0.0760). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 219 | 0.0955 | 0.1002 | [0.0061, 0.1755] |
| 4 | 59 | 0.0486 | 0.0760 | [0.0003, 0.1478] |
| 5 | 12 | 0.0486 | 0.0800 | [0.0014, 0.1567] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0784), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 800 | 1,630 | 0.0074 | 0.0683 |
| $>5{,}000$ km | 179 | 5,673 | 0.0228 | 0.0784 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1077), and lowest for **3 AS hops** (mean loss 0.0596). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 63 | 0.0040 | 0.0596 | [0.0003, 0.1140] |
| 4 | 76 | 0.0797 | 0.0913 | [0.0014, 0.1629] |
| 5 | 33 | 0.0876 | 0.1077 | [0.0184, 0.1925] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0674), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 422 | 4,714 | 0.0011 | 0.0674 |
| $>5{,}000$ km | 174 | 7,845 | 0.0226 | 0.0661 |

### May 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1218), and lowest for **4 AS hops** (mean loss 0.0930). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.1094 | 0.1094 | [0.1094, 0.1094] |
| 3 | 91 | 0.0900 | 0.0946 | [0.0064, 0.1517] |
| 4 | 104 | 0.1026 | 0.0930 | [0.0007, 0.1708] |
| 5 | 53 | 0.1800 | 0.1218 | [0.0003, 0.2172] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0739), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 697 | 4,681 | 0.0035 | 0.0627 |
| $>5{,}000$ km | 206 | 8,954 | 0.0217 | 0.0739 |

### June 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1428), and lowest for **3 AS hops** (mean loss 0.0900). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 97 | 0.0910 | 0.0900 | [0.0341, 0.1242] |
| 4 | 36 | 0.1605 | 0.1428 | [0.0977, 0.1841] |
| 5 | 30 | 0.1649 | 0.1152 | [0.0013, 0.1992] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0838), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 506 | 1,413 | 0.0339 | 0.0724 |
| $>5{,}000$ km | 110 | 8,136 | 0.0710 | 0.0838 |

### July 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2624), and lowest for **3 AS hops** (mean loss 0.0668). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 112 | 0.0432 | 0.0668 | [0.0035, 0.1122] |
| 4 | 46 | 0.0095 | 0.0712 | [0.0002, 0.1782] |
| 5 | 2 | 0.2624 | 0.2624 | [0.2619, 0.2630] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0654), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 851 | 1,408 | 0.0173 | 0.0654 |
| $>5{,}000$ km | 125 | 5,331 | 0.0051 | 0.0596 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0895), and lowest for **4 AS hops** (mean loss 0.0683). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 97 | 0.0752 | 0.0710 | [0.0047, 0.1165] |
| 4 | 61 | 0.0741 | 0.0683 | [0.0001, 0.1314] |
| 5 | 1 | 0.0895 | 0.0895 | [0.0895, 0.0895] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0875), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 836 | 1,548 | 0.0069 | 0.0635 |
| $>5{,}000$ km | 226 | 5,917 | 0.0419 | 0.0875 |

### September 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0815), and lowest for **2 AS hops** (mean loss 0.0475). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 20 | 0.0110 | 0.0475 | [0.0000, 0.1012] |
| 3 | 306 | 0.0581 | 0.0700 | [0.0024, 0.1172] |
| 4 | 293 | 0.0318 | 0.0570 | [0.0014, 0.0954] |
| 5 | 16 | 0.0682 | 0.0815 | [0.0494, 0.0860] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0715), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,370 | 4,515 | 0.0237 | 0.0665 |
| $>5{,}000$ km | 1,406 | 5,940 | 0.0360 | 0.0715 |

### October 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1046), and lowest for **4 AS hops** (mean loss 0.0385). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 176 | 0.1070 | 0.1046 | [0.0120, 0.1587] |
| 3 | 1,089 | 0.0308 | 0.0630 | [0.0015, 0.1098] |
| 4 | 531 | 0.0045 | 0.0385 | [0.0005, 0.0717] |
| 5 | 57 | 0.0872 | 0.0934 | [0.0786, 0.1174] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0687), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4,562 | 3,873 | 0.0198 | 0.0687 |
| $>5{,}000$ km | 2,468 | 6,000 | 0.0070 | 0.0652 |

### November 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.2216), and lowest for **4 AS hops** (mean loss 0.0412). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 370 | 0.0699 | 0.0782 | [0.0006, 0.1228] |
| 3 | 1,486 | 0.0546 | 0.0684 | [0.0022, 0.1118] |
| 4 | 790 | 0.0072 | 0.0412 | [0.0006, 0.0756] |
| 5 | 245 | 0.0817 | 0.0764 | [0.0163, 0.1064] |
| 6 | 1 | 0.2216 | 0.2216 | [0.2216, 0.2216] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0697), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 7,302 | 1,479 | 0.0244 | 0.0697 |
| $>5{,}000$ km | 1,400 | 11,017 | 0.0066 | 0.0429 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### February 2025

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 115.8$ ms and loss $\geq 0.1021$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 115.8$ ms, loss $\geq 0.1021$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 115.3 | 12.9 | 0.0907 | 0 |

### March 2025

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 113.7$ ms and loss $\geq 0.0404$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 113.7$ ms, loss $\geq 0.0404$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 111.3 | 4.9 | 0.0270 | 0 |

### April 2025

Only 6.7% of schools (1 of 15) are underserved (RTT $\geq 106.4$ ms and loss $\geq 0.1452$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **1** (6.7%)
- Thresholds: RTT $\geq 106.4$ ms, loss $\geq 0.1452$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS262234](https://asrank.caida.org/asns/262234) | 5 | 88.0 | 27.5 | 0.0993 | 0 |
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 115.7 | 4.3 | 0.0010 | 0 |
| [AS269934](https://asrank.caida.org/asns/269934) | 2 | 112.9 | 11.4 | 0.1493 | 1 |
| [AS271971](https://asrank.caida.org/asns/271971) | 2 | 102.0 | 40.1 | 0.0695 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 1 | 72.8 | 14.4 | 0.1464 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 88.9 | 13.2 | 0.0832 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 91.4 | 8.8 | 0.1522 | 0 |
| [AS265767](https://asrank.caida.org/asns/265767) | 1 | 92.7 | 3.1 | 0.1707 | 0 |

### May 2025

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 135.0$ ms and loss $\geq 0.1504$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 135.0$ ms, loss $\geq 0.1504$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS262234](https://asrank.caida.org/asns/262234) | 3 | 91.4 | 48.4 | 0.1290 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 2 | 168.9 | 4.6 | 0.0659 | 0 |
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 99.5 | 4.0 | 0.0094 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 88.3 | 12.6 | 0.0788 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 1 | 72.8 | 18.6 | 0.1708 | 0 |
| [AS269934](https://asrank.caida.org/asns/269934) | 1 | 115.2 | 10.0 | 0.2023 | 0 |
| [AS271971](https://asrank.caida.org/asns/271971) | 1 | 189.4 | 0.3 | 0.0000 | 0 |

### June 2025

Only 0.0% of schools (0 of 9) are underserved (RTT $\geq 94.2$ ms and loss $\geq 0.1170$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 94.2$ ms, loss $\geq 0.1170$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 102.2 | 4.2 | 0.0130 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 2 | 84.3 | 60.1 | 0.0987 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 2 | 77.2 | 12.3 | 0.1359 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 75.2 | 11.3 | 0.0737 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 1 | 196.4 | 1.9 | 0.1057 | 0 |
| [AS269934](https://asrank.caida.org/asns/269934) | 1 | 92.1 | 12.7 | 0.1643 | 0 |

### July 2025

12.5% of schools (1 of 8) are underserved (RTT $\geq 101.5$ ms and loss $\geq 0.1723$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **8**
- Underserved (top quartile RTT + loss): **1** (12.5%)
- Thresholds: RTT $\geq 101.5$ ms, loss $\geq 0.1723$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS262234](https://asrank.caida.org/asns/262234) | 3 | 92.7 | 67.2 | 0.1692 | 1 |
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 102.7 | 4.7 | 0.0330 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 87.5 | 12.8 | 0.0872 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 1 | 71.9 | 15.2 | 0.1531 | 0 |
| [AS269934](https://asrank.caida.org/asns/269934) | 1 | 95.4 | 9.4 | 0.2207 | 0 |

### August 2025

22.2% of schools (2 of 9) are underserved (RTT $\geq 92.2$ ms and loss $\geq 0.0968$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **2** (22.2%)
- Thresholds: RTT $\geq 92.2$ ms, loss $\geq 0.0968$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 95.7 | 2.9 | 0.0701 | 1 |
| [AS262234](https://asrank.caida.org/asns/262234) | 2 | 85.4 | 50.9 | 0.0858 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 2 | 72.8 | 14.8 | 0.0995 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 2 | 24.9 | 18.6 | 0.0000 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 75.4 | 13.0 | 0.0648 | 0 |

### September 2025

Only 9.7% of schools (3 of 31) are underserved (RTT $\geq 95.3$ ms and loss $\geq 0.1694$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **31**
- Underserved (top quartile RTT + loss): **3** (9.7%)
- Thresholds: RTT $\geq 95.3$ ms, loss $\geq 0.1694$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 10 | 94.0 | 5.7 | 0.0096 | 1 |
| [AS271781](https://asrank.caida.org/asns/271781) | 9 | 92.6 | 17.8 | 0.1064 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 3 | 26.9 | 44.9 | 0.0882 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 3 | 26.8 | 15.1 | 0.0002 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 2 | 24.9 | 21.5 | 0.0000 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 2 | 86.2 | 42.6 | 0.2204 | 1 |
| [AS27923](https://asrank.caida.org/asns/27923) | 1 | 31.6 | 3.4 | 0.0000 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 97.1 | 20.3 | 0.1677 | 0 |

### October 2025

Only 7.5% of schools (3 of 40) are underserved (RTT $\geq 98.1$ ms and loss $\geq 0.1010$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **40**
- Underserved (top quartile RTT + loss): **3** (7.5%)
- Thresholds: RTT $\geq 98.1$ ms, loss $\geq 0.1010$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 11 | 94.0 | 5.6 | 0.0057 | 1 |
| [AS271781](https://asrank.caida.org/asns/271781) | 8 | 87.4 | 17.6 | 0.1010 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 5 | 27.3 | 19.1 | 0.0088 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 4 | 108.7 | 8.5 | 0.0126 | 1 |
| [AS27923](https://asrank.caida.org/asns/27923) | 3 | 30.8 | 11.5 | 0.0232 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 2 | 24.9 | 23.3 | 0.0000 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 2 | 75.4 | 68.4 | 0.0883 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 98.6 | 61.9 | 0.0616 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 1 | 73.9 | 55.3 | 0.0000 | 0 |
| [AS52468](https://asrank.caida.org/asns/52468) | 1 | 81.9 | 0.9 | 0.0172 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 1 | 116.8 | 9.7 | 0.0942 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 99.6 | 29.6 | 0.1228 | 1 |

### November 2025

Only 2.3% of schools (1 of 43) are underserved (RTT $\geq 100.6$ ms and loss $\geq 0.0916$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **43**
- Underserved (top quartile RTT + loss): **1** (2.3%)
- Thresholds: RTT $\geq 100.6$ ms, loss $\geq 0.0916$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 12 | 97.9 | 5.5 | 0.0134 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 6 | 88.3 | 17.2 | 0.0923 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 5 | 79.4 | 23.8 | 0.0001 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 5 | 24.9 | 18.2 | 0.0000 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 5 | 103.0 | 53.8 | 0.0335 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 4 | 27.9 | 24.9 | 0.0595 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 3 | 93.1 | 61.0 | 0.0777 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 2 | 73.7 | 31.0 | 0.0877 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 1 | 103.2 | 10.1 | 0.1070 | 1 |

### December 2025

Only 9.1% of schools (1 of 11) are underserved (RTT $\geq 93.5$ ms and loss $\geq 0.0456$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **1** (9.1%)
- Thresholds: RTT $\geq 93.5$ ms, loss $\geq 0.0456$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS264847](https://asrank.caida.org/asns/264847) | 3 | 25.0 | 36.5 | 0.0000 | 0 |
| [AS14754](https://asrank.caida.org/asns/14754) | 2 | 93.0 | 60.6 | 0.0064 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 2 | 83.5 | 85.2 | 0.0000 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 2 | 98.4 | 12.0 | 0.0575 | 1 |
| [AS262234](https://asrank.caida.org/asns/262234) | 1 | 79.6 | 77.3 | 0.0813 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 1 | 74.4 | 125.6 | 0.0785 | 0 |

### January 2026

Only 3.0% of schools (1 of 33) are underserved (RTT $\geq 98.5$ ms and loss $\geq 0.0904$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **33**
- Underserved (top quartile RTT + loss): **1** (3.0%)
- Thresholds: RTT $\geq 98.5$ ms, loss $\geq 0.0904$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 7 | 102.5 | 5.2 | 0.0000 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 5 | 25.0 | 11.0 | 0.0000 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 5 | 96.5 | 20.3 | 0.1500 | 1 |
| [AS269729](https://asrank.caida.org/asns/269729) | 3 | 75.8 | 15.8 | 0.0001 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 3 | 72.5 | 27.6 | 0.1231 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 3 | 94.8 | 13.2 | 0.0707 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 97.0 | 71.2 | 0.0562 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 2 | 28.2 | 24.1 | 0.0467 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 78.4 | 8.7 | 0.1033 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 1 | 98.4 | 6.1 | 0.0196 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 1 | 88.5 | 9.4 | 0.0997 | 0 |

### February 2026

Only 4.9% of schools (2 of 41) are underserved (RTT $\geq 99.5$ ms and loss $\geq 0.0860$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **41**
- Underserved (top quartile RTT + loss): **2** (4.9%)
- Thresholds: RTT $\geq 99.5$ ms, loss $\geq 0.0860$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 9 | 98.2 | 28.5 | 0.0000 | 1 |
| [AS52262](https://asrank.caida.org/asns/52262) | 7 | 110.0 | 16.5 | 0.0048 | 1 |
| [AS264847](https://asrank.caida.org/asns/264847) | 6 | 24.9 | 8.8 | 0.0000 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 5 | 78.7 | 9.2 | 0.0003 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 3 | 30.7 | 11.5 | 0.0096 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 3 | 96.7 | 12.7 | 0.1523 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 3 | 81.9 | 19.6 | 0.1461 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 2 | 88.2 | 67.6 | 0.0474 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 96.0 | 20.0 | 0.1385 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 1 | 87.3 | 10.5 | 0.1087 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 80.2 | 16.4 | 0.0860 | 0 |

### March 2026

Only 2.6% of schools (1 of 38) are underserved (RTT $\geq 95.8$ ms and loss $\geq 0.0849$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **38**
- Underserved (top quartile RTT + loss): **1** (2.6%)
- Thresholds: RTT $\geq 95.8$ ms, loss $\geq 0.0849$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 11 | 95.9 | 29.5 | 0.0018 | 1 |
| [AS264847](https://asrank.caida.org/asns/264847) | 8 | 24.9 | 29.6 | 0.0000 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 5 | 78.2 | 21.0 | 0.1517 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 5 | 82.5 | 11.4 | 0.0579 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 4 | 126.8 | 17.4 | 0.0257 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 2 | 29.4 | 24.8 | 0.0541 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 1 | 94.5 | 17.9 | 0.2096 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 1 | 90.5 | 67.4 | 0.0925 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 1 | 89.7 | 10.0 | 0.1211 | 0 |

### April 2026

Only 3.0% of schools (1 of 33) are underserved (RTT $\geq 105.7$ ms and loss $\geq 0.0803$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **33**
- Underserved (top quartile RTT + loss): **1** (3.0%)
- Thresholds: RTT $\geq 105.7$ ms, loss $\geq 0.0803$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 10 | 101.3 | 27.2 | 0.0020 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 6 | 81.5 | 10.5 | 0.0586 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 5 | 108.3 | 14.1 | 0.0044 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 4 | 98.6 | 11.1 | 0.0755 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 3 | 25.2 | 37.1 | 0.1014 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 3 | 24.9 | 36.1 | 0.0000 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 2 | 176.3 | 39.8 | 0.0064 | 0 |

### May 2026

Only 5.6% of schools (2 of 36) are underserved (RTT $\geq 97.6$ ms and loss $\geq 0.0991$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **36**
- Underserved (top quartile RTT + loss): **2** (5.6%)
- Thresholds: RTT $\geq 97.6$ ms, loss $\geq 0.0991$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 8 | 101.4 | 24.2 | 0.0000 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 6 | 81.1 | 19.4 | 0.0155 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 5 | 91.9 | 9.9 | 0.0227 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 3 | 24.9 | 26.6 | 0.0000 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 3 | 102.5 | 15.8 | 0.0000 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 2 | 31.2 | 24.6 | 0.0550 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 2 | 82.4 | 70.6 | 0.0005 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 2 | 88.3 | 64.1 | 0.0368 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 2 | 88.6 | 18.7 | 0.1976 | 1 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 88.0 | 9.1 | 0.1146 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 120.0 | 5.7 | 0.0058 | 0 |

### June 2026

Only 6.9% of schools (2 of 29) are underserved (RTT $\geq 102.9$ ms and loss $\geq 0.1046$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **29**
- Underserved (top quartile RTT + loss): **2** (6.9%)
- Thresholds: RTT $\geq 102.9$ ms, loss $\geq 0.1046$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 8 | 105.4 | 24.5 | 0.0000 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 7 | 89.2 | 57.9 | 0.0818 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 3 | 98.4 | 16.1 | 0.0000 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 3 | 34.4 | 11.5 | 0.0375 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 2 | 88.8 | 18.8 | 0.1949 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 2 | 24.8 | 37.6 | 0.0006 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 96.3 | 10.1 | 0.1106 | 1 |
| [AS271781](https://asrank.caida.org/asns/271781) | 2 | 92.5 | 21.3 | 0.0663 | 0 |

### July 2026

Only 6.8% of schools (3 of 44) are underserved (RTT $\geq 100.9$ ms and loss $\geq 0.0604$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **44**
- Underserved (top quartile RTT + loss): **3** (6.8%)
- Thresholds: RTT $\geq 100.9$ ms, loss $\geq 0.0604$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 8 | 102.3 | 20.3 | 0.0097 | 2 |
| [AS52262](https://asrank.caida.org/asns/52262) | 8 | 96.6 | 21.8 | 0.0010 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 7 | 24.8 | 4.8 | 0.0000 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 4 | 31.1 | 23.8 | 0.0560 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 4 | 93.5 | 9.7 | 0.0129 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 3 | 83.7 | 105.3 | 0.0046 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 3 | 75.5 | 9.2 | 0.0001 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 2 | 86.0 | 18.3 | 0.1995 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 97.1 | 9.7 | 0.1040 | 1 |
| [AS64150](https://asrank.caida.org/asns/64150) | 1 | 102.4 | 136.4 | 0.0466 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 1 | 102.7 | 40.7 | 0.0120 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 96.5 | 46.9 | 0.0010 | 0 |

### August 2026

11.3% of schools (6 of 53) are underserved (RTT $\geq 101.1$ ms and loss $\geq 0.1151$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **53**
- Underserved (top quartile RTT + loss): **6** (11.3%)
- Thresholds: RTT $\geq 101.1$ ms, loss $\geq 0.1151$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 12 | 101.2 | 31.5 | 0.0736 | 3 |
| [AS52262](https://asrank.caida.org/asns/52262) | 12 | 100.3 | 10.2 | 0.0275 | 2 |
| [AS264847](https://asrank.caida.org/asns/264847) | 5 | 24.8 | 8.8 | 0.0000 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 5 | 82.2 | 9.1 | 0.0001 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 4 | 29.0 | 23.9 | 0.0371 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 3 | 76.6 | 19.1 | 0.1379 | 1 |
| [AS271781](https://asrank.caida.org/asns/271781) | 3 | 89.7 | 13.2 | 0.1151 | 0 |
| [AS273189](https://asrank.caida.org/asns/273189) | 2 | 87.9 | 53.9 | 0.0064 | 0 |
| [AS64150](https://asrank.caida.org/asns/64150) | 2 | 74.5 | 125.6 | 0.1324 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 96.7 | 10.4 | 0.0978 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 1 | 88.3 | 94.1 | 0.1354 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 1 | 96.7 | 37.8 | 0.0000 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 97.9 | 26.6 | 0.0075 | 0 |

### September 2026

Only 4.8% of schools (6 of 125) are underserved (RTT $\geq 98.5$ ms and loss $\geq 0.1104$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **125**
- Underserved (top quartile RTT + loss): **6** (4.8%)
- Thresholds: RTT $\geq 98.5$ ms, loss $\geq 0.1104$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14754](https://asrank.caida.org/asns/14754) | 31 | 97.7 | 34.4 | 0.0017 | 2 |
| [AS52262](https://asrank.caida.org/asns/52262) | 13 | 96.5 | 29.0 | 0.0077 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 11 | 94.5 | 25.7 | 0.1104 | 0 |
| [AS263725](https://asrank.caida.org/asns/263725) | 11 | 74.8 | 56.6 | 0.0965 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 8 | 48.4 | 11.3 | 0.0368 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 8 | 84.5 | 102.7 | 0.0463 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 6 | 24.8 | 21.9 | 0.0000 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 5 | 100.1 | 93.6 | 0.0340 | 0 |
| [AS20299](https://asrank.caida.org/asns/20299) | 5 | 85.5 | 103.8 | 0.0927 | 1 |
| [AS52468](https://asrank.caida.org/asns/52468) | 5 | 63.5 | 24.5 | 0.1167 | 0 |
| [AS7727](https://asrank.caida.org/asns/7727) | 4 | 79.1 | 29.6 | 0.0765 | 0 |
| [AS27696](https://asrank.caida.org/asns/27696) | 3 | 78.8 | 12.2 | 0.0407 | 1 |
| [AS262146](https://asrank.caida.org/asns/262146) | 3 | 79.1 | 19.3 | 0.1534 | 1 |
| [AS262262](https://asrank.caida.org/asns/262262) | 2 | 88.6 | 110.9 | 0.0480 | 0 |
| [AS64150](https://asrank.caida.org/asns/64150) | 2 | 82.7 | 66.1 | 0.0623 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 2 | 93.0 | 20.9 | 0.0656 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 89.0 | 9.9 | 0.1019 | 0 |
| [AS267761](https://asrank.caida.org/asns/267761) | 1 | 99.3 | 12.8 | 0.0016 | 0 |
| [AS265735](https://asrank.caida.org/asns/265735) | 1 | 27.6 | 6.7 | 0.0000 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 126.7 | 16.8 | 0.1132 | 1 |
| [AS273189](https://asrank.caida.org/asns/273189) | 1 | 90.5 | 58.4 | 0.0410 | 0 |

### October 2026

Only 5.2% of schools (12 of 231) are underserved (RTT $\geq 97.8$ ms and loss $\geq 0.0765$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **231**
- Underserved (top quartile RTT + loss): **12** (5.2%)
- Thresholds: RTT $\geq 97.8$ ms, loss $\geq 0.0765$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 50 | 94.9 | 51.3 | 0.0096 | 3 |
| [AS14754](https://asrank.caida.org/asns/14754) | 31 | 97.1 | 35.6 | 0.0002 | 0 |
| [AS52262](https://asrank.caida.org/asns/52262) | 29 | 96.1 | 42.4 | 0.0071 | 1 |
| [AS27923](https://asrank.caida.org/asns/27923) | 23 | 59.1 | 29.7 | 0.0399 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 15 | 81.3 | 43.8 | 0.0010 | 1 |
| [AS264847](https://asrank.caida.org/asns/264847) | 14 | 24.6 | 10.0 | 0.0000 | 0 |
| [AS52468](https://asrank.caida.org/asns/52468) | 13 | 87.2 | 14.4 | 0.0765 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 13 | 30.5 | 32.2 | 0.0883 | 0 |
| [AS20299](https://asrank.caida.org/asns/20299) | 8 | 94.0 | 20.5 | 0.0040 | 0 |
| [AS7727](https://asrank.caida.org/asns/7727) | 5 | 88.2 | 11.0 | 0.1482 | 2 |
| [AS262234](https://asrank.caida.org/asns/262234) | 5 | 95.8 | 13.2 | 0.0833 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 4 | 59.3 | 6.7 | 0.0101 | 0 |
| [AS27696](https://asrank.caida.org/asns/27696) | 3 | 38.7 | 10.8 | 0.1242 | 1 |
| [AS267761](https://asrank.caida.org/asns/267761) | 3 | 90.6 | 22.9 | 0.0064 | 0 |
| [AS273189](https://asrank.caida.org/asns/273189) | 2 | 88.7 | 44.1 | 0.1225 | 0 |
| [AS267803](https://asrank.caida.org/asns/267803) | 2 | 98.2 | 24.0 | 0.0891 | 1 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 97.5 | 9.8 | 0.1174 | 1 |
| [AS271781](https://asrank.caida.org/asns/271781) | 2 | 90.8 | 21.3 | 0.0658 | 0 |
| [AS28088](https://asrank.caida.org/asns/28088) | 1 | 76.5 | 8.4 | 0.1441 | 0 |
| [AS52422](https://asrank.caida.org/asns/52422) | 1 | 93.1 | 122.4 | 0.0681 | 0 |
| [AS263686](https://asrank.caida.org/asns/263686) | 1 | 88.7 | 20.3 | 0.0000 | 0 |
| [AS262262](https://asrank.caida.org/asns/262262) | 1 | 100.2 | 31.0 | 0.0004 | 0 |
| [AS265735](https://asrank.caida.org/asns/265735) | 1 | 27.8 | 142.7 | 0.0000 | 0 |
| [AS269919](https://asrank.caida.org/asns/269919) | 1 | 132.2 | 28.6 | 0.0963 | 1 |
| [AS272056](https://asrank.caida.org/asns/272056) | 1 | 91.2 | 23.0 | 0.0000 | 0 |

### November 2026

Only 5.0% of schools (14 of 280) are underserved (RTT $\geq 96.0$ ms and loss $\geq 0.0765$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **280**
- Underserved (top quartile RTT + loss): **14** (5.0%)
- Thresholds: RTT $\geq 96.0$ ms, loss $\geq 0.0765$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS52262](https://asrank.caida.org/asns/52262) | 50 | 104.5 | 38.1 | 0.0049 | 5 |
| [AS14593](https://asrank.caida.org/asns/14593) | 44 | 91.1 | 68.2 | 0.0257 | 0 |
| [AS14754](https://asrank.caida.org/asns/14754) | 31 | 93.9 | 41.4 | 0.0055 | 1 |
| [AS263725](https://asrank.caida.org/asns/263725) | 23 | 78.9 | 16.3 | 0.0838 | 0 |
| [AS264847](https://asrank.caida.org/asns/264847) | 23 | 24.9 | 17.7 | 0.0000 | 0 |
| [AS27923](https://asrank.caida.org/asns/27923) | 20 | 54.7 | 29.2 | 0.0461 | 0 |
| [AS27884](https://asrank.caida.org/asns/27884) | 19 | 79.0 | 111.1 | 0.0089 | 0 |
| [AS52468](https://asrank.caida.org/asns/52468) | 18 | 83.4 | 19.1 | 0.1018 | 0 |
| [AS267761](https://asrank.caida.org/asns/267761) | 9 | 86.4 | 65.8 | 0.0410 | 0 |
| [AS20299](https://asrank.caida.org/asns/20299) | 9 | 112.5 | 21.4 | 0.0486 | 2 |
| [AS263686](https://asrank.caida.org/asns/263686) | 4 | 86.4 | 31.4 | 0.0000 | 0 |
| [AS262234](https://asrank.caida.org/asns/262234) | 4 | 96.1 | 65.1 | 0.1120 | 3 |
| [AS7727](https://asrank.caida.org/asns/7727) | 4 | 92.1 | 2.1 | 0.1276 | 0 |
| [AS27696](https://asrank.caida.org/asns/27696) | 3 | 101.8 | 8.2 | 0.1182 | 2 |
| [AS265735](https://asrank.caida.org/asns/265735) | 3 | 27.6 | 103.5 | 0.0384 | 0 |
| [AS271781](https://asrank.caida.org/asns/271781) | 3 | 85.9 | 10.7 | 0.0028 | 0 |
| [AS273189](https://asrank.caida.org/asns/273189) | 2 | 91.3 | 44.4 | 0.0945 | 0 |
| [AS269780](https://asrank.caida.org/asns/269780) | 2 | 91.1 | 10.1 | 0.1081 | 0 |
| [AS262146](https://asrank.caida.org/asns/262146) | 2 | 86.8 | 53.1 | 0.0875 | 0 |
| [AS23383](https://asrank.caida.org/asns/23383) | 1 | 93.0 | 48.2 | 0.0888 | 0 |
| [AS28088](https://asrank.caida.org/asns/28088) | 1 | 100.4 | 1.7 | 0.1349 | 1 |
| [AS64150](https://asrank.caida.org/asns/64150) | 1 | 83.8 | 8.3 | 0.0644 | 0 |
| [AS262262](https://asrank.caida.org/asns/262262) | 1 | 91.6 | 31.5 | 0.0000 | 0 |
| [AS267803](https://asrank.caida.org/asns/267803) | 1 | 79.1 | 18.7 | 0.0000 | 0 |
| [AS269973](https://asrank.caida.org/asns/269973) | 1 | 29.6 | 23.8 | 0.0072 | 0 |
| [AS272056](https://asrank.caida.org/asns/272056) | 1 | 85.3 | 23.5 | 0.0000 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 7,379 of 8,702 traceroutes (84.8%) were attributed to a school, covering 195 of 197 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 1355 client IPs carry 195 schools: counting IPs overstates the school count by $6.95\times$. 67 IPs (4.9%) serve more than one school (up to 19), and 154 schools (79.0%) appear on more than one IP (up to 33). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 173 schools with at least 5 attributed tests, median RTT across schools is 89 ms and 7 (4.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 8.9% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 73% of the variance in school median RTT (log scale; 12 ISPs, 162 schools), leaving 27% unexplained. Most of the gap between schools is therefore explained by *which* ISP they are on, making procurement the lever rather than routing. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.29$ | $1.4\times 10^{-4}$ | 173 | yes |
| AS path length vs median RTT | $-0.29$ | $<10^{-4}$ | 173 | yes |
| Transit countries vs median RTT | $+0.38$ | $<10^{-4}$ | 173 | yes |
| Path churn vs median loss | $-0.13$ | $0.080$ | 173 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 2 distinct IXPs; 616 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 616 | 8.3% | 61 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), Newcom Limited ([AS20299](https://asrank.caida.org/asns/20299)) |
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 25 | 0.3% | 1 | ENRED S.DE.R.L ([AS263725](https://asrank.caida.org/asns/263725)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `39f499f6` | ENRED S.DE.R.L ([AS27696](https://asrank.caida.org/asns/27696)) | La Ceiba-Atlántida-HN | 15 | 138 | 6.6 | 0.168 | 0% | — | 2 | yes |
| `57793154` | Telefónica Celular S.A ([AS52262](https://asrank.caida.org/asns/52262)) | San Pedro Sula-Cortés-HN | 61 | 133 | 33.7 | 0.036 | 0% | — | 1 |  |
| `eefadb00` | Telefónica Celular S.A ([AS52262](https://asrank.caida.org/asns/52262)) | San Pedro Sula-Cortés-HN | 30 | 131 | 26.3 | 0.001 | 7% | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 |  |
| `e3921bea` | Telgua ([AS14754](https://asrank.caida.org/asns/14754)) | San Pedro Sula-Cortés-HN | 15 | 131 | 39.4 | 0.025 | 20% | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 3 |  |
| `bcc278e6` | Telgua ([AS14754](https://asrank.caida.org/asns/14754)) | Tegucigalpa-Francisco Morazán-HN | 49 | 124 | 16.1 | 0.008 | 6% | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 |  |
| `b9e0c917` | Telefónica Celular S.A ([AS52262](https://asrank.caida.org/asns/52262)) | San Pedro Sula-Cortés-HN | 43 | 119 | 0.5 | 0.001 | 0% | — | 1 |  |
| `856fcdcf` | Telefónica Celular S.A ([AS52262](https://asrank.caida.org/asns/52262)) | San Pedro Sula-Cortés-HN | 28 | 117 | 3.6 | 0.004 | 0% | — | 1 |  |
| `989d8b4a` | Telgua ([AS14754](https://asrank.caida.org/asns/14754)) | San Pedro Sula-Cortés-HN | 57 | 115 | 38.8 | 0.000 | 2% | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 |  |
| `c04d766c` | Telgua ([AS14754](https://asrank.caida.org/asns/14754)) | San Pedro Sula-Cortés-HN | 47 | 114 | 51.4 | 0.201 | 4% | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 | yes |
| `dd86bbad` | Telefónica Celular S.A ([AS52262](https://asrank.caida.org/asns/52262)) | Tegucigalpa-Francisco Morazán-HN | 41 | 114 | 95.5 | 0.000 | 0% | — | 1 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Telgua | [AS14754](https://asrank.caida.org/asns/14754) | 51 | 93 | 14 | 4% ± 10% | 3 |
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 26 | 93 | 4 | 39% ± 14% | 0 |
| Telefónica Celular S.A | [AS52262](https://asrank.caida.org/asns/52262) | 17 | 104 | 17 | 1% ± 2% | 1 |
| UFINET PANAMA S.A. | [AS52468](https://asrank.caida.org/asns/52468) | 17 | 79 | 32 | 1% ± 4% | 0 |
| TEVISAT, S.A. | [AS27923](https://asrank.caida.org/asns/27923) | 12 | 55 | 26 | 0% ± 1% | 0 |
| ENRED S.DE.R.L | [AS263725](https://asrank.caida.org/asns/263725) | 10 | 32 | 53 | 5% ± 10% | 0 |
| ENRED S.DE.R.L | [AS264847](https://asrank.caida.org/asns/264847) | 8 | 25 | 0 | 0% ± 0% | 0 |
| Newcom Limited | [AS20299](https://asrank.caida.org/asns/20299) | 7 | 91 | 7 | 30% ± 19% | 0 |
| CABLECOLOR S.A. | [AS27884](https://asrank.caida.org/asns/27884) | 5 | 79 | 4 | 0% ± 0% | 0 |
| ENRED S.DE.R.L | [AS27696](https://asrank.caida.org/asns/27696) | 3 | 102 | 46 | 0% ± 0% | 2 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 5,603 of 7,379 attributed tests (75.9%) reported a Wi-Fi link, across 157 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **5% of Wi-Fi tests (262, across 45 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.03 km from the school GIGA has registered, but 2 km at the 90th percentile and 137 km at worst, with 136 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 137 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Band | 2.4 GHz | 104 | 76% |
| Band | 5 GHz | 33 | 24% |

**Where throughput variation lives.** Of the spread in school median throughput, band explains 21% (2 groups, 137 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 104 | 23.8 | nan | nan | 90 |
| 5 GHz | 33 | 56.0 | nan | nan | 91 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._


### February 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **54.0 ms** between the best hour (12:00, 85.6 ms) and the worst (08:00, 139.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (49 tests); quietest: 06:00 (2)
- Median RTT: best at 12:00 (85.6 ms), worst at 08:00 (139.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 51 | 116.8 | 19.7 | 0.1838 |
| Tuesday | 42 | 98.6 | 4.6 | 0.1120 |
| Wednesday | 32 | 116.6 | 5.0 | 0.0646 |
| Thursday | 51 | 112.6 | 6.6 | 0.1688 |
| Friday | 19 | 116.5 | 3.8 | 0.0000 |
| Saturday | 4 | 119.8 | 8.3 | 0.0000 |

- Tests/day: mean=8, min=2, max=16
- IPs/day: mean=1

### March 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **46.1 ms** between the best hour (15:00, 90.6 ms) and the worst (16:00, 136.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (58 tests); quietest: 12:00 (3)
- Median RTT: best at 15:00 (90.6 ms), worst at 16:00 (136.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 17 | 96.4 | 5.2 | 0.3953 |
| Tuesday | 54 | 95.0 | 4.6 | 0.0343 |
| Wednesday | 42 | 105.5 | 4.9 | 0.0117 |
| Thursday | 29 | 132.3 | 4.8 | 0.3623 |
| Friday | 23 | 118.4 | 5.1 | 0.0376 |
| Saturday | 12 | 120.0 | 5.0 | 0.3635 |

- Tests/day: mean=8, min=1, max=30
- IPs/day: mean=1

### April 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **40.2 ms** between the best hour (23:00, 74.0 ms) and the worst (07:00, 114.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (112 tests); quietest: 05:00 (3)
- Median RTT: best at 23:00 (74.0 ms), worst at 07:00 (114.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 98 | 98.8 | 7.0 | 0.0838 |
| Tuesday | 153 | 96.1 | 7.3 | 0.0569 |
| Wednesday | 182 | 95.9 | 7.9 | 0.0917 |
| Thursday | 155 | 97.9 | 8.1 | 0.0559 |
| Friday | 141 | 94.7 | 8.7 | 0.1198 |
| Saturday | 11 | 101.8 | 14.4 | 0.1372 |
| Sunday | 26 | 101.6 | 5.3 | 0.0232 |

- Tests/day: mean=26, min=1, max=79
- IPs/day: mean=4

### May 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **33.0 ms** between the best hour (00:00, 72.3 ms) and the worst (15:00, 105.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (159 tests); quietest: 22:00 (2)
- Median RTT: best at 00:00 (72.3 ms), worst at 15:00 (105.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 178 | 95.8 | 12.9 | 0.1016 |
| Tuesday | 261 | 94.0 | 8.4 | 0.0765 |
| Wednesday | 185 | 93.8 | 11.8 | 0.1153 |
| Thursday | 139 | 97.3 | 7.6 | 0.0149 |
| Friday | 164 | 94.8 | 8.6 | 0.0673 |
| Saturday | 32 | 91.7 | 7.9 | 0.1400 |
| Sunday | 6 | 91.2 | 36.8 | 0.1891 |

- Tests/day: mean=31, min=3, max=90
- IPs/day: mean=4

### June 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **41.0 ms** between the best hour (18:00, 75.9 ms) and the worst (17:00, 116.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (126 tests); quietest: 21:00 (4)
- Median RTT: best at 18:00 (75.9 ms), worst at 17:00 (116.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 148 | 95.8 | 7.4 | 0.0379 |
| Tuesday | 134 | 92.1 | 9.0 | 0.0663 |
| Wednesday | 134 | 92.6 | 8.3 | 0.0630 |
| Thursday | 130 | 93.6 | 8.8 | 0.0756 |
| Friday | 105 | 91.6 | 6.7 | 0.0817 |
| Saturday | 33 | 87.6 | 28.3 | 0.0938 |
| Sunday | 10 | 94.4 | 33.9 | 0.1363 |

- Tests/day: mean=22, min=1, max=52
- IPs/day: mean=3

### July 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **33.3 ms** between the best hour (04:00, 77.6 ms) and the worst (12:00, 110.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (79 tests); quietest: 20:00 (1)
- Median RTT: best at 04:00 (77.6 ms), worst at 12:00 (110.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 116 | 104.3 | 8.1 | 0.0520 |
| Tuesday | 92 | 89.6 | 9.8 | 0.1185 |
| Wednesday | 94 | 94.9 | 9.4 | 0.0831 |
| Thursday | 107 | 93.6 | 9.7 | 0.1430 |
| Friday | 52 | 93.4 | 10.0 | 0.0720 |
| Saturday | 10 | 92.1 | 23.1 | 0.0403 |
| Sunday | 3 | 72.5 | 28.0 | 0.1452 |

- Tests/day: mean=17, min=1, max=48
- IPs/day: mean=4

### August 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **98.5 ms** between the best hour (00:00, 24.8 ms) and the worst (20:00, 123.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **13:00** (43 tests); quietest: 00:00 (1)
- Median RTT: best at 00:00 (24.8 ms), worst at 20:00 (123.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 43 | 90.5 | 7.7 | 0.0756 |
| Tuesday | 50 | 88.4 | 8.3 | 0.0738 |
| Wednesday | 49 | 94.5 | 7.3 | 0.0707 |
| Thursday | 78 | 92.3 | 3.7 | 0.0890 |
| Friday | 40 | 95.0 | 8.8 | 0.0775 |
| Saturday | 14 | 91.2 | 9.0 | 0.0393 |
| Sunday | 15 | 76.0 | 19.1 | 0.0624 |

- Tests/day: mean=8, min=1, max=34
- IPs/day: mean=3

### September 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **36.8 ms** between the best hour (21:00, 64.8 ms) and the worst (02:00, 101.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (90 tests); quietest: 05:00 (1)
- Median RTT: best at 21:00 (64.8 ms), worst at 02:00 (101.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 122 | 86.6 | 7.8 | 0.0979 |
| Tuesday | 135 | 92.4 | 9.4 | 0.0251 |
| Wednesday | 123 | 93.8 | 8.5 | 0.0546 |
| Thursday | 158 | 92.1 | 6.9 | 0.0707 |
| Friday | 128 | 86.8 | 13.6 | 0.0834 |
| Saturday | 30 | 87.2 | 15.8 | 0.0902 |
| Sunday | 23 | 95.8 | 17.2 | 0.0001 |

- Tests/day: mean=24, min=2, max=64
- IPs/day: mean=9

### October 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **88.3 ms** between the best hour (03:00, 25.4 ms) and the worst (23:00, 113.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (159 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (25.4 ms), worst at 23:00 (113.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 210 | 91.3 | 8.4 | 0.0254 |
| Tuesday | 196 | 91.2 | 9.7 | 0.0370 |
| Wednesday | 234 | 91.5 | 8.7 | 0.0236 |
| Thursday | 233 | 90.3 | 11.4 | 0.0489 |
| Friday | 213 | 90.2 | 10.1 | 0.0450 |
| Saturday | 33 | 98.8 | 9.4 | 0.0023 |
| Sunday | 34 | 84.2 | 15.7 | 0.0199 |

- Tests/day: mean=36, min=3, max=68
- IPs/day: mean=15

### November 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **94.6 ms** between the best hour (04:00, 12.5 ms) and the worst (01:00, 107.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (168 tests); quietest: 01:00 (1)
- Median RTT: best at 04:00 (12.5 ms), worst at 01:00 (107.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 186 | 92.0 | 12.9 | 0.0488 |
| Tuesday | 187 | 92.3 | 9.8 | 0.0659 |
| Wednesday | 189 | 91.6 | 11.5 | 0.0257 |
| Thursday | 195 | 92.2 | 19.4 | 0.0560 |
| Friday | 166 | 91.9 | 11.2 | 0.0120 |
| Saturday | 92 | 92.0 | 24.3 | 0.0377 |
| Sunday | 38 | 84.3 | 28.0 | 0.0040 |

- Tests/day: mean=34, min=1, max=64
- IPs/day: mean=15

### December 2025

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **526.3 ms** between the best hour (04:00, 24.9 ms) and the worst (23:00, 551.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (28 tests); quietest: 04:00 (1)
- Median RTT: best at 04:00 (24.9 ms), worst at 23:00 (551.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 38 | 80.5 | 36.7 | 0.0000 |
| Tuesday | 23 | 79.2 | 24.1 | 0.0000 |
| Wednesday | 36 | 82.1 | 16.6 | 0.0007 |
| Thursday | 30 | 80.2 | 21.5 | 0.0002 |
| Friday | 25 | 96.7 | 23.4 | 0.0000 |
| Saturday | 21 | 96.1 | 7.7 | 0.0002 |
| Sunday | 23 | 99.7 | 16.7 | 0.0001 |

- Tests/day: mean=7, min=2, max=19
- IPs/day: mean=4

### January 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **85.3 ms** between the best hour (04:00, 24.9 ms) and the worst (02:00, 110.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (97 tests); quietest: 01:00 (1)
- Median RTT: best at 04:00 (24.9 ms), worst at 02:00 (110.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 94 | 84.3 | 16.4 | 0.0043 |
| Tuesday | 96 | 91.7 | 9.4 | 0.0041 |
| Wednesday | 78 | 99.4 | 13.5 | 0.0491 |
| Thursday | 100 | 91.5 | 11.1 | 0.0318 |
| Friday | 101 | 91.8 | 11.0 | 0.0205 |
| Saturday | 35 | 92.1 | 33.1 | 0.0007 |
| Sunday | 40 | 93.3 | 15.8 | 0.0037 |

- Tests/day: mean=15, min=1, max=46
- IPs/day: mean=8

### February 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **77.2 ms** between the best hour (21:00, 26.2 ms) and the worst (22:00, 103.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (193 tests); quietest: 05:00 (1)
- Median RTT: best at 21:00 (26.2 ms), worst at 22:00 (103.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 225 | 87.1 | 12.0 | 0.0019 |
| Tuesday | 191 | 87.4 | 13.0 | 0.0031 |
| Wednesday | 240 | 95.5 | 10.5 | 0.0078 |
| Thursday | 237 | 90.2 | 11.6 | 0.0063 |
| Friday | 202 | 92.0 | 13.8 | 0.0082 |
| Saturday | 37 | 88.3 | 27.7 | 0.0015 |
| Sunday | 37 | 103.3 | 30.8 | 0.0019 |

- Tests/day: mean=33, min=1, max=69
- IPs/day: mean=17

### March 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **73.6 ms** between the best hour (03:00, 24.3 ms) and the worst (19:00, 98.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (131 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (24.3 ms), worst at 19:00 (98.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 209 | 85.0 | 16.2 | 0.0060 |
| Tuesday | 249 | 93.0 | 19.8 | 0.0157 |
| Wednesday | 166 | 92.4 | 14.5 | 0.0038 |
| Thursday | 150 | 83.9 | 21.5 | 0.0138 |
| Friday | 127 | 93.8 | 22.5 | 0.0698 |
| Saturday | 30 | 85.3 | 22.9 | 0.0006 |
| Sunday | 48 | 80.7 | 27.4 | 0.0004 |

- Tests/day: mean=26, min=1, max=118
- IPs/day: mean=12

### April 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **110.8 ms** between the best hour (02:00, 24.9 ms) and the worst (22:00, 135.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (81 tests); quietest: 02:00 (1)
- Median RTT: best at 02:00 (24.9 ms), worst at 22:00 (135.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 121 | 93.8 | 20.8 | 0.0005 |
| Tuesday | 119 | 94.9 | 21.1 | 0.0008 |
| Wednesday | 123 | 94.1 | 24.3 | 0.0311 |
| Thursday | 115 | 98.9 | 18.5 | 0.0056 |
| Friday | 72 | 93.9 | 22.9 | 0.0005 |
| Saturday | 24 | 97.8 | 11.5 | 0.0187 |
| Sunday | 22 | 84.6 | 24.5 | 0.0052 |

- Tests/day: mean=21, min=2, max=50
- IPs/day: mean=11

### May 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **81.5 ms** between the best hour (04:00, 24.8 ms) and the worst (21:00, 106.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (130 tests); quietest: 03:00 (1)
- Median RTT: best at 04:00 (24.8 ms), worst at 21:00 (106.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 194 | 89.3 | 21.0 | 0.0057 |
| Tuesday | 192 | 94.0 | 22.8 | 0.0072 |
| Wednesday | 172 | 94.4 | 21.4 | 0.0115 |
| Thursday | 171 | 91.7 | 18.4 | 0.0027 |
| Friday | 115 | 88.3 | 28.2 | 0.0341 |
| Saturday | 28 | 89.8 | 27.2 | 0.0001 |
| Sunday | 31 | 85.9 | 41.9 | 0.0000 |

- Tests/day: mean=26, min=1, max=56
- IPs/day: mean=13

### June 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **116.5 ms** between the best hour (21:00, 24.3 ms) and the worst (23:00, 140.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (111 tests); quietest: 05:00 (1)
- Median RTT: best at 21:00 (24.3 ms), worst at 23:00 (140.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 139 | 88.5 | 19.5 | 0.0522 |
| Tuesday | 140 | 81.0 | 21.9 | 0.0624 |
| Wednesday | 116 | 89.6 | 25.7 | 0.0410 |
| Thursday | 113 | 87.0 | 26.0 | 0.0262 |
| Friday | 86 | 89.3 | 24.5 | 0.0652 |
| Saturday | 15 | 45.7 | 44.0 | 0.0000 |
| Sunday | 7 | 80.2 | 17.4 | 0.0000 |

- Tests/day: mean=20, min=1, max=42
- IPs/day: mean=11

### July 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **84.4 ms** between the best hour (05:00, 24.8 ms) and the worst (22:00, 109.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (164 tests); quietest: 02:00 (1)
- Median RTT: best at 05:00 (24.8 ms), worst at 22:00 (109.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 174 | 88.0 | 17.1 | 0.0350 |
| Tuesday | 187 | 90.0 | 16.2 | 0.0171 |
| Wednesday | 193 | 92.9 | 18.4 | 0.0169 |
| Thursday | 220 | 84.7 | 15.1 | 0.0032 |
| Friday | 150 | 83.4 | 18.7 | 0.0164 |
| Saturday | 31 | 88.4 | 19.9 | 0.0019 |
| Sunday | 36 | 90.2 | 23.8 | 0.0243 |

- Tests/day: mean=25, min=1, max=69
- IPs/day: mean=14

### August 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **76.7 ms** between the best hour (02:00, 24.2 ms) and the worst (22:00, 100.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (151 tests); quietest: 23:00 (1)
- Median RTT: best at 02:00 (24.2 ms), worst at 22:00 (100.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 237 | 89.2 | 18.0 | 0.0067 |
| Tuesday | 209 | 88.1 | 15.6 | 0.0082 |
| Wednesday | 177 | 91.9 | 20.1 | 0.0337 |
| Thursday | 176 | 93.0 | 19.0 | 0.0069 |
| Friday | 156 | 91.3 | 12.1 | 0.0056 |
| Saturday | 54 | 91.6 | 25.7 | 0.0087 |
| Sunday | 53 | 97.1 | 33.6 | 0.0055 |

- Tests/day: mean=30, min=1, max=62
- IPs/day: mean=16

### September 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **74.5 ms** between the best hour (05:00, 24.8 ms) and the worst (03:00, 99.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (326 tests); quietest: 04:00 (1)
- Median RTT: best at 05:00 (24.8 ms), worst at 03:00 (99.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 478 | 88.7 | 29.3 | 0.0122 |
| Tuesday | 542 | 91.0 | 25.6 | 0.0236 |
| Wednesday | 635 | 95.8 | 30.9 | 0.0368 |
| Thursday | 415 | 92.3 | 37.9 | 0.0349 |
| Friday | 381 | 92.3 | 33.3 | 0.0271 |
| Saturday | 162 | 86.8 | 37.1 | 0.0728 |
| Sunday | 163 | 97.9 | 102.9 | 0.0878 |

- Tests/day: mean=82, min=1, max=220
- IPs/day: mean=27

### October 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **31.0 ms** between the best hour (01:00, 67.8 ms) and the worst (03:00, 98.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (828 tests); quietest: 04:00 (1)
- Median RTT: best at 01:00 (67.8 ms), worst at 03:00 (98.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,251 | 91.2 | 28.9 | 0.0109 |
| Tuesday | 1,349 | 92.0 | 27.4 | 0.0166 |
| Wednesday | 1,262 | 91.2 | 26.8 | 0.0156 |
| Thursday | 1,497 | 91.3 | 28.1 | 0.0105 |
| Friday | 1,146 | 91.4 | 27.3 | 0.0195 |
| Saturday | 286 | 93.0 | 29.1 | 0.0146 |
| Sunday | 240 | 89.1 | 24.5 | 0.0053 |

- Tests/day: mean=180, min=1, max=476
- IPs/day: mean=62

### November 2026

_Day-of-week and hour-of-day are in local time (America/Tegucigalpa)._

There is a pronounced diurnal RTT swing of **58.2 ms** between the best hour (03:00, 31.9 ms) and the worst (12:00, 90.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,105 tests); quietest: 02:00 (10)
- Median RTT: best at 03:00 (31.9 ms), worst at 12:00 (90.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,698 | 89.1 | 31.8 | 0.0175 |
| Tuesday | 1,675 | 89.0 | 28.0 | 0.0165 |
| Wednesday | 1,572 | 89.5 | 31.6 | 0.0139 |
| Thursday | 1,558 | 88.8 | 28.7 | 0.0278 |
| Friday | 1,343 | 87.7 | 30.7 | 0.0174 |
| Saturday | 439 | 86.7 | 37.6 | 0.0148 |
| Sunday | 417 | 84.1 | 39.2 | 0.0208 |

- Tests/day: mean=249, min=1, max=492
- IPs/day: mean=93

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### February 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 110 |
| mex04 | 0.0% | 89 |

The median detour ratio $\rho = 7.77$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.07, median=7.77
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.11 | 7.78 | 110 |
| mex04 | 3.56 | 3.53 | 89 |

Path stability is moderate: 75.0% of flows use a single AS path, with an average of 1.25 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 75.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 199 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 96 |
| mex04 | 0.0% | 81 |

The median detour ratio $\rho = 7.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.09, median=7.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.20 | 7.78 | 96 |
| mex04 | 3.60 | 3.59 | 81 |

Path stability is moderate: 50.0% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 50.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 177 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability is low at 7.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 4.3% | 415 |
| mex04 | 11.7% | 351 |

The median detour ratio $\rho = 7.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.64, median=7.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.83 | 7.52 | 415 |
| mex04 | 6.23 | 4.02 | 351 |

Path stability is high: 89.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 29
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 89.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 9 / 766 measurements have a reverse traceroute (1.2%)

### May 2025

Reachability is low at 9.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 9.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 1.3% | 450 |
| mex04 | 16.7% | 515 |

The median detour ratio $\rho = 5.62$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.58$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.58, median=5.62
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 9.76 | 7.53 | 450 |
| mex04 | 7.55 | 3.92 | 515 |

Path stability is high: 92.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 26
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 965 measurements have a reverse traceroute (0.6%)

### June 2025

Reachability is low at 6.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 6.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 2.0% | 346 |
| mex04 | 11.8% | 348 |

The median detour ratio $\rho = 4.94$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.26, median=4.94
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.66 | 7.19 | 346 |
| mex04 | 3.87 | 3.70 | 348 |

Path stability is moderate: 70.0% of flows use a single AS path, with an average of 1.30 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 20
- Mean distinct AS paths per flow: 1.30
- Flows with a single stable path: 70.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 694 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 7.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 257 |
| mex04 | 16.6% | 217 |

The median detour ratio $\rho = 4.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.15, median=4.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.15 | 5.70 | 257 |
| mex04 | 3.78 | 3.70 | 217 |

Path stability is moderate: 55.6% of flows use a single AS path, with an average of 1.61 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 18
- Mean distinct AS paths per flow: 1.61
- Flows with a single stable path: 55.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 474 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 20.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 2.6% | 116 |
| mex04 | 25.3% | 158 |
| mia02 | 100.0% | 5 |
| mia04 | 100.0% | 3 |
| mia05 | 100.0% | 7 |

The median detour ratio $\rho = 3.70$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.33, median=3.70
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 7.97 | 5.40 | 116 |
| mex04 | 3.76 | 3.68 | 158 |
| mia02 | 1.40 | 1.32 | 5 |
| mia04 | 1.32 | 1.32 | 3 |
| mia05 | 1.31 | 1.32 | 7 |

Path stability is high: 81.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 16
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 81.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 289 measurements have a reverse traceroute (0.7%)

### September 2025

Reachability is low at 12.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 12.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 2.6% | 308 |
| mex04 | 7.4% | 324 |
| mia02 | 74.1% | 27 |
| mia04 | 69.0% | 29 |
| mia05 | 67.7% | 31 |

The median detour ratio $\rho = 3.61$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.85, median=3.61
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 4.96 | 4.43 | 308 |
| mex04 | 3.51 | 3.44 | 324 |
| mia02 | 1.14 | 1.03 | 27 |
| mia04 | 1.15 | 1.20 | 29 |
| mia05 | 1.22 | 1.31 | 31 |

Path stability is high: 90.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 55
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 90.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 11 / 719 measurements have a reverse traceroute (1.5%)

### October 2025

Reachability is low at 18.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 18.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| chs02 | 100.0% | 2 |
| mex01 | 13.5% | 475 |
| mex04 | 15.8% | 488 |
| mia02 | 60.0% | 60 |
| mia04 | 31.8% | 66 |
| mia05 | 25.8% | 62 |

The median detour ratio $\rho = 3.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.50, median=3.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| chs02 | 14.94 | 14.94 | 2 |
| mex01 | 4.27 | 3.77 | 475 |
| mex04 | 3.61 | 3.49 | 488 |
| mia02 | 1.19 | 1.19 | 60 |
| mia04 | 1.11 | 1.03 | 66 |
| mia05 | 1.14 | 1.01 | 62 |

Path stability is moderate: 77.1% of flows use a single AS path, with an average of 1.23 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 83
- Mean distinct AS paths per flow: 1.23
- Flows with a single stable path: 77.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 33 / 1,153 measurements have a reverse traceroute (2.9%)

### November 2025

Reachability is low at 38.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 38.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 33.4% | 422 |
| mex04 | 38.4% | 398 |
| mia02 | 63.9% | 83 |
| mia04 | 40.3% | 77 |
| mia05 | 38.4% | 73 |

The median detour ratio $\rho = 3.55$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.15, median=3.55
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 6.19 | 4.29 | 422 |
| mex04 | 3.70 | 3.55 | 398 |
| mia02 | 1.38 | 1.28 | 83 |
| mia04 | 1.13 | 1.03 | 77 |
| mia05 | 1.13 | 1.01 | 73 |

Path stability is high: 86.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 88
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 86.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 69 / 1,053 measurements have a reverse traceroute (6.6%)

### December 2025

Reachability is low at 59.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 50.0% | 64 |
| mex04 | 43.8% | 80 |
| mia02 | 100.0% | 13 |
| mia04 | 100.0% | 24 |
| mia05 | 86.7% | 15 |

The median detour ratio $\rho = 3.82$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.99, median=3.82
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 5.31 | 3.82 | 64 |
| mex04 | 7.15 | 6.92 | 80 |
| mia02 | 1.29 | 1.28 | 13 |
| mia04 | 1.30 | 1.30 | 24 |
| mia05 | 1.25 | 1.28 | 15 |

Path stability is high: 81.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 22
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 81.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 23 / 196 measurements have a reverse traceroute (11.7%)

### January 2026

Reachability is low at 40.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 40.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 29.2% | 212 |
| mex04 | 49.7% | 199 |
| mia02 | 47.7% | 44 |
| mia04 | 49.0% | 49 |
| mia05 | 30.0% | 40 |

The median detour ratio $\rho = 3.38$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.50, median=3.38
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 4.52 | 3.89 | 212 |
| mex04 | 3.95 | 3.69 | 199 |
| mia02 | 1.26 | 1.31 | 44 |
| mia04 | 1.21 | 1.28 | 49 |
| mia05 | 1.12 | 1.01 | 40 |

Path stability is moderate: 65.0% of flows use a single AS path, with an average of 1.40 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 60
- Mean distinct AS paths per flow: 1.40
- Flows with a single stable path: 65.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 24 / 544 measurements have a reverse traceroute (4.4%)

### February 2026

Reachability is low at 29.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 29.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 1 |
| bog05 | 0.0% | 1 |
| mex01 | 20.8% | 433 |
| mex04 | 41.2% | 437 |
| mia02 | 28.0% | 100 |
| mia04 | 34.7% | 95 |
| mia05 | 18.6% | 102 |

The median detour ratio $\rho = 3.25$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.90, median=3.25
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.48 | 2.48 | 1 |
| bog05 | 2.52 | 2.52 | 1 |
| mex01 | 3.26 | 1.10 | 433 |
| mex04 | 3.70 | 3.52 | 437 |
| mia02 | 1.26 | 1.28 | 100 |
| mia04 | 1.23 | 1.28 | 95 |
| mia05 | 1.08 | 1.03 | 102 |

Path stability is moderate: 66.3% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 92
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 66.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,169 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 29.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 29.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 13.1% | 352 |
| mex04 | 52.2% | 416 |
| mia02 | 22.4% | 85 |
| mia04 | 10.8% | 65 |
| mia05 | 1.6% | 61 |

The median detour ratio $\rho = 3.30$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.68, median=3.30
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 2.44 | 1.01 | 352 |
| mex04 | 3.63 | 3.63 | 416 |
| mia02 | 1.25 | 1.28 | 85 |
| mia04 | 1.24 | 1.28 | 65 |
| mia05 | 1.02 | 1.03 | 61 |

Path stability is moderate: 73.7% of flows use a single AS path, with an average of 1.28 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 76
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 73.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5 / 979 measurements have a reverse traceroute (0.5%)

### April 2026

Reachability is low at 28.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 28.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 36.4% | 247 |
| mex04 | 25.4% | 232 |
| mia02 | 40.0% | 35 |
| mia04 | 20.5% | 39 |
| mia05 | 2.3% | 43 |

The median detour ratio $\rho = 3.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.82, median=3.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 4.95 | 4.39 | 247 |
| mex04 | 3.57 | 3.38 | 232 |
| mia02 | 1.19 | 1.19 | 35 |
| mia04 | 1.23 | 1.28 | 39 |
| mia05 | 3.08 | 1.03 | 43 |

Path stability is high: 81.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.21. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 58
- Mean distinct AS paths per flow: 1.21
- Flows with a single stable path: 81.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 23 / 596 measurements have a reverse traceroute (3.9%)

### May 2026

Reachability is low at 27.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 27.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 32.9% | 380 |
| mex04 | 34.9% | 335 |
| mia02 | 1.5% | 66 |
| mia04 | 9.5% | 63 |
| mia05 | 0.0% | 59 |

The median detour ratio $\rho = 3.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.77, median=3.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 5.10 | 3.78 | 380 |
| mex04 | 3.81 | 3.61 | 335 |
| mia02 | 1.01 | 1.01 | 66 |
| mia04 | 1.01 | 1.01 | 63 |
| mia05 | 1.05 | 1.03 | 59 |

Path stability is moderate: 76.3% of flows use a single AS path, with an average of 1.32 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 76
- Mean distinct AS paths per flow: 1.32
- Flows with a single stable path: 76.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 32 / 903 measurements have a reverse traceroute (3.5%)

### June 2026

Reachability is low at 26.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 26.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 20.4% | 230 |
| mex04 | 44.0% | 182 |
| mia02 | 18.1% | 72 |
| mia04 | 25.7% | 70 |
| mia05 | 8.1% | 62 |

The median detour ratio $\rho = 1.29$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.66$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.66, median=1.29
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 3.36 | 1.30 | 230 |
| mex04 | 3.61 | 3.64 | 182 |
| mia02 | 1.01 | 1.01 | 72 |
| mia04 | 1.02 | 1.01 | 70 |
| mia05 | 1.03 | 1.03 | 62 |

Path stability is moderate: 63.3% of flows use a single AS path, with an average of 1.55 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 49
- Mean distinct AS paths per flow: 1.55
- Flows with a single stable path: 63.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 44 / 616 measurements have a reverse traceroute (7.1%)

### July 2026

Reachability is low at 16.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 4.5% | 356 |
| mex04 | 36.8% | 356 |
| mia02 | 5.3% | 113 |
| mia04 | 4.8% | 83 |
| mia05 | 3.6% | 83 |

The median detour ratio $\rho = 1.01$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.68$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.68, median=1.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 1.36 | 1.01 | 356 |
| mex04 | 4.87 | 3.64 | 356 |
| mia02 | 1.01 | 1.01 | 113 |
| mia04 | 2.71 | 3.27 | 83 |
| mia05 | 1.24 | 1.03 | 83 |

Path stability is moderate: 76.8% of flows use a single AS path, with an average of 1.28 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 82
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 76.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 47 / 991 measurements have a reverse traceroute (4.7%)

### August 2026

Reachability is low at 15.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 15.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 2.1% | 420 |
| mex04 | 28.6% | 406 |
| mia02 | 12.2% | 90 |
| mia04 | 18.3% | 82 |
| mia05 | 12.5% | 64 |

The median detour ratio $\rho = 1.32$ indicates moderate routing inefficiency. Typical paths are about 32\% longer than the geographic optimum.

The mean is $\rho = 2.51$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.51, median=1.32
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 1.88 | 1.01 | 420 |
| mex04 | 3.91 | 3.66 | 406 |
| mia02 | 1.29 | 1.19 | 90 |
| mia04 | 1.13 | 1.19 | 82 |
| mia05 | 1.19 | 1.19 | 64 |

Path stability is high: 91.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 101
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 91.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 67 / 1,062 measurements have a reverse traceroute (6.3%)

### September 2026

Reachability is low at 22.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 22.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 10.9% | 1,149 |
| mex04 | 35.0% | 1,174 |
| mia02 | 22.0% | 141 |
| mia04 | 24.1% | 158 |
| mia05 | 19.5% | 154 |

The median detour ratio $\rho = 3.71$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.95, median=3.71
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 4.96 | 4.47 | 1,149 |
| mex04 | 4.02 | 3.47 | 1,174 |
| mia02 | 1.20 | 1.03 | 141 |
| mia04 | 1.06 | 1.02 | 158 |
| mia05 | 1.46 | 1.01 | 154 |

Path stability is high: 86.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 237
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 86.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 73 / 2,776 measurements have a reverse traceroute (2.6%)

### October 2026

Reachability is low at 26.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 26.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 15.3% | 2,617 |
| mex04 | 27.4% | 2,795 |
| mia02 | 36.7% | 553 |
| mia04 | 54.1% | 514 |
| mia05 | 37.1% | 552 |

The median detour ratio $\rho = 3.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.29, median=3.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 5.13 | 4.30 | 2,617 |
| mex04 | 5.19 | 3.44 | 2,795 |
| mia02 | 1.65 | 1.01 | 553 |
| mia04 | 1.07 | 1.02 | 514 |
| mia05 | 1.34 | 1.01 | 552 |

Path stability is high: 84.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 491
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 84.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 684 / 7,031 measurements have a reverse traceroute (9.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.4, reverse: 3.3

### November 2026

Reachability is low at 33.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 33.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dfw02 | 0.0% | 4 |
| dfw03 | 0.0% | 4 |
| dfw08 | 0.0% | 1 |
| dfw15830 | 0.0% | 2 |
| dfw396982 | 0.0% | 1 |
| lga04 | 0.0% | 2 |
| lga05 | 0.0% | 1 |
| lga06 | 0.0% | 4 |
| lga08 | 0.0% | 2 |
| mex01 | 18.0% | 3,252 |
| mex04 | 32.8% | 3,240 |
| mia02 | 59.4% | 747 |
| mia04 | 59.6% | 710 |
| mia05 | 51.8% | 732 |

The median detour ratio $\rho = 1.31$ indicates moderate routing inefficiency. Typical paths are about 31\% longer than the geographic optimum.

The mean is $\rho = 2.74$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.74, median=1.31
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dfw02 | 1.63 | 1.65 | 4 |
| dfw03 | 1.70 | 1.79 | 4 |
| dfw08 | 1.50 | 1.50 | 1 |
| dfw15830 | 1.61 | 1.61 | 2 |
| dfw396982 | 1.44 | 1.44 | 1 |
| lga04 | 1.06 | 1.06 | 2 |
| lga05 | 1.08 | 1.08 | 1 |
| lga06 | 1.08 | 1.08 | 4 |
| lga08 | 1.08 | 1.08 | 2 |
| mex01 | 2.41 | 1.02 | 3,252 |
| mex04 | 4.06 | 3.61 | 3,240 |
| mia02 | 1.55 | 1.01 | 747 |
| mia04 | 1.12 | 1.03 | 710 |
| mia05 | 1.27 | 1.01 | 732 |

Path stability is high: 90.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 587
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 90.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 906 / 8,702 measurements have a reverse traceroute (10.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.4

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### February 2025

The single largest RTT contributor is **AS174**, adding a mean of **80.9 ms** per traceroute (81.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 80.9 | 81.1 | 81.0% | 161 |
| [AS32098](https://asrank.caida.org/asns/32098) | 58.3 | 55.5 | 46.1% | 110 |
| [AS6453](https://asrank.caida.org/asns/6453) | 83.7 | 82.5 | 60.1% | 38 |

By country, **US** contributes the most to RTT with a mean of 11.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.5 | 9.6 | 1,558 |
| MX | 4.4 | 2.8 | 1,056 |

### March 2025

The single largest RTT contributor is **AS174**, adding a mean of **84.8 ms** per traceroute (86.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 84.8 | 85.5 | 86.1% | 131 |
| [AS32098](https://asrank.caida.org/asns/32098) | 59.0 | 55.6 | 46.6% | 96 |
| [AS6453](https://asrank.caida.org/asns/6453) | 81.8 | 80.9 | 60.8% | 46 |

By country, **US** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.9 | 7.9 | 1,415 |
| MX | 4.4 | 2.3 | 821 |

### April 2025

The single largest RTT contributor is **AS174**, adding a mean of **73.5 ms** per traceroute (74.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 73.5 | 73.3 | 74.9% | 650 |
| [AS32098](https://asrank.caida.org/asns/32098) | 50.8 | 40.0 | 46.3% | 415 |
| [AS23520](https://asrank.caida.org/asns/23520) | 19.6 | 21.1 | 23.1% | 208 |
| [AS12956](https://asrank.caida.org/asns/12956) | 17.5 | 17.2 | 18.1% | 92 |
| [AS2914](https://asrank.caida.org/asns/2914) | 50.3 | 52.1 | 52.1% | 70 |
| [AS1299](https://asrank.caida.org/asns/1299) | 53.7 | 49.5 | 64.0% | 65 |
| [AS263725](https://asrank.caida.org/asns/263725) | 0.8 | 0.7 | 0.9% | 50 |
| [AS54082](https://asrank.caida.org/asns/54082) | 4.3 | 0.0 | 3.4% | 50 |
| [AS6453](https://asrank.caida.org/asns/6453) | 45.1 | 51.2 | 47.0% | 32 |
| [AS27696](https://asrank.caida.org/asns/27696) | 0.1 | 0.0 | 0.1% | 31 |

By country, **US** contributes the most to RTT with a mean of 10.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.6 | 7.7 | 5,811 |
| MX | 4.6 | 1.9 | 3,860 |
| HN | 89.0 | 0.0 | 197 |
| us | 21.7 | 21.2 | 162 |
| GT | 1.4 | 1.0 | 159 |
| SV | 0.2 | 0.0 | 86 |
| RU | 6.4 | 1.0 | 64 |
| ES | 15.6 | 15.9 | 54 |

### May 2025

The single largest RTT contributor is **AS174**, adding a mean of **86.2 ms** per traceroute (85.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 86.2 | 76.1 | 85.1% | 817 |
| [AS32098](https://asrank.caida.org/asns/32098) | 53.1 | 40.7 | 47.8% | 450 |
| [AS23520](https://asrank.caida.org/asns/23520) | 23.7 | 21.3 | 26.3% | 210 |
| [AS12956](https://asrank.caida.org/asns/12956) | 25.8 | 17.7 | 27.1% | 139 |
| [AS2914](https://asrank.caida.org/asns/2914) | 36.4 | 50.6 | 37.4% | 105 |
| [AS54082](https://asrank.caida.org/asns/54082) | 7.1 | 0.2 | 5.5% | 92 |
| [AS263725](https://asrank.caida.org/asns/263725) | 4.6 | 0.8 | 5.9% | 92 |
| [AS1299](https://asrank.caida.org/asns/1299) | 49.0 | 49.4 | 62.6% | 84 |
| [AS22869](https://asrank.caida.org/asns/22869) | 13.3 | 13.0 | 14.0% | 41 |
| [AS6453](https://asrank.caida.org/asns/6453) | 48.1 | 51.0 | 49.4% | 34 |

By country, **US** contributes the most to RTT with a mean of 12.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.1 | 7.7 | 6,653 |
| MX | 5.0 | 2.2 | 5,082 |
| HN | 1.4 | 0.0 | 331 |
| us | 14.8 | 0.1 | 259 |
| RU | 9.6 | 2.3 | 146 |
| GT | 7.1 | 1.5 | 107 |
| SV | 9.9 | 14.3 | 84 |
| ES | 5.4 | 0.6 | 64 |

### June 2025

The single largest RTT contributor is **AS174**, adding a mean of **93.2 ms** per traceroute (99.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 93.2 | 75.0 | 99.2% | 563 |
| [AS32098](https://asrank.caida.org/asns/32098) | 52.2 | 36.6 | 48.0% | 346 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.7 | 21.3 | 27.6% | 133 |
| [AS12956](https://asrank.caida.org/asns/12956) | 66.3 | 66.3 | 69.4% | 105 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.0 | 0.0 | 0.0% | 65 |
| [AS263725](https://asrank.caida.org/asns/263725) | 1.3 | 0.4 | 1.7% | 48 |
| [AS54082](https://asrank.caida.org/asns/54082) | 0.2 | 0.0 | 0.3% | 44 |
| [AS1299](https://asrank.caida.org/asns/1299) | 48.7 | 49.4 | 65.1% | 42 |
| [AS6453](https://asrank.caida.org/asns/6453) | 0.9 | 0.3 | 0.9% | 40 |
| [AS6762](https://asrank.caida.org/asns/6762) | 59.5 | 66.9 | 64.5% | 16 |

By country, **US** contributes the most to RTT with a mean of 12.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.6 | 7.4 | 5,242 |
| MX | 5.2 | 2.1 | 3,193 |
| HN | 0.4 | 0.0 | 235 |
| GT | 7.8 | 12.5 | 204 |
| us | 0.0 | 0.0 | 73 |
| ES | 1.3 | 0.1 | 59 |
| JM | 0.8 | 1.2 | 10 |
| PA | 3.9 | 2.9 | 7 |

### July 2025

The single largest RTT contributor is **AS174**, adding a mean of **86.7 ms** per traceroute (93.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 86.7 | 75.6 | 93.5% | 287 |
| [AS32098](https://asrank.caida.org/asns/32098) | 44.7 | 31.4 | 43.0% | 253 |
| [AS6453](https://asrank.caida.org/asns/6453) | 66.8 | 75.4 | 63.6% | 116 |
| [AS23520](https://asrank.caida.org/asns/23520) | 23.1 | 21.2 | 28.0% | 98 |
| [AS12956](https://asrank.caida.org/asns/12956) | 66.2 | 67.3 | 70.6% | 77 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.0 | 0.0 | 0.0% | 61 |
| [AS1299](https://asrank.caida.org/asns/1299) | 42.2 | 47.5 | 57.6% | 36 |
| [AS263725](https://asrank.caida.org/asns/263725) | 1.5 | 0.9 | 2.1% | 36 |
| [AS54082](https://asrank.caida.org/asns/54082) | 0.1 | 0.0 | 0.2% | 31 |
| [AS22869](https://asrank.caida.org/asns/22869) | 10.8 | 9.8 | 12.0% | 9 |

By country, **US** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.8 | 6.2 | 3,515 |
| MX | 4.9 | 2.2 | 2,159 |
| HN | 0.8 | 0.1 | 242 |
| us | 0.0 | 0.0 | 78 |
| GT | 13.1 | 16.1 | 67 |
| ES | 5.2 | 1.4 | 55 |
| CA | 2.4 | 0.1 | 12 |
| PA | 3.9 | 3.9 | 8 |

### August 2025

The single largest RTT contributor is **AS174**, adding a mean of **77.2 ms** per traceroute (87.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 77.2 | 66.9 | 87.4% | 176 |
| [AS32098](https://asrank.caida.org/asns/32098) | 52.3 | 34.9 | 49.8% | 116 |
| [AS23520](https://asrank.caida.org/asns/23520) | 19.1 | 21.1 | 31.8% | 68 |
| [AS6453](https://asrank.caida.org/asns/6453) | 63.7 | 66.9 | 65.9% | 62 |
| [AS1299](https://asrank.caida.org/asns/1299) | 37.8 | 34.5 | 59.8% | 54 |
| [AS263725](https://asrank.caida.org/asns/263725) | 4.0 | 0.6 | 3.7% | 43 |
| [AS54082](https://asrank.caida.org/asns/54082) | 0.6 | 0.0 | 0.7% | 41 |
| [AS12956](https://asrank.caida.org/asns/12956) | 68.4 | 68.0 | 69.9% | 33 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.1 | 0.0 | 0.1% | 31 |
| [AS264847](https://asrank.caida.org/asns/264847) | 0.2 | 0.2 | 0.9% | 15 |

By country, **US** contributes the most to RTT with a mean of 11.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.1 | 4.7 | 1,953 |
| MX | 5.8 | 2.5 | 1,275 |
| HN | 1.1 | 0.2 | 253 |
| GT | 10.4 | 15.9 | 48 |
| us | 0.1 | 0.0 | 41 |
| ES | 0.7 | 0.6 | 34 |
| GB | 48.3 | 48.3 | 1 |

### September 2025

The single largest RTT contributor is **AS174**, adding a mean of **69.8 ms** per traceroute (80.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 69.8 | 78.7 | 80.1% | 374 |
| [AS32098](https://asrank.caida.org/asns/32098) | 76.7 | 35.3 | 76.0% | 307 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.3 | 23.1 | 43.7% | 220 |
| [AS3257](https://asrank.caida.org/asns/3257) | 44.6 | 1.8 | 43.9% | 149 |
| [AS6453](https://asrank.caida.org/asns/6453) | 61.3 | 64.3 | 63.7% | 144 |
| [AS6762](https://asrank.caida.org/asns/6762) | 67.2 | 63.8 | 61.8% | 120 |
| [AS1299](https://asrank.caida.org/asns/1299) | 27.6 | 24.6 | 65.2% | 59 |
| [AS264847](https://asrank.caida.org/asns/264847) | 0.2 | 0.2 | 0.9% | 38 |
| [AS263725](https://asrank.caida.org/asns/263725) | 2.1 | 1.0 | 5.7% | 33 |
| [AS6461](https://asrank.caida.org/asns/6461) | 32.9 | 0.5 | 122.7% | 31 |

By country, **US** contributes the most to RTT with a mean of 11.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.1 | 1.6 | 4,846 |
| MX | 6.7 | 2.2 | 4,172 |
| HN | 65.4 | 0.5 | 427 |
| us | 0.1 | 0.0 | 25 |
| ES | 7.0 | 9.6 | 14 |
| GT | 8.3 | 6.4 | 13 |

### October 2025

The single largest RTT contributor is **AS174**, adding a mean of **68.2 ms** per traceroute (78.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 68.2 | 70.0 | 78.1% | 605 |
| [AS32098](https://asrank.caida.org/asns/32098) | 84.0 | 38.5 | 77.1% | 472 |
| [AS23520](https://asrank.caida.org/asns/23520) | 20.9 | 22.9 | 45.2% | 369 |
| [AS3257](https://asrank.caida.org/asns/3257) | 14.0 | 1.6 | 20.6% | 226 |
| [AS6453](https://asrank.caida.org/asns/6453) | 63.6 | 60.1 | 63.5% | 204 |
| [AS6762](https://asrank.caida.org/asns/6762) | 64.6 | 65.6 | 60.3% | 154 |
| [AS1299](https://asrank.caida.org/asns/1299) | 20.0 | 4.8 | 42.9% | 123 |
| [AS6461](https://asrank.caida.org/asns/6461) | 37.0 | 0.7 | 134.6% | 62 |
| [AS264847](https://asrank.caida.org/asns/264847) | 0.3 | 0.3 | 1.2% | 55 |
| [AS27884](https://asrank.caida.org/asns/27884) | 0.0 | 0.0 | 0.0% | 43 |

By country, **US** contributes the most to RTT with a mean of 10.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.3 | 3.5 | 7,926 |
| MX | 5.6 | 1.3 | 7,335 |
| HN | 46.0 | 0.4 | 713 |
| GT | 5.0 | 2.5 | 73 |
| us | 0.2 | 0.0 | 49 |
| ES | 3.2 | 0.3 | 18 |
| DE | 0.0 | 0.0 | 1 |

### November 2025

The single largest RTT contributor is **AS174**, adding a mean of **68.9 ms** per traceroute (77.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 68.9 | 65.8 | 77.6% | 551 |
| [AS32098](https://asrank.caida.org/asns/32098) | 81.0 | 41.5 | 77.6% | 421 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.4 | 22.6 | 48.6% | 382 |
| [AS1299](https://asrank.caida.org/asns/1299) | 27.2 | 11.0 | 65.5% | 192 |
| [AS3257](https://asrank.caida.org/asns/3257) | 6.7 | 1.4 | 11.0% | 188 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 183 |
| [AS6453](https://asrank.caida.org/asns/6453) | 60.7 | 60.5 | 58.7% | 140 |
| [AS6762](https://asrank.caida.org/asns/6762) | 63.7 | 61.4 | 60.8% | 94 |
| [AS264847](https://asrank.caida.org/asns/264847) | 0.4 | 0.3 | 1.8% | 82 |
| [AS6461](https://asrank.caida.org/asns/6461) | 7.5 | 0.6 | 28.0% | 71 |

By country, **MX** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 5.2 | 1.6 | 6,833 |
| US | 10.4 | 2.5 | 6,760 |
| HN | 71.6 | 0.2 | 868 |
| us | 0.5 | 0.0 | 99 |
| ES | 4.6 | 0.8 | 65 |
| GT | 13.1 | 13.2 | 61 |
| SE | 0.3 | 0.0 | 3 |
| DE | 0.0 | 0.0 | 1 |

### December 2025

The single largest RTT contributor is **AS174**, adding a mean of **58.6 ms** per traceroute (61.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 58.6 | 54.2 | 61.6% | 100 |
| [AS23520](https://asrank.caida.org/asns/23520) | 22.5 | 23.0 | 56.9% | 97 |
| [AS32098](https://asrank.caida.org/asns/32098) | 52.9 | 38.3 | 49.7% | 64 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 63 |
| [AS3257](https://asrank.caida.org/asns/3257) | 6.9 | 1.7 | 8.9% | 62 |
| [AS264847](https://asrank.caida.org/asns/264847) | 0.3 | 0.3 | 1.1% | 49 |
| [AS6762](https://asrank.caida.org/asns/6762) | 56.5 | 62.3 | 52.3% | 40 |
| [AS1299](https://asrank.caida.org/asns/1299) | 5.8 | 3.4 | 21.9% | 27 |
| [AS6830](https://asrank.caida.org/asns/6830) | 10.3 | 0.8 | 41.8% | 24 |
| [AS12956](https://asrank.caida.org/asns/12956) | 35.5 | 27.4 | 38.9% | 17 |

By country, **US** contributes the most to RTT with a mean of 8.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.7 | 2.0 | 1,347 |
| MX | 4.6 | 2.0 | 895 |
| HN | 13.6 | 0.3 | 239 |
| GT | 3.6 | 2.3 | 19 |
| ES | 3.2 | 2.3 | 9 |
| us | 0.0 | 0.0 | 9 |
| DE | 0.0 | 0.0 | 2 |

### January 2026

The single largest RTT contributor is **AS174**, adding a mean of **60.2 ms** per traceroute (67.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 60.2 | 54.8 | 67.7% | 266 |
| [AS32098](https://asrank.caida.org/asns/32098) | 43.3 | 32.9 | 40.3% | 212 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.2 | 22.5 | 50.5% | 203 |
| [AS3257](https://asrank.caida.org/asns/3257) | 7.4 | 1.7 | 12.2% | 100 |
| [AS1299](https://asrank.caida.org/asns/1299) | 23.6 | 24.8 | 59.9% | 98 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 85 |
| [AS6762](https://asrank.caida.org/asns/6762) | 53.2 | 61.3 | 52.3% | 57 |
| [AS52468](https://asrank.caida.org/asns/52468) | 0.9 | 0.0 | 1.0% | 48 |
| [AS264847](https://asrank.caida.org/asns/264847) | 0.3 | 0.3 | 1.1% | 45 |
| [AS6453](https://asrank.caida.org/asns/6453) | 46.6 | 62.7 | 43.0% | 44 |

By country, **US** contributes the most to RTT with a mean of 9.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.7 | 1.5 | 2,835 |
| MX | 4.4 | 2.0 | 2,717 |
| HN | 61.0 | 0.4 | 560 |
| us | 16.5 | 0.0 | 17 |
| GT | 1.5 | 0.0 | 14 |
| ES | 1.8 | 0.2 | 11 |
| DE | 0.0 | 0.0 | 2 |
| SV | 0.0 | 0.0 | 2 |

### February 2026

The single largest RTT contributor is **AS174**, adding a mean of **61.8 ms** per traceroute (69.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 61.8 | 57.1 | 69.1% | 570 |
| [AS32098](https://asrank.caida.org/asns/32098) | 82.5 | 29.0 | 75.4% | 432 |
| [AS23520](https://asrank.caida.org/asns/23520) | 20.5 | 22.5 | 53.0% | 364 |
| [AS1299](https://asrank.caida.org/asns/1299) | 26.2 | 25.5 | 68.9% | 233 |
| [AS3257](https://asrank.caida.org/asns/3257) | 6.6 | 1.4 | 14.8% | 138 |
| [AS6461](https://asrank.caida.org/asns/6461) | 16.1 | 0.6 | 58.9% | 102 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 94 |
| [AS6453](https://asrank.caida.org/asns/6453) | 57.9 | 64.0 | 56.1% | 85 |
| [AS6762](https://asrank.caida.org/asns/6762) | 43.7 | 42.0 | 41.2% | 68 |
| [AS263725](https://asrank.caida.org/asns/263725) | 0.8 | 0.5 | 2.1% | 63 |

By country, **US** contributes the most to RTT with a mean of 9.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.8 | 2.1 | 5,794 |
| MX | 9.1 | 1.8 | 4,615 |
| HN | 102.7 | 0.6 | 1,018 |
| GT | 37.5 | 7.5 | 48 |
| us | 3.4 | 0.0 | 47 |
| ES | 5.1 | 4.1 | 18 |
| CO | 22.1 | 13.7 | 6 |
| DE | 1.8 | 1.8 | 2 |

### March 2026

The single largest RTT contributor is **AS174**, adding a mean of **65.1 ms** per traceroute (71.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 65.1 | 54.8 | 71.7% | 512 |
| [AS32098](https://asrank.caida.org/asns/32098) | 32.0 | 27.4 | 30.3% | 351 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.9 | 23.2 | 53.9% | 321 |
| [AS1299](https://asrank.caida.org/asns/1299) | 30.4 | 25.8 | 69.8% | 192 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 169 |
| [AS3257](https://asrank.caida.org/asns/3257) | 7.4 | 1.5 | 19.5% | 99 |
| [AS6453](https://asrank.caida.org/asns/6453) | 60.5 | 67.3 | 58.2% | 93 |
| [AS263725](https://asrank.caida.org/asns/263725) | 0.7 | 0.4 | 1.8% | 71 |
| [AS6461](https://asrank.caida.org/asns/6461) | 8.3 | 0.6 | 30.6% | 61 |
| [AS6762](https://asrank.caida.org/asns/6762) | 43.3 | 41.6 | 42.9% | 59 |

By country, **US** contributes the most to RTT with a mean of 9.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.9 | 2.2 | 4,993 |
| MX | 4.6 | 1.4 | 3,741 |
| HN | 55.7 | 0.6 | 978 |
| CO | 0.1 | 0.0 | 8 |
| GT | 517.5 | 0.2 | 6 |
| us | 27.4 | 0.1 | 6 |

### April 2026

The single largest RTT contributor is **AS174**, adding a mean of **66.0 ms** per traceroute (70.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 66.0 | 78.8 | 70.6% | 285 |
| [AS32098](https://asrank.caida.org/asns/32098) | 99.1 | 40.5 | 88.2% | 247 |
| [AS1299](https://asrank.caida.org/asns/1299) | 42.0 | 34.2 | 79.2% | 127 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.8 | 4.7 | 13.7% | 115 |
| [AS23520](https://asrank.caida.org/asns/23520) | 20.9 | 22.9 | 58.8% | 111 |
| [AS6453](https://asrank.caida.org/asns/6453) | 68.2 | 69.7 | 63.5% | 95 |
| [AS6762](https://asrank.caida.org/asns/6762) | 53.0 | 53.7 | 49.3% | 70 |
| [AS263725](https://asrank.caida.org/asns/263725) | 0.9 | 0.5 | 1.9% | 62 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 62 |
| [AS54082](https://asrank.caida.org/asns/54082) | 0.8 | 0.2 | 1.0% | 50 |

By country, **US** contributes the most to RTT with a mean of 10.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.3 | 5.0 | 3,884 |
| MX | 7.9 | 1.9 | 3,224 |
| HN | 106.0 | 0.3 | 500 |
| us | 17.8 | 0.0 | 12 |
| ES | 3.6 | 1.3 | 9 |
| GT | 34.1 | 18.6 | 9 |
| DE | 0.0 | 0.0 | 1 |

### May 2026

The single largest RTT contributor is **AS174**, adding a mean of **65.7 ms** per traceroute (74.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 65.7 | 72.6 | 74.6% | 477 |
| [AS32098](https://asrank.caida.org/asns/32098) | 136.5 | 41.2 | 113.2% | 379 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.5 | 20.1 | 32.8% | 203 |
| [AS1299](https://asrank.caida.org/asns/1299) | 36.1 | 26.2 | 84.7% | 181 |
| [AS3257](https://asrank.caida.org/asns/3257) | 8.4 | 3.9 | 13.5% | 166 |
| [AS6453](https://asrank.caida.org/asns/6453) | 64.0 | 65.8 | 60.3% | 146 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 125 |
| [AS6762](https://asrank.caida.org/asns/6762) | 62.3 | 60.6 | 57.1% | 83 |
| [AS263725](https://asrank.caida.org/asns/263725) | 41.9 | 0.4 | 157.3% | 73 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.8 | 0.6 | 3.9% | 62 |

By country, **US** contributes the most to RTT with a mean of 11.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.6 | 6.2 | 5,947 |
| MX | 9.8 | 2.1 | 4,347 |
| HN | 6.4 | 0.0 | 580 |
| ES | 0.2 | 0.0 | 24 |
| GT | 8.8 | 0.0 | 22 |
| us | 0.3 | 0.0 | 19 |

### June 2026

The single largest RTT contributor is **AS174**, adding a mean of **60.5 ms** per traceroute (69.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 60.5 | 63.9 | 69.0% | 291 |
| [AS32098](https://asrank.caida.org/asns/32098) | 38.5 | 36.6 | 36.7% | 230 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.1 | 19.8 | 38.9% | 199 |
| [AS1299](https://asrank.caida.org/asns/1299) | 33.3 | 25.6 | 87.3% | 147 |
| [AS3257](https://asrank.caida.org/asns/3257) | 62.6 | 1.5 | 83.9% | 94 |
| [AS263725](https://asrank.caida.org/asns/263725) | 85.4 | 1.8 | 302.4% | 72 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.0 | 0.6 | 3.3% | 62 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 58 |
| [AS6453](https://asrank.caida.org/asns/6453) | 59.8 | 64.3 | 53.8% | 38 |
| [AS262146](https://asrank.caida.org/asns/262146) | 0.0 | 0.0 | 0.0% | 27 |

By country, **US** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.8 | 3.9 | 2,749 |
| MX | 4.9 | 2.0 | 2,269 |
| HN | 21.8 | 0.5 | 471 |
| us | 6.9 | 0.0 | 29 |
| GT | 11.8 | 10.8 | 13 |

### July 2026

The single largest RTT contributor is **AS174**, adding a mean of **65.2 ms** per traceroute (79.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 65.2 | 73.0 | 79.5% | 472 |
| [AS32098](https://asrank.caida.org/asns/32098) | 16.9 | 2.3 | 15.8% | 353 |
| [AS23520](https://asrank.caida.org/asns/23520) | 17.1 | 20.4 | 44.8% | 243 |
| [AS1299](https://asrank.caida.org/asns/1299) | 29.8 | 25.0 | 91.3% | 109 |
| [AS3257](https://asrank.caida.org/asns/3257) | 22.0 | 28.3 | 56.5% | 83 |
| [AS6461](https://asrank.caida.org/asns/6461) | 2.9 | 0.6 | 6.8% | 83 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.9 | 21.6 | 56.7% | 65 |
| [AS271781](https://asrank.caida.org/asns/271781) | 0.0 | 0.0 | 0.0% | 58 |
| [AS263725](https://asrank.caida.org/asns/263725) | 1.3 | 0.0 | 4.7% | 38 |
| [AS6830](https://asrank.caida.org/asns/6830) | 2.9 | 0.7 | 12.0% | 34 |

By country, **US** contributes the most to RTT with a mean of 12.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.0 | 6.7 | 3,287 |
| MX | 4.3 | 1.5 | 2,925 |
| HN | 15.2 | 0.3 | 374 |
| SG | 3.4 | 1.4 | 70 |
| GT | 8.3 | 10.4 | 55 |
| NI | 1.8 | 0.2 | 32 |
| SV | 8.2 | 0.0 | 14 |
| ES | 1.0 | 0.2 | 4 |

### August 2026

The single largest RTT contributor is **AS174**, adding a mean of **64.3 ms** per traceroute (71.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 64.3 | 52.8 | 71.0% | 458 |
| [AS32098](https://asrank.caida.org/asns/32098) | 18.0 | 2.4 | 16.2% | 420 |
| [AS23520](https://asrank.caida.org/asns/23520) | 20.8 | 21.0 | 54.1% | 342 |
| [AS3257](https://asrank.caida.org/asns/3257) | 3.7 | 1.1 | 14.0% | 82 |
| [AS1299](https://asrank.caida.org/asns/1299) | 4.4 | 2.5 | 15.9% | 73 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.4 | 0.4 | 1.6% | 64 |
| [AS263725](https://asrank.caida.org/asns/263725) | 165.1 | 6.5 | 590.1% | 58 |
| [AS271781](https://asrank.caida.org/asns/271781) | 6.4 | 6.3 | 7.8% | 54 |
| [AS6830](https://asrank.caida.org/asns/6830) | 9.4 | 0.8 | 29.1% | 42 |
| [AS54082](https://asrank.caida.org/asns/54082) | 20.4 | 21.0 | 37.7% | 37 |

By country, **MX** contributes the most to RTT with a mean of 4.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 4.1 | 1.2 | 3,245 |
| US | 16.2 | 2.2 | 2,911 |
| HN | 25.0 | 15.3 | 689 |
| GT | 11.8 | 20.5 | 74 |
| PA | 30.2 | 33.8 | 11 |
| SG | 4.7 | 4.6 | 9 |
| SV | 24.3 | 24.8 | 6 |
| NI | 19.8 | 0.6 | 5 |

### September 2026

The single largest RTT contributor is **AS174**, adding a mean of **67.9 ms** per traceroute (79.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 67.9 | 56.2 | 79.1% | 1,295 |
| [AS32098](https://asrank.caida.org/asns/32098) | 22.1 | 3.6 | 21.2% | 1,144 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.3 | 21.4 | 40.6% | 515 |
| [AS6762](https://asrank.caida.org/asns/6762) | 40.9 | 32.6 | 50.0% | 215 |
| [AS12956](https://asrank.caida.org/asns/12956) | 256.7 | 47.6 | 296.5% | 171 |
| [AS1299](https://asrank.caida.org/asns/1299) | 28.3 | 24.2 | 44.8% | 157 |
| [AS27884](https://asrank.caida.org/asns/27884) | 2.1 | 1.9 | 2.7% | 156 |
| [AS6461](https://asrank.caida.org/asns/6461) | 5.5 | 0.5 | 14.2% | 154 |
| [AS3257](https://asrank.caida.org/asns/3257) | 12.2 | 1.2 | 30.6% | 152 |
| [AS6939](https://asrank.caida.org/asns/6939) | 15.7 | 2.7 | 13.3% | 148 |

By country, **US** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.8 | 3.4 | 10,451 |
| MX | 4.8 | 1.4 | 7,750 |
| HN | 17.2 | 1.6 | 1,826 |
| GT | 141.4 | 0.1 | 132 |
| ES | 449.0 | 0.1 | 84 |
| PA | 14.9 | 8.8 | 30 |
| SG | 1.8 | 1.0 | 10 |
| SV | 0.0 | 0.0 | 3 |

### October 2026

The single largest RTT contributor is **AS174**, adding a mean of **67.9 ms** per traceroute (82.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 67.9 | 56.2 | 82.0% | 3,347 |
| [AS32098](https://asrank.caida.org/asns/32098) | 21.8 | 4.1 | 21.2% | 2,616 |
| [AS12956](https://asrank.caida.org/asns/12956) | 1742.8 | 31.3 | 1797.3% | 1,000 |
| [AS14593](https://asrank.caida.org/asns/14593) | 33.1 | 0.0 | 37.2% | 814 |
| [AS23520](https://asrank.caida.org/asns/23520) | 20.1 | 21.4 | 49.8% | 591 |
| [AS6762](https://asrank.caida.org/asns/6762) | 33.0 | 30.7 | 54.1% | 561 |
| [AS6461](https://asrank.caida.org/asns/6461) | 7.9 | 0.6 | 16.7% | 552 |
| [AS6939](https://asrank.caida.org/asns/6939) | 12.8 | 0.0 | 11.7% | 530 |
| [AS52468](https://asrank.caida.org/asns/52468) | 4.5 | 0.0 | 7.4% | 512 |
| [AS3257](https://asrank.caida.org/asns/3257) | 33.6 | 43.8 | 59.3% | 512 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 2.3 | 31,103 |
| MX | 4.7 | 1.7 | 17,350 |
| HN | 64.8 | 0.0 | 2,482 |
| ES | 1899.3 | 0.0 | 725 |
| GT | 617.7 | 0.0 | 547 |
| SV | 30.8 | 0.0 | 57 |
| PA | 13.3 | 8.9 | 11 |
| DE | 3.3 | 3.3 | 2 |

### November 2026

The single largest RTT contributor is **AS174**, adding a mean of **46.9 ms** per traceroute (53.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 46.9 | 51.2 | 53.1% | 3,973 |
| [AS32098](https://asrank.caida.org/asns/32098) | 20.8 | 4.2 | 20.6% | 3,252 |
| [AS12956](https://asrank.caida.org/asns/12956) | 49.9 | 50.5 | 58.9% | 1,136 |
| [AS23520](https://asrank.caida.org/asns/23520) | 18.4 | 21.6 | 47.2% | 1,058 |
| [AS52468](https://asrank.caida.org/asns/52468) | 34.6 | 30.6 | 74.6% | 945 |
| [AS6762](https://asrank.caida.org/asns/6762) | 24.8 | 18.9 | 32.1% | 902 |
| [AS14593](https://asrank.caida.org/asns/14593) | 970.1 | 0.1 | 1034.1% | 890 |
| [AS6461](https://asrank.caida.org/asns/6461) | 4.0 | 0.5 | 8.3% | 731 |
| [AS3257](https://asrank.caida.org/asns/3257) | 6.8 | 1.1 | 19.0% | 698 |
| [AS6939](https://asrank.caida.org/asns/6939) | 5.3 | 3.2 | 5.5% | 671 |

By country, **US** contributes the most to RTT with a mean of 34.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 34.2 | 1.9 | 30,673 |
| MX | 3.6 | 1.2 | 19,625 |
| HN | 53.0 | 11.0 | 5,794 |
| GT | 101.8 | 0.3 | 785 |
| BS | 6.9 | 7.0 | 19 |
| PA | 33.2 | 33.9 | 16 |
| DE | 76.5 | 73.9 | 8 |
| CR | 28.2 | 31.5 | 5 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| mex01 | 0.0% | 55.3% | +55.3pp |
| mex04 | 0.0% | 44.7% | +44.7pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|

### IXP Crossing

- **January 2025:** 0.0% (0 / 0)
- **February 2025:** 0.0% (0 / 199)

