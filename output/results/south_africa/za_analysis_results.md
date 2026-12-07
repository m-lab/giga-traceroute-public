# South Africa School Traceroute Analysis Results

**Country:** South Africa (ZA)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,571 | 6,273 | 4,399 | 2,543 | 5,241 | 8,070 | 13,030 | 9,014 | 13,905 | 390 | 11,398 | 19,221 | 18,048 | 14,094 | 26,242 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,571 (100.0%) | 6,273 (100.0%) | 4,399 (100.0%) | 2,543 (100.0%) | 5,241 (100.0%) | 8,070 (100.0%) | 13,030 (100.0%) | 9,014 (100.0%) | 13,905 (100.0%) | 390 (100.0%) | 11,398 (100.0%) | 19,221 (100.0%) | 18,048 (100.0%) | 14,094 (100.0%) | 26,242 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,571 | 6,273 | 4,399 | 2,543 | 5,241 | 8,070 | 13,030 | 9,014 | 13,905 | 390 | 11,398 | 19,221 | 18,048 | 14,094 | 26,242 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 254 | 826 | 592 | 290 | 384 | 560 | 1,370 | 757 | 1,027 | 88 | 808 | 1,962 | 1,887 | 1,552 | 3,068 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 10 | 31 | 48 | 7 | 37 | 45 | 12 | 53 | 263 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 78 | 0 | 0 | 0 | 0 | 0 | 36 | 7 | 8 | 4 | 24 | 22 | 2 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 62 | 22 | 0 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,571 | 6,273 | 4,092 | 2,335 | 4,675 | 6,667 | 9,793 | 6,705 | 10,609 | 119 | 9,216 | 14,648 | 13,804 | 9,609 | 15,989 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

2 school tests (0.0%) in November 2026 are from schools GIGA lists in South Africa that geolocation places elsewhere (DE 1, LU 1). They are counted here.

34 tests geolocated here were dropped because their IP is listed by more than one country in the same month.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **April 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-04, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **May 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-05, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **June 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-06, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **July 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-07, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bcn01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 75 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 1.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bru02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cpt01 (Cape Town) | -- | -- | -- | -- | -- | -- | -- | -- | 1,000 | 2,940 | 2,351 | 1,791 | 3,363 | 5,327 | 7,920 | 5,724 | 8,340 | 139 | 7,292 | 11,132 | 10,411 | 8,273 | 11,761 | -- | -- | -- | -- | -- | -- | -- | -- | 38.9% | 46.9% | 53.4% | 70.4% | 64.2% | 66.0% | 60.8% | 63.5% | 60.0% | 35.6% | 64.0% | 57.9% | 57.7% | 58.7% | 44.8% |
| doh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 28 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| doh03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb01 (Johannesburg) | -- | -- | -- | -- | -- | -- | -- | -- | 1,164 | 2,549 | 1,403 | 434 | 957 | 1,557 | 2,528 | 1,084 | 1,955 | 178 | 1,468 | 3,668 | 4,063 | 3,126 | 11,373 | -- | -- | -- | -- | -- | -- | -- | -- | 45.3% | 40.6% | 31.9% | 17.1% | 18.3% | 19.3% | 19.4% | 12.0% | 14.1% | 45.6% | 12.9% | 19.1% | 22.5% | 22.2% | 43.3% |
| jnb02 (Johannesburg) | -- | -- | -- | -- | -- | -- | -- | -- | 108 | 300 | 202 | 51 | 152 | 240 | 248 | 118 | 279 | 40 | 38 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4.2% | 4.8% | 4.6% | 2.0% | 2.9% | 3.0% | 1.9% | 1.3% | 2.0% | 10.3% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 204 | 528 | 565 | 384 | 1,744 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.8% | 2.7% | 3.1% | 2.7% | 6.6% |
| lhr04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mpm02 (Maputo) | -- | -- | -- | -- | -- | -- | -- | -- | 299 | 479 | 365 | 267 | 766 | 946 | 2,334 | 2,088 | 3,303 | 33 | 2,393 | 3,891 | 3,007 | 2,303 | 1,234 | -- | -- | -- | -- | -- | -- | -- | -- | 11.6% | 7.6% | 8.3% | 10.5% | 14.6% | 11.7% | 17.9% | 23.2% | 23.8% | 8.5% | 21.0% | 20.2% | 16.7% | 16.3% | 4.7% |
| mrs01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mrs02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nbo01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 20 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| svg01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tnr01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | 3 | -- | -- | -- | -- | -- | 3 | -- | -- | -- | 104 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 215 | 45 | 1,539 | 200 | 820 | 111 | 712 | 50 | 2,613 | 78 | 4,024 | 139 | 6,296 | 296 | 5,423 | 178 | 7,512 | 236 | 24 | 14 | 7,167 | 255 | 8,248 | 370 | 6,164 | 372 | 4,844 | 236 | 8,480 | 525 |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 764 | 62 | 1,745 | 176 | 1,360 | 163 | 590 | 85 | 593 | 37 | 750 | 39 | 1,761 | 244 | 395 | 40 | 1,257 | 74 | -- | -- | 197 | 35 | 3,053 | 214 | 3,520 | 239 | 2,497 | 236 | 2,577 | 290 |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 345 | 45 | 558 | 92 | 556 | 77 | 308 | 40 | 494 | 50 | 603 | 72 | 1,389 | 198 | 1,139 | 153 | 1,603 | 192 | 13 | 11 | 1,038 | 161 | 1,705 | 264 | 1,849 | 280 | 1,255 | 233 | 3,230 | 474 |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 268 | 75 | 702 | 260 | 536 | 171 | 178 | 70 | 464 | 163 | 637 | 209 | 1,296 | 441 | 753 | 234 | 1,016 | 313 | 43 | 24 | 433 | 159 | 1,905 | 680 | 1,845 | 578 | 1,543 | 545 | 2,749 | 825 |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 85 | 12 | 201 | 30 | 203 | 22 | 71 | 12 | 78 | 10 | 199 | 7 | 582 | 50 | 445 | 35 | 617 | 54 | 3 | 2 | 313 | 40 | 1,639 | 97 | 2,226 | 97 | 1,544 | 70 | 1,949 | 130 |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 3 | 64 | 6 | 69 | 9 | 16 | 7 | 38 | 8 | 81 | 24 | 114 | 42 | 92 | 19 | 231 | 44 | 34 | 12 | 122 | 30 | 390 | 125 | 309 | 89 | 360 | 93 | 1,163 | 265 |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 364 | 2 | 422 | 5 | 227 | 4 | 424 | 4 | 214 | 4 | 260 | 7 | 254 | 11 | 134 | 5 | 597 | 6 | 88 | 2 | 466 | 9 | 620 | 21 | 639 | 29 | 638 | 17 | 969 | 31 |
| [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecommunications South Africa . | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 31 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | -- | -- | -- | -- | -- | -- | 14 | 1 | 64 | 3 | 747 | 19 |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 123 | 1 | 93 | 3 | 163 | 1 | 31 | 1 | 134 | 1 | 564 | 6 | 524 | 6 | 102 | 1 | 268 | 4 | 64 | 2 | 62 | 4 | 124 | 6 | 117 | 5 | 212 | 2 | 214 | 3 |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 24 | 5 | 5 | 1 | -- | -- | 3 | 1 | -- | -- | 6 | 1 | 2 | 1 | -- | -- | -- | -- | 507 | 7 | 336 | 12 | 329 | 17 | 4 | 1 | 119 | 7 |
| [AS327750](https://asrank.caida.org/asns/327750) | Jenny Internet cc | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 1 | 451 | 19 |
| [AS37356](https://asrank.caida.org/asns/37356) | OTEL TELECOMS | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 226 | 7 | 422 | 16 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 388 | 17 | -- | -- | -- | -- | 330 | 7 | 26 | 16 | 4 | 3 | 29 | 13 | 39 | 15 | 7 | 6 | 32 | 13 | 38 | 24 | 9 | 5 | -- | -- | 59 | 17 |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 287 | 1 | 216 | 1 | -- | -- | -- | -- | -- | -- | 383 | 1 | 26 | 1 | -- | -- | 78 | 1 | -- | -- | 386 | 1 | 255 | 1 | 54 | 1 | 351 | 1 | 45 | 1 |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 37 | 18 | 57 | 19 | 7 | 5 | 10 | 5 | 18 | 11 | 78 | 36 | 73 | 31 | 86 | 42 | 2 | 2 | 126 | 48 | 330 | 87 | 375 | 105 | 148 | 52 | 212 | 68 |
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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### March 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### April 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### May 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### June 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### July 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### August 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 28 autonomous systems connected by 42 observed edges, built from 2,317 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 114 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 42 | 2,317 |
| AS-city | 114 | 162 | 2,503 |
- IXP nodes in AS-city graph: **6**

### October 2025

The AS-level graph for this period contains 37 autonomous systems connected by 63 observed edges, built from 5,363 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 217 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 63 | 5,363 |
| AS-city | 217 | 300 | 5,991 |
- IXP nodes in AS-city graph: **7**

### November 2025

The AS-level graph for this period contains 31 autonomous systems connected by 44 observed edges, built from 3,753 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 149 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 44 | 3,753 |
| AS-city | 149 | 212 | 4,052 |
- IXP nodes in AS-city graph: **6**

### December 2025

The AS-level graph for this period contains 20 autonomous systems connected by 27 observed edges, built from 2,320 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 120 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 27 | 2,320 |
| AS-city | 120 | 161 | 2,411 |
- IXP nodes in AS-city graph: **6**

### January 2026

The AS-level graph for this period contains 29 autonomous systems connected by 41 observed edges, built from 4,457 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 211 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 29 | 41 | 4,457 |
| AS-city | 211 | 285 | 4,872 |
- IXP nodes in AS-city graph: **6**

### February 2026

The AS-level graph for this period contains 31 autonomous systems connected by 46 observed edges, built from 6,993 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 252 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 46 | 6,993 |
| AS-city | 252 | 374 | 8,015 |
- IXP nodes in AS-city graph: **7**

### March 2026

The AS-level graph for this period contains 37 autonomous systems connected by 56 observed edges, built from 11,211 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 326 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 56 | 11,211 |
| AS-city | 326 | 470 | 11,980 |
- IXP nodes in AS-city graph: **6**

### April 2026

The AS-level graph for this period contains 37 autonomous systems connected by 53 observed edges, built from 8,055 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 175 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 53 | 8,055 |
| AS-city | 175 | 243 | 8,350 |
- IXP nodes in AS-city graph: **7**

### May 2026

The AS-level graph for this period contains 43 autonomous systems connected by 65 observed edges, built from 12,258 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 205 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 43 | 65 | 12,258 |
| AS-city | 205 | 311 | 13,738 |
- IXP nodes in AS-city graph: **7**

### June 2026

The AS-level graph for this period contains 25 autonomous systems connected by 28 observed edges, built from 277 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 93 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 28 | 277 |
| AS-city | 93 | 109 | 376 |
- IXP nodes in AS-city graph: **5**

### July 2026

The AS-level graph for this period contains 37 autonomous systems connected by 60 observed edges, built from 10,518 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 243 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 60 | 10,518 |
| AS-city | 243 | 359 | 10,757 |
- IXP nodes in AS-city graph: **7**

### August 2026

The AS-level graph for this period contains 39 autonomous systems connected by 70 observed edges, built from 19,144 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 311 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 39 | 70 | 19,144 |
| AS-city | 311 | 442 | 19,143 |
- IXP nodes in AS-city graph: **6**

### September 2026

The AS-level graph for this period contains 53 autonomous systems connected by 86 observed edges, built from 16,749 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 294 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 53 | 86 | 16,749 |
| AS-city | 294 | 465 | 17,626 |
- IXP nodes in AS-city graph: **8**

### October 2026

The AS-level graph for this period contains 45 autonomous systems connected by 76 observed edges, built from 11,883 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 303 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 45 | 76 | 11,883 |
| AS-city | 303 | 472 | 13,861 |
- IXP nodes in AS-city graph: **7**

### November 2026

The AS-level graph for this period contains 83 autonomous systems connected by 167 observed edges, built from 25,945 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 544 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 83 | 167 | 25,945 |
| AS-city | 544 | 813 | 26,049 |
- IXP nodes in AS-city graph: **7**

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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### March 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### April 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### May 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### June 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### July 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### August 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **5.6 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 760 km (median 565 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 5.1 / 6.0 | 6.1 / 7.0 | 5.2 / 5.0 | 5.6 / 5.0 |
| **AS Path Length** | 2.6 / 3.0 | 1.9 / 2.0 | 1.9 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 2059.6 / 2960.0 | 354.2 / 158.1 | 773.4 / 548.6 | 759.9 / 565.3 |
| **Countries Traversed** | 2.0 / 2.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 560 km (median 146 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 5.2 / 6.0 | 5.6 / 5.0 | 5.0 / 5.0 | 5.3 / 5.0 |
| **AS Path Length** | 2.6 / 3.0 | 1.9 / 2.0 | 1.8 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 2051.9 / 2583.7 | 314.5 / 54.5 | 560.4 / 374.1 | 560.2 / 146.5 |
| **Countries Traversed** | 2.0 / 2.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **5.4 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 543 km (median 149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 4.6 / 4.0 | 5.6 / 5.0 | 5.3 / 5.0 | 5.4 / 5.0 |
| **AS Path Length** | 2.4 / 2.0 | 1.9 / 2.0 | 1.9 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 1252.9 / 620.1 | 290.7 / 54.5 | 717.8 / 523.5 | 543.4 / 149.2 |
| **Countries Traversed** | 1.8 / 2.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 1,617 km (median 149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 4.7 / 5.0 | 5.8 / 5.0 | 5.2 / 5.0 | 5.5 / 5.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.0 / 2.0 | 1.8 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 2205.7 / 621.6 | 1808.8 / 52.6 | 586.4 / 130.9 | 1617.3 / 149.2 |
| **Countries Traversed** | 2.3 / 2.0 | 1.4 / 1.0 | 1.0 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 1,014 km (median 53 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 4.7 / 5.0 | 5.3 / 5.0 | 4.7 / 5.0 | 5.1 / 5.0 |
| **AS Path Length** | 2.6 / 3.0 | 1.9 / 2.0 | 1.6 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 2295.8 / 621.5 | 848.3 / 52.6 | 626.7 / 47.4 | 1013.8 / 52.6 |
| **Countries Traversed** | 2.4 / 2.0 | 1.2 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **5.2 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 1,169 km (median 53 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 5.1 / 5.0 | 5.2 / 5.0 | 5.4 / 5.0 | 5.2 / 5.0 |
| **AS Path Length** | 2.8 / 3.0 | 1.9 / 2.0 | 1.7 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 2985.1 / 730.7 | 727.6 / 52.5 | 1522.1 / 652.6 | 1169.2 / 52.6 |
| **Countries Traversed** | 2.7 / 2.0 | 1.1 / 1.0 | 1.1 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 1,020 km (median 77 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 4.6 / 4.0 | 5.2 / 5.0 | 5.3 / 5.0 | 5.1 / 5.0 |
| **AS Path Length** | 2.5 / 2.0 | 1.9 / 2.0 | 1.7 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 2051.9 / 620.5 | 723.4 / 52.2 | 999.0 / 523.0 | 1020.1 / 77.3 |
| **Countries Traversed** | 2.4 / 2.0 | 1.1 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 727 km (median 53 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 4.6 / 4.0 | 5.3 / 5.0 | 5.2 / 5.0 | 5.1 / 5.0 |
| **AS Path Length** | 2.5 / 2.0 | 1.9 / 2.0 | 1.7 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 787.4 / 620.1 | 594.2 / 52.3 | 1253.5 / 759.9 | 726.9 / 52.6 |
| **Countries Traversed** | 2.0 / 2.0 | 1.1 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **4.9 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 863 km (median 72 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 3.5 / 3.0 | 5.3 / 5.0 | 5.2 / 5.0 | 4.9 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 1.9 / 2.0 | 1.7 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 685.5 / 619.9 | 941.5 / 52.5 | 833.7 / 522.9 | 862.9 / 71.9 |
| **Countries Traversed** | 2.0 / 2.0 | 1.2 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **5.8 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 3,194 km (median 1,675 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 3.0 / 3.0 | 7.0 / 8.0 | 5.5 / 5.0 | 5.8 / 5.0 |
| **AS Path Length** | 2.0 / 2.0 | 1.8 / 2.0 | 1.7 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 1213.5 / 1674.7 | 6150.0 / 9316.8 | 1608.8 / 1282.8 | 3193.9 / 1674.7 |
| **Countries Traversed** | 2.0 / 2.0 | 2.1 / 3.0 | 1.1 / 1.0 | 1.5 / 1.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 722 km (median 53 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 4.2 / 3.0 | 5.4 / 5.0 | 5.3 / 5.0 | 5.1 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 1.9 / 2.0 | 1.8 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 665.3 / 611.3 | 722.4 / 52.6 | 818.4 / 688.5 | 722.1 / 52.6 |
| **Countries Traversed** | 1.9 / 2.0 | 1.1 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 743 km (median 714 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 6.3 / 6.0 | 6.2 / 6.0 | 5.9 / 6.0 | 6.2 / 6.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.0 / 2.0 | 2.0 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 744.2 / 612.2 | 786.1 / 714.4 | 610.9 / 171.2 | 743.0 / 714.4 |
| **Countries Traversed** | 1.9 / 2.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 1,249 km (median 714 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 5.8 / 6.0 | 5.8 / 6.0 | 5.4 / 5.0 | 5.7 / 6.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.0 / 2.0 | 1.9 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 845.6 / 620.5 | 1545.3 / 714.4 | 837.8 / 778.8 | 1249.1 / 714.4 |
| **Countries Traversed** | 1.8 / 2.0 | 1.1 / 1.0 | 1.0 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **5.4 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 2,847 km (median 2,540 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 5.4 / 5.0 | 5.3 / 5.0 | 5.4 / 5.0 | 5.4 / 5.0 |
| **AS Path Length** | 2.3 / 2.0 | 1.9 / 2.0 | 1.7 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 797.7 / 620.5 | 4279.7 / 3151.0 | 778.7 / 522.4 | 2846.7 / 2540.1 |
| **Countries Traversed** | 1.9 / 2.0 | 1.2 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **6.6 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 2,007 km (median 1,284 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Local (Cape Town) | Local (Johannesburg) | Overall |
|---|---|---|---|---|
| **IP Hops** | 5.7 / 6.0 | 6.6 / 6.0 | 6.8 / 7.0 | 6.6 / 6.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.1 / 2.0 | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 942.5 / 495.6 | 3578.6 / 3244.5 | 645.4 / 393.4 | 2007.5 / 1283.8 |
| **Countries Traversed** | 1.4 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### February 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### March 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### April 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### May 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### June 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### July 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### August 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### September 2025

With a crossing rate of $f_{\text{IXP}} = 1,522 / 2,571 = 59.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 59.2% of tests cross at least one IXP (1,522 / 2,571)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 61.3% | 0.61 | 1,000 |
| jnb01 (Johannesburg) | 60.9% | 0.61 | 1,164 |
| jnb02 (Johannesburg) | 19.4% | 0.19 | 108 |
| mpm02 (Maputo) | 59.9% | 0.60 | 299 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36874](https://asrank.caida.org/asns/36874) | Cybersmart | **100.0%** | 4 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 26 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **95.5%** | 268 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (56.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (39.6%) |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | **95.2%** | 21 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (90.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.8%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **93.8%** | 764 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (40.1%), [CINX](https://www.peeringdb.com/search?q=CINX) (38.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (14.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.9%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **80.5%** | 215 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (58.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (17.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.1%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **75.7%** | 345 | [CINX](https://www.peeringdb.com/search?q=CINX) (72.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (3.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.3%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | 44.4% | 9 | [CINX](https://www.peeringdb.com/search?q=CINX) (33.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (11.1%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 9.1% | 364 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.1%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 8.4% | 287 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.0%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 4.7% | 85 | [DINX](https://www.peeringdb.com/search?q=DINX) (2.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.4%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 7 | -- |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.0% | 123 | -- |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 0.0% | 1 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 12 | -- |
| [AS327909](https://asrank.caida.org/asns/327909) | iONLINE INTERNET SERVICE PROVIDER | 0.0% | 40 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 596 | ZA | cpt01, jnb01, jnb02, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 545 | ZA | cpt01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 224 | ZA | cpt01, jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 125 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 30 | ZA | jnb01, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 2 | ZA | mpm02 |

### October 2025

With a crossing rate of $f_{\text{IXP}} = 4,365 / 6,273 = 69.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 69.6% of tests cross at least one IXP (4,365 / 6,273)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bcn01 | 100.0% | 1.00 | 2 |
| cpt01 (Cape Town) | 79.2% | 0.79 | 2,940 |
| jnb01 (Johannesburg) | 67.7% | 0.68 | 2,549 |
| jnb02 (Johannesburg) | 5.3% | 0.05 | 300 |
| mpm02 (Maputo) | 60.3% | 0.60 | 479 |
| tnr01 | 100.0% | 1.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12479](https://asrank.caida.org/asns/12479) | Orange Espagne SA | **100.0%** | 2 | [CATNIX](https://www.peeringdb.com/search?q=CATNIX) (100.0%) |
| [AS36874](https://asrank.caida.org/asns/36874) | Cybersmart | **100.0%** | 3 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **100.0%** | 24 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 58 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **96.4%** | 1,539 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (77.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.5%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **91.7%** | 1,745 | [CINX](https://www.peeringdb.com/search?q=CINX) (36.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (30.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (23.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.2%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **87.5%** | 8 | [JINX](https://www.peeringdb.com/search?q=JINX) (75.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (12.5%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **86.3%** | 702 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (51.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (34.8%) |
| [AS327808](https://asrank.caida.org/asns/327808) | TESUCO TELECOMMUNICATIONS (PTY) LTD | **85.7%** | 7 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.7%) |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | **79.5%** | 39 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (71.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.1%), [DINX](https://www.peeringdb.com/search?q=DINX) (2.6%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **73.1%** | 558 | [CINX](https://www.peeringdb.com/search?q=CINX) (66.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (4.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.8%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **65.0%** | 40 | [CINX](https://www.peeringdb.com/search?q=CINX) (45.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (20.0%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 43.0% | 93 | [JINX](https://www.peeringdb.com/search?q=JINX) (24.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.1%), [CINX](https://www.peeringdb.com/search?q=CINX) (2.2%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 13.5% | 37 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (8.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (5.4%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 8.3% | 422 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.2%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 7.4% | 216 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.4%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 4.0% | 201 | [DINX](https://www.peeringdb.com/search?q=DINX) (2.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.5%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 1.6% | 64 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.6%) |
| [AS327909](https://asrank.caida.org/asns/327909) | iONLINE INTERNET SERVICE PROVIDER | 0.9% | 110 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.9%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | 0.8% | 388 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.8%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | 0.0% | 7 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 10 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,527 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,145 | ZA | cpt01, jnb01, jnb02, mpm02, tnr01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1,053 | ZA | cpt01, jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 594 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 40 | ZA | jnb01, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 5 | ZA | jnb01, mpm02 |
| [CATNIX](https://www.peeringdb.com/search?q=CATNIX) | 2 | ES | bcn01 |

### November 2025

A crossing rate this high ($f_{\text{IXP}} = 3,151 / 4,399 = 71.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 71.6% of tests cross at least one IXP (3,151 / 4,399)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bcn01 | 0.0% | 0.00 | 75 |
| cpt01 (Cape Town) | 78.6% | 0.79 | 2,351 |
| jnb01 (Johannesburg) | 78.7% | 0.79 | 1,403 |
| jnb02 (Johannesburg) | 0.0% | 0.00 | 202 |
| mpm02 (Maputo) | 54.2% | 0.54 | 365 |
| mrs01 | 0.0% | 0.00 | 1 |
| mrs02 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **100.0%** | 5 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 129 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecommunications South Af. | **96.8%** | 31 | [JINX](https://www.peeringdb.com/search?q=JINX) (96.8%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **94.0%** | 1,360 | [CINX](https://www.peeringdb.com/search?q=CINX) (54.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (35.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.9%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **92.1%** | 820 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (72.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (15.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.8%) |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | **87.8%** | 41 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (65.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (17.1%), [DINX](https://www.peeringdb.com/search?q=DINX) (4.9%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **86.4%** | 536 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (61.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (25.2%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **75.4%** | 556 | [CINX](https://www.peeringdb.com/search?q=CINX) (67.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.6%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | 35.7% | 28 | [CINX](https://www.peeringdb.com/search?q=CINX) (21.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.3%) |
| [AS37254](https://asrank.caida.org/asns/37254) | Green Flash Trading | 13.3% | 15 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (13.3%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 8.8% | 57 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (3.5%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 4.4% | 227 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.4%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 3.4% | 203 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.5%), [DINX](https://www.peeringdb.com/search?q=DINX) (1.0%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.6% | 163 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.6%) |
| [AS12430](https://asrank.caida.org/asns/12430) | VODAFONE ESPANA S.A.U. | 0.0% | 78 | -- |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 69 | -- |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 0.0% | 1 | -- |
| [AS327909](https://asrank.caida.org/asns/327909) | iONLINE INTERNET SERVICE PROVIDER | 0.0% | 80 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1,126 | ZA | cpt01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 993 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 913 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 71 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 44 | ZA | jnb01, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 4 | ZA | jnb01, mpm02 |

### December 2025

With a crossing rate of $f_{\text{IXP}} = 1,745 / 2,543 = 68.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 68.6% of tests cross at least one IXP (1,745 / 2,543)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 70.1% | 0.70 | 1,791 |
| jnb01 (Johannesburg) | 79.3% | 0.79 | 434 |
| jnb02 (Johannesburg) | 0.0% | 0.00 | 51 |
| mpm02 (Maputo) | 54.7% | 0.55 | 267 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 92 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **96.8%** | 712 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (86.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.9%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.9%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **96.1%** | 590 | [CINX](https://www.peeringdb.com/search?q=CINX) (62.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.7%), [JINX](https://www.peeringdb.com/search?q=JINX) (9.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.2%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **93.8%** | 178 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (61.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (32.6%) |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | **88.2%** | 17 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (64.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (23.5%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **63.6%** | 308 | [CINX](https://www.peeringdb.com/search?q=CINX) (53.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.4%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 28.6% | 7 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (28.6%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 25.0% | 48 | [CINX](https://www.peeringdb.com/search?q=CINX) (25.0%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 1.4% | 71 | [DINX](https://www.peeringdb.com/search?q=DINX) (1.4%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 0.9% | 424 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.9%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | 0.0% | 3 | -- |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 16 | -- |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.0% | 31 | -- |
| [AS327909](https://asrank.caida.org/asns/327909) | iONLINE INTERNET SERVICE PROVIDER | 0.0% | 42 | -- |
| [AS328487](https://asrank.caida.org/asns/328487) | BitCo Home Pty Ltd | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 842 | MU, ZA | cpt01, jnb01, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 543 | ZA | cpt01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 258 | ZA | cpt01, jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 53 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 48 | ZA | jnb01, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 1 | ZA | mpm02 |

### January 2026

A crossing rate this high ($f_{\text{IXP}} = 3,926 / 5,241 = 74.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 74.9% of tests cross at least one IXP (3,926 / 5,241)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 85.7% | 0.86 | 3,363 |
| jnb01 (Johannesburg) | 56.6% | 0.57 | 957 |
| jnb02 (Johannesburg) | 0.0% | 0.00 | 152 |
| mpm02 (Maputo) | 65.1% | 0.65 | 766 |
| tnr01 | 100.0% | 1.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **100.0%** | 3 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 70 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 31 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **94.4%** | 593 | [CINX](https://www.peeringdb.com/search?q=CINX) (60.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.7%), [JINX](https://www.peeringdb.com/search?q=JINX) (10.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.5%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **94.1%** | 2,613 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (80.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (9.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.0%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **89.7%** | 464 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (59.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (30.4%) |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | **80.0%** | 15 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (80.0%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **65.8%** | 494 | [CINX](https://www.peeringdb.com/search?q=CINX) (58.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (3.0%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **52.6%** | 19 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (42.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.5%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 50.0% | 10 | [JINX](https://www.peeringdb.com/search?q=JINX) (50.0%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 29.5% | 44 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.2%), [CINX](https://www.peeringdb.com/search?q=CINX) (11.4%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 6.1% | 214 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.4%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 2.6% | 78 | [DINX](https://www.peeringdb.com/search?q=DINX) (2.6%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | 1.5% | 330 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.5%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.7% | 134 | [CINX](https://www.peeringdb.com/search?q=CINX) (0.7%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | 0.0% | 2 | -- |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 38 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 15 | -- |
| [AS327909](https://asrank.caida.org/asns/327909) | iONLINE INTERNET SERVICE PROVIDER | 0.0% | 73 | -- |
| [AS329360](https://asrank.caida.org/asns/329360) | iiNet Connect Pty Ltd | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2,491 | MU, ZA | cpt01, jnb01, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 655 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 441 | ZA | cpt01, jnb01, mpm02, tnr01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 253 | ZA | cpt01, jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 84 | ZA | jnb01, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 2 | ZA | mpm02 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 6,059 / 8,070 = 75.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 75.1% of tests cross at least one IXP (6,059 / 8,070)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 86.8% | 0.87 | 5,327 |
| jnb01 (Johannesburg) | 41.8% | 0.42 | 1,557 |
| jnb02 (Johannesburg) | 33.8% | 0.34 | 240 |
| mpm02 (Maputo) | 74.5% | 0.75 | 946 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37356](https://asrank.caida.org/asns/37356) | OTEL TELECOMS | **100.0%** | 226 | [JINX](https://www.peeringdb.com/search?q=JINX) (92.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.6%), [DINX](https://www.peeringdb.com/search?q=DINX) (1.3%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **100.0%** | 26 | [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (76.9%), [CINX](https://www.peeringdb.com/search?q=CINX) (15.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (7.7%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 74 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **98.7%** | 750 | [CINX](https://www.peeringdb.com/search?q=CINX) (91.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (4.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.2%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **98.7%** | 75 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (97.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.3%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **97.3%** | 37 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (62.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (35.1%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **96.9%** | 4,024 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (86.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.6%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **82.7%** | 637 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (64.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.7%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **70.6%** | 17 | [CINX](https://www.peeringdb.com/search?q=CINX) (64.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.9%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **59.2%** | 603 | [CINX](https://www.peeringdb.com/search?q=CINX) (44.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (14.8%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 38.9% | 18 | [JINX](https://www.peeringdb.com/search?q=JINX) (38.9%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 15.4% | 26 | [CINX](https://www.peeringdb.com/search?q=CINX) (15.4%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 14.1% | 383 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.1%) |
| [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Company | 7.1% | 14 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (7.1%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 4.6% | 260 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.5%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 1.2% | 564 | [JINX](https://www.peeringdb.com/search?q=JINX) (1.2%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 0.5% | 199 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 81 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 48 | -- |
| [AS328487](https://asrank.caida.org/asns/328487) | BitCo Home Pty Ltd | 0.0% | 8 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 4,089 | MU, ZA | cpt01, jnb01, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 973 | ZA | cpt01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 397 | ZA | cpt01, jnb01, jnb02, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 341 | ZA | jnb01, jnb02, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 236 | ZA | mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 20 | ZA | cpt01 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 3 | ZA | jnb01 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 9,526 / 13,030 = 73.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 73.1% of tests cross at least one IXP (9,526 / 13,030)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 84.4% | 0.84 | 7,920 |
| jnb01 (Johannesburg) | 67.8% | 0.68 | 2,528 |
| jnb02 (Johannesburg) | 24.2% | 0.24 | 248 |
| mpm02 (Maputo) | 45.9% | 0.46 | 2,334 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 5 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **100.0%** | 6 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **100.0%** | 4 | [CINX](https://www.peeringdb.com/search?q=CINX) (75.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (25.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 51 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 74 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (95.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.1%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **97.1%** | 1,761 | [CINX](https://www.peeringdb.com/search?q=CINX) (66.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (28.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.3%) |
| [AS37356](https://asrank.caida.org/asns/37356) | OTEL TELECOMS | **96.7%** | 422 | [JINX](https://www.peeringdb.com/search?q=JINX) (89.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.3%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **89.9%** | 6,296 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (79.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (6.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **88.2%** | 17 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.9%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **74.8%** | 1,296 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (49.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.5%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **56.2%** | 16 | [CINX](https://www.peeringdb.com/search?q=CINX) (56.2%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | 34.7% | 1,389 | [CINX](https://www.peeringdb.com/search?q=CINX) (21.7%), [JINX](https://www.peeringdb.com/search?q=JINX) (13.0%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | 28.6% | 7 | [CINX](https://www.peeringdb.com/search?q=CINX) (28.6%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 20.0% | 15 | [CINX](https://www.peeringdb.com/search?q=CINX) (20.0%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 17.9% | 78 | [JINX](https://www.peeringdb.com/search?q=JINX) (17.9%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 13.4% | 582 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (12.0%), [DINX](https://www.peeringdb.com/search?q=DINX) (1.4%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 8.7% | 254 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.7%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 7.7% | 26 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.7%) |
| [AS2018](https://asrank.caida.org/asns/2018) | TENET (The UNINET Project) | 3.4% | 29 | [DINX](https://www.peeringdb.com/search?q=DINX) (3.4%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 1.5% | 524 | [JINX](https://www.peeringdb.com/search?q=JINX) (1.5%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 114 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 29 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 35 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 5,853 | MU, ZA | cpt01, jnb01, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1,500 | ZA | cpt01, jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,080 | ZA | cpt01, jnb01, jnb02, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 707 | ZA | cpt01, jnb01, jnb02, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 377 | ZA | mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 9 | ZA | mpm02 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 6,680 / 9,014 = 74.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 74.1% of tests cross at least one IXP (6,680 / 9,014)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 87.1% | 0.87 | 5,724 |
| jnb01 (Johannesburg) | 64.6% | 0.65 | 1,084 |
| jnb02 (Johannesburg) | 0.0% | 0.00 | 118 |
| mpm02 (Maputo) | 47.7% | 0.48 | 2,088 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 10 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **100.0%** | 2 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS328464](https://asrank.caida.org/asns/328464) | The Computer Shop Plett | **100.0%** | 18 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **100.0%** | 9 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **100.0%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 51 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 43 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (90.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.3%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **98.1%** | 753 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (67.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (30.3%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **96.6%** | 29 | [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (41.4%), [CINX](https://www.peeringdb.com/search?q=CINX) (31.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (20.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.4%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **96.2%** | 395 | [CINX](https://www.peeringdb.com/search?q=CINX) (61.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (31.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.3%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **86.6%** | 5,423 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (71.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (10.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%) |
| [AS36874](https://asrank.caida.org/asns/36874) | Cybersmart | **64.5%** | 31 | [CINX](https://www.peeringdb.com/search?q=CINX) (58.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.5%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **57.4%** | 68 | [DINX](https://www.peeringdb.com/search?q=DINX) (41.2%), [CINX](https://www.peeringdb.com/search?q=CINX) (14.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.5%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **53.8%** | 26 | [CINX](https://www.peeringdb.com/search?q=CINX) (53.8%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **52.2%** | 46 | [CINX](https://www.peeringdb.com/search?q=CINX) (50.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.2%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | 47.5% | 1,139 | [CINX](https://www.peeringdb.com/search?q=CINX) (35.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (12.0%) |
| [AS2018](https://asrank.caida.org/asns/2018) | TENET (The UNINET Project) | 28.6% | 7 | [DINX](https://www.peeringdb.com/search?q=DINX) (28.6%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 10.3% | 445 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (9.9%), [DINX](https://www.peeringdb.com/search?q=DINX) (0.4%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 4.5% | 134 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.5%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 1.4% | 73 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.4%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | 0.0% | 4 | -- |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 92 | -- |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.0% | 102 | -- |
| [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Company | 0.0% | 21 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 28 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 52 | -- |
| [AS329303](https://asrank.caida.org/asns/329303) | Splizr Networks (Pty) Ltd | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 4,260 | MU, ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 822 | ZA | cpt01, jnb01, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 732 | ZA | cpt01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 545 | ZA | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 277 | ZA | jnb01 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 32 | ZA | cpt01, jnb01, mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 12 | ZA | cpt01 |

### May 2026

With a crossing rate of $f_{\text{IXP}} = 8,663 / 13,905 = 62.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 62.3% of tests cross at least one IXP (8,663 / 13,905)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 81.8% | 0.82 | 8,340 |
| doh02 | 0.0% | 0.00 | 28 |
| jnb01 (Johannesburg) | 65.9% | 0.66 | 1,955 |
| jnb02 (Johannesburg) | 5.4% | 0.05 | 279 |
| mpm02 (Maputo) | 16.4% | 0.16 | 3,303 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecommunications South Af. | **100.0%** | 5 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 17 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **100.0%** | 39 | [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (64.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (17.9%), [CINX](https://www.peeringdb.com/search?q=CINX) (17.9%) |
| [AS328464](https://asrank.caida.org/asns/328464) | The Computer Shop Plett | **100.0%** | 9 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (88.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (11.1%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **100.0%** | 20 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 98 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (88.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (11.2%) |
| [AS329300](https://asrank.caida.org/asns/329300) | HEROTEL BUSINESS (PTY) LTD | **100.0%** | 5 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **98.1%** | 54 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (98.1%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **96.0%** | 25 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (96.0%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **94.7%** | 1,257 | [CINX](https://www.peeringdb.com/search?q=CINX) (65.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (25.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.2%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **89.7%** | 39 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (12.8%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **85.3%** | 102 | [CINX](https://www.peeringdb.com/search?q=CINX) (82.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.9%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **79.2%** | 48 | [DINX](https://www.peeringdb.com/search?q=DINX) (58.3%), [CINX](https://www.peeringdb.com/search?q=CINX) (20.8%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **74.5%** | 7,512 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (63.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.3%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **55.6%** | 45 | [CINX](https://www.peeringdb.com/search?q=CINX) (55.6%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **50.8%** | 1,016 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (19.1%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | 43.5% | 1,603 | [CINX](https://www.peeringdb.com/search?q=CINX) (30.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (13.0%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 22.9% | 617 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (22.9%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 17.4% | 86 | [JINX](https://www.peeringdb.com/search?q=JINX) (17.4%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 16.7% | 78 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.7%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 5.5% | 597 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.5%) |
| [AS2018](https://asrank.caida.org/asns/2018) | TENET (The UNINET Project) | 3.8% | 26 | [DINX](https://www.peeringdb.com/search?q=DINX) (3.8%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.4% | 268 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.4%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 231 | -- |
| [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Company | 0.0% | 12 | -- |
| [AS198504](https://asrank.caida.org/asns/198504) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 8 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 28 | -- |
| [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | 0.0% | 4 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 56 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 5,330 | MU, ZA | cpt01, jnb01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1,458 | ZA | cpt01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 921 | ZA | cpt01, jnb01, jnb02, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 577 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 323 | ZA | mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 29 | ZA | cpt01, mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 25 | ZA | cpt01 |

### June 2026

With a crossing rate of $f_{\text{IXP}} = 129 / 390 = 33.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 33.1% of tests cross at least one IXP (129 / 390)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 15.1% | 0.15 | 139 |
| jnb01 (Johannesburg) | 57.9% | 0.58 | 178 |
| jnb02 (Johannesburg) | 12.5% | 0.12 | 40 |
| mpm02 (Maputo) | 0.0% | 0.00 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **100.0%** | 13 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **100.0%** | 7 | [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (85.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (14.3%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **100.0%** | 23 | [JINX](https://www.peeringdb.com/search?q=JINX) (78.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (21.7%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 1 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **88.9%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.9%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **83.3%** | 54 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.3%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **70.8%** | 24 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (66.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.2%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | 46.2% | 13 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (23.1%), [CINX](https://www.peeringdb.com/search?q=CINX) (23.1%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | 20.9% | 43 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.9%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 0.0% | 88 | -- |
| [AS14115](https://asrank.caida.org/asns/14115) | ABSA (Amalgamated Banks of South A. | 0.0% | 4 | -- |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 34 | -- |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.0% | 64 | -- |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 0.0% | 2 | -- |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 0.0% | 3 | -- |
| [AS198504](https://asrank.caida.org/asns/198504) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 1 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 6 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 83 | ZA | cpt01, jnb01, jnb02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 31 | ZA | jnb01 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 6 | ZA | cpt01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 5 | ZA | cpt01, jnb01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 4 | ZA | cpt01 |

### July 2026

With a crossing rate of $f_{\text{IXP}} = 7,841 / 11,398 = 68.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 68.8% of tests cross at least one IXP (7,841 / 11,398)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 87.2% | 0.87 | 7,292 |
| jnb01 (Johannesburg) | 62.0% | 0.62 | 1,468 |
| jnb02 (Johannesburg) | 28.9% | 0.29 | 38 |
| jnb03 | 33.8% | 0.34 | 204 |
| mpm02 (Maputo) | 20.6% | 0.21 | 2,393 |
| tnr01 | 100.0% | 1.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 19 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS328464](https://asrank.caida.org/asns/328464) | The Computer Shop Plett | **100.0%** | 25 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **100.0%** | 8 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (75.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 28 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 123 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (99.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.8%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **96.7%** | 60 | [DINX](https://www.peeringdb.com/search?q=DINX) (88.3%), [CINX](https://www.peeringdb.com/search?q=CINX) (8.3%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **93.8%** | 32 | [JINX](https://www.peeringdb.com/search?q=JINX) (62.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (18.8%), [CINX](https://www.peeringdb.com/search?q=CINX) (6.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.1%) |
| [AS3741](https://asrank.caida.org/asns/3741) | Internet Solutions | **92.9%** | 28 | [CINX](https://www.peeringdb.com/search?q=CINX) (71.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (21.4%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **89.8%** | 197 | [JINX](https://www.peeringdb.com/search?q=JINX) (58.9%), [CINX](https://www.peeringdb.com/search?q=CINX) (30.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **84.0%** | 81 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.0%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **79.0%** | 7,167 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (67.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.1%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **75.8%** | 433 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (47.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (28.2%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **64.9%** | 1,038 | [CINX](https://www.peeringdb.com/search?q=CINX) (58.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (6.5%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **57.8%** | 90 | [CINX](https://www.peeringdb.com/search?q=CINX) (55.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.2%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **57.6%** | 507 | [CINX](https://www.peeringdb.com/search?q=CINX) (57.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.6%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **52.4%** | 42 | [CINX](https://www.peeringdb.com/search?q=CINX) (52.4%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 24.9% | 313 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (24.9%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 20.5% | 386 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.5%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 15.0% | 466 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.2%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 13.5% | 126 | [JINX](https://www.peeringdb.com/search?q=JINX) (13.5%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 0.0% | 122 | -- |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 0.0% | 62 | -- |
| [AS198504](https://asrank.caida.org/asns/198504) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 8 | -- |
| [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | 0.0% | 16 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 18 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 5,225 | MU, ZA | cpt01, jnb01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1,074 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 893 | ZA | cpt01, jnb01, jnb02, jnb03, mpm02, tnr01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 363 | ZA | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 227 | ZA | cpt01, jnb01, jnb03 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 53 | ZA | cpt01 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 6 | ZA | cpt01 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 16,148 / 19,221 = 84.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 84.0% of tests cross at least one IXP (16,148 / 19,221)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 (Cape Town) | 88.0% | 0.88 | 11,132 |
| doh03 | 0.0% | 0.00 | 2 |
| jnb01 (Johannesburg) | 93.4% | 0.93 | 3,668 |
| jnb03 | 7.6% | 0.08 | 528 |
| mpm02 (Maputo) | 74.3% | 0.74 | 3,891 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS3741](https://asrank.caida.org/asns/3741) | Internet Solutions | **100.0%** | 9 | [CINX](https://www.peeringdb.com/search?q=CINX) (88.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (11.1%) |
| [AS7020](https://asrank.caida.org/asns/7020) | Business Connexion Communications | **100.0%** | 1 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | **100.0%** | 1 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 50 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **100.0%** | 13 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **100.0%** | 85 | [CINX](https://www.peeringdb.com/search?q=CINX) (96.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.5%) |
| [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | **100.0%** | 24 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **100.0%** | 48 | [JINX](https://www.peeringdb.com/search?q=JINX) (93.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.2%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 102 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (99.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.0%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **99.3%** | 8,248 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (66.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (27.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.2%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **99.1%** | 336 | [CINX](https://www.peeringdb.com/search?q=CINX) (98.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.3%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **98.0%** | 50 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (98.0%) |
| [AS328464](https://asrank.caida.org/asns/328464) | The Computer Shop Plett | **95.7%** | 46 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (95.7%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **94.9%** | 3,053 | [CINX](https://www.peeringdb.com/search?q=CINX) (67.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (22.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.4%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **94.7%** | 38 | [CINX](https://www.peeringdb.com/search?q=CINX) (68.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (15.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.3%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | **92.8%** | 1,639 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (52.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (38.1%), [DINX](https://www.peeringdb.com/search?q=DINX) (2.1%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | **89.5%** | 124 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (89.5%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | **89.1%** | 330 | [JINX](https://www.peeringdb.com/search?q=JINX) (63.3%), [CINX](https://www.peeringdb.com/search?q=CINX) (17.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.3%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **87.5%** | 64 | [DINX](https://www.peeringdb.com/search?q=DINX) (46.9%), [CINX](https://www.peeringdb.com/search?q=CINX) (40.6%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | **85.6%** | 390 | [JINX](https://www.peeringdb.com/search?q=JINX) (39.2%), [CINX](https://www.peeringdb.com/search?q=CINX) (35.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.0%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **78.7%** | 47 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (78.7%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | 49.3% | 1,905 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (49.3%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | 48.1% | 1,705 | [CINX](https://www.peeringdb.com/search?q=CINX) (40.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (6.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.2%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 18.2% | 620 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (17.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.2%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 14.1% | 255 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.1%) |
| [AS198504](https://asrank.caida.org/asns/198504) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 2 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 5 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 31 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6,514 | ZA | cpt01, jnb01, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 3,479 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,626 | ZA | cpt01, jnb01, jnb03, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 2,238 | ZA | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,228 | ZA | cpt01, jnb01, jnb03, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 64 | ZA | cpt01, jnb01, mpm02 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 14,081 / 18,048 = 78.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 78.0% of tests cross at least one IXP (14,081 / 18,048)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 1 |
| cpt01 (Cape Town) | 84.2% | 0.84 | 10,411 |
| jnb01 (Johannesburg) | 83.3% | 0.83 | 4,063 |
| jnb03 | 1.4% | 0.01 | 565 |
| mpm02 (Maputo) | 63.7% | 0.64 | 3,007 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS7020](https://asrank.caida.org/asns/7020) | Business Connexion Communications | **100.0%** | 1 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS10474](https://asrank.caida.org/asns/10474) | Dimension Data (Pty) Ltd - Optinet | **100.0%** | 2 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (100.0%) |
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 29 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **100.0%** | 3 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS328464](https://asrank.caida.org/asns/328464) | The Computer Shop Plett | **100.0%** | 2 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS328575](https://asrank.caida.org/asns/328575) | SA Domain Internet Services cc | **100.0%** | 3 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **100.0%** | 7 | [JINX](https://www.peeringdb.com/search?q=JINX) (85.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.3%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 36 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **96.9%** | 32 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (96.9%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **95.3%** | 3,520 | [CINX](https://www.peeringdb.com/search?q=CINX) (61.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (28.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (2.8%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **95.2%** | 21 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (95.2%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **94.2%** | 6,164 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (68.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (19.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.6%) |
| [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecommunications South Af. | **92.9%** | 14 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (92.9%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **90.7%** | 97 | [CINX](https://www.peeringdb.com/search?q=CINX) (88.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.1%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **90.2%** | 41 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.2%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **90.2%** | 102 | [DINX](https://www.peeringdb.com/search?q=DINX) (39.2%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (26.5%), [CINX](https://www.peeringdb.com/search?q=CINX) (24.5%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **88.8%** | 329 | [CINX](https://www.peeringdb.com/search?q=CINX) (88.8%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **77.8%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (77.8%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | **66.7%** | 6 | [CINX](https://www.peeringdb.com/search?q=CINX) (50.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.7%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | **65.8%** | 117 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (65.8%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | **64.3%** | 375 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (44.8%), [CINX](https://www.peeringdb.com/search?q=CINX) (14.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (4.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.8%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **63.6%** | 11 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (63.6%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | **63.5%** | 2,226 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (44.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (16.4%), [DINX](https://www.peeringdb.com/search?q=DINX) (2.4%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **60.9%** | 1,845 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (36.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (24.6%), [Equinix Amsterdam](https://www.peeringdb.com/search?q=Equinix%20Amsterdam) (0.1%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **58.8%** | 1,849 | [CINX](https://www.peeringdb.com/search?q=CINX) (50.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.5%) |
| [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Company | **58.3%** | 36 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (52.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.6%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 47.2% | 309 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.9%), [CINX](https://www.peeringdb.com/search?q=CINX) (15.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.1%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | 27.4% | 84 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (26.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.2%) |
| [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | 16.7% | 12 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (16.7%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 16.6% | 639 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.3%), [CINX](https://www.peeringdb.com/search?q=CINX) (0.2%) |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 11.1% | 54 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (11.1%) |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 17 | -- |
| [AS328505](https://asrank.caida.org/asns/328505) | City Lodge Hotels (Proprietary) Li. | 0.0% | 17 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 39 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 5,322 | MU, ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3,712 | ZA | cpt01, jnb01, jnb03, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 3,621 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 1,181 | ZA | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 122 | ZA | jnb01, jnb03, mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 93 | ZA | cpt01, jnb01, mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 29 | GB | cpt01, jnb01 |
| [Equinix Amsterdam](https://www.peeringdb.com/search?q=Equinix%20Amsterdam) | 1 | NL | ams15830 |

### October 2026

With a crossing rate of $f_{\text{IXP}} = 9,426 / 14,094 = 66.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 66.9% of tests cross at least one IXP (9,426 / 14,094)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 4 |
| cpt01 (Cape Town) | 80.1% | 0.80 | 8,273 |
| jnb01 (Johannesburg) | 59.6% | 0.60 | 3,126 |
| jnb03 | 0.0% | 0.00 | 384 |
| mpm02 (Maputo) | 40.4% | 0.40 | 2,303 |
| nbo01 | 100.0% | 1.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS32437](https://asrank.caida.org/asns/32437) | Webdev CC T/A Cybertek | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 32 | [CINX](https://www.peeringdb.com/search?q=CINX) (93.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.2%) |
| [AS327750](https://asrank.caida.org/asns/327750) | Jenny Internet cc | **100.0%** | 4 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 48 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **96.0%** | 2,497 | [CINX](https://www.peeringdb.com/search?q=CINX) (63.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (28.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.1%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **95.5%** | 22 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (95.5%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | **94.1%** | 68 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (66.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (27.9%) |
| [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecommunications South Af. | **93.8%** | 64 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (93.8%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **92.5%** | 1,543 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (51.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (41.5%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **92.3%** | 13 | [JINX](https://www.peeringdb.com/search?q=JINX) (92.3%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **89.6%** | 77 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.6%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **86.8%** | 4,844 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (69.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (11.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **66.7%** | 6 | [CINX](https://www.peeringdb.com/search?q=CINX) (66.7%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **59.7%** | 149 | [DINX](https://www.peeringdb.com/search?q=DINX) (26.2%), [CINX](https://www.peeringdb.com/search?q=CINX) (17.4%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (15.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.7%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | 50.0% | 4 | [CINX](https://www.peeringdb.com/search?q=CINX) (50.0%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | 42.4% | 1,255 | [CINX](https://www.peeringdb.com/search?q=CINX) (34.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.8%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 41.6% | 89 | [CINX](https://www.peeringdb.com/search?q=CINX) (33.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.1%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | 33.8% | 148 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (3.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.7%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | 20.8% | 24 | [CINX](https://www.peeringdb.com/search?q=CINX) (20.8%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 16.6% | 638 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (15.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (1.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.5%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | 14.2% | 1,544 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (9.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.2%), [DINX](https://www.peeringdb.com/search?q=DINX) (1.2%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | 9.9% | 212 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.7%) |
| [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Company | 6.7% | 15 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (6.7%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | 5.6% | 360 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (0.8%) |
| [AS2018](https://asrank.caida.org/asns/2018) | TENET (The UNINET Project) | 0.0% | 7 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 16 | -- |
| [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | 0.0% | 18 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 43 | -- |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 0.0% | 351 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 4,489 | MU, ZA | cpt01, jnb01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 2,131 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,120 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 556 | ZA | mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 58 | ZA | cpt01, jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 45 | ZA | cpt01, jnb01, mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 27 | GB | cpt01, jnb01, nbo01 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 21,846 / 26,242 = 83.2\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 83.2% of tests cross at least one IXP (21,846 / 26,242)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bru02 | 0.0% | 0.00 | 1 |
| cpt01 (Cape Town) | 80.9% | 0.81 | 11,761 |
| jnb01 (Johannesburg) | 98.6% | 0.99 | 11,373 |
| jnb03 | 3.9% | 0.04 | 1,744 |
| lhr04 | 0.0% | 0.00 | 2 |
| lhr07 | 0.0% | 0.00 | 2 |
| mpm02 (Maputo) | 76.7% | 0.77 | 1,234 |
| nbo01 | 65.0% | 0.65 | 20 |
| svg01 | 0.0% | 0.00 | 1 |
| tnr01 | 86.5% | 0.87 | 104 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36968](https://asrank.caida.org/asns/36968) | Electronic Communications Network . | **100.0%** | 32 | [CINX](https://www.peeringdb.com/search?q=CINX) (93.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.2%) |
| [AS37049](https://asrank.caida.org/asns/37049) | South African Digital Villages (Pt. | **100.0%** | 11 | [CINX](https://www.peeringdb.com/search?q=CINX) (100.0%) |
| [AS37100](https://asrank.caida.org/asns/37100) | SEACOM Limited | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37254](https://asrank.caida.org/asns/37254) | Green Flash Trading | **100.0%** | 19 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37491](https://asrank.caida.org/asns/37491) | Trinet Online | **100.0%** | 143 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37525](https://asrank.caida.org/asns/37525) | Bytes Connect, a Division of Bytes. | **100.0%** | 4 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37542](https://asrank.caida.org/asns/37542) | Iclix (PTY) Ltd | **100.0%** | 93 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327688](https://asrank.caida.org/asns/327688) | Screamer Telecommunications | **100.0%** | 12 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327794](https://asrank.caida.org/asns/327794) | Clear Access (Pty) Ltd | **100.0%** | 55 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327804](https://asrank.caida.org/asns/327804) | Municipal Network Services | **100.0%** | 17 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS327892](https://asrank.caida.org/asns/327892) | BETHNET cc | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328112](https://asrank.caida.org/asns/328112) | Linux Based Systems Design SA (Pty. | **100.0%** | 61 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (85.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (11.5%), [CINX](https://www.peeringdb.com/search?q=CINX) (4.9%) |
| [AS328315](https://asrank.caida.org/asns/328315) | UWBA Pty Ltd | **100.0%** | 4 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328333](https://asrank.caida.org/asns/328333) | Fixed Mobile Telecommunications (P. | **100.0%** | 34 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (94.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.9%) |
| [AS328388](https://asrank.caida.org/asns/328388) | Internet NS (Pty) Ltd | **100.0%** | 131 | [JINX](https://www.peeringdb.com/search?q=JINX) (84.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (15.3%) |
| [AS328464](https://asrank.caida.org/asns/328464) | The Computer Shop Plett | **100.0%** | 8 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS328575](https://asrank.caida.org/asns/328575) | SA Domain Internet Services cc | **100.0%** | 2 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (50.0%) |
| [AS328732](https://asrank.caida.org/asns/328732) | Krypton Web (Pty) Ltd | **100.0%** | 58 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS328884](https://asrank.caida.org/asns/328884) | BLUE ITS BUSINESS SOLUTIONS (PTY) . | **100.0%** | 57 | [JINX](https://www.peeringdb.com/search?q=JINX) (87.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (12.3%) |
| [AS329124](https://asrank.caida.org/asns/329124) | True Technologies cc | **100.0%** | 44 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS329126](https://asrank.caida.org/asns/329126) | IIP1 Pty Ltd | **100.0%** | 112 | [CINX](https://www.peeringdb.com/search?q=CINX) (97.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.7%) |
| [AS329800](https://asrank.caida.org/asns/329800) | CHANTIERRE (PTY) LTD | **100.0%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37053](https://asrank.caida.org/asns/37053) | RSAWEB (PTY) LTD | **99.2%** | 119 | [CINX](https://www.peeringdb.com/search?q=CINX) (99.2%) |
| [AS328471](https://asrank.caida.org/asns/328471) | HERO TELECOMS (PTY) LTD | **95.5%** | 2,577 | [CINX](https://www.peeringdb.com/search?q=CINX) (54.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (34.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (2.9%) |
| [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | **95.5%** | 22 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (77.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.2%) |
| [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecommunications South Af. | **95.4%** | 747 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (95.4%) |
| [AS37457](https://asrank.caida.org/asns/37457) | Telkom SA Ltd. | **95.3%** | 8,480 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (57.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (8.7%) |
| [AS328320](https://asrank.caida.org/asns/328320) | Kurlec Wireless (PTY) Ltd | **93.9%** | 212 | [JINX](https://www.peeringdb.com/search?q=JINX) (85.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.0%) |
| [AS3741](https://asrank.caida.org/asns/3741) | Internet Solutions | **92.3%** | 39 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (2.6%) |
| [AS37611](https://asrank.caida.org/asns/37611) | Afrihost (Pty) Ltd | **91.9%** | 1,949 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (54.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (37.1%) |
| [AS37168](https://asrank.caida.org/asns/37168) | Cell C (Pty) Ltd | **90.1%** | 212 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (74.1%), [CINX](https://www.peeringdb.com/search?q=CINX) (15.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.9%) |
| [AS327750](https://asrank.caida.org/asns/327750) | Jenny Internet cc | **90.0%** | 451 | [JINX](https://www.peeringdb.com/search?q=JINX) (89.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.2%) |
| [AS328660](https://asrank.caida.org/asns/328660) | Davo Corp CC | **89.7%** | 68 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.8%), [CINX](https://www.peeringdb.com/search?q=CINX) (2.9%) |
| [AS62651](https://asrank.caida.org/asns/62651) | Strong Technology, LLC. | **89.4%** | 47 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.4%) |
| [AS20011](https://asrank.caida.org/asns/20011) | Internet Solutions | **88.7%** | 151 | [CINX](https://www.peeringdb.com/search?q=CINX) (49.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (19.9%), [DINX](https://www.peeringdb.com/search?q=DINX) (10.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.6%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.7%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | **88.5%** | 373 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (69.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (17.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.6%) |
| [AS327782](https://asrank.caida.org/asns/327782) | Metrofibre Networx | **88.1%** | 59 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.1%) |
| [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | **87.8%** | 1,163 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (66.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (21.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS329032](https://asrank.caida.org/asns/329032) | Mdantsane Mobile | **87.5%** | 8 | [JINX](https://www.peeringdb.com/search?q=JINX) (87.5%) |
| [AS37130](https://asrank.caida.org/asns/37130) | SITA Pty LTD | **87.4%** | 214 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (82.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS327943](https://asrank.caida.org/asns/327943) | Mezobyte (Pty) LTD | **87.3%** | 110 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.3%) |
| [AS328450](https://asrank.caida.org/asns/328450) | F & G Telecommunications cc | **86.7%** | 30 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.7%) |
| [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | **86.0%** | 215 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.0%) |
| [AS327901](https://asrank.caida.org/asns/327901) | Level 7 Wireless (Pty) Ltd | **85.7%** | 21 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.7%) |
| [AS11845](https://asrank.caida.org/asns/11845) | Vox Telecom Ltd | **85.0%** | 120 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (80.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (5.0%) |
| [AS328961](https://asrank.caida.org/asns/328961) | NET99 (PTY) LTD | **83.8%** | 74 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.8%) |
| [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Company | **82.4%** | 17 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.9%) |
| [AS29975](https://asrank.caida.org/asns/29975) | Vodacom | **82.2%** | 3,230 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (60.4%), [CINX](https://www.peeringdb.com/search?q=CINX) (21.6%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.1%) |
| [AS12091](https://asrank.caida.org/asns/12091) | MTN SA | **59.1%** | 2,749 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (59.1%) |
| [AS329089](https://asrank.caida.org/asns/329089) | Boost Networks Pty Ltd | 42.1% | 38 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (42.1%) |
| [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | 26.7% | 969 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (26.7%) |
| [AS37680](https://asrank.caida.org/asns/37680) | Cool Ideas Service Provider (Pty) . | 3.1% | 64 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.1%) |
| [AS328868](https://asrank.caida.org/asns/328868) | Spearhead Sales (Pty) Ltd | 2.5% | 323 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.5%) |
| [AS328176](https://asrank.caida.org/asns/328176) | ITTX Telecoms (Pty) Ltd | 1.6% | 250 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.6%) |
| [AS29286](https://asrank.caida.org/asns/29286) | SKYLOGIC S.P.A. | 0.0% | 103 | -- |
| [AS198504](https://asrank.caida.org/asns/198504) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 2 | -- |
| [AS206283](https://asrank.caida.org/asns/206283) | STAR SATELLITE COMMUNICATIONS COMP. | 0.0% | 49 | -- |
| [AS328313](https://asrank.caida.org/asns/328313) | GVSC Communications (SA) (Pty) Ltd | 0.0% | 4 | -- |
| [AS329045](https://asrank.caida.org/asns/329045) | Ilitha Infrastructure (Pty) Ltd | 0.0% | 12 | -- |
| [AS329237](https://asrank.caida.org/asns/329237) | Snowvalley Communications | 0.0% | 45 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 11,349 | ZA | cpt01, jnb01, jnb03, mpm02, nbo01, tnr01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6,073 | ZA | cpt01, jnb01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 2,798 | ZA | cpt01, jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 870 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 738 | ZA | mpm02 |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 16 | ZA | cpt01, jnb01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 4 | GB | cpt01, nbo01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025


### February 2025


### March 2025


### April 2025


### May 2025


### June 2025


### July 2025


### August 2025


### September 2025


**Local paths crossing foreign countries:** 12 / 2,272 (0.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### October 2025


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.6% | 3 |

**Local paths crossing foreign countries:** 10 / 5,789 (0.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2025

By IP geolocation, **ES** is the most common transit country (0.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 0.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 0.7% | 3 |
| MU | 0.7% | 3 |
| EU | 0.5% | 2 |

**Local paths crossing foreign countries:** 0 / 3,956 (0.0%)


### December 2025

By IP geolocation, **MU** is the most common transit country (24.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 24.3% | 65 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.7% | 2 |

**Local paths crossing foreign countries:** 343 / 2,276 (15.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### January 2026

By IP geolocation, **MU** is the most common transit country (32.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 32.6% | 251 |

**Local paths crossing foreign countries:** 290 / 4,472 (6.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### February 2026

By IP geolocation, **MU** is the most common transit country (45.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 45.6% | 431 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.1% | 1 |

**Local paths crossing foreign countries:** 387 / 7,124 (5.4%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### March 2026

By IP geolocation, **MU** is the most common transit country (27.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 27.4% | 640 |
| FR | 0.1% | 2 |
| NL | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 0.1% | 2 |

**Local paths crossing foreign countries:** 532 / 10,696 (5.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### April 2026

By IP geolocation, **MU** is the most common transit country (1.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 1.8% | 38 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.0% | 1 |

**Local paths crossing foreign countries:** 350 / 6,926 (5.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### May 2026

By IP geolocation, **FR** is the most common transit country (0.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 0.8% | 28 |
| DE | 0.8% | 28 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 0.8% | 28 |
| HK | 0.8% | 28 |

**Local paths crossing foreign countries:** 767 / 10,574 (7.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### June 2026


**Local paths crossing foreign countries:** 84 / 357 (23.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### July 2026

By IP geolocation, **NG** is the most common transit country (0.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| NG | 0.1% | 3 |
| KE | 0.1% | 3 |
| US | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.1% | 3 |
| MW | 0.1% | 3 |

**Local paths crossing foreign countries:** 519 / 9,002 (5.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### August 2026

By IP geolocation, **FR** is the most common transit country (0.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 0.1% | 2 |
| DE | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.1% | 2 |
| US | 0.1% | 2 |
| HK | 0.1% | 2 |
| MW | 0.0% | 1 |

**Local paths crossing foreign countries:** 5 / 15,328 (0.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### September 2026

By IP geolocation, **MU** is the most common transit country (1.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 1.7% | 52 |
| MW | 0.7% | 20 |
| FR | 0.0% | 1 |
| GB | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.8% | 23 |
| MW | 0.7% | 20 |
| US | 0.1% | 2 |
| BW | 0.0% | 1 |
| EU | 0.0% | 1 |

**Local paths crossing foreign countries:** 713 / 15,039 (4.7%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### October 2026

By IP geolocation, **MW** is the most common transit country (0.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 0.9% | 20 |
| FR | 0.2% | 5 |
| NL | 0.2% | 4 |
| GB | 0.2% | 4 |
| DE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 0.9% | 21 |
| RW | 0.9% | 20 |
| MW | 0.2% | 4 |
| EU | 0.2% | 4 |
| US | 0.0% | 1 |
| HK | 0.0% | 1 |

**Local paths crossing foreign countries:** 1,346 / 11,783 (11.4%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2026

By IP geolocation, **GB** is the most common transit country (1.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 1.5% | 20 |
| NL | 1.2% | 16 |
| US | 0.7% | 10 |
| FR | 0.7% | 9 |
| DE | 0.3% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 1.2% | 16 |
| US | 1.0% | 13 |
| GB | 0.9% | 12 |
| HK | 0.4% | 5 |
| EU | 0.1% | 2 |
| IT | 0.1% | 2 |

**Local paths crossing foreign countries:** 152 / 24,878 (0.6%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from ZA is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### September 2025

299 of 299 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 100.0% | 299 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 100.0% | 299 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 299 | 1 | ZA (100%) *(first hop)* | -- |


### October 2025

484 of 484 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 99.0% | 479 |
| `ZA -> MG` | 0.6% | 3 |
| `ZA -> ES` | 0.4% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 99.0% | 479 |
| ZA → MG | 0.6% | 3 |
| ZA → ES | 0.4% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 479 | 1 | ZA (100%) *(first hop)* | -- |
| MG | 3 | 1 | ZA (100%) *(first hop)* | -- |
| ES | 2 | 1 | ZA (100%) *(first hop)* | -- |


### November 2025

443 of 443 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 82.4% | 365 |
| `ZA -> ES` | 16.9% | 75 |
| `ZA -> ES -> FR` | 0.5% | 2 |
| `ZA -> FR` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 82.4% | 365 |
| ZA → ES | 17.4% | 77 |
| ES → FR | 0.5% | 2 |
| ZA → FR | 0.2% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 365 | 1 | ZA (100%) *(first hop)* | -- |
| ES | 77 | 1 | ZA (100%) *(first hop)* | -- |
| FR | 3 | 2 | ES (67%) | -- |


### December 2025

267 of 267 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 75.7% | 202 |
| `ZA -> MU -> MZ` | 24.3% | 65 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 75.7% | 202 |
| ZA → MU | 24.3% | 65 |
| MU → MZ | 24.3% | 65 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 267 | 2 | ZA (76%) *(first hop)* | -- |
| MU | 65 | 1 | ZA (100%) *(first hop)* | -- |


### January 2026

769 of 769 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 67.0% | 515 |
| `ZA -> MU -> MZ` | 32.6% | 251 |
| `ZA -> MG` | 0.4% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 67.0% | 515 |
| ZA → MU | 32.6% | 251 |
| MU → MZ | 32.6% | 251 |
| ZA → MG | 0.4% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 766 | 2 | ZA (67%) *(first hop)* | -- |
| MU | 251 | 1 | ZA (100%) *(first hop)* | -- |
| MG | 3 | 1 | ZA (100%) *(first hop)* | -- |


### February 2026

946 of 946 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 54.4% | 515 |
| `ZA -> MU -> MZ` | 45.6% | 431 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 54.4% | 515 |
| ZA → MU | 45.6% | 431 |
| MU → MZ | 45.6% | 431 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 946 | 2 | ZA (54%) *(first hop)* | -- |
| MU | 431 | 1 | ZA (100%) *(first hop)* | -- |


### March 2026

2,334 of 2,334 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 72.5% | 1,692 |
| `ZA -> MU -> MZ` | 27.4% | 640 |
| `ZA -> NL -> FR -> MZ` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 72.5% | 1,692 |
| ZA → MU | 27.4% | 640 |
| MU → MZ | 27.4% | 640 |
| ZA → NL | 0.1% | 2 |
| NL → FR | 0.1% | 2 |
| FR → MZ | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 2,334 | 3 | ZA (72%) *(first hop)* | -- |
| MU | 640 | 1 | ZA (100%) *(first hop)* | -- |
| NL | 2 | 1 | ZA (100%) *(first hop)* | -- |
| FR | 2 | 1 | NL (100%) **gated** | NL |

Gated relationships found: **FR** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

2,088 of 2,088 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 98.2% | 2,050 |
| `ZA -> MU -> MZ` | 1.8% | 38 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 98.2% | 2,050 |
| ZA → MU | 1.8% | 38 |
| MU → MZ | 1.8% | 38 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 2,088 | 2 | ZA (98%) *(first hop)* | -- |
| MU | 38 | 1 | ZA (100%) *(first hop)* | -- |


### May 2026

3,331 of 3,331 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 99.2% | 3,303 |
| `ZA -> DE -> FR -> QA` | 0.8% | 28 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 99.2% | 3,303 |
| ZA → DE | 0.8% | 28 |
| DE → FR | 0.8% | 28 |
| FR → QA | 0.8% | 28 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 3,303 | 1 | ZA (100%) *(first hop)* | -- |
| DE | 28 | 1 | ZA (100%) *(first hop)* | -- |
| FR | 28 | 1 | DE (100%) **gated** | DE |
| QA | 28 | 1 | FR (100%) **gated** | DE, FR |

Gated relationships found: **FR** behind **DE** (100%), **QA** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

33 of 33 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 100.0% | 33 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 100.0% | 33 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 33 | 1 | ZA (100%) *(first hop)* | -- |


### July 2026

2,396 of 2,396 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 99.9% | 2,393 |
| `ZA -> NG -> KE -> MG` | 0.1% | 2 |
| `ZA -> NG -> KE -> US -> MG` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 99.9% | 2,393 |
| ZA → NG | 0.1% | 3 |
| NG → KE | 0.1% | 3 |
| KE → MG | 0.1% | 2 |
| KE → US | 0.0% | 1 |
| US → MG | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 2,393 | 1 | ZA (100%) *(first hop)* | -- |
| NG | 3 | 1 | ZA (100%) *(first hop)* | -- |
| KE | 3 | 1 | NG (100%) **gated** | NG |
| MG | 3 | 2 | KE (67%) | KE, NG |
| US | 1 | 1 | KE (100%) **gated** | KE, NG |

Gated relationships found: **KE** behind **NG** (100%), **US** behind **KE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

3,893 of 3,893 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 99.9% | 3,891 |
| `ZA -> DE -> FR -> QA` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 99.9% | 3,891 |
| ZA → DE | 0.1% | 2 |
| DE → FR | 0.1% | 2 |
| FR → QA | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 3,891 | 1 | ZA (100%) *(first hop)* | -- |
| DE | 2 | 1 | ZA (100%) *(first hop)* | -- |
| FR | 2 | 1 | DE (100%) **gated** | DE |
| QA | 2 | 1 | FR (100%) **gated** | DE, FR |

Gated relationships found: **FR** behind **DE** (100%), **QA** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

3,009 of 3,009 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 97.5% | 2,935 |
| `ZA -> MU -> MZ` | 1.7% | 52 |
| `ZA -> MW -> MZ` | 0.7% | 20 |
| `ZA -> FR -> NL` | 0.0% | 1 |
| `ZA -> GB -> NL` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 97.5% | 2,935 |
| ZA → MU | 1.7% | 52 |
| MU → MZ | 1.7% | 52 |
| ZA → MW | 0.7% | 20 |
| MW → MZ | 0.7% | 20 |
| ZA → FR | 0.0% | 1 |
| FR → NL | 0.0% | 1 |
| ZA → GB | 0.0% | 1 |
| GB → NL | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 3,007 | 3 | ZA (98%) *(first hop)* | -- |
| MU | 52 | 1 | ZA (100%) *(first hop)* | -- |
| MW | 20 | 1 | ZA (100%) *(first hop)* | -- |
| NL | 2 | 2 | FR (50%) | -- |
| FR | 1 | 1 | ZA (100%) *(first hop)* | -- |
| GB | 1 | 1 | ZA (100%) *(first hop)* | -- |


### October 2026

2,311 of 2,311 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 98.7% | 2,282 |
| `ZA -> MW -> MZ` | 0.9% | 20 |
| `ZA -> GB -> NL -> KE` | 0.2% | 4 |
| `ZA -> FR -> NL` | 0.2% | 4 |
| `ZA -> DE -> FR -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 98.7% | 2,282 |
| ZA → MW | 0.9% | 20 |
| MW → MZ | 0.9% | 20 |
| ZA → GB | 0.2% | 4 |
| GB → NL | 0.2% | 4 |
| NL → KE | 0.2% | 4 |
| ZA → FR | 0.2% | 4 |
| FR → NL | 0.2% | 4 |
| ZA → DE | 0.0% | 1 |
| DE → FR | 0.0% | 1 |
| FR → MZ | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 2,303 | 3 | ZA (99%) *(first hop)* | -- |
| MW | 20 | 1 | ZA (100%) *(first hop)* | -- |
| NL | 8 | 2 | GB (50%) | -- |
| FR | 5 | 2 | ZA (80%) *(first hop)* | -- |
| GB | 4 | 1 | ZA (100%) *(first hop)* | -- |
| KE | 4 | 1 | NL (100%) **gated** | GB, NL |
| DE | 1 | 1 | ZA (100%) *(first hop)* | -- |

Gated relationships found: **KE** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

1,364 of 1,364 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZA -> MZ` | 90.5% | 1,234 |
| `ZA -> MG` | 6.1% | 83 |
| `ZA -> GB -> NL -> KE` | 1.0% | 14 |
| `ZA -> US -> MG` | 0.7% | 9 |
| `ZA -> FR -> GB -> MG` | 0.4% | 5 |
| `ZA -> KE` | 0.3% | 4 |
| `ZA -> GB` | 0.3% | 4 |
| `ZA -> FR -> MG` | 0.2% | 3 |
| `ZA -> DE -> MG` | 0.2% | 3 |
| `ZA -> NL -> KE` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 90.5% | 1,234 |
| ZA → MG | 6.1% | 83 |
| ZA → GB | 1.4% | 19 |
| NL → KE | 1.2% | 16 |
| GB → NL | 1.0% | 14 |
| US → MG | 0.7% | 10 |
| ZA → US | 0.7% | 9 |
| ZA → FR | 0.7% | 9 |
| FR → GB | 0.4% | 5 |
| GB → MG | 0.4% | 5 |
| ZA → KE | 0.3% | 4 |
| ZA → DE | 0.3% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 1,234 | 1 | ZA (100%) *(first hop)* | -- |
| MG | 104 | 5 | ZA (80%) *(first hop)* | -- |
| GB | 24 | 2 | ZA (79%) *(first hop)* | -- |
| KE | 20 | 2 | NL (80%) **gated** | -- |
| NL | 16 | 2 | GB (88%) **gated** | -- |
| US | 10 | 2 | ZA (90%) *(first hop)* | -- |
| FR | 9 | 1 | ZA (100%) *(first hop)* | -- |
| DE | 4 | 1 | ZA (100%) *(first hop)* | -- |
| BE | 1 | 1 | DE (100%) **gated** | DE |
| NO | 1 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **KE** behind **NL** (80%), **NL** behind **GB** (88%), **BE** behind **DE** (100%), **NO** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### September 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first out-of-country: no qualifying transit ($\mathrm{HHI}$ undefined; 299 tests)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 299 tests)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 299 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 153 | 51.2% |
| 3 | [AS328748](https://asrank.caida.org/asns/328748) | Agile Solutions Provider | ZA | 3 | 1.0% |
| 4 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 2 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 153 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 82 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 42 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329237](https://asrank.caida.org/asns/329237) (Snowvalley Communications) | 6 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### October 2025

Chokepoint coverage: **99.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.992$, top operator AS36994 carries 99.6% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS13041 carries 100.0% of tests (482 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.520$, top operator AS37662 carries 60.0% of tests (479 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 479 | 99.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 248 | 51.2% |
| 3 | [AS328748](https://asrank.caida.org/asns/328748) | Agile Solutions Provider | ZA | 6 | 1.2% |
| 4 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 4 | 0.8% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 3 | 0.6% |
| 6 | [AS3741](https://asrank.caida.org/asns/3741) | Internet Solutions | ZA | 3 | 0.6% |
| 7 | [AS13041](https://asrank.caida.org/asns/13041) | CSUC | ES | 2 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 248 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 144 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 14 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327782](https://asrank.caida.org/asns/327782) (Metrofibre Networx) | 32 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (91%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 22 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329237](https://asrank.caida.org/asns/329237) (Snowvalley Communications) | 9 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### November 2025

Chokepoint coverage: **81.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.708$, top operator AS36994 carries 82.3% of tests (7 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.949$, top operator AS13041 carries 97.4% of tests (366 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.881$, top operator AS13041 carries 93.8% of tests (363 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 359 | 81.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 135 | 30.5% |
| 3 | [AS13041](https://asrank.caida.org/asns/13041) | CSUC | ES | 75 | 16.9% |
| 4 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 4 | 0.9% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 3 | 0.7% |
| 6 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 2 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 135 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS12430](https://asrank.caida.org/asns/12430) (VODAFONE ESPANA S.A.U.) | 78 | 0.95 | [AS13041](https://asrank.caida.org/asns/13041) (96%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 132 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 6 | 0.00 | direct |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 67 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 17 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### December 2025

Chokepoint coverage: **99.6%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (202 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS37662 carries 100.0% of tests (265 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 266 | 99.6% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 103 | 38.6% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 2 | 0.7% |
| 4 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 1 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 103 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 105 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 50 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 5 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### January 2026

Chokepoint coverage: **97.4%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (20 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (518 tests without one)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 769 tests)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 749 | 97.4% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 253 | 32.9% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 2 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 253 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 138 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 17 | 0.00 | direct |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 339 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327782](https://asrank.caida.org/asns/327782) (Metrofibre Networx) | 14 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (79%) |


### February 2026

Chokepoint coverage: **98.6%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (13 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (515 tests without one)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 946 tests)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 933 | 98.6% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 457 | 48.3% |
| 3 | [AS328333](https://asrank.caida.org/asns/328333) | Fixed Mobile Telecommunicatio. | ZA | 23 | 2.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 437 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 126 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 13 | 0.00 | direct |
| [AS37356](https://asrank.caida.org/asns/37356) (OTEL TELECOMS) | 12 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 318 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329089](https://asrank.caida.org/asns/329089) (Boost Networks) | 23 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329237](https://asrank.caida.org/asns/329237) (Snowvalley Communications) | 12 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### March 2026

Chokepoint coverage: **99.6%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (10 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.994$, top operator AS16637 carries 99.7% of tests (1,692 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS3356 carries 100.0% of tests (2,332 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,324 | 99.6% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 672 | 28.8% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 10 | 0.4% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 2 | 0.1% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 2 | 0.1% |
| 6 | [AS328333](https://asrank.caida.org/asns/328333) | Fixed Mobile Telecommunicatio. | ZA | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 683 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 647 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 10 | 0.00 | direct |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 965 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37611](https://asrank.caida.org/asns/37611) (Afrihost (Pty) Ltd) | 10 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 12 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### April 2026

Chokepoint coverage: **99.8%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (5 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (2,050 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS37662 carries 100.0% of tests (2,087 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,083 | 99.8% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 445 | 21.3% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 2 | 0.1% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 445 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 405 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 1,227 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### May 2026

Chokepoint coverage: **98.8%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.983$, top operator AS36994 carries 99.2% of tests (11 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS3491 carries 100.0% of tests (3,303 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS3491 carries 100.0% of tests (3,303 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3,292 | 98.8% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 172 | 5.2% |
| 3 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 28 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 655 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 478 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 11 | 0.00 | direct |
| [AS37168](https://asrank.caida.org/asns/37168) (Cell C (Pty) Ltd) | 6 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 2,132 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37611](https://asrank.caida.org/asns/37611) (Afrihost (Pty) Ltd) | 6 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS206283](https://asrank.caida.org/asns/206283) (STAR SATELLITE COMMUNICA.) | 28 | 1.00 | [AS3491](https://asrank.caida.org/asns/3491) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### June 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first out-of-country: no qualifying transit ($\mathrm{HHI}$ undefined; 33 tests)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 33 tests)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 33 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 33 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### July 2026

Chokepoint coverage: **99.7%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.997$, top operator AS36994 carries 99.9% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS37662 carries 100.0% of tests (2,393 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS37187 carries 100.0% of tests (2,393 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,389 | 99.7% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 110 | 4.6% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 3 | 0.1% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 3 | 0.1% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA Ltd. | ZA | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 201 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 359 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 1,812 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329237](https://asrank.caida.org/asns/329237) (Snowvalley Communications) | 6 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### August 2026

Chokepoint coverage: **99.3%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.999$, top operator AS36994 carries 99.9% of tests (25 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS3491 carries 100.0% of tests (3,891 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.375$, top operator AS3491 carries 50.0% of tests (3,889 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3,866 | 99.3% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 558 | 14.3% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 37 | 1.0% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 2 | 0.1% |
| 5 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 2 | 0.1% |
| 6 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 558 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 865 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 25 | 0.00 | direct |
| [AS37168](https://asrank.caida.org/asns/37168) (Cell C (Pty) Ltd) | 14 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 2,342 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37611](https://asrank.caida.org/asns/37611) (Afrihost (Pty) Ltd) | 37 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 32 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329237](https://asrank.caida.org/asns/329237) (Snowvalley Communications) | 14 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### September 2026

Chokepoint coverage: **99.1%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.999$, top operator AS36994 carries 99.9% of tests (25 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.928$, top operator AS16637 carries 96.3% of tests (2,955 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.837$, top operator AS37662 carries 91.3% of tests (2,986 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,982 | 99.1% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 611 | 20.3% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 53 | 1.8% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 21 | 0.7% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 0.0% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 611 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 746 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 23 | 0.00 | direct |
| [AS37168](https://asrank.caida.org/asns/37168) (Cell C (Pty) Ltd) | 17 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 20 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 1,454 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37611](https://asrank.caida.org/asns/37611) (Afrihost (Pty) Ltd) | 53 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 73 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328505](https://asrank.caida.org/asns/328505) (City Lodge Hotels (Propr.) | 5 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (60%) |


### October 2026

Chokepoint coverage: **99.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.997$, top operator AS36994 carries 99.8% of tests (24 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.680$, top operator AS36944 carries 80.0% of tests (2,306 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.667$, top operator AS37662 carries 80.0% of tests (2,286 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,287 | 99.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 286 | 12.4% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 25 | 1.1% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | West Indian Ocean Cable Compa. | MU | 20 | 0.9% |
| 5 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 4 | 0.2% |
| 6 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 1 | 0.0% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 286 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 718 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 24 | 0.00 | direct |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 1,188 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37611](https://asrank.caida.org/asns/37611) (Afrihost (Pty) Ltd) | 28 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327708](https://asrank.caida.org/asns/327708) (Airtel Rwanda Ltd.) | 20 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 20 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329237](https://asrank.caida.org/asns/329237) (Snowvalley Communications) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### November 2026

Chokepoint coverage: **90.3%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.925$, top operator AS36994 carries 96.2% of tests (86 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.280$, top operator AS36944 carries 43.2% of tests (1,327 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.252$, top operator AS36944 carries 36.4% of tests (1,320 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,232 | 90.3% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN SA | ZA | 140 | 10.3% |
| 3 | [AS327693](https://asrank.caida.org/asns/327693) | Echotel Pty Ltd | ZA | 29 | 2.1% |
| 4 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 16 | 1.2% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 12 | 0.9% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 9 | 0.7% |
| 7 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 5 | 0.4% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 2 | 0.1% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5713](https://asrank.caida.org/asns/5713) (Telkom SA Ltd.) | 14 | 0.43 | [AS174](https://asrank.caida.org/asns/174) (57%) |
| [AS12091](https://asrank.caida.org/asns/12091) (MTN SA) | 140 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS29975](https://asrank.caida.org/asns/29975) (Vodacom) | 279 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS36937](https://asrank.caida.org/asns/36937) (Liquid Telecommunication.) | 8 | 0.47 | [AS30844](https://asrank.caida.org/asns/30844) (62%) |
| [AS36994](https://asrank.caida.org/asns/36994) (Vodacom) | 8 | 0.00 | direct |
| [AS37168](https://asrank.caida.org/asns/37168) (Cell C (Pty) Ltd) | 5 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (60%) |
| [AS37457](https://asrank.caida.org/asns/37457) (Telkom SA Ltd.) | 800 | 0.97 | [AS36994](https://asrank.caida.org/asns/36994) (92%) |
| [AS37611](https://asrank.caida.org/asns/37611) (Afrihost (Pty) Ltd) | 31 | 0.56 | [AS36994](https://asrank.caida.org/asns/36994) (71%) |
| [AS328471](https://asrank.caida.org/asns/328471) (HERO TELECOMS) | 56 | 0.91 | [AS36994](https://asrank.caida.org/asns/36994) (73%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


### February 2025


### March 2025


### April 2025


### May 2025


### June 2025


### July 2025


### August 2025


### September 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2048), and lowest for **3 AS hops** (mean loss 0.0707). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,551 | 0.0554 | 0.0884 | [0.0089, 0.1389] |
| 3 | 76 | 0.0138 | 0.0707 | [0.0014, 0.1290] |
| 4 | 2 | 0.2048 | 0.2048 | [0.2022, 0.2075] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0858), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 78 | 48 | 0.0012 | 0.0858 |
| 50–200 km | 934 | 131 | 0.0125 | 0.0497 |
| 200–1,000 km | 1,183 | 620 | 0.0513 | 0.0838 |
| 1,000–5,000 km | 364 | 2,669 | 0.0000 | 0.0310 |
| $>5{,}000$ km | 12 | 18,852 | 0.0394 | 0.0525 |

### October 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0757), and lowest for **2 AS hops** (mean loss 0.0628). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,926 | 0.0245 | 0.0628 | [0.0007, 0.0951] |
| 3 | 104 | 0.0436 | 0.0757 | [0.0109, 0.1085] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0641), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 376 | 47 | 0.0012 | 0.0358 |
| 50–200 km | 3,281 | 54 | 0.0108 | 0.0479 |
| 200–1,000 km | 1,526 | 620 | 0.0052 | 0.0542 |
| 1,000–5,000 km | 1,079 | 1,329 | 0.0205 | 0.0641 |
| $>5{,}000$ km | 10 | 20,329 | 0.0015 | 0.0378 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0648), and lowest for **3 AS hops** (mean loss 0.0568). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,316 | 0.0293 | 0.0648 | [0.0030, 0.0979] |
| 3 | 219 | 0.0130 | 0.0568 | [0.0035, 0.0967] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1376), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 377 | 25 | 0.0005 | 0.0495 |
| 50–200 km | 2,102 | 53 | 0.0075 | 0.0393 |
| 200–1,000 km | 1,052 | 620 | 0.0009 | 0.0500 |
| 1,000–5,000 km | 857 | 1,292 | 0.0190 | 0.0650 |
| $>5{,}000$ km | 11 | 5,542 | 0.1136 | 0.1376 |

### December 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0776), and lowest for **3 AS hops** (mean loss 0.0362). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,679 | 0.0369 | 0.0776 | [0.0011, 0.1170] |
| 3 | 95 | 0.0085 | 0.0362 | [0.0028, 0.0551] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0863), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 162 | 25 | 0.0020 | 0.0426 |
| 50–200 km | 1,209 | 53 | 0.0038 | 0.0526 |
| 200–1,000 km | 472 | 650 | 0.0080 | 0.0496 |
| 1,000–5,000 km | 292 | 1,530 | 0.0213 | 0.0656 |
| $>5{,}000$ km | 408 | 7,687 | 0.0726 | 0.0863 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0661), and lowest for **3 AS hops** (mean loss 0.0638). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,101 | 0.0077 | 0.0661 | [0.0000, 0.0970] |
| 3 | 328 | 0.0098 | 0.0638 | [0.0000, 0.0954] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0678), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 609 | 25 | 0.0054 | 0.0469 |
| 50–200 km | 2,598 | 53 | 0.0006 | 0.0484 |
| 200–1,000 km | 1,268 | 622 | 0.0010 | 0.0546 |
| 1,000–5,000 km | 224 | 1,283 | 0.0085 | 0.0678 |
| $>5{,}000$ km | 542 | 7,231 | 0.0001 | 0.0406 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0837), and lowest for **2 AS hops** (mean loss 0.0640). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 5,329 | 0.0080 | 0.0640 | [0.0000, 0.1019] |
| 3 | 380 | 0.0090 | 0.0668 | [0.0000, 0.1021] |
| 4 | 15 | 0.0782 | 0.0837 | [0.0179, 0.0981] |
| 5 | 23 | 0.0230 | 0.0737 | [0.0047, 0.0495] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0974), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 317 | 25 | 0.0325 | 0.0974 |
| 50–200 km | 4,108 | 52 | 0.0005 | 0.0409 |
| 200–1,000 km | 1,845 | 621 | 0.0617 | 0.0816 |
| 1,000–5,000 km | 982 | 2,143 | 0.0000 | 0.0328 |
| $>5{,}000$ km | 818 | 6,010 | 0.0000 | 0.0365 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0644), and lowest for **1 AS hops** (mean loss 0.0056). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 28 | 0.0003 | 0.0056 | [0.0000, 0.0061] |
| 2 | 7,876 | 0.0086 | 0.0578 | [0.0000, 0.0897] |
| 3 | 517 | 0.0085 | 0.0644 | [0.0000, 0.1050] |
| 4 | 15 | 0.0216 | 0.0342 | [0.0028, 0.0498] |
| 5 | 1 | 0.0516 | 0.0516 | [0.0516, 0.0516] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0893), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 469 | 25 | 0.0059 | 0.0893 |
| 50–200 km | 6,735 | 52 | 0.0025 | 0.0479 |
| 200–1,000 km | 3,259 | 620 | 0.0002 | 0.0447 |
| 1,000–5,000 km | 1,386 | 1,326 | 0.0000 | 0.0284 |
| $>5{,}000$ km | 1,174 | 5,746 | 0.0000 | 0.0252 |

### April 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0822), and lowest for **1 AS hops** (mean loss 0.0027). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 4 | 0.0028 | 0.0027 | [0.0017, 0.0039] |
| 2 | 4,981 | 0.0063 | 0.0556 | [0.0000, 0.0857] |
| 3 | 653 | 0.0019 | 0.0522 | [0.0000, 0.0808] |
| 4 | 9 | 0.0519 | 0.0822 | [0.0340, 0.0921] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0489), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 185 | 25 | 0.0025 | 0.0489 |
| 50–200 km | 5,041 | 52 | 0.0015 | 0.0442 |
| 200–1,000 km | 2,814 | 620 | 0.0000 | 0.0384 |
| 1,000–5,000 km | 586 | 1,283 | 0.0023 | 0.0422 |
| $>5{,}000$ km | 388 | 8,283 | 0.0000 | 0.0432 |

### May 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1190), and lowest for **1 AS hops** (mean loss 0.0051). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 23 | 0.0043 | 0.0051 | [0.0011, 0.0080] |
| 2 | 7,561 | 0.0118 | 0.0645 | [0.0000, 0.1003] |
| 3 | 605 | 0.0177 | 0.0562 | [0.0000, 0.0855] |
| 4 | 17 | 0.0430 | 0.1190 | [0.0151, 0.1130] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0769), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 382 | 25 | 0.0020 | 0.0526 |
| 50–200 km | 6,688 | 52 | 0.0011 | 0.0479 |
| 200–1,000 km | 5,068 | 620 | 0.0006 | 0.0501 |
| 1,000–5,000 km | 972 | 1,363 | 0.0026 | 0.0475 |
| $>5{,}000$ km | 795 | 8,205 | 0.0531 | 0.0769 |

### June 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1202), and lowest for **3 AS hops** (mean loss 0.0994). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 193 | 0.0962 | 0.1202 | [0.0277, 0.1770] |
| 3 | 11 | 0.0978 | 0.0994 | [0.0051, 0.1456] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1163), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 7 | 13 | 0.0369 | 0.0366 |
| 50–200 km | 63 | 75 | 0.0561 | 0.0963 |
| 200–1,000 km | 61 | 625 | 0.0870 | 0.1009 |
| 1,000–5,000 km | 175 | 2,000 | 0.0000 | 0.0454 |
| $>5{,}000$ km | 84 | 10,230 | 0.1043 | 0.1163 |

### July 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0815), and lowest for **2 AS hops** (mean loss 0.0684). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7,011 | 0.0102 | 0.0684 | [0.0000, 0.1035] |
| 3 | 553 | 0.0253 | 0.0815 | [0.0000, 0.1360] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0749), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 295 | 25 | 0.0020 | 0.0493 |
| 50–200 km | 6,543 | 53 | 0.0026 | 0.0556 |
| 200–1,000 km | 3,235 | 611 | 0.0001 | 0.0595 |
| 1,000–5,000 km | 803 | 1,292 | 0.0109 | 0.0606 |
| $>5{,}000$ km | 521 | 8,436 | 0.0347 | 0.0749 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1042), and lowest for **3 AS hops** (mean loss 0.0511). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 11,438 | 0.0232 | 0.0739 | [0.0000, 0.1112] |
| 3 | 2,720 | 0.0006 | 0.0511 | [0.0000, 0.0756] |
| 4 | 1 | 0.0663 | 0.0663 | [0.0663, 0.0663] |
| 5 | 1 | 0.1042 | 0.1042 | [0.1042, 0.1042] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1564), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,342 | 21 | 0.0023 | 0.0459 |
| 50–200 km | 3,941 | 72 | 0.0115 | 0.0445 |
| 200–1,000 km | 9,211 | 714 | 0.0007 | 0.0588 |
| 1,000–5,000 km | 4,473 | 1,323 | 0.0050 | 0.0719 |
| $>5{,}000$ km | 94 | 5,247 | 0.1339 | 0.1564 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2337), and lowest for **3 AS hops** (mean loss 0.0463). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 9,857 | 0.0146 | 0.0631 | [0.0000, 0.0998] |
| 3 | 1,531 | 0.0008 | 0.0463 | [0.0000, 0.0625] |
| 4 | 26 | 0.2342 | 0.2337 | [0.1537, 0.3457] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0620), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 713 | 21 | 0.0022 | 0.0507 |
| 50–200 km | 3,433 | 51 | 0.0074 | 0.0463 |
| 200–1,000 km | 8,426 | 714 | 0.0001 | 0.0465 |
| 1,000–5,000 km | 4,524 | 1,323 | 0.0141 | 0.0620 |
| $>5{,}000$ km | 794 | 7,685 | 0.0000 | 0.0508 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2351), and lowest for **1 AS hops** (mean loss 0.0015). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 7 | 0.0000 | 0.0015 | [0.0000, 0.0000] |
| 2 | 7,319 | 0.0240 | 0.0780 | [0.0001, 0.1160] |
| 3 | 959 | 0.0355 | 0.0933 | [0.0000, 0.1475] |
| 4 | 21 | 0.2071 | 0.2351 | [0.1596, 0.3141] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.1012), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 720 | 21 | 0.0711 | 0.1012 |
| 50–200 km | 723 | 170 | 0.0164 | 0.0486 |
| 200–1,000 km | 3,484 | 621 | 0.0000 | 0.0514 |
| 1,000–5,000 km | 7,536 | 3,151 | 0.0134 | 0.0699 |
| $>5{,}000$ km | 1,542 | 10,110 | 0.0000 | 0.0467 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1159), and lowest for **3 AS hops** (mean loss 0.0644). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 15,814 | 0.0203 | 0.0735 | [0.0000, 0.1108] |
| 3 | 2,178 | 0.0225 | 0.0644 | [0.0000, 0.0946] |
| 4 | 3 | 0.1198 | 0.1159 | [0.0741, 0.1596] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0760), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 3,369 | 22 | 0.0000 | 0.0306 |
| 50–200 km | 1,246 | 128 | 0.0169 | 0.0571 |
| 200–1,000 km | 7,744 | 522 | 0.0007 | 0.0515 |
| 1,000–5,000 km | 12,722 | 3,245 | 0.0106 | 0.0678 |
| $>5{,}000$ km | 612 | 5,111 | 0.0288 | 0.0760 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### February 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### March 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### April 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### May 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### June 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### July 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### August 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### September 2025

Only 7.0% of schools (9 of 128) are underserved (RTT $\geq 33.3$ ms and loss $\geq 0.0486$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **128**
- Underserved (top quartile RTT + loss): **9** (7.0%)
- Thresholds: RTT $\geq 33.3$ ms, loss $\geq 0.0486$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS328471](https://asrank.caida.org/asns/328471) | 43 | 17.4 | 3.9 | 0.0481 | 6 |
| [AS29975](https://asrank.caida.org/asns/29975) | 32 | 1.0 | 26.3 | 0.0000 | 0 |
| [AS37457](https://asrank.caida.org/asns/37457) | 20 | 28.1 | 6.8 | 0.0015 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 18 | 34.7 | 48.9 | 0.0000 | 0 |
| [AS37611](https://asrank.caida.org/asns/37611) | 5 | 30.9 | 0.8 | 0.1849 | 1 |
| [AS5713](https://asrank.caida.org/asns/5713) | 2 | 221.2 | 1.2 | 0.1775 | 2 |
| [AS327909](https://asrank.caida.org/asns/327909) | 2 | 26.7 | 13.2 | 0.0004 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 16.4 | 23.5 | 0.0000 | 0 |
| [AS20011](https://asrank.caida.org/asns/20011) | 1 | 43.1 | 2.8 | 0.0405 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 1 | 195.4 | 0.7 | 0.0394 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 62.7 | 56.0 | 0.0026 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 22.6 | 41.7 | 0.0876 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 29.1 | 2.1 | 0.1644 | 0 |

### October 2025

Only 7.8% of schools (31 of 400) are underserved (RTT $\geq 30.0$ ms and loss $\geq 0.0459$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **400**
- Underserved (top quartile RTT + loss): **31** (7.8%)
- Thresholds: RTT $\geq 30.0$ ms, loss $\geq 0.0459$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 137 | 27.0 | 8.8 | 0.0008 | 3 |
| [AS328471](https://asrank.caida.org/asns/328471) | 121 | 18.8 | 6.4 | 0.0410 | 16 |
| [AS29975](https://asrank.caida.org/asns/29975) | 52 | 1.1 | 23.3 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 37 | 11.6 | 64.4 | 0.0000 | 1 |
| [AS327782](https://asrank.caida.org/asns/327782) | 17 | 6.5 | 39.1 | 0.0276 | 0 |
| [AS37611](https://asrank.caida.org/asns/37611) | 11 | 32.8 | 1.2 | 0.1865 | 6 |
| [AS5713](https://asrank.caida.org/asns/5713) | 4 | 31.3 | 2.7 | 0.0759 | 1 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3 | 34.5 | 10.3 | 0.0635 | 2 |
| [AS37130](https://asrank.caida.org/asns/37130) | 3 | 16.4 | 23.3 | 0.0000 | 0 |
| [AS37168](https://asrank.caida.org/asns/37168) | 2 | 30.8 | 4.2 | 0.0005 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 2 | 24.1 | 29.9 | 0.0485 | 0 |
| [AS37053](https://asrank.caida.org/asns/37053) | 2 | 24.5 | 26.3 | 0.0121 | 0 |
| [AS327909](https://asrank.caida.org/asns/327909) | 2 | 21.9 | 10.9 | 0.0003 | 0 |
| [AS11845](https://asrank.caida.org/asns/11845) | 1 | 13.6 | 63.2 | 0.0526 | 0 |
| [AS20011](https://asrank.caida.org/asns/20011) | 1 | 33.3 | 8.5 | 0.0617 | 1 |
| [AS37105](https://asrank.caida.org/asns/37105) | 1 | 14.7 | 4.7 | 0.0003 | 0 |
| [AS327808](https://asrank.caida.org/asns/327808) | 1 | 6.2 | 56.0 | 0.0177 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 1 | 196.3 | 2.2 | 0.0015 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 65.8 | 30.0 | 0.0377 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 34.0 | 1.8 | 0.1368 | 1 |

### November 2025

10.0% of schools (29 of 289) are underserved (RTT $\geq 29.9$ ms and loss $\geq 0.0424$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **289**
- Underserved (top quartile RTT + loss): **29** (10.0%)
- Thresholds: RTT $\geq 29.9$ ms, loss $\geq 0.0424$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS328471](https://asrank.caida.org/asns/328471) | 100 | 20.8 | 8.2 | 0.0333 | 10 |
| [AS37457](https://asrank.caida.org/asns/37457) | 78 | 28.1 | 8.8 | 0.0023 | 7 |
| [AS29975](https://asrank.caida.org/asns/29975) | 51 | 1.4 | 20.6 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 26 | 11.6 | 38.6 | 0.0000 | 0 |
| [AS37611](https://asrank.caida.org/asns/37611) | 12 | 37.8 | 1.7 | 0.1600 | 9 |
| [AS37168](https://asrank.caida.org/asns/37168) | 4 | 17.6 | 22.3 | 0.0101 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 3 | 19.4 | 36.7 | 0.0582 | 0 |
| [AS11845](https://asrank.caida.org/asns/11845) | 3 | 13.8 | 52.3 | 0.0412 | 0 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3 | 36.4 | 10.8 | 0.1218 | 2 |
| [AS5713](https://asrank.caida.org/asns/5713) | 2 | 35.3 | 2.7 | 0.1054 | 1 |
| [AS37053](https://asrank.caida.org/asns/37053) | 1 | 21.3 | 5.9 | 0.0401 | 0 |
| [AS36937](https://asrank.caida.org/asns/36937) | 1 | 29.0 | 4.7 | 0.1241 | 0 |
| [AS12430](https://asrank.caida.org/asns/12430) | 1 | 14.7 | 66.8 | 0.0000 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 0.4 | 29.5 | 0.0000 | 0 |
| [AS37254](https://asrank.caida.org/asns/37254) | 1 | 29.0 | 2.5 | 0.1256 | 0 |
| [AS327909](https://asrank.caida.org/asns/327909) | 1 | 21.0 | 7.1 | 0.0007 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 65.9 | 49.0 | 0.0126 | 0 |

### December 2025

Only 7.9% of schools (10 of 126) are underserved (RTT $\geq 30.0$ ms and loss $\geq 0.0431$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **126**
- Underserved (top quartile RTT + loss): **10** (7.9%)
- Thresholds: RTT $\geq 30.0$ ms, loss $\geq 0.0431$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS328471](https://asrank.caida.org/asns/328471) | 44 | 25.1 | 6.8 | 0.0399 | 7 |
| [AS37457](https://asrank.caida.org/asns/37457) | 32 | 27.8 | 6.1 | 0.0017 | 0 |
| [AS29975](https://asrank.caida.org/asns/29975) | 29 | 1.7 | 18.6 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 7 | 43.5 | 31.5 | 0.0000 | 0 |
| [AS5713](https://asrank.caida.org/asns/5713) | 4 | 31.0 | 6.2 | 0.0928 | 2 |
| [AS37105](https://asrank.caida.org/asns/37105) | 4 | 27.4 | 21.1 | 0.0419 | 1 |
| [AS37611](https://asrank.caida.org/asns/37611) | 2 | 29.4 | 5.6 | 0.0439 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 0.4 | 35.1 | 0.0000 | 0 |
| [AS327909](https://asrank.caida.org/asns/327909) | 1 | 27.4 | 14.7 | 0.0000 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 62.3 | 61.2 | 0.0077 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 18.5 | 29.8 | 0.0123 | 0 |

### January 2026

Only 7.6% of schools (15 of 198) are underserved (RTT $\geq 30.9$ ms and loss $\geq 0.0129$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **198**
- Underserved (top quartile RTT + loss): **15** (7.6%)
- Thresholds: RTT $\geq 30.9$ ms, loss $\geq 0.0129$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 76 | 28.2 | 6.2 | 0.0009 | 2 |
| [AS29975](https://asrank.caida.org/asns/29975) | 39 | 1.3 | 23.4 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 30 | 42.6 | 42.9 | 0.0000 | 3 |
| [AS328471](https://asrank.caida.org/asns/328471) | 26 | 13.7 | 23.9 | 0.0761 | 1 |
| [AS327782](https://asrank.caida.org/asns/327782) | 7 | 7.1 | 42.0 | 0.0123 | 0 |
| [AS37105](https://asrank.caida.org/asns/37105) | 6 | 39.5 | 40.6 | 0.0253 | 4 |
| [AS37611](https://asrank.caida.org/asns/37611) | 4 | 35.8 | 6.8 | 0.0894 | 2 |
| [AS5713](https://asrank.caida.org/asns/5713) | 2 | 35.4 | 3.4 | 0.0820 | 2 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 0.4 | 36.4 | 0.0000 | 0 |
| [AS36994](https://asrank.caida.org/asns/36994) | 1 | 45.4 | 13.7 | 0.0004 | 0 |
| [AS16637](https://asrank.caida.org/asns/16637) | 1 | 22.4 | 94.5 | 0.0070 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 1 | 190.2 | 5.4 | 0.0000 | 0 |
| [AS327909](https://asrank.caida.org/asns/327909) | 1 | 28.9 | 10.7 | 0.0003 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 77.3 | 8.3 | 0.0147 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 22.5 | 33.4 | 0.0641 | 0 |
| [AS329126](https://asrank.caida.org/asns/329126) | 1 | 12.8 | 11.8 | 0.0010 | 0 |

### February 2026

Only 5.8% of schools (17 of 292) are underserved (RTT $\geq 30.4$ ms and loss $\geq 0.0066$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **292**
- Underserved (top quartile RTT + loss): **17** (5.8%)
- Thresholds: RTT $\geq 30.4$ ms, loss $\geq 0.0066$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 137 | 27.6 | 7.3 | 0.0008 | 3 |
| [AS29975](https://asrank.caida.org/asns/29975) | 53 | 1.5 | 16.0 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 35 | 35.9 | 46.0 | 0.0000 | 1 |
| [AS328471](https://asrank.caida.org/asns/328471) | 28 | 13.9 | 38.0 | 0.0917 | 0 |
| [AS5713](https://asrank.caida.org/asns/5713) | 6 | 36.6 | 3.9 | 0.0861 | 4 |
| [AS37130](https://asrank.caida.org/asns/37130) | 6 | 16.4 | 25.6 | 0.0000 | 0 |
| [AS37356](https://asrank.caida.org/asns/37356) | 6 | 28.1 | 2.2 | 0.1381 | 1 |
| [AS37611](https://asrank.caida.org/asns/37611) | 5 | 26.0 | 13.2 | 0.0225 | 1 |
| [AS37105](https://asrank.caida.org/asns/37105) | 3 | 37.4 | 19.4 | 0.0717 | 2 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3 | 43.5 | 3.9 | 0.1279 | 3 |
| [AS206283](https://asrank.caida.org/asns/206283) | 3 | 189.5 | 3.9 | 0.0000 | 0 |
| [AS20011](https://asrank.caida.org/asns/20011) | 1 | 12.5 | 16.8 | 0.0898 | 0 |
| [AS37662](https://asrank.caida.org/asns/37662) | 1 | 5.0 | 67.1 | 0.0003 | 0 |
| [AS328487](https://asrank.caida.org/asns/328487) | 1 | 38.8 | 5.5 | 0.0643 | 1 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 60.6 | 1.1 | 0.0322 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 22.7 | 29.4 | 0.0764 | 0 |
| [AS329126](https://asrank.caida.org/asns/329126) | 1 | 12.0 | 8.0 | 0.0251 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 28.9 | 3.1 | 0.1487 | 0 |

### March 2026

Only 6.2% of schools (40 of 645) are underserved (RTT $\geq 31.7$ ms and loss $\geq 0.0201$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **645**
- Underserved (top quartile RTT + loss): **40** (6.2%)
- Thresholds: RTT $\geq 31.7$ ms, loss $\geq 0.0201$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 250 | 27.8 | 7.5 | 0.0012 | 3 |
| [AS29975](https://asrank.caida.org/asns/29975) | 133 | 12.6 | 19.4 | 0.0000 | 0 |
| [AS328471](https://asrank.caida.org/asns/328471) | 117 | 15.2 | 11.7 | 0.0423 | 18 |
| [AS12091](https://asrank.caida.org/asns/12091) | 73 | 36.0 | 50.2 | 0.0000 | 0 |
| [AS37611](https://asrank.caida.org/asns/37611) | 22 | 31.9 | 10.7 | 0.0831 | 6 |
| [AS37356](https://asrank.caida.org/asns/37356) | 15 | 31.7 | 2.6 | 0.0376 | 3 |
| [AS5713](https://asrank.caida.org/asns/5713) | 7 | 34.8 | 3.8 | 0.0566 | 5 |
| [AS36994](https://asrank.caida.org/asns/36994) | 5 | 41.8 | 7.6 | 0.0151 | 1 |
| [AS329126](https://asrank.caida.org/asns/329126) | 4 | 12.3 | 11.9 | 0.0367 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 3 | 16.4 | 31.2 | 0.0000 | 0 |
| [AS37168](https://asrank.caida.org/asns/37168) | 3 | 45.5 | 6.9 | 0.0001 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 2 | 196.3 | 2.0 | 0.0000 | 0 |
| [AS2018](https://asrank.caida.org/asns/2018) | 2 | 19.8 | 13.0 | 0.0023 | 0 |
| [AS20011](https://asrank.caida.org/asns/20011) | 1 | 12.1 | 19.8 | 0.0855 | 0 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.8 | 52.1 | 0.0007 | 0 |
| [AS37053](https://asrank.caida.org/asns/37053) | 1 | 33.2 | 5.5 | 0.0460 | 1 |
| [AS37105](https://asrank.caida.org/asns/37105) | 1 | 33.5 | 23.7 | 0.0668 | 1 |
| [AS37049](https://asrank.caida.org/asns/37049) | 1 | 14.3 | 5.8 | 0.0793 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 110.1 | 9.0 | 0.0790 | 1 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 30.5 | 6.2 | 0.0216 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 24.1 | 41.9 | 0.0831 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 35.8 | 2.6 | 0.1243 | 1 |

### April 2026

Only 6.6% of schools (26 of 393) are underserved (RTT $\geq 31.3$ ms and loss $\geq 0.0069$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **393**
- Underserved (top quartile RTT + loss): **26** (6.6%)
- Thresholds: RTT $\geq 31.3$ ms, loss $\geq 0.0069$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 171 | 29.7 | 7.2 | 0.0015 | 3 |
| [AS29975](https://asrank.caida.org/asns/29975) | 96 | 6.0 | 13.9 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 42 | 18.3 | 33.8 | 0.0000 | 2 |
| [AS328471](https://asrank.caida.org/asns/328471) | 27 | 16.0 | 37.9 | 0.0779 | 1 |
| [AS37611](https://asrank.caida.org/asns/37611) | 16 | 29.9 | 13.3 | 0.0073 | 3 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7 | 37.3 | 7.0 | 0.0303 | 5 |
| [AS37168](https://asrank.caida.org/asns/37168) | 5 | 49.3 | 5.2 | 0.0012 | 1 |
| [AS5713](https://asrank.caida.org/asns/5713) | 4 | 38.3 | 4.9 | 0.0993 | 3 |
| [AS206283](https://asrank.caida.org/asns/206283) | 3 | 190.1 | 6.5 | 0.0006 | 0 |
| [AS37105](https://asrank.caida.org/asns/37105) | 3 | 15.7 | 27.8 | 0.0000 | 1 |
| [AS20011](https://asrank.caida.org/asns/20011) | 3 | 33.9 | 34.2 | 0.0099 | 2 |
| [AS37662](https://asrank.caida.org/asns/37662) | 2 | 7.6 | 50.2 | 0.0016 | 0 |
| [AS329126](https://asrank.caida.org/asns/329126) | 2 | 15.5 | 11.0 | 0.0047 | 0 |
| [AS37049](https://asrank.caida.org/asns/37049) | 2 | 12.6 | 19.7 | 0.0830 | 0 |
| [AS2018](https://asrank.caida.org/asns/2018) | 1 | 24.3 | 23.4 | 0.0024 | 0 |
| [AS36874](https://asrank.caida.org/asns/36874) | 1 | 38.3 | 9.8 | 0.0632 | 1 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.8 | 53.0 | 0.0000 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 17.1 | 36.2 | 0.0000 | 0 |
| [AS328464](https://asrank.caida.org/asns/328464) | 1 | 71.7 | 3.0 | 0.1006 | 1 |
| [AS327782](https://asrank.caida.org/asns/327782) | 1 | 12.0 | 389.8 | 0.0015 | 0 |
| [AS329032](https://asrank.caida.org/asns/329032) | 1 | 46.0 | 3.1 | 0.1170 | 1 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 114.3 | 10.4 | 0.0672 | 1 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 61.1 | 0.1 | 0.0519 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 23.0 | 39.0 | 0.0877 | 0 |

### May 2026

Only 7.9% of schools (43 of 544) are underserved (RTT $\geq 31.6$ ms and loss $\geq 0.0128$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **544**
- Underserved (top quartile RTT + loss): **43** (7.9%)
- Thresholds: RTT $\geq 31.6$ ms, loss $\geq 0.0128$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 224 | 29.9 | 7.2 | 0.0016 | 9 |
| [AS29975](https://asrank.caida.org/asns/29975) | 137 | 1.7 | 15.4 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 52 | 30.5 | 38.1 | 0.0000 | 6 |
| [AS328471](https://asrank.caida.org/asns/328471) | 50 | 14.0 | 37.5 | 0.0565 | 3 |
| [AS37611](https://asrank.caida.org/asns/37611) | 26 | 26.6 | 19.0 | 0.0363 | 1 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12 | 50.8 | 6.3 | 0.0676 | 8 |
| [AS37105](https://asrank.caida.org/asns/37105) | 6 | 45.5 | 28.3 | 0.1404 | 5 |
| [AS5713](https://asrank.caida.org/asns/5713) | 5 | 30.3 | 3.9 | 0.0983 | 2 |
| [AS329126](https://asrank.caida.org/asns/329126) | 4 | 12.9 | 18.0 | 0.0028 | 0 |
| [AS329032](https://asrank.caida.org/asns/329032) | 3 | 47.2 | 1.4 | 0.2054 | 3 |
| [AS206283](https://asrank.caida.org/asns/206283) | 3 | 114.8 | 12.2 | 0.0000 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 2 | 20.0 | 40.9 | 0.0670 | 0 |
| [AS329089](https://asrank.caida.org/asns/329089) | 2 | 49.7 | 5.6 | 0.0695 | 2 |
| [AS37130](https://asrank.caida.org/asns/37130) | 2 | 16.4 | 21.3 | 0.0000 | 0 |
| [AS37168](https://asrank.caida.org/asns/37168) | 2 | 40.2 | 5.9 | 0.0297 | 1 |
| [AS20011](https://asrank.caida.org/asns/20011) | 2 | 22.9 | 22.8 | 0.0527 | 0 |
| [AS37049](https://asrank.caida.org/asns/37049) | 2 | 12.6 | 16.5 | 0.0950 | 0 |
| [AS16637](https://asrank.caida.org/asns/16637) | 1 | 32.8 | 1.6 | 0.0103 | 0 |
| [AS2018](https://asrank.caida.org/asns/2018) | 1 | 22.0 | 26.8 | 0.0034 | 0 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.9 | 50.2 | 0.0002 | 0 |
| [AS36937](https://asrank.caida.org/asns/36937) | 1 | 149.3 | 0.3 | 0.3777 | 1 |
| [AS37662](https://asrank.caida.org/asns/37662) | 1 | 17.0 | 96.3 | 0.0028 | 0 |
| [AS327782](https://asrank.caida.org/asns/327782) | 1 | 11.7 | 436.2 | 0.0007 | 0 |
| [AS328464](https://asrank.caida.org/asns/328464) | 1 | 64.0 | 6.3 | 0.0764 | 1 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 135.2 | 2.1 | 0.0391 | 1 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 28.2 | 2.8 | 0.1398 | 0 |
| [AS329300](https://asrank.caida.org/asns/329300) | 1 | 61.5 | 38.0 | 0.0000 | 0 |

### June 2026

Only 0.0% of schools (0 of 14) are underserved (RTT $\geq 58.3$ ms and loss $\geq 0.1416$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 58.3$ ms, loss $\geq 0.1416$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS329032](https://asrank.caida.org/asns/329032) | 3 | 51.8 | 0.9 | 0.1914 | 0 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3 | 43.6 | 10.3 | 0.0784 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 1 | 42.2 | 0.4 | 0.0158 | 0 |
| [AS5713](https://asrank.caida.org/asns/5713) | 1 | 45.0 | 2.5 | 0.1107 | 0 |
| [AS37049](https://asrank.caida.org/asns/37049) | 1 | 16.7 | 18.4 | 0.0933 | 0 |
| [AS16637](https://asrank.caida.org/asns/16637) | 1 | 52.7 | 0.2 | 0.0509 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 16.4 | 49.3 | 0.0000 | 0 |
| [AS37457](https://asrank.caida.org/asns/37457) | 1 | 83.2 | 0.3 | 0.0643 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 1 | 194.4 | 7.0 | 0.0000 | 0 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 78.6 | 4.1 | 0.0166 | 0 |

### July 2026

Only 8.2% of schools (31 of 377) are underserved (RTT $\geq 31.2$ ms and loss $\geq 0.0109$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **377**
- Underserved (top quartile RTT + loss): **31** (8.2%)
- Thresholds: RTT $\geq 31.2$ ms, loss $\geq 0.0109$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 169 | 30.1 | 6.2 | 0.0008 | 10 |
| [AS29975](https://asrank.caida.org/asns/29975) | 95 | 1.3 | 17.9 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 24 | 17.7 | 32.0 | 0.0000 | 0 |
| [AS328471](https://asrank.caida.org/asns/328471) | 17 | 14.9 | 8.1 | 0.0812 | 4 |
| [AS37611](https://asrank.caida.org/asns/37611) | 14 | 21.2 | 11.4 | 0.0116 | 0 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8 | 43.8 | 10.3 | 0.0932 | 6 |
| [AS20011](https://asrank.caida.org/asns/20011) | 6 | 33.4 | 23.0 | 0.0441 | 5 |
| [AS5713](https://asrank.caida.org/asns/5713) | 6 | 6.9 | 18.7 | 0.0033 | 1 |
| [AS37105](https://asrank.caida.org/asns/37105) | 6 | 22.3 | 24.6 | 0.1370 | 0 |
| [AS37053](https://asrank.caida.org/asns/37053) | 6 | 8.0 | 33.6 | 0.0295 | 0 |
| [AS37168](https://asrank.caida.org/asns/37168) | 5 | 32.3 | 9.6 | 0.0000 | 1 |
| [AS329126](https://asrank.caida.org/asns/329126) | 4 | 31.0 | 11.7 | 0.0020 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 4 | 16.4 | 41.4 | 0.0000 | 0 |
| [AS327782](https://asrank.caida.org/asns/327782) | 2 | 21.0 | 315.6 | 0.0682 | 0 |
| [AS37049](https://asrank.caida.org/asns/37049) | 2 | 12.9 | 15.5 | 0.1075 | 0 |
| [AS3741](https://asrank.caida.org/asns/3741) | 1 | 30.1 | 3.4 | 0.1889 | 0 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.8 | 52.1 | 0.0000 | 0 |
| [AS16637](https://asrank.caida.org/asns/16637) | 1 | 70.9 | 0.3 | 0.0248 | 1 |
| [AS327693](https://asrank.caida.org/asns/327693) | 1 | 24.2 | 9.8 | 0.0613 | 0 |
| [AS328464](https://asrank.caida.org/asns/328464) | 1 | 56.1 | 4.9 | 0.1210 | 1 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 32.6 | 21.4 | 0.0000 | 0 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 53.6 | 13.6 | 0.1999 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 18.1 | 48.3 | 0.0681 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 33.0 | 2.3 | 0.1577 | 1 |

### August 2026

Only 8.5% of schools (70 of 824) are underserved (RTT $\geq 32.6$ ms and loss $\geq 0.0375$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **824**
- Underserved (top quartile RTT + loss): **70** (8.5%)
- Thresholds: RTT $\geq 32.6$ ms, loss $\geq 0.0375$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 282 | 30.6 | 6.7 | 0.0011 | 16 |
| [AS328471](https://asrank.caida.org/asns/328471) | 162 | 24.7 | 6.4 | 0.0379 | 19 |
| [AS29975](https://asrank.caida.org/asns/29975) | 144 | 12.7 | 18.2 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 99 | 10.4 | 43.3 | 0.0000 | 3 |
| [AS37611](https://asrank.caida.org/asns/37611) | 37 | 32.3 | 11.3 | 0.0321 | 7 |
| [AS37168](https://asrank.caida.org/asns/37168) | 25 | 47.3 | 12.2 | 0.0004 | 0 |
| [AS36994](https://asrank.caida.org/asns/36994) | 18 | 49.5 | 7.6 | 0.1146 | 12 |
| [AS5713](https://asrank.caida.org/asns/5713) | 14 | 22.8 | 15.3 | 0.0428 | 4 |
| [AS37053](https://asrank.caida.org/asns/37053) | 11 | 3.5 | 48.6 | 0.0439 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 5 | 16.4 | 27.8 | 0.0000 | 0 |
| [AS20011](https://asrank.caida.org/asns/20011) | 5 | 32.9 | 24.5 | 0.0163 | 1 |
| [AS329032](https://asrank.caida.org/asns/329032) | 4 | 61.2 | 1.2 | 0.1575 | 4 |
| [AS37105](https://asrank.caida.org/asns/37105) | 4 | 30.3 | 29.8 | 0.0706 | 1 |
| [AS329126](https://asrank.caida.org/asns/329126) | 3 | 29.6 | 13.5 | 0.0002 | 0 |
| [AS37049](https://asrank.caida.org/asns/37049) | 2 | 15.3 | 11.5 | 0.0540 | 0 |
| [AS328464](https://asrank.caida.org/asns/328464) | 2 | 79.5 | 3.1 | 0.0977 | 2 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.8 | 52.1 | 0.0000 | 0 |
| [AS3741](https://asrank.caida.org/asns/3741) | 1 | 29.8 | 2.7 | 0.1777 | 0 |
| [AS16637](https://asrank.caida.org/asns/16637) | 1 | 52.0 | 0.7 | 0.0249 | 0 |
| [AS327693](https://asrank.caida.org/asns/327693) | 1 | 15.7 | 17.7 | 0.0711 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 30.8 | 4.2 | 0.0000 | 0 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 17.8 | 50.5 | 0.0814 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 37.6 | 3.0 | 0.1305 | 1 |

### September 2026

Only 9.7% of schools (81 of 835) are underserved (RTT $\geq 32.4$ ms and loss $\geq 0.0310$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **835**
- Underserved (top quartile RTT + loss): **81** (9.7%)
- Thresholds: RTT $\geq 32.4$ ms, loss $\geq 0.0310$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 249 | 30.0 | 7.5 | 0.0004 | 8 |
| [AS328471](https://asrank.caida.org/asns/328471) | 164 | 23.4 | 6.8 | 0.0366 | 25 |
| [AS29975](https://asrank.caida.org/asns/29975) | 143 | 1.9 | 18.3 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 116 | 16.9 | 40.9 | 0.0000 | 3 |
| [AS37611](https://asrank.caida.org/asns/37611) | 54 | 32.8 | 9.8 | 0.0265 | 16 |
| [AS37168](https://asrank.caida.org/asns/37168) | 23 | 44.9 | 11.1 | 0.0003 | 1 |
| [AS37053](https://asrank.caida.org/asns/37053) | 16 | 4.0 | 37.7 | 0.0404 | 0 |
| [AS5713](https://asrank.caida.org/asns/5713) | 16 | 14.1 | 16.3 | 0.0105 | 2 |
| [AS36994](https://asrank.caida.org/asns/36994) | 15 | 60.8 | 7.5 | 0.1184 | 14 |
| [AS20011](https://asrank.caida.org/asns/20011) | 8 | 33.4 | 19.9 | 0.0442 | 4 |
| [AS37105](https://asrank.caida.org/asns/37105) | 8 | 29.7 | 27.3 | 0.1000 | 2 |
| [AS329126](https://asrank.caida.org/asns/329126) | 4 | 30.4 | 73.5 | 0.0000 | 0 |
| [AS37678](https://asrank.caida.org/asns/37678) | 2 | 34.0 | 2.2 | 0.2632 | 1 |
| [AS328505](https://asrank.caida.org/asns/328505) | 2 | 13.9 | 13.8 | 0.2068 | 0 |
| [AS37662](https://asrank.caida.org/asns/37662) | 2 | 9.9 | 59.7 | 0.0129 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 1 | 16.4 | 50.0 | 0.0000 | 0 |
| [AS11845](https://asrank.caida.org/asns/11845) | 1 | 11.9 | 34.8 | 0.0493 | 0 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.8 | 50.7 | 0.0000 | 0 |
| [AS36937](https://asrank.caida.org/asns/36937) | 1 | 41.6 | 5.2 | 0.0881 | 1 |
| [AS16637](https://asrank.caida.org/asns/16637) | 1 | 39.4 | 4.2 | 0.0591 | 1 |
| [AS327693](https://asrank.caida.org/asns/327693) | 1 | 15.7 | 17.7 | 0.0574 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 1 | 229.9 | 3.3 | 0.0000 | 0 |
| [AS37440](https://asrank.caida.org/asns/37440) | 1 | 106.3 | 1.2 | 0.2899 | 1 |
| [AS329032](https://asrank.caida.org/asns/329032) | 1 | 38.8 | 0.4 | 0.2769 | 1 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 30.8 | 2.4 | 0.0000 | 0 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 60.9 | 11.1 | 0.0970 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 18.0 | 48.1 | 0.0824 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 32.4 | 2.8 | 0.1538 | 0 |

### October 2026

Only 9.4% of schools (58 of 619) are underserved (RTT $\geq 32.8$ ms and loss $\geq 0.0434$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **619**
- Underserved (top quartile RTT + loss): **58** (9.4%)
- Thresholds: RTT $\geq 32.8$ ms, loss $\geq 0.0434$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 171 | 29.8 | 5.1 | 0.0019 | 3 |
| [AS328471](https://asrank.caida.org/asns/328471) | 131 | 26.5 | 5.7 | 0.0255 | 14 |
| [AS29975](https://asrank.caida.org/asns/29975) | 112 | 12.7 | 18.4 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 79 | 10.4 | 54.2 | 0.0000 | 2 |
| [AS37611](https://asrank.caida.org/asns/37611) | 46 | 35.4 | 9.1 | 0.0280 | 9 |
| [AS36994](https://asrank.caida.org/asns/36994) | 16 | 54.7 | 6.4 | 0.0818 | 12 |
| [AS37168](https://asrank.caida.org/asns/37168) | 13 | 37.8 | 22.9 | 0.0004 | 0 |
| [AS5713](https://asrank.caida.org/asns/5713) | 13 | 31.0 | 7.1 | 0.0850 | 5 |
| [AS20011](https://asrank.caida.org/asns/20011) | 8 | 31.0 | 19.1 | 0.0351 | 2 |
| [AS37105](https://asrank.caida.org/asns/37105) | 6 | 35.2 | 29.6 | 0.1545 | 5 |
| [AS16637](https://asrank.caida.org/asns/16637) | 3 | 6.8 | 21.5 | 0.0049 | 0 |
| [AS36937](https://asrank.caida.org/asns/36937) | 2 | 64.0 | 2.7 | 0.0697 | 1 |
| [AS329032](https://asrank.caida.org/asns/329032) | 2 | 41.6 | 7.4 | 0.0805 | 2 |
| [AS329126](https://asrank.caida.org/asns/329126) | 2 | 34.2 | 71.6 | 0.0023 | 0 |
| [AS37130](https://asrank.caida.org/asns/37130) | 2 | 16.7 | 21.0 | 0.0171 | 0 |
| [AS327693](https://asrank.caida.org/asns/327693) | 2 | 25.0 | 17.2 | 0.0475 | 1 |
| [AS37662](https://asrank.caida.org/asns/37662) | 2 | 9.5 | 52.2 | 0.0017 | 0 |
| [AS329089](https://asrank.caida.org/asns/329089) | 2 | 70.1 | 1.0 | 0.0388 | 1 |
| [AS2018](https://asrank.caida.org/asns/2018) | 1 | 4.2 | 65.6 | 0.0000 | 0 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.9 | 52.3 | 0.0003 | 0 |
| [AS206283](https://asrank.caida.org/asns/206283) | 1 | 247.1 | 6.2 | 0.0000 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 30.9 | 4.0 | 0.0000 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1 | 95.8 | 1.1 | 0.2024 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 18.0 | 51.3 | 0.0757 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 32.8 | 3.0 | 0.1561 | 0 |

### November 2026

11.0% of schools (145 of 1,323) are underserved (RTT $\geq 33.5$ ms and loss $\geq 0.0434$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **1,323**
- Underserved (top quartile RTT + loss): **145** (11.0%)
- Thresholds: RTT $\geq 33.5$ ms, loss $\geq 0.0434$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37457](https://asrank.caida.org/asns/37457) | 352 | 30.2 | 5.7 | 0.0025 | 39 |
| [AS29975](https://asrank.caida.org/asns/29975) | 262 | 2.2 | 20.5 | 0.0000 | 0 |
| [AS12091](https://asrank.caida.org/asns/12091) | 182 | 10.4 | 42.8 | 0.0000 | 8 |
| [AS328471](https://asrank.caida.org/asns/328471) | 153 | 24.3 | 6.9 | 0.0321 | 15 |
| [AS37611](https://asrank.caida.org/asns/37611) | 74 | 32.3 | 6.7 | 0.0180 | 18 |
| [AS36994](https://asrank.caida.org/asns/36994) | 63 | 38.7 | 6.4 | 0.0124 | 14 |
| [AS37105](https://asrank.caida.org/asns/37105) | 30 | 32.2 | 22.9 | 0.0013 | 5 |
| [AS5713](https://asrank.caida.org/asns/5713) | 22 | 29.5 | 12.4 | 0.0768 | 6 |
| [AS328868](https://asrank.caida.org/asns/328868) | 21 | 30.0 | 89.8 | 0.0292 | 6 |
| [AS36937](https://asrank.caida.org/asns/36937) | 16 | 40.1 | 79.1 | 0.0340 | 5 |
| [AS327750](https://asrank.caida.org/asns/327750) | 14 | 40.0 | 9.6 | 0.0863 | 7 |
| [AS16637](https://asrank.caida.org/asns/16637) | 13 | 6.6 | 64.4 | 0.0005 | 0 |
| [AS37168](https://asrank.caida.org/asns/37168) | 12 | 37.6 | 8.5 | 0.0000 | 0 |
| [AS37491](https://asrank.caida.org/asns/37491) | 11 | 42.3 | 3.1 | 0.1299 | 6 |
| [AS328320](https://asrank.caida.org/asns/328320) | 10 | 26.9 | 2.4 | 0.0789 | 3 |
| [AS11845](https://asrank.caida.org/asns/11845) | 8 | 13.4 | 48.8 | 0.0280 | 0 |
| [AS329126](https://asrank.caida.org/asns/329126) | 8 | 31.0 | 40.0 | 0.0076 | 0 |
| [AS20011](https://asrank.caida.org/asns/20011) | 7 | 12.7 | 28.0 | 0.0007 | 0 |
| [AS37053](https://asrank.caida.org/asns/37053) | 6 | 4.1 | 56.8 | 0.0280 | 1 |
| [AS328884](https://asrank.caida.org/asns/328884) | 5 | 16.0 | 62.5 | 0.0095 | 0 |
| [AS29286](https://asrank.caida.org/asns/29286) | 4 | 228.9 | 10.6 | 0.0240 | 2 |
| [AS206283](https://asrank.caida.org/asns/206283) | 4 | 287.8 | 4.6 | 0.0000 | 1 |
| [AS328112](https://asrank.caida.org/asns/328112) | 3 | 26.2 | 4.5 | 0.1478 | 1 |
| [AS37130](https://asrank.caida.org/asns/37130) | 3 | 16.4 | 28.1 | 0.0000 | 0 |
| [AS37542](https://asrank.caida.org/asns/37542) | 3 | 26.0 | 2.8 | 0.1509 | 0 |
| [AS62651](https://asrank.caida.org/asns/62651) | 3 | 30.6 | 36.9 | 0.1259 | 1 |
| [AS3741](https://asrank.caida.org/asns/3741) | 2 | 25.1 | 16.9 | 0.0557 | 0 |
| [AS327943](https://asrank.caida.org/asns/327943) | 2 | 30.6 | 22.0 | 0.0792 | 1 |
| [AS328961](https://asrank.caida.org/asns/328961) | 2 | 10.0 | 279.4 | 0.0000 | 0 |
| [AS328388](https://asrank.caida.org/asns/328388) | 2 | 16.6 | 47.6 | 0.0122 | 0 |
| [AS327782](https://asrank.caida.org/asns/327782) | 2 | 8.6 | 71.7 | 0.0499 | 0 |
| [AS37680](https://asrank.caida.org/asns/37680) | 2 | 26.3 | 8.4 | 0.0590 | 0 |
| [AS37049](https://asrank.caida.org/asns/37049) | 1 | 12.6 | 11.0 | 0.0697 | 0 |
| [AS37100](https://asrank.caida.org/asns/37100) | 1 | 6.8 | 72.3 | 0.0002 | 0 |
| [AS37254](https://asrank.caida.org/asns/37254) | 1 | 25.6 | 3.0 | 0.1115 | 0 |
| [AS36968](https://asrank.caida.org/asns/36968) | 1 | 10.9 | 52.2 | 0.0006 | 0 |
| [AS327688](https://asrank.caida.org/asns/327688) | 1 | 38.5 | 8.2 | 0.1182 | 1 |
| [AS327693](https://asrank.caida.org/asns/327693) | 1 | 13.2 | 4.6 | 0.0047 | 0 |
| [AS328176](https://asrank.caida.org/asns/328176) | 1 | 6.6 | 70.7 | 0.0082 | 0 |
| [AS327804](https://asrank.caida.org/asns/327804) | 1 | 17.4 | 16.9 | 0.1067 | 0 |
| [AS327892](https://asrank.caida.org/asns/327892) | 1 | 24.2 | 17.3 | 0.0000 | 0 |
| [AS327901](https://asrank.caida.org/asns/327901) | 1 | 38.3 | 3.4 | 0.0812 | 1 |
| [AS327794](https://asrank.caida.org/asns/327794) | 1 | 39.3 | 6.5 | 0.0389 | 0 |
| [AS37662](https://asrank.caida.org/asns/37662) | 1 | 18.4 | 29.2 | 0.0300 | 0 |
| [AS328464](https://asrank.caida.org/asns/328464) | 1 | 37.5 | 6.6 | 0.0749 | 1 |
| [AS328333](https://asrank.caida.org/asns/328333) | 1 | 55.0 | 2.4 | 0.0755 | 1 |
| [AS328732](https://asrank.caida.org/asns/328732) | 1 | 10.4 | 9.9 | 0.0818 | 0 |
| [AS328660](https://asrank.caida.org/asns/328660) | 1 | 15.0 | 13.5 | 0.0695 | 0 |
| [AS328450](https://asrank.caida.org/asns/328450) | 1 | 11.2 | 30.9 | 0.0402 | 0 |
| [AS329045](https://asrank.caida.org/asns/329045) | 1 | 31.1 | 13.9 | 0.0000 | 0 |
| [AS329089](https://asrank.caida.org/asns/329089) | 1 | 113.9 | 0.5 | 0.0712 | 1 |
| [AS329124](https://asrank.caida.org/asns/329124) | 1 | 18.0 | 48.3 | 0.0735 | 0 |
| [AS329237](https://asrank.caida.org/asns/329237) | 1 | 28.0 | 3.0 | 0.1578 | 0 |
| [AS329800](https://asrank.caida.org/asns/329800) | 1 | 56.7 | 2.8 | 0.1141 | 1 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 9,672 of 26,242 traceroutes (36.9%) were attributed to a school, covering 478 of 483 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 2578 client IPs carry 478 schools: counting IPs overstates the school count by $5.39\times$. 161 IPs (6.2%) serve more than one school (up to 8), and 357 schools (74.7%) appear on more than one IP (up to 34). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 423 schools with at least 5 attributed tests, median RTT across schools is 27 ms and 39 (9.2%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 78.8% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 71% of the variance in school median RTT (log scale; 21 ISPs, 393 schools), leaving 29% unexplained. Most of the gap between schools is therefore explained by *which* ISP they are on, making procurement the lever rather than routing. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.10$ | $0.048$ | 423 | yes |
| AS path length vs median RTT | $+0.26$ | $<10^{-4}$ | 423 | yes |
| Transit countries vs median RTT | $+0.20$ | $<10^{-4}$ | 423 | yes |
| Path churn vs median loss | $-0.17$ | $5.8\times 10^{-4}$ | 423 | yes |
| IXP crossing vs RTT, domestic server only | $+0.00$ | $0.943$ | 411 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

Restricted to domestic-server tests, where every school aims at the same nearby destination, the relationship does not hold — so the raw row is the destination artefact and not a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 7 distinct IXPs; 7,656 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 5,058 | 52.3% | 397 | MTN SA ([AS12091](https://asrank.caida.org/asns/12091)), Vodacom ([AS29975](https://asrank.caida.org/asns/29975)) |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,040 | 10.8% | 96 | Telkom SA Ltd. ([AS37457](https://asrank.caida.org/asns/37457)), Afrihost (Pty) Ltd ([AS37611](https://asrank.caida.org/asns/37611)) |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1,002 | 10.4% | 122 | Telkom SA Ltd. ([AS328471](https://asrank.caida.org/asns/328471)), Vodacom ([AS36994](https://asrank.caida.org/asns/36994)) |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 513 | 5.3% | 45 | Jenny Internet cc ([AS327750](https://asrank.caida.org/asns/327750)), Kurlec Wireless (PTY) Ltd ([AS328320](https://asrank.caida.org/asns/328320)) |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 28 | 0.3% | 5 | Telkom SA Ltd. ([AS37457](https://asrank.caida.org/asns/37457)) |
| [DINX](https://www.peeringdb.com/search?q=DINX) | 16 | 0.2% | 1 | Afrihost (Pty) Ltd ([AS20011](https://asrank.caida.org/asns/20011)) |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | 0.0% | 1 | Afrihost (Pty) Ltd ([AS20011](https://asrank.caida.org/asns/20011)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `2188fcdf` | Vodacom ([AS36994](https://asrank.caida.org/asns/36994)) | Klerksdorp-North West-ZA | 6 | 659 | 0.3 | 0.000 | 83% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `ac99fa62` | STAR SATELLITE COMMUNICATIONS COMPANY PJSC ([AS206283](https://asrank.caida.org/asns/206283)) | Johannesburg-Gauteng-ZA | 21 | 289 | 3.0 | 0.018 | 0% | — | 4 |  |
| `18aeea0c` | STAR SATELLITE COMMUNICATIONS COMPANY PJSC ([AS206283](https://asrank.caida.org/asns/206283)) | Johannesburg-Gauteng-ZA | 7 | 288 | 4.1 | 0.000 | 0% | — | 4 |  |
| `787bca0a` | SKYLOGIC S.P.A. ([AS29286](https://asrank.caida.org/asns/29286)) | Johannesburg-Gauteng-ZA | 40 | 239 | 0.9 | 0.283 | 0% | — | 4 | yes |
| `5a05e883` | SKYLOGIC S.P.A. ([AS29286](https://asrank.caida.org/asns/29286)) | Johannesburg-Gauteng-ZA | 7 | 237 | 16.8 | 0.000 | 0% | — | 4 |  |
| `9d3ea964` | SKYLOGIC S.P.A. ([AS29286](https://asrank.caida.org/asns/29286)) | Johannesburg-Gauteng-ZA | 19 | 221 | 15.4 | 0.000 | 21% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 4 |  |
| `c79d22b4` | SKYLOGIC S.P.A. ([AS29286](https://asrank.caida.org/asns/29286)) | Bloemfontein-Free State-ZA | 70 | 219 | 8.8 | 0.000 | 41% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 4 |  |
| `fd313a59` | Jenny Internet cc ([AS327750](https://asrank.caida.org/asns/327750)) | Johannesburg-Gauteng-ZA | 7 | 181 | 0.3 | 0.000 | 71% | [JINX](https://www.peeringdb.com/search?q=JINX) | 2 |  |
| `993c8716` | Vodacom ([AS36994](https://asrank.caida.org/asns/36994)) | Benoni-Gauteng-ZA | 23 | 159 | 0.5 | 0.000 | 87% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `6d92d3bf` | Telkom SA Ltd. ([AS328471](https://asrank.caida.org/asns/328471)) | Middelburg-Mpumalanga-ZA | 52 | 137 | 0.3 | 0.069 | 96% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | yes |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| MTN SA | [AS12091](https://asrank.caida.org/asns/12091) | 84 | 10 | 9 | 71% ± 27% | 2 |
| Vodacom | [AS29975](https://asrank.caida.org/asns/29975) | 49 | 2 | 1 | 85% ± 12% | 0 |
| Telkom SA Ltd. | [AS37457](https://asrank.caida.org/asns/37457) | 45 | 42 | 17 | 88% ± 11% | 5 |
| Vodacom | [AS36994](https://asrank.caida.org/asns/36994) | 44 | 39 | 14 | 87% ± 10% | 5 |
| Telkom SA Ltd. | [AS328471](https://asrank.caida.org/asns/328471) | 23 | 28 | 17 | 93% ± 7% | 1 |
| Telkom SA Ltd. | [AS5713](https://asrank.caida.org/asns/5713) | 20 | 25 | 24 | 28% ± 36% | 4 |
| Liquid Telecommunications South Africa (Pty) Ltd | [AS36937](https://asrank.caida.org/asns/36937) | 18 | 40 | 1 | 98% ± 4% | 2 |
| Afrihost (Pty) Ltd | [AS37611](https://asrank.caida.org/asns/37611) | 18 | 31 | 15 | 94% ± 7% | 2 |
| Neology (Pty) Ltd | [AS37105](https://asrank.caida.org/asns/37105) | 15 | 33 | 13 | 91% ± 8% | 0 |
| Neology (Pty) Ltd | [AS328868](https://asrank.caida.org/asns/328868) | 14 | 43 | 21 | 6% ± 13% | 4 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 7,213 of 9,672 attributed tests (74.6%) reported a Wi-Fi link, across 360 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **13% of Wi-Fi tests (924, across 131 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.06 km from the school GIGA has registered, but 11 km at the 90th percentile and 620 km at worst, with 467 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 312 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 178 | 57% |
| Generation | 802.11ac | 99 | 32% |
| Generation | 802.11ax | 34 | 11% |
| Generation | 802.11g | 1 | 0% |
| Band | 2.4 GHz | 189 | 61% |
| Band | 5 GHz | 123 | 39% |
| Security | WPA2 | 279 | 89% |
| Security | WPA3 | 25 | 8% |
| Security | Open | 5 | 2% |
| Security | WPA/WEP (legacy) | 3 | 1% |

8 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 150 Mb/s against a median measured 12.4 Mb/s — a ratio of 0.06. Only 6.0% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

223 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.01$ | $0.885$ | 312 | no |
| Signal strength vs RTT | $+0.02$ | $0.734$ | 312 | no |
| Signal strength vs loss | $-0.00$ | $0.937$ | 312 | no |
| Radio rate vs throughput | $+0.19$ | $5.8\times 10^{-4}$ | 312 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 6% (2 groups, 312 schools); Wi-Fi generation explains 8% (3 groups, 311 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 189 | 9.8 | 144 | -52 | 28 |
| 5 GHz | 123 | 29.2 | 454 | -55 | 23 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 178 | 9.7 | 144 | 27 |
| 802.11ac | 99 | 21.7 | 433 | 27 |
| 802.11ax | 34 | 35.7 | 600 | 16 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._


### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

There is a pronounced diurnal RTT swing of **22.5 ms** between the best hour (00:00, 12.4 ms) and the worst (04:00, 34.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (247 tests); quietest: 03:00 (7)
- Median RTT: best at 00:00 (12.4 ms), worst at 04:00 (34.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 408 | 23.8 | 5.6 | 0.0159 |
| Tuesday | 537 | 27.3 | 9.6 | 0.0088 |
| Wednesday | 353 | 27.7 | 6.9 | 0.0165 |
| Thursday | 398 | 26.0 | 9.5 | 0.0039 |
| Friday | 384 | 21.8 | 7.7 | 0.0071 |
| Saturday | 258 | 29.0 | 5.4 | 0.0326 |
| Sunday | 233 | 25.5 | 4.8 | 0.0590 |

- Tests/day: mean=86, min=1, max=190
- IPs/day: mean=30

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (9.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (593 tests); quietest: 02:00 (19)
- Median RTT: best at 03:00 (17.3 ms), worst at 08:00 (26.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 908 | 25.4 | 9.6 | 0.0133 |
| Tuesday | 927 | 24.7 | 10.3 | 0.0091 |
| Wednesday | 1,102 | 23.6 | 10.8 | 0.0075 |
| Thursday | 1,071 | 22.3 | 12.2 | 0.0069 |
| Friday | 1,090 | 22.6 | 8.6 | 0.0051 |
| Saturday | 607 | 23.0 | 8.7 | 0.0143 |
| Sunday | 568 | 22.5 | 8.8 | 0.0097 |

- Tests/day: mean=196, min=12, max=340
- IPs/day: mean=93

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (14.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (481 tests); quietest: 03:00 (11)
- Median RTT: best at 03:00 (12.7 ms), worst at 08:00 (27.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 672 | 21.3 | 10.8 | 0.0047 |
| Tuesday | 652 | 22.6 | 13.0 | 0.0080 |
| Wednesday | 758 | 21.0 | 11.1 | 0.0024 |
| Thursday | 593 | 18.2 | 17.8 | 0.0021 |
| Friday | 645 | 25.7 | 13.3 | 0.0023 |
| Saturday | 566 | 18.9 | 14.0 | 0.0097 |
| Sunday | 513 | 19.5 | 10.2 | 0.0174 |

- Tests/day: mean=142, min=11, max=242
- IPs/day: mean=62

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (9.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (198 tests); quietest: 02:00 (8)
- Median RTT: best at 00:00 (20.0 ms), worst at 20:00 (29.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 511 | 27.9 | 8.5 | 0.0160 |
| Tuesday | 429 | 27.4 | 7.9 | 0.0151 |
| Wednesday | 383 | 26.3 | 6.7 | 0.0144 |
| Thursday | 417 | 26.2 | 8.7 | 0.0090 |
| Friday | 327 | 27.8 | 9.6 | 0.0087 |
| Saturday | 227 | 25.1 | 10.7 | 0.0024 |
| Sunday | 249 | 22.0 | 8.1 | 0.0098 |

- Tests/day: mean=65, min=5, max=152
- IPs/day: mean=29

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (15.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (434 tests); quietest: 02:00 (15)
- Median RTT: best at 03:00 (15.3 ms), worst at 02:00 (31.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 777 | 26.0 | 10.7 | 0.0007 |
| Tuesday | 831 | 26.0 | 11.0 | 0.0003 |
| Wednesday | 833 | 22.8 | 11.9 | 0.0003 |
| Thursday | 777 | 26.7 | 12.1 | 0.0004 |
| Friday | 783 | 25.6 | 10.7 | 0.0007 |
| Saturday | 685 | 26.1 | 9.2 | 0.0083 |
| Sunday | 555 | 27.0 | 8.4 | 0.0053 |

- Tests/day: mean=134, min=6, max=220
- IPs/day: mean=60

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (8.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (655 tests); quietest: 03:00 (20)
- Median RTT: best at 02:00 (19.4 ms), worst at 07:00 (27.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,425 | 25.8 | 11.8 | 0.0017 |
| Tuesday | 1,236 | 26.9 | 10.8 | 0.0009 |
| Wednesday | 1,196 | 25.2 | 12.5 | 0.0004 |
| Thursday | 1,160 | 25.9 | 11.3 | 0.0005 |
| Friday | 1,204 | 23.7 | 12.9 | 0.0001 |
| Saturday | 1,005 | 26.8 | 4.6 | 0.0036 |
| Sunday | 844 | 25.6 | 7.3 | 0.0035 |

- Tests/day: mean=224, min=5, max=392
- IPs/day: mean=89

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (5.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,099 tests); quietest: 03:00 (34)
- Median RTT: best at 00:00 (23.0 ms), worst at 06:00 (28.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,576 | 26.1 | 10.1 | 0.0009 |
| Tuesday | 2,563 | 25.4 | 10.8 | 0.0007 |
| Wednesday | 1,904 | 26.0 | 11.4 | 0.0004 |
| Thursday | 1,745 | 25.2 | 11.8 | 0.0004 |
| Friday | 1,658 | 24.9 | 11.7 | 0.0003 |
| Saturday | 1,112 | 26.9 | 7.9 | 0.0013 |
| Sunday | 1,472 | 26.5 | 8.3 | 0.0016 |

- Tests/day: mean=334, min=12, max=741
- IPs/day: mean=148

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (5.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **19:00** (667 tests); quietest: 01:00 (45)
- Median RTT: best at 08:00 (24.9 ms), worst at 20:00 (30.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,143 | 28.2 | 9.8 | 0.0011 |
| Tuesday | 1,287 | 26.8 | 10.4 | 0.0005 |
| Wednesday | 1,866 | 27.8 | 10.1 | 0.0009 |
| Thursday | 1,742 | 27.2 | 10.6 | 0.0003 |
| Friday | 1,176 | 26.6 | 10.6 | 0.0004 |
| Saturday | 919 | 29.0 | 9.1 | 0.0002 |
| Sunday | 881 | 28.6 | 9.3 | 0.0006 |

- Tests/day: mean=291, min=28, max=436
- IPs/day: mean=119

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (4.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,086 tests); quietest: 04:00 (50)
- Median RTT: best at 03:00 (24.7 ms), worst at 20:00 (29.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,073 | 26.9 | 10.3 | 0.0011 |
| Tuesday | 2,234 | 28.2 | 11.0 | 0.0026 |
| Wednesday | 2,137 | 27.2 | 10.0 | 0.0020 |
| Thursday | 1,995 | 26.8 | 10.0 | 0.0004 |
| Friday | 2,235 | 27.4 | 9.6 | 0.0017 |
| Saturday | 1,609 | 28.8 | 8.6 | 0.0021 |
| Sunday | 1,622 | 28.0 | 8.2 | 0.0016 |

- Tests/day: mean=357, min=11, max=695
- IPs/day: mean=145

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

There is a pronounced diurnal RTT swing of **112.7 ms** between the best hour (14:00, 18.0 ms) and the worst (17:00, 130.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (93 tests); quietest: 04:00 (1)
- Median RTT: best at 14:00 (18.0 ms), worst at 17:00 (130.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 57 | 46.5 | 5.4 | 0.0734 |
| Tuesday | 91 | 32.7 | 10.0 | 0.0076 |
| Wednesday | 82 | 37.0 | 6.3 | 0.0356 |
| Thursday | 70 | 43.8 | 2.6 | 0.0692 |
| Friday | 57 | 41.3 | 7.5 | 0.0050 |
| Saturday | 16 | 49.1 | 8.9 | 0.0373 |
| Sunday | 17 | 37.1 | 4.2 | 0.1137 |

- Tests/day: mean=13, min=1, max=42
- IPs/day: mean=6

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (5.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **19:00** (858 tests); quietest: 02:00 (41)
- Median RTT: best at 03:00 (25.2 ms), worst at 20:00 (30.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,430 | 28.9 | 8.1 | 0.0011 |
| Tuesday | 1,565 | 28.3 | 7.6 | 0.0015 |
| Wednesday | 1,888 | 28.6 | 9.1 | 0.0017 |
| Thursday | 2,000 | 27.8 | 8.1 | 0.0019 |
| Friday | 2,147 | 28.7 | 7.6 | 0.0049 |
| Saturday | 1,308 | 29.5 | 6.4 | 0.0048 |
| Sunday | 1,060 | 29.2 | 7.3 | 0.0017 |

- Tests/day: mean=292, min=23, max=609
- IPs/day: mean=113

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (4.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,531 tests); quietest: 03:00 (78)
- Median RTT: best at 03:00 (25.6 ms), worst at 19:00 (30.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,196 | 27.8 | 9.7 | 0.0015 |
| Tuesday | 2,799 | 27.4 | 9.6 | 0.0012 |
| Wednesday | 2,888 | 28.3 | 9.9 | 0.0076 |
| Thursday | 2,713 | 27.0 | 9.6 | 0.0010 |
| Friday | 2,767 | 27.4 | 9.1 | 0.0032 |
| Saturday | 2,801 | 30.0 | 7.2 | 0.0206 |
| Sunday | 2,057 | 29.1 | 7.2 | 0.0028 |

- Tests/day: mean=493, min=19, max=950
- IPs/day: mean=204

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (5.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (1,409 tests); quietest: 03:00 (45)
- Median RTT: best at 05:00 (23.0 ms), worst at 19:00 (28.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,662 | 26.8 | 9.6 | 0.0024 |
| Tuesday | 3,623 | 27.2 | 10.2 | 0.0029 |
| Wednesday | 3,109 | 26.7 | 10.8 | 0.0025 |
| Thursday | 2,450 | 27.0 | 9.5 | 0.0014 |
| Friday | 2,334 | 27.2 | 9.5 | 0.0019 |
| Saturday | 2,061 | 26.2 | 9.2 | 0.0014 |
| Sunday | 1,809 | 27.8 | 7.2 | 0.0019 |

- Tests/day: mean=475, min=20, max=942
- IPs/day: mean=194

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (6.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,438 tests); quietest: 02:00 (51)
- Median RTT: best at 04:00 (23.0 ms), worst at 01:00 (29.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,895 | 28.2 | 8.5 | 0.0090 |
| Tuesday | 2,234 | 28.0 | 9.1 | 0.0086 |
| Wednesday | 2,148 | 27.9 | 8.2 | 0.0050 |
| Thursday | 2,380 | 27.3 | 8.7 | 0.0051 |
| Friday | 2,448 | 26.7 | 9.2 | 0.0049 |
| Saturday | 1,622 | 27.7 | 7.7 | 0.0086 |
| Sunday | 1,367 | 28.2 | 8.1 | 0.0021 |

- Tests/day: mean=361, min=24, max=613
- IPs/day: mean=146

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Johannesburg)._

RTT variation across the day is modest (4.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,394 tests); quietest: 03:00 (93)
- Median RTT: best at 04:00 (25.0 ms), worst at 21:00 (29.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,278 | 26.6 | 10.4 | 0.0020 |
| Tuesday | 3,568 | 27.8 | 9.4 | 0.0045 |
| Wednesday | 3,565 | 27.5 | 9.6 | 0.0021 |
| Thursday | 4,466 | 27.0 | 10.6 | 0.0023 |
| Friday | 4,116 | 27.5 | 9.8 | 0.0051 |
| Saturday | 2,165 | 27.0 | 9.4 | 0.0104 |
| Sunday | 3,084 | 27.2 | 8.7 | 0.0038 |

- Tests/day: mean=691, min=79, max=2,043
- IPs/day: mean=262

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


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 63.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 63.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 67.1% | 1,000 |
| jnb01 (Johannesburg) | 72.8% | 1,164 |
| jnb02 (Johannesburg) | 75.0% | 108 |
| mpm02 (Maputo) | 10.0% | 299 |

The median detour ratio $\rho = 1.11$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.39$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.39, median=1.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 2.23 | 1.88 | 1,000 |
| jnb01 (Johannesburg) | 4.36 | 1.07 | 1,164 |
| jnb02 (Johannesburg) | 1.22 | 1.02 | 108 |
| mpm02 (Maputo) | 4.28 | 4.88 | 299 |

Path stability is high: 97.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 194
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 373 / 2,571 measurements have a reverse traceroute (14.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.1

### October 2025

Reachability is low at 64.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bcn01 | 100.0% | 2 |
| cpt01 (Cape Town) | 77.6% | 2,940 |
| jnb01 (Johannesburg) | 58.6% | 2,549 |
| jnb02 (Johannesburg) | 70.7% | 300 |
| mpm02 (Maputo) | 8.4% | 479 |
| tnr01 | 33.3% | 3 |

The median detour ratio $\rho = 1.71$ indicates moderate routing inefficiency. Typical paths are about 71\% longer than the geographic optimum.

The mean is $\rho = 2.99$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.99, median=1.71
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bcn01 | 1.01 | 1.01 | 2 |
| cpt01 (Cape Town) | 2.81 | 3.02 | 2,940 |
| jnb01 (Johannesburg) | 3.04 | 1.11 | 2,549 |
| jnb02 (Johannesburg) | 2.46 | 1.01 | 300 |
| mpm02 (Maputo) | 4.26 | 4.88 | 479 |
| tnr01 | 1.03 | 1.03 | 3 |

Path stability is high: 98.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 591
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 98.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 792 / 6,273 measurements have a reverse traceroute (12.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.0

### November 2025

Reachability is low at 57.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 57.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bcn01 | 0.0% | 75 |
| cpt01 (Cape Town) | 70.1% | 2,351 |
| jnb01 (Johannesburg) | 52.1% | 1,403 |
| jnb02 (Johannesburg) | 49.0% | 202 |
| mpm02 (Maputo) | 15.3% | 365 |
| mrs01 | 0.0% | 1 |
| mrs02 | 0.0% | 2 |

The median detour ratio $\rho = 1.65$ indicates moderate routing inefficiency. Typical paths are about 65\% longer than the geographic optimum.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.21, median=1.65
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bcn01 | 1.01 | 1.01 | 75 |
| cpt01 (Cape Town) | 2.30 | 2.86 | 2,351 |
| jnb01 (Johannesburg) | 1.96 | 1.06 | 1,403 |
| jnb02 (Johannesburg) | 1.20 | 1.05 | 202 |
| mpm02 (Maputo) | 3.44 | 1.34 | 365 |
| mrs01 | 1.06 | 1.06 | 1 |
| mrs02 | 1.20 | 1.20 | 2 |

Path stability is high: 97.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 408
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 97.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 610 / 4,399 measurements have a reverse traceroute (13.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.2

### December 2025

Reachability is low at 69.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 81.1% | 1,791 |
| jnb01 (Johannesburg) | 58.3% | 434 |
| jnb02 (Johannesburg) | 56.9% | 51 |
| mpm02 (Maputo) | 15.0% | 267 |

The median detour ratio $\rho = 2.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.91$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.91, median=2.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 5.88 | 2.89 | 1,791 |
| jnb01 (Johannesburg) | 1.37 | 1.07 | 434 |
| jnb02 (Johannesburg) | 1.29 | 1.05 | 51 |
| mpm02 (Maputo) | 4.86 | 1.34 | 267 |

Path stability is high: 99.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 195
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 467 / 2,543 measurements have a reverse traceroute (18.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.1

### January 2026

Reachability is low at 65.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 65.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 82.7% | 3,363 |
| jnb01 (Johannesburg) | 38.2% | 957 |
| jnb02 (Johannesburg) | 24.3% | 152 |
| mpm02 (Maputo) | 31.9% | 766 |
| tnr01 | 0.0% | 3 |

The median detour ratio $\rho = 2.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.22$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.22, median=2.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 10.79 | 2.89 | 3,363 |
| jnb01 (Johannesburg) | 2.82 | 1.17 | 957 |
| jnb02 (Johannesburg) | 1.98 | 1.17 | 152 |
| mpm02 (Maputo) | 4.96 | 1.34 | 766 |
| tnr01 | 1.01 | 1.01 | 3 |

Path stability is high: 95.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 293
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 95.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 670 / 5,241 measurements have a reverse traceroute (12.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.0

### February 2026

Reachability is low at 71.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 71.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 86.3% | 5,327 |
| jnb01 (Johannesburg) | 49.8% | 1,557 |
| jnb02 (Johannesburg) | 38.8% | 240 |
| mpm02 (Maputo) | 29.9% | 946 |

The median detour ratio $\rho = 2.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 9.81$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.81, median=2.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 12.20 | 2.89 | 5,327 |
| jnb01 (Johannesburg) | 4.44 | 1.17 | 1,557 |
| jnb02 (Johannesburg) | 4.88 | 1.10 | 240 |
| mpm02 (Maputo) | 6.44 | 1.34 | 946 |

Path stability is high: 94.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 434
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 40 / 8,070 measurements have a reverse traceroute (0.5%)

### March 2026

Reachability is low at 64.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 83.7% | 7,920 |
| jnb01 (Johannesburg) | 51.3% | 2,528 |
| jnb02 (Johannesburg) | 47.6% | 248 |
| mpm02 (Maputo) | 16.9% | 2,334 |

The median detour ratio $\rho = 2.92$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 14.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.67, median=2.92
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 20.82 | 2.94 | 7,920 |
| jnb01 (Johannesburg) | 5.81 | 1.15 | 2,528 |
| jnb02 (Johannesburg) | 4.79 | 1.05 | 248 |
| mpm02 (Maputo) | 4.43 | 1.34 | 2,334 |

Path stability is high: 98.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 943
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 194 / 13,030 measurements have a reverse traceroute (1.5%)
- Forward/reverse AS path match: 0.5%
- Mean forward AS length: 2.0, reverse: 2.0

### April 2026

Reachability is low at 62.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 79.4% | 5,724 |
| jnb01 (Johannesburg) | 48.5% | 1,084 |
| jnb02 (Johannesburg) | 26.3% | 118 |
| mpm02 (Maputo) | 26.2% | 2,088 |

The median detour ratio $\rho = 2.90$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 13.63$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.63, median=2.90
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 19.90 | 2.92 | 5,724 |
| jnb01 (Johannesburg) | 4.76 | 1.05 | 1,084 |
| jnb02 (Johannesburg) | 2.32 | 1.05 | 118 |
| mpm02 (Maputo) | 1.70 | 1.34 | 2,088 |

Path stability is high: 99.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 564
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,171 / 9,014 measurements have a reverse traceroute (13.0%)
- Forward/reverse AS path match: 0.1%
- Mean forward AS length: 2.0, reverse: 2.0

### May 2026

Reachability is low at 59.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 80.4% | 8,340 |
| doh02 | 0.0% | 28 |
| jnb01 (Johannesburg) | 53.9% | 1,955 |
| jnb02 (Johannesburg) | 25.1% | 279 |
| mpm02 (Maputo) | 11.4% | 3,303 |

The median detour ratio $\rho = 2.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 9.87$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.87, median=2.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 14.12 | 2.90 | 8,340 |
| doh02 | 34.59 | 34.59 | 28 |
| jnb01 (Johannesburg) | 6.27 | 1.17 | 1,955 |
| jnb02 (Johannesburg) | 5.92 | 1.17 | 279 |
| mpm02 (Maputo) | 1.39 | 1.34 | 3,303 |

Path stability is high: 85.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 792
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 85.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,902 / 13,905 measurements have a reverse traceroute (13.7%)
- Forward/reverse AS path match: 0.3%
- Mean forward AS length: 2.0, reverse: 2.0

### June 2026

Reachability is low at 52.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 52.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 77.7% | 139 |
| jnb01 (Johannesburg) | 45.5% | 178 |
| jnb02 (Johannesburg) | 37.5% | 40 |
| mpm02 (Maputo) | 0.0% | 33 |

The median detour ratio $\rho = 1.95$ indicates moderate routing inefficiency. Typical paths are about 95\% longer than the geographic optimum.

The mean is $\rho = 13.73$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.73, median=1.95
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 8.40 | 9.08 | 139 |
| jnb01 (Johannesburg) | 20.51 | 1.11 | 178 |
| jnb02 (Johannesburg) | 12.44 | 1.30 | 40 |
| mpm02 (Maputo) | 1.14 | 1.03 | 33 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 29
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 55 / 390 measurements have a reverse traceroute (14.1%)

### July 2026

Reachability is low at 66.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 66.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 82.1% | 7,292 |
| jnb01 (Johannesburg) | 72.4% | 1,468 |
| jnb02 (Johannesburg) | 44.7% | 38 |
| jnb03 | 52.5% | 204 |
| mpm02 (Maputo) | 16.2% | 2,393 |
| tnr01 | 0.0% | 3 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.91$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.91, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 12.84 | 2.89 | 7,292 |
| jnb01 (Johannesburg) | 2.83 | 1.17 | 1,468 |
| jnb02 (Johannesburg) | 1.48 | 1.17 | 38 |
| jnb03 | 2.45 | 1.17 | 204 |
| mpm02 (Maputo) | 1.36 | 1.32 | 2,393 |
| tnr01 | 6.96 | 4.11 | 3 |

Path stability is high: 88.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 572
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 88.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,559 / 11,398 measurements have a reverse traceroute (22.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.0

### August 2026

Reachability is low at 73.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 73.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 (Cape Town) | 82.6% | 11,132 |
| doh03 | 0.0% | 2 |
| jnb01 (Johannesburg) | 60.3% | 3,668 |
| jnb03 | 59.5% | 528 |
| mpm02 (Maputo) | 62.5% | 3,891 |

The median detour ratio $\rho = 1.11$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.65$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.65, median=1.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 (Cape Town) | 8.39 | 1.10 | 11,132 |
| doh03 | 1.18 | 1.18 | 2 |
| jnb01 (Johannesburg) | 2.26 | 1.04 | 3,668 |
| jnb03 | 1.36 | 1.02 | 528 |
| mpm02 (Maputo) | 1.62 | 1.32 | 3,891 |

Path stability is high: 98.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,265
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,865 / 19,221 measurements have a reverse traceroute (30.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.0

### September 2026

Reachability is low at 63.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 63.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 0.0% | 1 |
| ams15830 | 0.0% | 1 |
| cpt01 (Cape Town) | 74.3% | 10,411 |
| jnb01 (Johannesburg) | 53.1% | 4,063 |
| jnb03 | 39.6% | 565 |
| mpm02 (Maputo) | 43.2% | 3,007 |

The median detour ratio $\rho = 1.16$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 12.45$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.45, median=1.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.01 | 1.01 | 1 |
| ams15830 | 1.04 | 1.04 | 1 |
| cpt01 (Cape Town) | 20.04 | 1.12 | 10,411 |
| jnb01 (Johannesburg) | 2.45 | 1.00 | 4,063 |
| jnb03 | 1.33 | 1.00 | 565 |
| mpm02 (Maputo) | 1.79 | 1.34 | 3,007 |

Path stability is high: 88.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,267
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 88.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,518 / 18,048 measurements have a reverse traceroute (30.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.0

### October 2026

Reachability is low at 58.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 0.0% | 4 |
| cpt01 (Cape Town) | 70.8% | 8,273 |
| jnb01 (Johannesburg) | 54.5% | 3,126 |
| jnb03 | 28.4% | 384 |
| mpm02 (Maputo) | 27.4% | 2,303 |
| nbo01 | 0.0% | 4 |

The median detour ratio $\rho = 4.87$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 37.92$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=37.92, median=4.87
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.01 | 1.01 | 4 |
| cpt01 (Cape Town) | 61.59 | 9.59 | 8,273 |
| jnb01 (Johannesburg) | 6.62 | 1.01 | 3,126 |
| jnb03 | 1.31 | 1.03 | 384 |
| mpm02 (Maputo) | 1.60 | 1.34 | 2,303 |
| nbo01 | 4.07 | 4.07 | 4 |

Path stability is high: 93.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 939
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,256 / 14,094 measurements have a reverse traceroute (30.2%)
- Forward/reverse AS path match: 0.1%
- Mean forward AS length: 2.0, reverse: 2.0

### November 2026

Reachability is low at 68.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 68.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bru02 | 100.0% | 1 |
| cpt01 (Cape Town) | 78.8% | 11,761 |
| jnb01 (Johannesburg) | 60.2% | 11,373 |
| jnb03 | 55.7% | 1,744 |
| lhr04 | 100.0% | 2 |
| lhr07 | 100.0% | 2 |
| mpm02 (Maputo) | 64.7% | 1,234 |
| nbo01 | 80.0% | 20 |
| svg01 | 100.0% | 1 |
| tnr01 | 84.6% | 104 |

The median detour ratio $\rho = 2.57$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 27.10$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=27.10, median=2.57
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bru02 | 1.11 | 1.11 | 1 |
| cpt01 (Cape Town) | 51.35 | 5.10 | 11,761 |
| jnb01 (Johannesburg) | 8.44 | 1.05 | 11,373 |
| jnb03 | 5.22 | 1.05 | 1,744 |
| lhr04 | 1.07 | 1.07 | 2 |
| lhr07 | 1.10 | 1.10 | 2 |
| mpm02 (Maputo) | 1.40 | 1.00 | 1,234 |
| nbo01 | 4.63 | 5.36 | 20 |
| svg01 | 1.08 | 1.08 | 1 |
| tnr01 | 2.02 | 1.30 | 104 |

Path stability is high: 99.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,150
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7,614 / 26,242 measurements have a reverse traceroute (29.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### September 2025

The single largest RTT contributor is **AS2018**, adding a mean of **11.6 ms** per traceroute (158.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 11.6 | 2.0 | 158.8% | 2,129 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.5 | 0.0 | 2.7% | 758 |
| [AS36994](https://asrank.caida.org/asns/36994) | 11.1 | 10.4 | 43.6% | 537 |
| [AS5713](https://asrank.caida.org/asns/5713) | 11.1 | 2.5 | 13.7% | 360 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 7.7% | 280 |
| [AS329237](https://asrank.caida.org/asns/329237) | 0.0 | 0.0 | 0.0% | 278 |
| [AS16637](https://asrank.caida.org/asns/16637) | 5.9 | 4.9 | 15.5% | 239 |
| [AS37457](https://asrank.caida.org/asns/37457) | 7.7 | 8.6 | 23.3% | 181 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1472.9 | 1.8 | 2784.1% | 106 |
| [AS328748](https://asrank.caida.org/asns/328748) | 9.7 | 8.4 | 78.6% | 100 |

By country, **ZA** contributes the most to RTT with a mean of 19.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 19.2 | 0.5 | 10,349 |
| MZ | 2.2 | 2.2 | 280 |
| NL | 0.4 | 0.4 | 46 |
| GB | 0.4 | 0.3 | 5 |

### October 2025

The single largest RTT contributor is **AS2018**, adding a mean of **10.9 ms** per traceroute (151.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 10.9 | 1.7 | 151.1% | 5,402 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.9 | 0.0 | 3.3% | 1,725 |
| [AS37457](https://asrank.caida.org/asns/37457) | 3.4 | 1.2 | 11.0% | 1,509 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12.8 | 9.1 | 52.0% | 874 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 9.3% | 472 |
| [AS5713](https://asrank.caida.org/asns/5713) | 4.7 | 2.2 | 8.4% | 405 |
| [AS16637](https://asrank.caida.org/asns/16637) | 10.7 | 4.5 | 44.7% | 383 |
| [AS328748](https://asrank.caida.org/asns/328748) | 6.3 | 7.1 | 63.8% | 345 |
| [AS15169](https://asrank.caida.org/asns/15169) | 856.8 | 1.8 | 984.0% | 295 |
| [AS329237](https://asrank.caida.org/asns/329237) | 0.0 | 0.0 | 0.0% | 210 |

By country, **ZA** contributes the most to RTT with a mean of 23.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 23.5 | 0.5 | 24,365 |
| MZ | 2.2 | 2.1 | 472 |
| GB | 1.4 | 0.2 | 35 |
| NL | 0.8 | 0.2 | 22 |
| ES | 18.3 | 0.9 | 9 |
| MG | 13.9 | 0.9 | 9 |
| DE | 0.7 | 0.7 | 2 |
| FR | 8.2 | 8.2 | 1 |

### November 2025

The single largest RTT contributor is **AS2018**, adding a mean of **13.4 ms** per traceroute (179.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 13.4 | 1.9 | 179.7% | 3,655 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.2 | 0.1 | 1.1% | 1,354 |
| [AS37457](https://asrank.caida.org/asns/37457) | 4.1 | 1.2 | 10.8% | 759 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.6 | 1.6 | 44.6% | 746 |
| [AS16637](https://asrank.caida.org/asns/16637) | 11.4 | 1.8 | 40.8% | 416 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 9.4% | 352 |
| [AS5713](https://asrank.caida.org/asns/5713) | 3.1 | 2.2 | 6.1% | 224 |
| [AS15169](https://asrank.caida.org/asns/15169) | 696.5 | 2.2 | 371.7% | 199 |
| [AS328748](https://asrank.caida.org/asns/328748) | 7.7 | 8.5 | 65.1% | 190 |
| [AS37662](https://asrank.caida.org/asns/37662) | 1.8 | 0.2 | 8.9% | 132 |

By country, **ZA** contributes the most to RTT with a mean of 20.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 20.6 | 0.5 | 16,897 |
| MZ | 2.2 | 2.1 | 352 |
| ES | 6.4 | 2.2 | 152 |
| FR | 4.9 | 0.7 | 9 |

### December 2025

The single largest RTT contributor is **AS2018**, adding a mean of **7.9 ms** per traceroute (127.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.9 | 1.6 | 127.6% | 2,202 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.3 | 1.2 | 7.6% | 685 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.2 | 0.0 | 1.1% | 584 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12.2 | 10.8 | 49.8% | 452 |
| [AS5713](https://asrank.caida.org/asns/5713) | 7.0 | 2.3 | 17.0% | 423 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 9.0% | 258 |
| [AS16637](https://asrank.caida.org/asns/16637) | 15.5 | 8.1 | 47.1% | 166 |
| [AS37662](https://asrank.caida.org/asns/37662) | 9.1 | 11.3 | 42.7% | 94 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1220.1 | 1.9 | 1617.1% | 51 |
| [AS329124](https://asrank.caida.org/asns/329124) | 12.3 | 12.3 | 73.2% | 38 |

By country, **ZA** contributes the most to RTT with a mean of 9.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 9.3 | 0.5 | 10,083 |
| MU | 11.8 | 11.3 | 407 |
| MZ | 2.2 | 2.1 | 258 |

### January 2026

The single largest RTT contributor is **AS2018**, adding a mean of **9.1 ms** per traceroute (153.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 9.1 | 1.6 | 153.9% | 4,237 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.1 | 1.1 | 6.8% | 2,439 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12.9 | 11.2 | 46.6% | 1,031 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 7.7% | 752 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.1 | 0.0 | 0.8% | 577 |
| [AS16637](https://asrank.caida.org/asns/16637) | 18.7 | 9.7 | 60.6% | 433 |
| [AS5713](https://asrank.caida.org/asns/5713) | 6.9 | 5.7 | 20.1% | 219 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1244.9 | 2.1 | 1199.4% | 150 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.2 | 0.2 | 0.9% | 70 |
| [AS329124](https://asrank.caida.org/asns/329124) | 12.3 | 12.3 | 57.8% | 70 |

By country, **ZA** contributes the most to RTT with a mean of 13.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.7 | 0.6 | 18,350 |
| MZ | 2.2 | 2.2 | 752 |
| MU | 12.1 | 11.2 | 513 |
| NL | 3.3 | 0.1 | 70 |
| DE | 1.5 | 0.5 | 30 |
| MG | 22.7 | 0.4 | 9 |
| ES | 52.5 | 17.7 | 3 |
| SE | 3.0 | 3.0 | 2 |

### February 2026

The single largest RTT contributor is **AS2018**, adding a mean of **7.2 ms** per traceroute (66.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.2 | 1.4 | 66.9% | 6,809 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.3 | 1.1 | 6.9% | 3,879 |
| [AS36994](https://asrank.caida.org/asns/36994) | 16.1 | 11.4 | 52.0% | 1,256 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 7.0% | 927 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.2 | 0.0 | 1.0% | 748 |
| [AS16637](https://asrank.caida.org/asns/16637) | 15.0 | 7.4 | 38.4% | 562 |
| [AS329237](https://asrank.caida.org/asns/329237) | 0.0 | 0.0 | 0.0% | 376 |
| [AS5713](https://asrank.caida.org/asns/5713) | 11.2 | 4.0 | 27.1% | 253 |
| [AS15169](https://asrank.caida.org/asns/15169) | 14.8 | 4.4 | 47.8% | 238 |
| [AS37356](https://asrank.caida.org/asns/37356) | 1.7 | 1.6 | 6.5% | 224 |

By country, **ZA** contributes the most to RTT with a mean of 3.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.1 | 0.6 | 29,822 |
| MZ | 2.2 | 2.2 | 927 |
| MU | 10.5 | 8.8 | 760 |
| NL | 2.2 | 0.3 | 200 |
| DE | 22.3 | 2.9 | 95 |
| ES | 60.4 | 19.5 | 21 |
| FR | 9.6 | 8.9 | 8 |

### March 2026

The single largest RTT contributor is **AS2018**, adding a mean of **7.9 ms** per traceroute (87.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.9 | 1.5 | 87.7% | 10,308 |
| [AS37457](https://asrank.caida.org/asns/37457) | 3.2 | 1.1 | 8.8% | 5,618 |
| [AS36994](https://asrank.caida.org/asns/36994) | 15.5 | 11.3 | 55.8% | 2,719 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 8.8% | 2,271 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.3 | 0.0 | 2.4% | 1,748 |
| [AS16637](https://asrank.caida.org/asns/16637) | 21.2 | 7.6 | 66.5% | 1,003 |
| [AS37356](https://asrank.caida.org/asns/37356) | 40.3 | 1.7 | 115.3% | 402 |
| [AS5713](https://asrank.caida.org/asns/5713) | 12.8 | 6.1 | 29.0% | 251 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.9 | 2.5 | 35.5% | 246 |
| [AS327693](https://asrank.caida.org/asns/327693) | 8.8 | 8.4 | 35.5% | 78 |

By country, **ZA** contributes the most to RTT with a mean of 4.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.0 | 0.6 | 45,420 |
| MZ | 2.2 | 2.1 | 2,271 |
| MU | 10.9 | 6.7 | 1,131 |
| NL | 7.9 | 0.2 | 149 |
| DE | 24.5 | 3.3 | 16 |
| FR | 57.8 | 3.1 | 7 |
| nl | 0.2 | 0.2 | 4 |
| ES | 52.4 | 18.5 | 3 |

### April 2026

The single largest RTT contributor is **AS2018**, adding a mean of **7.3 ms** per traceroute (73.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.3 | 1.3 | 73.4% | 6,691 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.2 | 1.1 | 6.2% | 4,646 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12.0 | 11.1 | 49.2% | 2,556 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.2 | 8.8% | 2,035 |
| [AS16637](https://asrank.caida.org/asns/16637) | 13.2 | 8.9 | 72.3% | 714 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.1 | 0.0 | 0.7% | 390 |
| [AS5713](https://asrank.caida.org/asns/5713) | 11.3 | 6.3 | 26.9% | 130 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2344.0 | 11.6 | 2271.5% | 117 |
| [AS20011](https://asrank.caida.org/asns/20011) | 7.7 | 10.7 | 56.4% | 68 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.6 | 0.2 | 1.8% | 52 |

By country, **ZA** contributes the most to RTT with a mean of 12.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 12.5 | 0.6 | 30,428 |
| MZ | 2.3 | 2.2 | 2,035 |
| MU | 6.2 | 1.3 | 350 |
| NL | 9.8 | 0.2 | 162 |
| ES | 55.0 | 27.8 | 3 |
| FR | 3.0 | 0.2 | 3 |
| DE | 1.8 | 1.8 | 2 |

### May 2026

The single largest RTT contributor is **AS2018**, adding a mean of **6.0 ms** per traceroute (76.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 6.0 | 1.4 | 76.2% | 10,092 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.5 | 1.3 | 7.3% | 5,568 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3.4 | 0.0 | 15.5% | 3,855 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.7 | 2.7 | 9.8% | 3,212 |
| [AS328471](https://asrank.caida.org/asns/328471) | 0.7 | 0.0 | 4.2% | 1,202 |
| [AS5713](https://asrank.caida.org/asns/5713) | 12.4 | 3.8 | 28.4% | 593 |
| [AS16637](https://asrank.caida.org/asns/16637) | 37.0 | 3.2 | 170.8% | 568 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1619.7 | 11.1 | 1205.0% | 299 |
| [AS327693](https://asrank.caida.org/asns/327693) | 8.1 | 8.4 | 35.8% | 138 |
| [AS37611](https://asrank.caida.org/asns/37611) | 4.1 | 2.9 | 18.3% | 127 |

By country, **ZA** contributes the most to RTT with a mean of 16.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 16.4 | 0.5 | 45,822 |
| MZ | 2.7 | 2.7 | 3,212 |
| MU | 10.2 | 9.6 | 749 |
| FR | 34.8 | 16.8 | 85 |
| NL | 3.4 | 0.3 | 37 |
| DE | 2.1 | 0.2 | 30 |
| ES | 68.8 | 37.2 | 5 |
| KE | 1.4 | 1.4 | 2 |

### June 2026

The single largest RTT contributor is **AS2018**, adding a mean of **13.6 ms** per traceroute (42.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 13.6 | 3.8 | 42.2% | 312 |
| [AS5713](https://asrank.caida.org/asns/5713) | 30.8 | 26.3 | 64.8% | 88 |
| [AS16637](https://asrank.caida.org/asns/16637) | 42.3 | 1.2 | 30.3% | 64 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3.2 | 0.0 | 16.7% | 45 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1847.9 | 19.9 | 1862.6% | 38 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.7 | 2.7 | 8.1% | 32 |
| [AS37457](https://asrank.caida.org/asns/37457) | 29.0 | 18.6 | 39.8% | 24 |
| [AS329032](https://asrank.caida.org/asns/329032) | 15.4 | 16.9 | 28.9% | 22 |
| [AS3741](https://asrank.caida.org/asns/3741) | 2.6 | 1.9 | 14.3% | 10 |
| [AS329089](https://asrank.caida.org/asns/329089) | 0.0 | 0.0 | 0.0% | 9 |

By country, **ZA** contributes the most to RTT with a mean of 52.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 52.3 | 0.9 | 1,642 |
| MU | 18.9 | 18.4 | 77 |
| MZ | 2.7 | 2.7 | 32 |
| GB | 1.8 | 0.1 | 24 |
| NL | 4.5 | 0.9 | 12 |
| DE | 0.2 | 0.1 | 6 |

### July 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.7 ms** per traceroute (62.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.7 | 1.3 | 62.0% | 8,607 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.7 | 1.3 | 7.5% | 5,619 |
| [AS36994](https://asrank.caida.org/asns/36994) | 4.4 | 0.4 | 26.1% | 2,955 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.0 | 2.3 | 7.2% | 2,338 |
| [AS5713](https://asrank.caida.org/asns/5713) | 6.8 | 3.2 | 15.5% | 460 |
| [AS16637](https://asrank.caida.org/asns/16637) | 14.3 | 1.5 | 60.5% | 404 |
| [AS329237](https://asrank.caida.org/asns/329237) | 0.0 | 0.0 | 0.0% | 371 |
| [AS37053](https://asrank.caida.org/asns/37053) | 0.4 | 0.0 | 3.3% | 289 |
| [AS15169](https://asrank.caida.org/asns/15169) | 10.1 | 3.0 | 30.4% | 237 |
| [AS328471](https://asrank.caida.org/asns/328471) | 3.1 | 0.0 | 25.9% | 177 |

By country, **ZA** contributes the most to RTT with a mean of 2.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.5 | 0.5 | 39,049 |
| MZ | 2.0 | 2.3 | 2,339 |
| MU | 8.3 | 10.2 | 509 |
| GB | 1.7 | 0.5 | 32 |
| MG | 7.6 | 0.4 | 12 |
| DE | 1.3 | 0.6 | 8 |
| NL | 4.4 | 6.1 | 7 |
| KE | 16.6 | 16.6 | 2 |

### August 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.4 ms** per traceroute (39.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.4 | 0.9 | 39.9% | 14,769 |
| [AS37457](https://asrank.caida.org/asns/37457) | 6.0 | 1.7 | 16.6% | 8,230 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3.5 | 0.7 | 52.6% | 5,070 |
| [AS328471](https://asrank.caida.org/asns/328471) | 2.7 | 0.2 | 15.5% | 3,048 |
| [AS16637](https://asrank.caida.org/asns/16637) | 12.6 | 9.5 | 86.8% | 1,938 |
| [AS327693](https://asrank.caida.org/asns/327693) | 1.0 | 0.0 | 2.5% | 1,597 |
| [AS5713](https://asrank.caida.org/asns/5713) | 26.3 | 13.8 | 75.4% | 620 |
| [AS37053](https://asrank.caida.org/asns/37053) | 0.5 | 0.4 | 10.7% | 335 |
| [AS37168](https://asrank.caida.org/asns/37168) | 1.9 | 1.2 | 4.6% | 329 |
| [AS329237](https://asrank.caida.org/asns/329237) | 0.7 | 0.0 | 1.1% | 255 |

By country, **ZA** contributes the most to RTT with a mean of 4.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.2 | 0.6 | 65,516 |
| GB | 30.1 | 0.2 | 20 |
| DE | 6.6 | 7.0 | 14 |
| FR | 43.6 | 43.4 | 4 |
| NL | 164.9 | 164.9 | 1 |

### September 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.1 ms** per traceroute (46.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.1 | 1.1 | 46.9% | 14,358 |
| [AS37457](https://asrank.caida.org/asns/37457) | 4.2 | 1.5 | 12.0% | 5,818 |
| [AS36994](https://asrank.caida.org/asns/36994) | 6.1 | 1.0 | 66.1% | 4,187 |
| [AS328471](https://asrank.caida.org/asns/328471) | 1.3 | 0.1 | 6.6% | 3,423 |
| [AS16637](https://asrank.caida.org/asns/16637) | 14.5 | 9.1 | 72.9% | 1,838 |
| [AS327693](https://asrank.caida.org/asns/327693) | 2.7 | 0.0 | 7.8% | 1,469 |
| [AS37223](https://asrank.caida.org/asns/37223) | 1.3 | 1.3 | 5.4% | 1,152 |
| [AS5713](https://asrank.caida.org/asns/5713) | 21.7 | 17.8 | 57.9% | 620 |
| [AS37053](https://asrank.caida.org/asns/37053) | 1.0 | 0.4 | 14.3% | 293 |
| [AS15169](https://asrank.caida.org/asns/15169) | 507.3 | 1.7 | 1752.5% | 277 |

By country, **ZA** contributes the most to RTT with a mean of 5.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 5.3 | 0.6 | 61,083 |
| MZ | 1.3 | 1.3 | 1,152 |
| MU | 11.5 | 9.4 | 673 |
| GB | 2.5 | 0.1 | 91 |
| US | 60.2 | 0.3 | 68 |
| MW | 19.2 | 0.0 | 46 |
| us | 12.1 | 0.2 | 34 |
| DE | 29.0 | 3.5 | 32 |

### October 2026

The single largest RTT contributor is **AS2018**, adding a mean of **6.8 ms** per traceroute (49.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 6.8 | 1.6 | 49.7% | 11,314 |
| [AS37457](https://asrank.caida.org/asns/37457) | 2.6 | 1.3 | 7.7% | 4,212 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.4 | 11.2 | 49.4% | 2,806 |
| [AS328471](https://asrank.caida.org/asns/328471) | 1.1 | 0.0 | 4.7% | 2,400 |
| [AS37223](https://asrank.caida.org/asns/37223) | 1.3 | 1.3 | 5.8% | 2,100 |
| [AS16637](https://asrank.caida.org/asns/16637) | 11.1 | 8.5 | 66.3% | 1,637 |
| [AS5713](https://asrank.caida.org/asns/5713) | 17.4 | 11.6 | 47.1% | 602 |
| [AS15169](https://asrank.caida.org/asns/15169) | 9.6 | 2.4 | 36.6% | 363 |
| [AS329237](https://asrank.caida.org/asns/329237) | 0.0 | 0.0 | 0.0% | 336 |
| [AS327693](https://asrank.caida.org/asns/327693) | 7.8 | 1.0 | 30.7% | 219 |

By country, **ZA** contributes the most to RTT with a mean of 3.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.2 | 0.5 | 50,279 |
| MZ | 1.3 | 1.3 | 2,100 |
| MU | 11.5 | 9.3 | 1,283 |
| GB | 12.7 | 0.1 | 83 |
| US | 0.5 | 0.1 | 56 |
| MW | 22.3 | 21.0 | 34 |
| us | 88.8 | 106.0 | 28 |
| DE | 0.5 | 0.2 | 15 |

### November 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.1 ms** per traceroute (42.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.1 | 1.0 | 42.9% | 23,134 |
| [AS37457](https://asrank.caida.org/asns/37457) | 6.7 | 1.7 | 18.1% | 8,458 |
| [AS36994](https://asrank.caida.org/asns/36994) | 11.2 | 1.6 | 118.0% | 5,291 |
| [AS16637](https://asrank.caida.org/asns/16637) | 11.7 | 9.1 | 82.6% | 3,019 |
| [AS328471](https://asrank.caida.org/asns/328471) | 3.3 | 0.3 | 14.2% | 2,577 |
| [AS327693](https://asrank.caida.org/asns/327693) | 1.0 | 0.0 | 2.2% | 1,873 |
| [AS5713](https://asrank.caida.org/asns/5713) | 28.4 | 25.5 | 70.4% | 1,174 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.0 | 1.5 | 26.4% | 786 |
| [AS30844](https://asrank.caida.org/asns/30844) | 23.8 | 22.4 | 57.0% | 755 |
| [AS36937](https://asrank.caida.org/asns/36937) | 93.1 | 4.7 | 230.6% | 747 |

By country, **ZA** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 5.2 | 0.6 | 105,794 |
| US | 47.1 | 11.6 | 877 |
| FR | 12.3 | 2.7 | 437 |
| MG | 3.7 | 0.4 | 382 |
| us | 1.6 | 0.2 | 191 |
| DE | 59.1 | 13.8 | 104 |
| GB | 28.0 | 0.6 | 43 |
| KE | 8.1 | 0.4 | 35 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|

### IXP Crossing

- **January 2025:** 0.0% (0 / 0)
- **February 2025:** 0.0% (0 / 0)

