# Zambia School Traceroute Analysis Results

**Country:** Zambia (ZM)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 205 | 1,430 | 3,448 | 2,207 | 1,977 | 856 | 1,459 | 1,346 | 1,895 | 1,260 | 1,623 | 1,313 | 1,235 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 205 (100.0%) | 1,430 (100.0%) | 3,448 (100.0%) | 2,207 (100.0%) | 1,977 (100.0%) | 856 (100.0%) | 1,459 (100.0%) | 1,346 (100.0%) | 1,895 (100.0%) | 1,260 (100.0%) | 1,623 (100.0%) | 1,313 (100.0%) | 1,235 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 205 | 1,430 | 3,448 | 2,207 | 1,977 | 856 | 1,459 | 1,346 | 1,895 | 1,260 | 1,623 | 1,313 | 1,235 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52 | 446 | 597 | 674 | 569 | 351 | 586 | 487 | 509 | 365 | 514 | 471 | 493 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 3 | 0 | 0 | 0 | 7 | 0 | 31 | 16 | 45 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1,760 | 425 | 315 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 3 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 744 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 107 | 1,865 | 544 | 409 | 105 | 133 | 184 | 703 | 568 | 442 | 89 | 160 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2025-11-02 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

3 school tests (0.2%) in November 2026 are from schools GIGA lists in Zambia that geolocation places elsewhere (RO 3). They are counted here.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **April 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-04, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **May 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-05, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **June 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-06, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **July 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-07, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **September 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-09, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

> **October 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-10, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 299 | 92 | 5 | -- | -- | -- | -- | -- | 13 | 10 | 28 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 8.7% | 4.2% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.8% | 2.3% |
| ams11 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 310 | 91 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 9.0% | 4.1% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 392 | 109 | 16 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 11.4% | 4.9% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| chs02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| chs396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 202 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 5.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cmh396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| doh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 53 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 1.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dub01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 187 | 1,302 | 1,451 | 1,528 | 1,505 | 788 | 1,248 | 1,231 | 1,570 | 1,038 | 1,341 | 1,127 | 1,003 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 91.2% | 91.0% | 42.1% | 69.2% | 76.1% | 92.1% | 85.5% | 91.5% | 82.8% | 82.4% | 82.6% | 85.8% | 81.2% |
| jnb02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 81 | 176 | 177 | 143 | 57 | 160 | 73 | 20 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2.0% | 5.7% | 5.1% | 8.0% | 7.2% | 6.7% | 11.0% | 5.4% | 1.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 241 | 171 | 199 | 114 | 130 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 12.7% | 13.6% | 12.3% | 8.7% | 10.5% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 40 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 37 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 1.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 37 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 1.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mpm02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 14 | 47 | 61 | 77 | 14 | 11 | 51 | 42 | 64 | 51 | 55 | 53 | 21 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6.8% | 3.3% | 1.8% | 3.5% | 0.7% | 1.3% | 3.5% | 3.1% | 3.4% | 4.0% | 3.4% | 4.0% | 1.7% |
| nbo01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 9 | 49 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.7% | 4.0% |
| sof01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 59 | 130 | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 2.7% | 6.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% |
| sof02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 60 | 158 | -- | -- | -- | -- | -- | 1 | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 2.7% | 8.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.1% |
| svg01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 185 | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 5.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% |
| tlv02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tnr01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| zrh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 159 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 4.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 157 | 44 | 1,106 | 374 | 1,349 | 509 | 1,485 | 594 | 1,475 | 522 | 738 | 324 | 1,357 | 563 | 1,142 | 455 | 1,425 | 464 | 856 | 328 | 1,068 | 406 | 1,064 | 414 | 916 | 384 |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 637 | 5 | 100 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS208172](https://asrank.caida.org/asns/208172) | Proton AG | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 422 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 35 | 4 | 281 | 53 | 253 | 53 | 180 | 37 | 118 | 24 | 96 | 18 | 95 | 19 | 154 | 22 | 419 | 36 | 383 | 31 | 417 | 66 | 99 | 29 | 182 | 43 |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 360 | 4 | 112 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 119 | 1 | 288 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | 3 | 1 |
| [AS199218](https://asrank.caida.org/asns/199218) | SAS Neo Services | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 223 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 118 | 1 | 94 | 1 | 27 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company Ltd a. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 4 | 40 | 17 | 86 | 20 | 100 | 34 | 54 | 14 | 21 | 8 | 7 | 4 | 40 | 9 | 43 | 6 | 5 | 2 | 39 | 8 | 57 | 7 | 46 | 19 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | 1 | 1 | 3 | 1 | -- | -- | -- | -- | -- | -- | 8 | 3 | -- | -- | 35 | 28 | 16 | 16 | 56 | 42 |
| [AS37532](https://asrank.caida.org/asns/37532) | Zambia Research and Education Network (. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | 13 | 1 | 33 | 2 | 20 | 2 |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | 3 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | 27 | 1 | 18 | 1 | -- | -- |
| [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 13 | 1 | 15 | 1 | 9 | 1 |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 1 | 3 | 1 | 1 | 1 | -- | -- | 10 | 1 | -- | -- | 7 | 1 | 9 | 1 | 11 | 1 | 3 | 1 |
| [AS329444](https://asrank.caida.org/asns/329444) | BEELINE TELECOMS LIMITED | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### October 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 15 autonomous systems connected by 17 observed edges, built from 58 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 36 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 17 | 58 |
| AS-city | 36 | 44 | 204 |
- IXP nodes in AS-city graph: **2**

### December 2025

The AS-level graph for this period contains 18 autonomous systems connected by 29 observed edges, built from 349 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 50 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 29 | 349 |
| AS-city | 50 | 81 | 1,362 |
- IXP nodes in AS-city graph: **4**

### January 2026

The AS-level graph for this period contains 36 autonomous systems connected by 64 observed edges, built from 1,587 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 243 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 36 | 64 | 1,587 |
| AS-city | 243 | 359 | 2,764 |
- IXP nodes in AS-city graph: **8**

### February 2026

The AS-level graph for this period contains 37 autonomous systems connected by 60 observed edges, built from 676 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 175 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 60 | 676 |
| AS-city | 175 | 241 | 1,954 |
- IXP nodes in AS-city graph: **8**

### March 2026

The AS-level graph for this period contains 28 autonomous systems connected by 35 observed edges, built from 497 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 114 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 35 | 497 |
| AS-city | 114 | 153 | 1,820 |
- IXP nodes in AS-city graph: **5**

### April 2026

The AS-level graph for this period contains 17 autonomous systems connected by 22 observed edges, built from 128 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 37 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 22 | 128 |
| AS-city | 37 | 44 | 800 |
- IXP nodes in AS-city graph: **2**

### May 2026

The AS-level graph for this period contains 19 autonomous systems connected by 27 observed edges, built from 179 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 42 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 27 | 179 |
| AS-city | 42 | 57 | 1,301 |
- IXP nodes in AS-city graph: **2**

### June 2026

The AS-level graph for this period contains 19 autonomous systems connected by 28 observed edges, built from 255 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 48 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 28 | 255 |
| AS-city | 48 | 68 | 1,282 |
- IXP nodes in AS-city graph: **2**

### July 2026

The AS-level graph for this period contains 18 autonomous systems connected by 33 observed edges, built from 521 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 33 | 521 |
| AS-city | 68 | 112 | 1,741 |
- IXP nodes in AS-city graph: **4**

### August 2026

The AS-level graph for this period contains 20 autonomous systems connected by 31 observed edges, built from 430 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 31 | 430 |
| AS-city | 68 | 95 | 1,125 |
- IXP nodes in AS-city graph: **2**

### September 2026

The AS-level graph for this period contains 33 autonomous systems connected by 55 observed edges, built from 584 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 123 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 55 | 584 |
| AS-city | 123 | 178 | 1,483 |
- IXP nodes in AS-city graph: **4**

### October 2026

The AS-level graph for this period contains 28 autonomous systems connected by 49 observed edges, built from 289 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 105 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 49 | 289 |
| AS-city | 105 | 148 | 1,217 |
- IXP nodes in AS-city graph: **5**

### November 2026

The AS-level graph for this period contains 33 autonomous systems connected by 63 observed edges, built from 893 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 134 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 63 | 893 |
| AS-city | 134 | 218 | 1,128 |
- IXP nodes in AS-city graph: **5**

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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### October 2025

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **4.5 IP hops** and cross **1.4 autonomous systems** on average. The mean geographic path distance is 1,448 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.5 / 4.0 | 4.5 / 4.0 |
| **AS Path Length** | 1.4 / 1.0 | 1.4 / 1.0 |
| **Geographic Distance (km)** | 1448.0 / 1220.8 | 1448.0 / 1220.8 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **4.6 IP hops** and cross **1.3 autonomous systems** on average. The mean geographic path distance is 1,593 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.6 / 4.0 | 4.6 / 4.0 |
| **AS Path Length** | 1.3 / 1.0 | 1.3 / 1.0 |
| **Geographic Distance (km)** | 1593.1 / 1220.8 | 1593.1 / 1220.8 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.6 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 2,667 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.6 / 4.0 | 5.6 / 4.0 |
| **AS Path Length** | 1.7 / 1.0 | 1.7 / 1.0 |
| **Geographic Distance (km)** | 2666.9 / 1220.8 | 2666.9 / 1220.8 |
| **Countries Traversed** | 1.6 / 1.0 | 1.6 / 1.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **4.6 IP hops** and cross **1.4 autonomous systems** on average. The mean geographic path distance is 1,949 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.6 / 4.0 | 4.6 / 4.0 |
| **AS Path Length** | 1.4 / 1.0 | 1.4 / 1.0 |
| **Geographic Distance (km)** | 1948.6 / 1220.8 | 1948.6 / 1220.8 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **4.4 IP hops** and cross **1.3 autonomous systems** on average. The mean geographic path distance is 1,404 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.4 / 4.0 | 4.4 / 4.0 |
| **AS Path Length** | 1.3 / 1.0 | 1.3 / 1.0 |
| **Geographic Distance (km)** | 1404.0 / 1220.8 | 1404.0 / 1220.8 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **4.0 IP hops** and cross **1.2 autonomous systems** on average. The mean geographic path distance is 1,333 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.0 / 4.0 | 4.0 / 4.0 |
| **AS Path Length** | 1.2 / 1.0 | 1.2 / 1.0 |
| **Geographic Distance (km)** | 1332.7 / 1220.8 | 1332.7 / 1220.8 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **3.9 IP hops** and cross **1.2 autonomous systems** on average. The mean geographic path distance is 1,287 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 3.9 / 4.0 | 3.9 / 4.0 |
| **AS Path Length** | 1.2 / 1.0 | 1.2 / 1.0 |
| **Geographic Distance (km)** | 1287.4 / 1220.8 | 1287.4 / 1220.8 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **4.2 IP hops** and cross **1.3 autonomous systems** on average. The mean geographic path distance is 1,317 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.2 / 4.0 | 4.2 / 4.0 |
| **AS Path Length** | 1.3 / 1.0 | 1.3 / 1.0 |
| **Geographic Distance (km)** | 1316.5 / 1220.8 | 1316.5 / 1220.8 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **4.1 IP hops** and cross **1.4 autonomous systems** on average. The mean geographic path distance is 1,409 km (median 1,221 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.1 / 4.0 | 4.1 / 4.0 |
| **AS Path Length** | 1.4 / 1.0 | 1.4 / 1.0 |
| **Geographic Distance (km)** | 1409.1 / 1220.8 | 1409.1 / 1220.8 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **4.7 IP hops** and cross **1.5 autonomous systems** on average. The mean geographic path distance is 1,399 km (median 1,222 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.7 / 4.0 | 4.7 / 4.0 |
| **AS Path Length** | 1.5 / 1.0 | 1.5 / 1.0 |
| **Geographic Distance (km)** | 1399.3 / 1222.1 | 1399.3 / 1222.1 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 1,801 km (median 1,482 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.1 / 4.0 | 5.1 / 4.0 |
| **AS Path Length** | 1.7 / 1.0 | 1.7 / 1.0 |
| **Geographic Distance (km)** | 1800.5 / 1481.9 | 1800.5 / 1481.9 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **4.2 IP hops** and cross **1.5 autonomous systems** on average. The mean geographic path distance is 1,960 km (median 1,495 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.2 / 3.0 | 4.2 / 3.0 |
| **AS Path Length** | 1.5 / 1.0 | 1.5 / 1.0 |
| **Geographic Distance (km)** | 1959.6 / 1495.3 | 1959.6 / 1495.3 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **6.6 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 3,256 km (median 3,575 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.6 / 6.0 | 6.6 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 3256.0 / 3574.9 | 3256.0 / 3574.9 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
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

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### October 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### November 2025

The low crossing rate ($f_{\text{IXP}} = 51 / 205 = 24.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 24.9% of tests cross at least one IXP (51 / 205)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 21.9% | 0.22 | 187 |
| jnb02 | 0.0% | 0.00 | 4 |
| mpm02 | 71.4% | 0.71 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **100.0%** | 13 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (61.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.5%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **88.6%** | 35 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.7%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 4.5% | 157 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 41 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 10 | ZA | jnb01 |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 329 / 1,430 = 23.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 23.0% of tests cross at least one IXP (329 / 1,430)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 22.2% | 0.22 | 1,302 |
| jnb02 | 0.0% | 0.00 | 81 |
| mpm02 | 85.1% | 0.85 | 47 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | **100.0%** | 2 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **97.5%** | 40 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (67.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (30.0%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **89.0%** | 281 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (54.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (23.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.4%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (5.0%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 3.3% | 1,106 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 201 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 69 | ZA | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 45 | ZA | jnb01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 14 | GB | jnb01 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 644 / 3,448 = 18.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 18.7% of tests cross at least one IXP (644 / 3,448)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 299 |
| ams11 | 0.0% | 0.00 | 13 |
| ams15830 | 100.0% | 1.00 | 310 |
| ams396982 | 0.0% | 0.00 | 392 |
| arn02 | 0.0% | 0.00 | 2 |
| arn03 | 0.0% | 0.00 | 2 |
| arn04 | 0.0% | 0.00 | 2 |
| arn396982 | 0.0% | 0.00 | 6 |
| chs02 | 0.0% | 0.00 | 4 |
| chs396982 | 0.0% | 0.00 | 202 |
| cmh396982 | 0.0% | 0.00 | 4 |
| doh02 | 0.0% | 0.00 | 53 |
| jnb01 | 19.2% | 0.19 | 1,451 |
| jnb02 | 0.6% | 0.01 | 176 |
| mia02 | 0.0% | 0.00 | 40 |
| mia04 | 0.0% | 0.00 | 37 |
| mia05 | 0.0% | 0.00 | 37 |
| mil05 | 0.0% | 0.00 | 5 |
| mil07 | 0.0% | 0.00 | 3 |
| mpm02 | 88.5% | 0.89 | 61 |
| svg01 | 0.0% | 0.00 | 185 |
| tlv02 | 0.0% | 0.00 | 5 |
| zrh02 | 0.0% | 0.00 | 159 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **87.2%** | 86 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (51.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (25.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (10.5%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **82.6%** | 253 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (50.2%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (17.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (14.2%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.4%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | 38.1% | 118 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (38.1%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 30.3% | 360 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (16.1%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (14.2%) |
| [AS199218](https://asrank.caida.org/asns/199218) | SAS Neo Services | 18.4% | 223 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (18.4%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 18.1% | 637 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (18.1%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 3.7% | 1,349 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.7%) |
| [AS208172](https://asrank.caida.org/asns/208172) | Proton AG | 0.0% | 422 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 221 | ZA | jnb01, mpm02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 145 | NL | ams15830, jnb01 |
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 115 | NL | ams15830 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 51 | NL | ams15830 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 45 | GB | jnb01, jnb02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 36 | ZA | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 22 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 9 | ZA | jnb01 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 413 / 2,207 = 18.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 18.7% of tests cross at least one IXP (413 / 2,207)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 92 |
| ams11 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 91 |
| ams396982 | 0.0% | 0.00 | 109 |
| dub01 | 0.0% | 0.00 | 13 |
| jnb01 | 16.8% | 0.17 | 1,528 |
| jnb02 | 0.6% | 0.01 | 177 |
| mpm02 | 84.4% | 0.84 | 77 |
| sof01 | 0.0% | 0.00 | 59 |
| sof02 | 0.0% | 0.00 | 60 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (80.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (20.0%) |
| [AS329444](https://asrank.caida.org/asns/329444) | BEELINE TELECOMS LIMITED | **100.0%** | 6 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (16.7%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **90.0%** | 180 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (78.9%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (5.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (5.0%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.6%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **87.0%** | 100 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (39.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (9.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.0%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | 31.9% | 94 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (31.9%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 29.5% | 112 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (29.5%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 28.0% | 100 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (28.0%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 3.8% | 1,485 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.8%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 119 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 249 | ZA | jnb01, mpm02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 64 | NL | ams15830, jnb01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 39 | ZA | jnb01 |
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 28 | NL | ams15830 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 13 | ZA | jnb01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 10 | GB | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 9 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | jnb02 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 203 / 1,977 = 10.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 10.3% of tests cross at least one IXP (203 / 1,977)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 5 |
| ams15830 | 100.0% | 1.00 | 6 |
| ams396982 | 0.0% | 0.00 | 16 |
| jnb01 | 12.2% | 0.12 | 1,505 |
| jnb02 | 0.0% | 0.00 | 143 |
| mpm02 | 100.0% | 1.00 | 14 |
| sof01 | 0.0% | 0.00 | 130 |
| sof02 | 0.0% | 0.00 | 158 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 3 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **100.0%** | 118 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (99.2%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.8%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **96.3%** | 54 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (66.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (24.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.6%) |
| [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | **83.3%** | 6 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.3%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | 22.2% | 27 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (22.2%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 0.9% | 1,475 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.9%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 288 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 144 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 36 | ZA | jnb01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 13 | ZA | jnb01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 7 | NL | ams15830, jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 3 | ZA | jnb01 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 127 / 856 = 14.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 14.8% of tests cross at least one IXP (127 / 856)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 14.7% | 0.15 | 788 |
| jnb02 | 0.0% | 0.00 | 57 |
| mpm02 | 100.0% | 1.00 | 11 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **100.0%** | 21 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (81.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (19.0%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **99.0%** | 96 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (99.0%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 1.4% | 738 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 110 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 17 | ZA | jnb01 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 132 / 1,459 = 9.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 9.0% of tests cross at least one IXP (132 / 1,459)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 10.1% | 0.10 | 1,248 |
| jnb02 | 0.0% | 0.00 | 160 |
| mpm02 | 11.8% | 0.12 | 51 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **85.7%** | 7 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (85.7%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **85.3%** | 95 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.3%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 3.3% | 1,357 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 126 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6 | ZA | jnb01 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 204 / 1,346 = 15.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 15.2% of tests cross at least one IXP (204 / 1,346)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 16.6% | 0.17 | 1,231 |
| jnb02 | 0.0% | 0.00 | 73 |
| mpm02 | 0.0% | 0.00 | 42 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **87.0%** | 154 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.0%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **80.0%** | 40 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (60.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (20.0%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 2.5% | 1,142 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 196 | ZA | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 8 | ZA | jnb01 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 374 / 1,895 = 19.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 19.7% of tests cross at least one IXP (374 / 1,895)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 22.2% | 0.22 | 1,570 |
| jnb02 | 0.0% | 0.00 | 20 |
| jnb03 | 0.8% | 0.01 | 241 |
| mpm02 | 35.9% | 0.36 | 64 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.5%** | 8 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (75.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (12.5%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **81.4%** | 43 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (58.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (23.3%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **75.7%** | 419 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (75.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 1.1% | 1,425 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 355 | ZA | jnb01, jnb03, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 12 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 6 | ZA | jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1 | ZA | jnb01 |

### August 2026

With a crossing rate of $f_{\text{IXP}} = 394 / 1,260 = 31.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 31.3% of tests cross at least one IXP (394 / 1,260)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 33.0% | 0.33 | 1,038 |
| jnb03 | 0.0% | 0.00 | 171 |
| mpm02 | 100.0% | 1.00 | 51 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37532](https://asrank.caida.org/asns/37532) | Zambia Research and Education Netw. | **100.0%** | 5 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **100.0%** | 7 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **89.0%** | 383 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.5%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | 40.0% | 5 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (40.0%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 4.1% | 856 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 392 | ZA | jnb01, mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 2 | GB | jnb01 |

### September 2026

With a crossing rate of $f_{\text{IXP}} = 498 / 1,623 = 30.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 30.7% of tests cross at least one IXP (498 / 1,623)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 13 |
| jnb01 | 32.5% | 0.33 | 1,341 |
| jnb03 | 0.5% | 0.01 | 199 |
| mpm02 | 100.0% | 1.00 | 55 |
| nbo01 | 46.2% | 0.46 | 13 |
| sof02 | 0.0% | 0.00 | 1 |
| svg01 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | **92.6%** | 27 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (92.6%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **92.3%** | 39 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (79.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (12.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **91.4%** | 35 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.9%) |
| [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | **84.6%** | 13 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (7.7%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **81.8%** | 417 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (81.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS37532](https://asrank.caida.org/asns/37532) | Zambia Research and Education Netw. | **76.9%** | 13 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.9%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **66.7%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (66.7%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 3.5% | 1,068 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.5%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 1 | -- |
| [AS208172](https://asrank.caida.org/asns/208172) | Proton AG | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 489 | ZA | jnb01, jnb03, mpm02, nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 7 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1 | ZA | mpm02 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 254 / 1,313 = 19.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 19.3% of tests cross at least one IXP (254 / 1,313)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 10 |
| jnb01 | 17.3% | 0.17 | 1,127 |
| jnb03 | 3.5% | 0.04 | 114 |
| mpm02 | 98.1% | 0.98 | 53 |
| nbo01 | 33.3% | 0.33 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | **94.4%** | 18 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (94.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **93.8%** | 16 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (93.8%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **89.5%** | 57 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (3.5%) |
| [AS37532](https://asrank.caida.org/asns/37532) | Zambia Research and Education Netw. | **84.8%** | 33 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.8%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **81.8%** | 11 | [JINX](https://www.peeringdb.com/search?q=JINX) (63.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.2%) |
| [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | **80.0%** | 15 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (80.0%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **78.8%** | 99 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (78.8%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | 4.1% | 1,064 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.4%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 238 | ZA | jnb01, jnb03, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 7 | ZA | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6 | ZA | jnb01, mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 2 | GB | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1 | KE | nbo01 |

### November 2026

With a crossing rate of $f_{\text{IXP}} = 825 / 1,235 = 66.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 66.8% of tests cross at least one IXP (825 / 1,235)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 3.6% | 0.04 | 28 |
| jnb01 | 76.6% | 0.77 | 1,003 |
| jnb03 | 0.0% | 0.00 | 130 |
| mpm02 | 100.0% | 1.00 | 21 |
| nbo01 | 69.4% | 0.69 | 49 |
| sof01 | 0.0% | 0.00 | 2 |
| sof02 | 0.0% | 0.00 | 1 |
| tnr01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37532](https://asrank.caida.org/asns/37532) | Zambia Research and Education Netw. | **90.0%** | 20 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **89.3%** | 56 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.3%) |
| [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | **88.9%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (77.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (11.1%) |
| [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Company . | **84.8%** | 46 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (60.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (21.7%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (2.2%) |
| [AS36962](https://asrank.caida.org/asns/36962) | MTN Zambia | **76.4%** | 182 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (75.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS328570](https://asrank.caida.org/asns/328570) | Fibrecom Limited | **66.7%** | 3 | [JINX](https://www.peeringdb.com/search?q=JINX) (66.7%) |
| [AS37287](https://asrank.caida.org/asns/37287) | Zain Zambia PLC | **62.1%** | 916 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (58.1%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.9%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 543 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 258 | ZA | ams05, jnb01, mpm02, nbo01, tnr01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 20 | KE | nbo01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 3 | ZA | jnb01, mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | nbo01 |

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


### October 2025


### November 2025

By IP geolocation, **ZA** is the most common transit country (6.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 6.8% | 14 |
| NA | 3.9% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 6.8% | 14 |
| MW | 5.9% | 12 |
| NA | 3.9% | 8 |
| GB | 2.9% | 6 |
| US | 2.0% | 4 |

### December 2025

By IP geolocation, **ZA** is the most common transit country (3.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 3.3% | 47 |
| NA | 2.0% | 28 |
| ZW | 1.2% | 17 |
| GB | 1.2% | 17 |
| NL | 1.0% | 14 |
| PT | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 5.7% | 82 |
| GB | 5.6% | 80 |
| ZA | 3.3% | 47 |
| MU | 2.8% | 40 |
| NA | 2.0% | 28 |
| MW | 0.6% | 9 |

### January 2026

By IP geolocation, **US** is the most common transit country (9.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 9.0% | 311 |
| CZ | 8.8% | 304 |
| NO | 6.9% | 237 |
| GB | 6.6% | 227 |
| SE | 4.2% | 145 |
| DE | 4.1% | 143 |
| NL | 2.3% | 79 |
| FR | 1.8% | 62 |
| ZA | 1.8% | 61 |
| NA | 0.7% | 24 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 24.1% | 830 |
| CH | 11.8% | 406 |
| SE | 8.9% | 308 |
| EU | 8.9% | 306 |
| GB | 5.8% | 201 |
| MU | 3.0% | 102 |
| ZA | 1.8% | 61 |
| NA | 0.7% | 25 |

### February 2026

By IP geolocation, **RO** is the most common transit country (5.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 5.4% | 119 |
| US | 4.3% | 94 |
| ZA | 3.4% | 76 |
| AT | 2.7% | 60 |
| GB | 2.4% | 52 |
| CZ | 1.1% | 25 |
| NL | 1.1% | 24 |
| DE | 0.9% | 20 |
| NA | 0.8% | 17 |
| ZW | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 18.8% | 414 |
| RO | 5.3% | 118 |
| MU | 4.6% | 102 |
| EU | 4.2% | 92 |
| GB | 3.7% | 81 |
| ZA | 3.4% | 76 |
| SE | 2.7% | 60 |
| MW | 1.9% | 43 |
| NA | 0.8% | 17 |
| NL | 0.6% | 13 |

### March 2026

By IP geolocation, **RO** is the most common transit country (14.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 14.6% | 288 |
| AT | 8.0% | 158 |
| NA | 1.9% | 37 |
| ZA | 0.7% | 14 |
| US | 0.5% | 9 |
| ZW | 0.3% | 5 |
| DE | 0.2% | 4 |
| GB | 0.1% | 1 |
| NL | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 14.5% | 287 |
| US | 14.0% | 277 |
| SE | 8.0% | 158 |
| NA | 1.9% | 37 |
| GB | 1.4% | 27 |
| MW | 0.9% | 17 |
| ZA | 0.7% | 14 |
| MU | 0.7% | 14 |
| EU | 0.3% | 5 |
| BW | 0.1% | 2 |

### April 2026

By IP geolocation, **NA** is the most common transit country (2.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| NA | 2.0% | 17 |
| ZA | 1.3% | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 6.7% | 57 |
| NA | 2.0% | 17 |
| MW | 1.6% | 14 |
| ZA | 1.3% | 11 |
| GB | 0.5% | 4 |
| BW | 0.1% | 1 |

### May 2026

By IP geolocation, **ZA** is the most common transit country (3.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 3.5% | 51 |
| NA | 0.5% | 7 |
| ZW | 0.4% | 6 |
| US | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 11.0% | 161 |
| ZA | 3.5% | 51 |
| MW | 2.7% | 39 |
| GB | 1.2% | 18 |
| NA | 0.5% | 7 |
| MU | 0.4% | 6 |
| RW | 0.4% | 6 |

### June 2026

By IP geolocation, **ZA** is the most common transit country (3.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 3.1% | 42 |
| ZW | 1.9% | 25 |
| NA | 0.2% | 3 |
| KE | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 5.4% | 73 |
| GB | 4.5% | 61 |
| ZA | 3.1% | 42 |
| MW | 2.7% | 36 |
| MU | 1.2% | 16 |
| NA | 0.8% | 11 |
| BW | 0.7% | 10 |

### July 2026

By IP geolocation, **ZA** is the most common transit country (3.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 3.1% | 59 |
| ZW | 1.5% | 29 |
| KE | 0.5% | 10 |
| US | 0.4% | 7 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 14.1% | 268 |
| MU | 6.3% | 119 |
| GB | 3.7% | 71 |
| ZA | 3.1% | 59 |
| MW | 2.1% | 40 |
| NA | 0.5% | 10 |

### August 2026

By IP geolocation, **ZA** is the most common transit country (4.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 4.0% | 51 |
| ZW | 3.2% | 40 |
| BW | 0.6% | 7 |
| MW | 0.2% | 2 |
| GB | 0.2% | 2 |
| NL | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 6.7% | 84 |
| ZA | 4.0% | 51 |
| US | 3.8% | 48 |
| MW | 3.3% | 42 |
| MU | 3.0% | 38 |
| BW | 0.6% | 7 |
| NA | 0.2% | 2 |

### September 2026

By IP geolocation, **ZA** is the most common transit country (4.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 4.6% | 75 |
| ZW | 2.3% | 38 |
| US | 0.9% | 14 |
| GB | 0.4% | 7 |
| PT | 0.4% | 7 |
| ES | 0.4% | 7 |
| FR | 0.4% | 6 |
| BW | 0.2% | 4 |
| SE | 0.1% | 1 |
| DE | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 15.3% | 248 |
| US | 12.6% | 204 |
| MU | 6.3% | 102 |
| ZA | 4.2% | 68 |
| MW | 2.6% | 43 |
| EU | 0.8% | 13 |
| BW | 0.6% | 9 |
| NA | 0.4% | 6 |
| SE | 0.1% | 2 |
| CH | 0.1% | 1 |

### October 2026

By IP geolocation, **ZA** is the most common transit country (5.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 5.4% | 71 |
| US | 1.3% | 17 |
| BW | 0.8% | 10 |
| PT | 0.5% | 7 |
| GB | 0.5% | 6 |
| FR | 0.5% | 6 |
| MW | 0.4% | 5 |
| KE | 0.3% | 4 |
| NA | 0.2% | 3 |
| NL | 0.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 9.3% | 122 |
| GB | 8.2% | 108 |
| MU | 8.1% | 106 |
| ZA | 4.0% | 52 |
| MW | 2.7% | 35 |
| BW | 0.8% | 11 |
| EU | 0.8% | 10 |
| RW | 0.3% | 4 |
| FR | 0.3% | 4 |
| NA | 0.2% | 3 |

### November 2026

By IP geolocation, **ZA** is the most common transit country (7.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 7.4% | 91 |
| ZW | 2.3% | 28 |
| GB | 1.9% | 24 |
| NA | 0.9% | 11 |
| KE | 0.6% | 8 |
| FR | 0.6% | 8 |
| MW | 0.5% | 6 |
| PT | 0.3% | 4 |
| NL | 0.2% | 3 |
| ES | 0.2% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RW | 43.1% | 532 |
| GB | 12.0% | 148 |
| MU | 10.1% | 125 |
| US | 7.7% | 95 |
| ZA | 3.4% | 42 |
| EU | 2.3% | 28 |
| MW | 1.9% | 23 |
| NA | 1.2% | 15 |
| FR | 0.5% | 6 |
| SE | 0.4% | 5 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from ZM is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### November 2025

205 of 205 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 89.3% | 183 |
| `ZM -> ZA -> MZ` | 6.8% | 14 |
| `ZM -> NA -> ZA` | 3.9% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 96.1% | 197 |
| ZA → MZ | 6.8% | 14 |
| ZM → NA | 3.9% | 8 |
| NA → ZA | 3.9% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 205 | 2 | ZM (96%) *(first hop)* | -- |
| MZ | 14 | 1 | ZA (100%) **gated** | ZA |
| NA | 8 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

1,430 of 1,430 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 92.3% | 1,320 |
| `ZM -> ZA -> MZ` | 3.3% | 47 |
| `ZM -> NA -> ZA` | 2.0% | 28 |
| `ZM -> ZW -> ZA` | 1.2% | 17 |
| `ZM -> GB -> NL -> ZA` | 1.0% | 14 |
| `ZM -> GB -> ZA` | 0.2% | 3 |
| `ZM -> PT -> ZA` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 95.6% | 1,367 |
| ZA → MZ | 3.3% | 47 |
| ZM → NA | 2.0% | 28 |
| NA → ZA | 2.0% | 28 |
| ZM → ZW | 1.2% | 17 |
| ZW → ZA | 1.2% | 17 |
| ZM → GB | 1.2% | 17 |
| GB → NL | 1.0% | 14 |
| NL → ZA | 1.0% | 14 |
| GB → ZA | 0.2% | 3 |
| ZM → PT | 0.1% | 1 |
| PT → ZA | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,430 | 6 | ZM (96%) *(first hop)* | -- |
| MZ | 47 | 1 | ZA (100%) **gated** | ZA |
| NA | 28 | 1 | ZM (100%) *(first hop)* | -- |
| ZW | 17 | 1 | ZM (100%) *(first hop)* | -- |
| GB | 17 | 1 | ZM (100%) *(first hop)* | -- |
| NL | 14 | 1 | GB (100%) **gated** | GB |
| PT | 1 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

3,436 of 3,448 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 44.9% | 1,544 |
| `ZM -> NL` | 16.5% | 566 |
| `ZM -> CZ -> US` | 5.8% | 200 |
| `ZM -> GB -> US -> NL` | 4.8% | 166 |
| `ZM -> US -> NL` | 4.2% | 144 |
| `ZM -> US` | 3.6% | 124 |
| `ZM -> NO` | 3.5% | 119 |
| `ZM -> CZ -> NL` | 3.0% | 104 |
| `ZM -> SE -> NO` | 1.9% | 66 |
| `ZM -> NO -> CH` | 1.7% | 60 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 46.7% | 1,604 |
| ZM → NL | 16.5% | 566 |
| ZM → NO | 10.4% | 356 |
| US → NL | 9.0% | 310 |
| ZM → CZ | 8.8% | 304 |
| ZM → US | 7.8% | 268 |
| ZM → GB | 6.4% | 220 |
| CZ → US | 5.8% | 200 |
| GB → US | 4.9% | 167 |
| CZ → NL | 3.0% | 104 |
| DE → CH | 2.9% | 99 |
| NO → SE | 2.6% | 89 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,688 | 6 | ZM (95%) *(first hop)* | -- |
| NL | 1,081 | 6 | ZM (52%) *(first hop)* | -- |
| US | 635 | 3 | ZM (42%) *(first hop)* | -- |
| NO | 422 | 2 | ZM (84%) *(first hop)* | -- |
| CZ | 304 | 1 | ZM (100%) *(first hop)* | -- |
| GB | 227 | 3 | ZM (97%) *(first hop)* | -- |
| CH | 159 | 2 | DE (62%) | NO |
| SE | 157 | 3 | NO (57%) | -- |
| DE | 143 | 5 | SE (55%) | -- |
| FR | 62 | 3 | NO (69%) | NO |
| MZ | 61 | 1 | ZA (100%) **gated** | ZA |
| QA | 53 | 1 | FR (100%) **gated** | FR, NO |

Gated relationships found: **MZ** behind **ZA** (100%), **QA** behind **FR** (100%), **IL** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

2,207 of 2,207 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 75.9% | 1,675 |
| `ZM -> NL` | 7.5% | 165 |
| `ZM -> ZA -> MZ` | 3.4% | 75 |
| `ZM -> US -> NL` | 2.9% | 63 |
| `ZM -> RO -> AT -> BG` | 2.7% | 60 |
| `ZM -> RO -> BG` | 2.7% | 59 |
| `ZM -> GB -> US -> NL` | 1.3% | 28 |
| `ZM -> DE -> NL` | 0.9% | 19 |
| `ZM -> CZ -> NL` | 0.8% | 18 |
| `ZM -> NA -> ZA` | 0.7% | 15 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 79.3% | 1,750 |
| ZM → NL | 8.1% | 178 |
| ZM → RO | 5.4% | 119 |
| US → NL | 4.1% | 91 |
| ZA → MZ | 3.4% | 76 |
| ZM → US | 2.9% | 65 |
| RO → AT | 2.7% | 60 |
| AT → BG | 2.7% | 60 |
| RO → BG | 2.7% | 59 |
| ZM → GB | 1.8% | 39 |
| GB → US | 1.3% | 28 |
| ZM → DE | 0.9% | 19 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,781 | 6 | ZM (98%) *(first hop)* | -- |
| NL | 317 | 5 | ZM (56%) *(first hop)* | -- |
| RO | 119 | 1 | ZM (100%) *(first hop)* | -- |
| BG | 119 | 2 | AT (50%) | RO |
| US | 94 | 3 | ZM (69%) *(first hop)* | -- |
| MZ | 77 | 2 | ZA (99%) **gated** | -- |
| AT | 60 | 1 | RO (100%) **gated** | RO |
| GB | 52 | 3 | ZM (75%) *(first hop)* | -- |
| CZ | 25 | 2 | ZM (72%) *(first hop)* | -- |
| DE | 20 | 2 | ZM (95%) *(first hop)* | -- |
| NA | 17 | 1 | ZM (100%) *(first hop)* | -- |
| IE | 13 | 1 | GB (100%) **gated** | GB, NL |

Gated relationships found: **MZ** behind **ZA** (99%), **AT** behind **RO** (100%), **IE** behind **GB** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

1,977 of 1,977 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 81.0% | 1,602 |
| `ZM -> RO -> AT -> BG` | 8.0% | 158 |
| `ZM -> RO -> BG` | 6.6% | 130 |
| `ZM -> NA -> ZA` | 1.9% | 37 |
| `ZM -> NL` | 0.9% | 17 |
| `ZM -> ZA -> MZ` | 0.7% | 14 |
| `ZM -> US -> NL` | 0.3% | 6 |
| `ZM -> ZW -> ZA` | 0.3% | 5 |
| `ZM -> DE -> NL` | 0.2% | 4 |
| `ZM -> US -> ZA` | 0.2% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 81.7% | 1,616 |
| ZM → RO | 14.6% | 288 |
| RO → AT | 8.0% | 158 |
| AT → BG | 8.0% | 158 |
| RO → BG | 6.6% | 130 |
| ZM → NA | 1.9% | 37 |
| NA → ZA | 1.9% | 37 |
| ZM → NL | 0.9% | 17 |
| ZA → MZ | 0.7% | 14 |
| ZM → US | 0.5% | 9 |
| US → NL | 0.3% | 6 |
| ZM → ZW | 0.3% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,662 | 5 | ZM (97%) *(first hop)* | -- |
| RO | 288 | 1 | ZM (100%) *(first hop)* | -- |
| BG | 288 | 2 | AT (55%) | RO |
| AT | 158 | 1 | RO (100%) **gated** | RO |
| NA | 37 | 1 | ZM (100%) *(first hop)* | -- |
| NL | 28 | 4 | ZM (61%) *(first hop)* | -- |
| MZ | 14 | 1 | ZA (100%) **gated** | ZA |
| US | 9 | 1 | ZM (100%) *(first hop)* | -- |
| ZW | 5 | 1 | ZM (100%) *(first hop)* | -- |
| DE | 4 | 1 | ZM (100%) *(first hop)* | -- |
| GB | 1 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **AT** behind **RO** (100%), **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

856 of 856 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 96.7% | 828 |
| `ZM -> NA -> ZA` | 2.0% | 17 |
| `ZM -> ZA -> MZ` | 1.3% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 98.0% | 839 |
| ZM → NA | 2.0% | 17 |
| NA → ZA | 2.0% | 17 |
| ZA → MZ | 1.3% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 856 | 2 | ZM (98%) *(first hop)* | -- |
| NA | 17 | 1 | ZM (100%) *(first hop)* | -- |
| MZ | 11 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

1,459 of 1,459 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 95.5% | 1,394 |
| `ZM -> ZA -> MZ` | 3.5% | 51 |
| `ZM -> NA -> ZA` | 0.5% | 7 |
| `ZM -> ZW -> ZA` | 0.4% | 6 |
| `ZM -> US -> ZA` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 99.0% | 1,445 |
| ZA → MZ | 3.5% | 51 |
| ZM → NA | 0.5% | 7 |
| NA → ZA | 0.5% | 7 |
| ZM → ZW | 0.4% | 6 |
| ZW → ZA | 0.4% | 6 |
| ZM → US | 0.1% | 1 |
| US → ZA | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,459 | 4 | ZM (99%) *(first hop)* | -- |
| MZ | 51 | 1 | ZA (100%) **gated** | ZA |
| NA | 7 | 1 | ZM (100%) *(first hop)* | -- |
| ZW | 6 | 1 | ZM (100%) *(first hop)* | -- |
| US | 1 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

1,346 of 1,346 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 94.8% | 1,276 |
| `ZM -> ZA -> MZ` | 3.1% | 42 |
| `ZM -> ZW -> ZA` | 1.7% | 23 |
| `ZM -> NA -> ZA` | 0.2% | 3 |
| `ZM -> ZW -> KE -> ZA` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 97.9% | 1,318 |
| ZA → MZ | 3.1% | 42 |
| ZM → ZW | 1.9% | 25 |
| ZW → ZA | 1.7% | 23 |
| ZM → NA | 0.2% | 3 |
| NA → ZA | 0.2% | 3 |
| ZW → KE | 0.1% | 2 |
| KE → ZA | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,346 | 4 | ZM (98%) *(first hop)* | -- |
| MZ | 42 | 1 | ZA (100%) **gated** | ZA |
| ZW | 25 | 1 | ZM (100%) *(first hop)* | -- |
| NA | 3 | 1 | ZM (100%) *(first hop)* | -- |
| KE | 2 | 1 | ZW (100%) **gated** | ZW |

Gated relationships found: **MZ** behind **ZA** (100%), **KE** behind **ZW** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

1,895 of 1,895 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 94.7% | 1,795 |
| `ZM -> ZA -> MZ` | 2.6% | 49 |
| `ZM -> ZW -> ZA` | 1.5% | 29 |
| `ZM -> KE -> ZA -> MZ` | 0.5% | 10 |
| `ZM -> US -> ZA` | 0.4% | 7 |
| `ZM -> MZ` | 0.3% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 97.3% | 1,844 |
| ZA → MZ | 3.1% | 59 |
| ZM → ZW | 1.5% | 29 |
| ZW → ZA | 1.5% | 29 |
| ZM → KE | 0.5% | 10 |
| KE → ZA | 0.5% | 10 |
| ZM → US | 0.4% | 7 |
| US → ZA | 0.4% | 7 |
| ZM → MZ | 0.3% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,890 | 4 | ZM (98%) *(first hop)* | -- |
| MZ | 64 | 2 | ZA (92%) **gated** | -- |
| ZW | 29 | 1 | ZM (100%) *(first hop)* | -- |
| KE | 10 | 1 | ZM (100%) *(first hop)* | -- |
| US | 7 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (92%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

1,137 of 1,260 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 91.3% | 1,038 |
| `ZM -> ZA -> MZ` | 4.2% | 48 |
| `ZM -> ZW -> ZA` | 3.3% | 37 |
| `ZM -> BW -> ZA` | 0.6% | 7 |
| `ZM -> ZW -> ZA -> MZ` | 0.3% | 3 |
| `ZM -> MW -> ZA` | 0.2% | 2 |
| `ZM -> GB -> NL -> ZA` | 0.1% | 1 |
| `ZM -> GB -> ZA` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 95.5% | 1,086 |
| ZA → MZ | 4.5% | 51 |
| ZM → ZW | 3.5% | 40 |
| ZW → ZA | 3.5% | 40 |
| ZM → BW | 0.6% | 7 |
| BW → ZA | 0.6% | 7 |
| ZM → MW | 0.2% | 2 |
| MW → ZA | 0.2% | 2 |
| ZM → GB | 0.2% | 2 |
| GB → NL | 0.1% | 1 |
| NL → ZA | 0.1% | 1 |
| GB → ZA | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,137 | 6 | ZM (96%) *(first hop)* | -- |
| MZ | 51 | 1 | ZA (100%) **gated** | ZA |
| ZW | 40 | 1 | ZM (100%) *(first hop)* | -- |
| BW | 7 | 1 | ZM (100%) *(first hop)* | -- |
| MW | 2 | 1 | ZM (100%) *(first hop)* | -- |
| GB | 2 | 1 | ZM (100%) *(first hop)* | -- |
| NL | 1 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **MZ** behind **ZA** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

1,584 of 1,623 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 91.7% | 1,452 |
| `ZM -> ZA -> MZ` | 3.1% | 49 |
| `ZM -> ZW -> ZA` | 2.1% | 33 |
| `ZM -> ZA -> KE` | 0.8% | 13 |
| `ZM -> US -> ZA` | 0.8% | 13 |
| `ZM -> GB -> NL` | 0.4% | 6 |
| `ZM -> ZW -> ZA -> MZ` | 0.3% | 4 |
| `ZM -> ZA -> ES -> PT -> FR -> NL` | 0.3% | 4 |
| `ZM -> BW -> ZA` | 0.2% | 3 |
| `ZM -> SE -> NO` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 96.0% | 1,521 |
| ZA → MZ | 3.3% | 53 |
| ZM → ZW | 2.4% | 38 |
| ZW → ZA | 2.4% | 38 |
| ZM → US | 0.9% | 14 |
| US → ZA | 0.9% | 14 |
| ZA → KE | 0.8% | 13 |
| GB → NL | 0.4% | 7 |
| ZM → GB | 0.4% | 6 |
| FR → NL | 0.4% | 6 |
| ZA → ES | 0.3% | 4 |
| ES → PT | 0.3% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,576 | 4 | ZM (97%) *(first hop)* | -- |
| MZ | 55 | 3 | ZA (96%) **gated** | ZA |
| ZW | 38 | 1 | ZM (100%) *(first hop)* | -- |
| US | 14 | 1 | ZM (100%) *(first hop)* | -- |
| KE | 13 | 1 | ZA (100%) **gated** | ZA |
| NL | 13 | 2 | GB (54%) | -- |
| GB | 7 | 2 | ZM (86%) *(first hop)* | -- |
| ES | 7 | 2 | ZA (57%) | ZA |
| PT | 7 | 2 | ES (57%) | ZA |
| FR | 6 | 2 | PT (67%) | ES, PT, ZA |
| BW | 4 | 2 | ZM (75%) *(first hop)* | -- |
| SE | 1 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (96%), **KE** behind **ZA** (100%), **NO** behind **SE** (100%), **DE** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

1,300 of 1,313 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 92.0% | 1,196 |
| `ZM -> ZA -> MZ` | 3.8% | 50 |
| `ZM -> US -> ZA` | 1.2% | 15 |
| `ZM -> BW -> ZA` | 0.8% | 10 |
| `ZM -> ZA -> KE` | 0.5% | 6 |
| `ZM -> MW -> ZA` | 0.3% | 4 |
| `ZM -> ZA -> GB -> NL` | 0.2% | 3 |
| `ZM -> NA -> ZA` | 0.2% | 2 |
| `ZM -> ZA -> PT -> GB -> NL -> KE` | 0.2% | 2 |
| `ZM -> ZA -> ES -> PT -> FR -> NL` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 97.3% | 1,265 |
| ZA → MZ | 4.0% | 52 |
| ZM → US | 1.2% | 15 |
| US → ZA | 1.2% | 15 |
| ZA → KE | 0.8% | 10 |
| ZM → BW | 0.8% | 10 |
| BW → ZA | 0.8% | 10 |
| GB → NL | 0.5% | 6 |
| FR → NL | 0.5% | 6 |
| ZM → MW | 0.4% | 5 |
| MW → ZA | 0.4% | 5 |
| ZM → NA | 0.2% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,299 | 6 | ZM (97%) *(first hop)* | -- |
| MZ | 53 | 2 | ZA (98%) **gated** | -- |
| US | 17 | 2 | ZM (88%) *(first hop)* | -- |
| KE | 13 | 3 | ZA (77%) | ZA |
| NL | 12 | 2 | GB (50%) | ZA |
| BW | 10 | 1 | ZM (100%) *(first hop)* | -- |
| PT | 7 | 3 | ZA (43%) | ZA |
| GB | 6 | 2 | PT (50%) | ZA |
| FR | 6 | 3 | PT (33%) | ZA |
| MW | 5 | 1 | ZM (100%) *(first hop)* | -- |
| NA | 3 | 1 | ZM (100%) *(first hop)* | -- |
| ES | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **ZA** (98%), **ES** behind **ZA** (100%), **MU** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

1,129 of 1,235 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ZM -> ZA` | 87.6% | 989 |
| `ZM -> ZA -> KE` | 3.9% | 44 |
| `ZM -> ZW -> ZA` | 2.0% | 23 |
| `ZM -> ZA -> MZ` | 1.9% | 21 |
| `ZM -> ZA -> GB -> NL` | 0.7% | 8 |
| `ZM -> NA -> ZA` | 0.6% | 7 |
| `ZM -> MW -> ZA` | 0.5% | 6 |
| `ZM -> GB -> NL` | 0.5% | 6 |
| `ZM -> ZA -> KE -> FR -> NL` | 0.4% | 4 |
| `ZM -> ZA -> KE -> GB -> NL` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZM → ZA | 95.0% | 1,073 |
| ZA → KE | 4.8% | 54 |
| ZM → ZW | 2.5% | 28 |
| ZW → ZA | 2.5% | 28 |
| GB → NL | 2.1% | 24 |
| ZA → MZ | 1.9% | 21 |
| ZA → GB | 1.2% | 13 |
| ZM → NA | 1.0% | 11 |
| NA → ZA | 0.8% | 9 |
| FR → NL | 0.6% | 7 |
| ZM → MW | 0.5% | 6 |
| MW → ZA | 0.5% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,118 | 5 | ZM (96%) *(first hop)* | -- |
| KE | 57 | 2 | ZA (95%) **gated** | ZA |
| NL | 31 | 2 | GB (77%) | -- |
| ZW | 28 | 1 | ZM (100%) *(first hop)* | -- |
| GB | 24 | 5 | ZA (54%) | -- |
| MZ | 21 | 1 | ZA (100%) **gated** | ZA |
| NA | 11 | 1 | ZM (100%) *(first hop)* | -- |
| FR | 8 | 2 | KE (62%) | -- |
| MW | 6 | 1 | ZM (100%) *(first hop)* | -- |
| PT | 4 | 3 | NA (50%) | -- |
| ES | 3 | 1 | PT (100%) **gated** | PT |
| RO | 3 | 1 | ZM (100%) *(first hop)* | -- |

Gated relationships found: **KE** behind **ZA** (95%), **MZ** behind **ZA** (100%), **ES** behind **PT** (100%), **AT** behind **RO** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### November 2025

Chokepoint coverage: **13.7%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.320$, top operator AS16637 carries 48.3% of tests (147 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.320$, top operator AS16637 carries 48.3% of tests (147 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.320$, top operator AS16637 carries 48.3% of tests (147 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 28 | 13.7% |
| 2 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 14 | 6.8% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 12 | 5.9% |
| 4 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 8 | 3.9% |
| 5 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 8 | 3.9% |
| 6 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 6 | 2.9% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 6 | 2.9% |
| 8 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 3 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 35 | 0.69 | [AS16637](https://asrank.caida.org/asns/16637) (80%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 13 | 0.53 | [AS20459](https://asrank.caida.org/asns/20459) (62%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 157 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (7%) |


### December 2025

Chokepoint coverage: **12.9%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.346$, top operator AS16637 carries 52.4% of tests (1,083 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.345$, top operator AS16637 carries 52.3% of tests (1,084 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.348$, top operator AS16637 carries 52.6% of tests (1,084 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 184 | 12.9% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 78 | 5.5% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 47 | 3.3% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 40 | 2.8% |
| 5 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 35 | 2.4% |
| 6 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 28 | 2.0% |
| 7 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 27 | 1.9% |
| 8 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 9 | 0.6% |
| 9 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 4 | 0.3% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 281 | 0.56 | [AS16637](https://asrank.caida.org/asns/16637) (65%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 40 | 0.55 | [AS20459](https://asrank.caida.org/asns/20459) (68%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,106 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |


### January 2026

Chokepoint coverage: **9.0%** of international tests traverse the single most-used transit AS (AS1299), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.129$, top operator AS1299 carries 25.7% of tests (2,240 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.129$, top operator AS1299 carries 25.7% of tests (2,240 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.129$, top operator AS1299 carries 25.7% of tests (2,240 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 312 | 9.0% |
| 2 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 182 | 5.3% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 164 | 4.8% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 118 | 3.4% |
| 5 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 115 | 3.3% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 106 | 3.1% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 101 | 2.9% |
| 8 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 63 | 1.8% |
| 9 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 61 | 1.8% |
| 10 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 60 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 253 | 0.57 | [AS16637](https://asrank.caida.org/asns/16637) (64%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 86 | 0.48 | [AS37662](https://asrank.caida.org/asns/37662) (56%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,349 | 0.97 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 118 | 0.62 | [AS6830](https://asrank.caida.org/asns/6830) (30%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 360 | 0.41 | [AS174](https://asrank.caida.org/asns/174) (18%) |
| [AS199218](https://asrank.caida.org/asns/199218) (SAS Neo Services) | 223 | 0.27 | [AS174](https://asrank.caida.org/asns/174) (24%) |
| [AS208172](https://asrank.caida.org/asns/208172) (Proton AG) | 422 | 0.49 | [AS1299](https://asrank.caida.org/asns/1299) (64%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 637 | 0.63 | [AS6830](https://asrank.caida.org/asns/6830) (14%) |


### February 2026

Chokepoint coverage: **5.9%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.142$, top operator AS16637 carries 24.4% of tests (1,694 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.142$, top operator AS16637 carries 24.4% of tests (1,694 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.142$, top operator AS16637 carries 24.4% of tests (1,694 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 130 | 5.9% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 99 | 4.5% |
| 3 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 91 | 4.1% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 76 | 3.4% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 67 | 3.0% |
| 6 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 43 | 1.9% |
| 7 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 41 | 1.9% |
| 8 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 40 | 1.8% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 39 | 1.8% |
| 10 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 28 | 1.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 119 | 0.00 | direct |
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 180 | 0.60 | [AS16637](https://asrank.caida.org/asns/16637) (69%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 100 | 0.40 | [AS37662](https://asrank.caida.org/asns/37662) (57%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,485 | 0.91 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 94 | 0.49 | [AS54825](https://asrank.caida.org/asns/54825) (32%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 112 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (35%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 100 | 0.57 | [AS54825](https://asrank.caida.org/asns/54825) (28%) |
| [AS328570](https://asrank.caida.org/asns/328570) (Fibrecom Limited) | 10 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |
| [AS329444](https://asrank.caida.org/asns/329444) (BEELINE TELECOMS LIMITED) | 6 | 0.72 | [AS327996](https://asrank.caida.org/asns/327996) (83%) |


### March 2026

Chokepoint coverage: **5.1%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.301$, top operator AS16637 carries 49.3% of tests (1,776 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.301$, top operator AS16637 carries 49.3% of tests (1,776 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.301$, top operator AS16637 carries 49.3% of tests (1,776 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 100 | 5.1% |
| 2 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 37 | 1.9% |
| 3 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 36 | 1.8% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 26 | 1.3% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 24 | 1.2% |
| 6 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 17 | 0.9% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 16 | 0.8% |
| 8 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 14 | 0.7% |
| 9 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 14 | 0.7% |
| 10 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 5 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 288 | 0.00 | direct |
| [AS36959](https://asrank.caida.org/asns/36959) (AfriConnect Zambia Ltd) | 6 | 0.72 | [AS327996](https://asrank.caida.org/asns/327996) (83%) |
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 118 | 0.73 | [AS16637](https://asrank.caida.org/asns/16637) (84%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 54 | 0.52 | [AS20459](https://asrank.caida.org/asns/20459) (67%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,475 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 27 | 1.00 | [AS6830](https://asrank.caida.org/asns/6830) (19%) |


### April 2026

Chokepoint coverage: **10.7%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.543$, top operator AS16637 carries 71.9% of tests (728 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.540$, top operator AS16637 carries 71.7% of tests (729 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.543$, top operator AS16637 carries 71.9% of tests (728 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 92 | 10.7% |
| 2 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 17 | 2.0% |
| 3 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 17 | 2.0% |
| 4 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 14 | 1.6% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 11 | 1.3% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 4 | 0.5% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 4 | 0.5% |
| 8 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 4 | 0.5% |
| 9 | [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Com. | ZM | 1 | 0.1% |
| 10 | [AS37678](https://asrank.caida.org/asns/37678) | Botswana Fibre Networks | BW | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 96 | 0.92 | [AS16637](https://asrank.caida.org/asns/16637) (96%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 21 | 0.69 | [AS20459](https://asrank.caida.org/asns/20459) (81%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 738 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |


### May 2026

Chokepoint coverage: **4.4%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.254$, top operator AS16637 carries 35.2% of tests (1,280 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.254$, top operator AS16637 carries 35.2% of tests (1,280 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.254$, top operator AS16637 carries 35.2% of tests (1,280 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 64 | 4.4% |
| 2 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 51 | 3.5% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 39 | 2.7% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 18 | 1.2% |
| 5 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 17 | 1.2% |
| 6 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 7 | 0.5% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 7 | 0.5% |
| 8 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 6 | 0.4% |
| 9 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 6 | 0.4% |
| 10 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 6 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 95 | 0.60 | [AS16637](https://asrank.caida.org/asns/16637) (66%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 7 | 0.76 | [AS20459](https://asrank.caida.org/asns/20459) (86%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,357 | 0.45 | [AS36994](https://asrank.caida.org/asns/36994) (3%) |


### June 2026

Chokepoint coverage: **5.9%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.199$, top operator AS16637 carries 31.4% of tests (1,091 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.199$, top operator AS16637 carries 31.4% of tests (1,091 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.199$, top operator AS16637 carries 31.4% of tests (1,091 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 80 | 5.9% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 61 | 4.5% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 55 | 4.1% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 42 | 3.1% |
| 5 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 37 | 2.7% |
| 6 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 36 | 2.7% |
| 7 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 15 | 1.1% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 11 | 0.8% |
| 9 | [AS37154](https://asrank.caida.org/asns/37154) | Zambia Telecommunications Com. | ZM | 10 | 0.7% |
| 10 | [AS37678](https://asrank.caida.org/asns/37678) | Botswana Fibre Networks | BW | 10 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 154 | 0.46 | [AS16637](https://asrank.caida.org/asns/16637) (52%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 40 | 0.50 | [AS37187](https://asrank.caida.org/asns/37187) (57%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,142 | 0.43 | [AS36994](https://asrank.caida.org/asns/36994) (3%) |
| [AS328570](https://asrank.caida.org/asns/328570) (Fibrecom Limited) | 10 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### July 2026

Chokepoint coverage: **13.7%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.301$, top operator AS16637 carries 48.6% of tests (1,376 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.301$, top operator AS16637 carries 48.5% of tests (1,377 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.301$, top operator AS16637 carries 48.6% of tests (1,376 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 259 | 13.7% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 99 | 5.2% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 71 | 3.7% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 61 | 3.2% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 59 | 3.1% |
| 6 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 40 | 2.1% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 31 | 1.6% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 20 | 1.1% |
| 9 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 10 | 0.5% |
| 10 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 10 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 8 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (75%) |
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 419 | 0.59 | [AS16637](https://asrank.caida.org/asns/16637) (60%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 43 | 0.49 | [AS37187](https://asrank.caida.org/asns/37187) (53%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,425 | 0.59 | [AS37100](https://asrank.caida.org/asns/37100) (7%) |


### August 2026

Chokepoint coverage: **23.7%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.487$, top operator AS16637 carries 66.5% of tests (830 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.468$, top operator AS16637 carries 64.7% of tests (855 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.487$, top operator AS16637 carries 66.5% of tests (830 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 299 | 23.7% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 81 | 6.4% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 78 | 6.2% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 51 | 4.0% |
| 5 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 46 | 3.7% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 38 | 3.0% |
| 7 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 37 | 2.9% |
| 8 | [AS37678](https://asrank.caida.org/asns/37678) | Botswana Fibre Networks | BW | 7 | 0.6% |
| 9 | [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | ZM | 6 | 0.5% |
| 10 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 5 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 383 | 0.62 | [AS16637](https://asrank.caida.org/asns/16637) (75%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 5 | 0.36 | [AS36996](https://asrank.caida.org/asns/36996) (40%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 856 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS37532](https://asrank.caida.org/asns/37532) (Zambia Research and Educ.) | 5 | 1.00 | [AS327996](https://asrank.caida.org/asns/327996) (100%) |
| [AS328570](https://asrank.caida.org/asns/328570) (Fibrecom Limited) | 7 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### September 2026

Chokepoint coverage: **13.6%** of international tests traverse the single most-used transit AS (AS30844), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.211$, top operator AS16637 carries 34.4% of tests (1,053 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.220$, top operator AS16637 carries 35.2% of tests (1,066 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.219$, top operator AS16637 carries 35.1% of tests (1,064 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 221 | 13.6% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 217 | 13.4% |
| 3 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 161 | 9.9% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 102 | 6.3% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 101 | 6.2% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 55 | 3.4% |
| 7 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 30 | 1.8% |
| 8 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 13 | 0.8% |
| 9 | [AS37678](https://asrank.caida.org/asns/37678) | Botswana Fibre Networks | BW | 9 | 0.6% |
| 10 | [AS36959](https://asrank.caida.org/asns/36959) | AfriConnect Zambia Ltd | ZM | 9 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 35 | 0.87 | [AS37662](https://asrank.caida.org/asns/37662) (80%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Intelligent Techn.) | 27 | 0.50 | [AS327996](https://asrank.caida.org/asns/327996) (44%) |
| [AS36959](https://asrank.caida.org/asns/36959) (AfriConnect Zambia Ltd) | 13 | 0.73 | [AS30844](https://asrank.caida.org/asns/30844) (85%) |
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 417 | 0.34 | [AS16637](https://asrank.caida.org/asns/16637) (47%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 39 | 0.40 | [AS37662](https://asrank.caida.org/asns/37662) (56%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,068 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (3%) |
| [AS37532](https://asrank.caida.org/asns/37532) (Zambia Research and Educ.) | 13 | 0.50 | [AS30844](https://asrank.caida.org/asns/30844) (54%) |
| [AS328570](https://asrank.caida.org/asns/328570) (Fibrecom Limited) | 9 | 0.80 | [AS37678](https://asrank.caida.org/asns/37678) (89%) |


### October 2026

Chokepoint coverage: **8.0%** of international tests traverse the single most-used transit AS (AS37662), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.195$, top operator AS30844 carries 29.5% of tests (1,032 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.210$, top operator AS30844 carries 30.7% of tests (1,043 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.210$, top operator AS30844 carries 30.7% of tests (1,043 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 105 | 8.0% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 90 | 6.9% |
| 3 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 76 | 5.8% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 59 | 4.5% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 52 | 4.0% |
| 6 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 35 | 2.7% |
| 7 | [AS37678](https://asrank.caida.org/asns/37678) | Botswana Fibre Networks | BW | 11 | 0.8% |
| 8 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 4 | 0.3% |
| 9 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 4 | 0.3% |
| 10 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 3 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 16 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (81%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Intelligent Techn.) | 18 | 0.85 | [AS37146](https://asrank.caida.org/asns/37146) (61%) |
| [AS36959](https://asrank.caida.org/asns/36959) (AfriConnect Zambia Ltd) | 15 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 99 | 0.42 | [AS16637](https://asrank.caida.org/asns/16637) (52%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 57 | 0.60 | [AS37662](https://asrank.caida.org/asns/37662) (72%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 1,064 | 0.73 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS37532](https://asrank.caida.org/asns/37532) (Zambia Research and Educ.) | 33 | 0.94 | [AS30844](https://asrank.caida.org/asns/30844) (97%) |
| [AS328570](https://asrank.caida.org/asns/328570) (Fibrecom Limited) | 11 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### November 2026

Chokepoint coverage: **43.1%** of international tests traverse the single most-used transit AS (AS327708), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.398$, top operator AS327708 carries 60.2% of tests (351 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.404$, top operator AS327708 carries 60.4% of tests (354 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.398$, top operator AS327708 carries 60.2% of tests (351 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 532 | 43.1% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 148 | 12.0% |
| 3 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 107 | 8.7% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 104 | 8.4% |
| 5 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 79 | 6.4% |
| 6 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 23 | 1.9% |
| 7 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 21 | 1.7% |
| 8 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 20 | 1.6% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 16 | 1.3% |
| 10 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 15 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 56 | 0.75 | [AS37662](https://asrank.caida.org/asns/37662) (79%) |
| [AS36959](https://asrank.caida.org/asns/36959) (AfriConnect Zambia Ltd) | 9 | 0.80 | [AS30844](https://asrank.caida.org/asns/30844) (89%) |
| [AS36962](https://asrank.caida.org/asns/36962) (MTN Zambia) | 182 | 0.43 | [AS30844](https://asrank.caida.org/asns/30844) (56%) |
| [AS37154](https://asrank.caida.org/asns/37154) (Zambia Telecommunication.) | 46 | 0.49 | [AS37662](https://asrank.caida.org/asns/37662) (65%) |
| [AS37287](https://asrank.caida.org/asns/37287) (Zain Zambia PLC) | 916 | 0.86 | [AS327708](https://asrank.caida.org/asns/327708) (58%) |
| [AS37532](https://asrank.caida.org/asns/37532) (Zambia Research and Educ.) | 20 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |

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


### October 2025


### November 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0820), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 203 | 1,221 | 0.0057 | 0.0419 |
| $>5{,}000$ km | 2 | 6,322 | 0.0820 | 0.0820 |

### December 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1289), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2 | 0.0048 | 0.0048 | [0.0027, 0.0069] |
| 3 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 5 | 5 | 0.1886 | 0.1289 | [0.0000, 0.1962] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0311), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,402 | 1,221 | 0.0019 | 0.0311 |
| $>5{,}000$ km | 28 | 18,160 | 0.0015 | 0.0286 |

### January 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1962), and lowest for **3 AS hops** (mean loss 0.0519). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 103 | 0.0397 | 0.0963 | [0.0045, 0.1285] |
| 2 | 393 | 0.0663 | 0.1143 | [0.0167, 0.1744] |
| 3 | 649 | 0.0000 | 0.0519 | [0.0000, 0.0317] |
| 4 | 11 | 0.1923 | 0.1522 | [0.0592, 0.2318] |
| 5 | 8 | 0.0541 | 0.1284 | [0.0000, 0.1979] |
| 6 | 5 | 0.2377 | 0.1962 | [0.2172, 0.2473] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.1231), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 363 | 12 | 0.0329 | 0.0869 |
| 50–200 km | 162 | 74 | 0.0915 | 0.1231 |
| 200–1,000 km | 278 | 508 | 0.0000 | 0.0271 |
| 1,000–5,000 km | 2,093 | 1,221 | 0.0012 | 0.0386 |
| $>5{,}000$ km | 319 | 15,946 | 0.0545 | 0.1099 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2634), and lowest for **4 AS hops** (mean loss 0.0514). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 52 | 0.0098 | 0.0653 | [0.0000, 0.0968] |
| 2 | 210 | 0.0596 | 0.0809 | [0.0094, 0.1193] |
| 3 | 70 | 0.0354 | 0.0932 | [0.0000, 0.1820] |
| 4 | 28 | 0.0000 | 0.0514 | [0.0000, 0.0181] |
| 5 | 3 | 0.2418 | 0.2634 | [0.2093, 0.3067] |
| 6 | 8 | 0.1188 | 0.1042 | [0.0263, 0.1669] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.1176), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 54 | 12 | 0.0711 | 0.1059 |
| 50–200 km | 52 | 74 | 0.1065 | 0.1176 |
| 200–1,000 km | 102 | 308 | 0.0125 | 0.0503 |
| 1,000–5,000 km | 1,875 | 1,221 | 0.0009 | 0.0280 |
| $>5{,}000$ km | 86 | 15,883 | 0.0706 | 0.1009 |

### March 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1018), and lowest for **7 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 13 | 0.0074 | 0.0689 | [0.0001, 0.0541] |
| 2 | 296 | 0.0931 | 0.1018 | [0.0641, 0.1276] |
| 3 | 20 | 0.0818 | 0.0848 | [0.0000, 0.1433] |
| 4 | 11 | 0.0000 | 0.0196 | [0.0000, 0.0183] |
| 5 | 3 | 0.0006 | 0.0115 | [0.0003, 0.0172] |
| 6 | 4 | 0.0955 | 0.0816 | [0.0416, 0.1355] |
| 7 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.1203), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 7 | 22 | 0.0001 | 0.0242 |
| 50–200 km | 7 | 88 | 0.0076 | 0.1203 |
| 200–1,000 km | 134 | 308 | 0.1156 | 0.1141 |
| 1,000–5,000 km | 1,816 | 1,221 | 0.0017 | 0.0366 |
| $>5{,}000$ km | 7 | 15,739 | 0.0241 | 0.0696 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0963), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 7 | 0.1130 | 0.0963 | [0.0433, 0.1461] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0334), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 856 | 1,221 | 0.0023 | 0.0334 |

### May 2026


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0292), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,458 | 1,221 | 0.0019 | 0.0292 |
| $>5{,}000$ km | 1 | 28,284 | 0.0000 | 0.0000 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1383), and lowest for **4 AS hops** (mean loss 0.0111). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 7 | 0.1281 | 0.1383 | [0.0500, 0.1944] |
| 4 | 10 | 0.0012 | 0.0111 | [0.0002, 0.0075] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0392), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,344 | 1,221 | 0.0016 | 0.0392 |
| $>5{,}000$ km | 2 | 5,270 | 0.0023 | 0.0023 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2037), and lowest for **2 AS hops** (mean loss 0.0016). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0016 | 0.0016 | [0.0016, 0.0016] |
| 3 | 21 | 0.0006 | 0.0305 | [0.0000, 0.0102] |
| 4 | 1 | 0.2037 | 0.2037 | [0.2037, 0.2037] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0367), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,878 | 1,221 | 0.0015 | 0.0367 |
| $>5{,}000$ km | 10 | 5,221 | 0.0165 | 0.0330 |

### August 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.2458), and lowest for **7 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 9 | 0.0043 | 0.0274 | [0.0012, 0.0203] |
| 4 | 7 | 0.0104 | 0.0085 | [0.0062, 0.0111] |
| 6 | 1 | 0.2458 | 0.2458 | [0.2458, 0.2458] |
| 7 | 5 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0365), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 9 | 978 | 0.0003 | 0.0151 |
| 1,000–5,000 km | 1,126 | 1,222 | 0.0017 | 0.0365 |
| $>5{,}000$ km | 2 | 22,600 | 0.0143 | 0.0143 |

### September 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0704), and lowest for **7 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 11 | 0.0181 | 0.0704 | [0.0037, 0.0771] |
| 3 | 62 | 0.0085 | 0.0440 | [0.0019, 0.0691] |
| 4 | 24 | 0.0009 | 0.0094 | [0.0000, 0.0053] |
| 5 | 19 | 0.0189 | 0.0297 | [0.0026, 0.0573] |
| 6 | 4 | 0.0000 | 0.0002 | [0.0000, 0.0002] |
| 7 | 3 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 8+ | 4 | 0.0000 | 0.0108 | [0.0000, 0.0108] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0456), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 11 | 978 | 0.0000 | 0.0303 |
| 1,000–5,000 km | 1,541 | 1,475 | 0.0037 | 0.0456 |
| $>5{,}000$ km | 18 | 8,393 | 0.0033 | 0.0183 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0408), and lowest for **6 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 8 | 0.0079 | 0.0141 | [0.0063, 0.0153] |
| 3 | 46 | 0.0031 | 0.0376 | [0.0000, 0.0571] |
| 4 | 23 | 0.0012 | 0.0408 | [0.0000, 0.0297] |
| 5 | 12 | 0.0000 | 0.0143 | [0.0000, 0.0158] |
| 6 | 9 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 7 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 8+ | 18 | 0.0000 | 0.0002 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0447), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 29 | 978 | 0.0000 | 0.0038 |
| 1,000–5,000 km | 1,243 | 1,495 | 0.0036 | 0.0447 |
| $>5{,}000$ km | 13 | 13,143 | 0.0002 | 0.0217 |

### November 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0416), and lowest for **8+ AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 5 | 0.0013 | 0.0088 | [0.0000, 0.0089] |
| 3 | 123 | 0.0020 | 0.0193 | [0.0000, 0.0184] |
| 4 | 43 | 0.0004 | 0.0129 | [0.0000, 0.0054] |
| 5 | 37 | 0.0001 | 0.0295 | [0.0000, 0.0148] |
| 6 | 24 | 0.0006 | 0.0416 | [0.0000, 0.0532] |
| 7 | 5 | 0.0015 | 0.0347 | [0.0000, 0.0787] |
| 8+ | 14 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0341), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,047 | 3,575 | 0.0016 | 0.0341 |
| $>5{,}000$ km | 82 | 6,782 | 0.0010 | 0.0294 |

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

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### October 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### November 2025

13.3% of schools (2 of 15) are underserved (RTT $\geq 72.2$ ms and loss $\geq 0.0513$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **2** (13.3%)
- Thresholds: RTT $\geq 72.2$ ms, loss $\geq 0.0513$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 11 | 68.0 | 10.2 | 0.0027 | 0 |
| [AS36962](https://asrank.caida.org/asns/36962) | 3 | 63.4 | 5.3 | 0.0717 | 1 |
| [AS37154](https://asrank.caida.org/asns/37154) | 1 | 106.1 | 0.8 | 0.0769 | 1 |

### December 2025

Only 7.7% of schools (6 of 78) are underserved (RTT $\geq 71.8$ ms and loss $\geq 0.0315$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **78**
- Underserved (top quartile RTT + loss): **6** (7.7%)
- Thresholds: RTT $\geq 71.8$ ms, loss $\geq 0.0315$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 57 | 60.3 | 6.5 | 0.0038 | 4 |
| [AS36962](https://asrank.caida.org/asns/36962) | 19 | 50.1 | 4.0 | 0.0092 | 1 |
| [AS37154](https://asrank.caida.org/asns/37154) | 2 | 78.5 | 3.3 | 0.0342 | 1 |

### January 2026

Only 8.4% of schools (10 of 119) are underserved (RTT $\geq 64.9$ ms and loss $\geq 0.0407$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **119**
- Underserved (top quartile RTT + loss): **10** (8.4%)
- Thresholds: RTT $\geq 64.9$ ms, loss $\geq 0.0407$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 82 | 53.1 | 11.2 | 0.0037 | 7 |
| [AS36962](https://asrank.caida.org/asns/36962) | 20 | 57.5 | 4.6 | 0.0050 | 3 |
| [AS212238](https://asrank.caida.org/asns/212238) | 5 | 1.7 | 66.5 | 0.0390 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 4 | 1.7 | 76.3 | 0.0748 | 0 |
| [AS208172](https://asrank.caida.org/asns/208172) | 3 | 7.2 | 55.9 | 0.0000 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 2 | 44.1 | 1.0 | 0.0000 | 0 |
| [AS199218](https://asrank.caida.org/asns/199218) | 2 | 17.5 | 54.5 | 0.0000 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 1 | 3.0 | 61.2 | 0.0247 | 0 |

### February 2026

Only 9.3% of schools (8 of 86) are underserved (RTT $\geq 65.7$ ms and loss $\geq 0.0280$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **86**
- Underserved (top quartile RTT + loss): **8** (9.3%)
- Thresholds: RTT $\geq 65.7$ ms, loss $\geq 0.0280$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 65 | 55.5 | 5.1 | 0.0027 | 7 |
| [AS36962](https://asrank.caida.org/asns/36962) | 13 | 55.2 | 6.6 | 0.0007 | 1 |
| [AS37154](https://asrank.caida.org/asns/37154) | 3 | 27.8 | 1.4 | 0.0007 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 1 | 8.0 | 66.2 | 0.0376 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 1 | 3.0 | 72.7 | 0.0046 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1 | 1.4 | 119.7 | 0.1073 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 1 | 1.7 | 93.7 | 0.0445 | 0 |
| [AS328570](https://asrank.caida.org/asns/328570) | 1 | 0.0 | 0.0 | 0.0000 | 0 |

### March 2026

Only 9.5% of schools (9 of 95) are underserved (RTT $\geq 64.9$ ms and loss $\geq 0.0074$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **95**
- Underserved (top quartile RTT + loss): **9** (9.5%)
- Thresholds: RTT $\geq 64.9$ ms, loss $\geq 0.0074$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 79 | 57.0 | 7.4 | 0.0012 | 9 |
| [AS36962](https://asrank.caida.org/asns/36962) | 9 | 49.2 | 2.4 | 0.0046 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 2 | 125.8 | 2.1 | 0.0000 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 2 | 30.5 | 65.0 | 0.0494 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 2 | 4.7 | 102.5 | 0.0074 | 0 |
| [AS36959](https://asrank.caida.org/asns/36959) | 1 | 27.1 | 2.8 | 0.0183 | 0 |

### April 2026

Only 5.9% of schools (2 of 34) are underserved (RTT $\geq 72.4$ ms and loss $\geq 0.0052$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **34**
- Underserved (top quartile RTT + loss): **2** (5.9%)
- Thresholds: RTT $\geq 72.4$ ms, loss $\geq 0.0052$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 24 | 65.0 | 10.4 | 0.0015 | 2 |
| [AS36962](https://asrank.caida.org/asns/36962) | 9 | 45.9 | 1.9 | 0.0021 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 1 | 44.9 | 1.6 | 0.0000 | 0 |

### May 2026

Only 9.4% of schools (6 of 64) are underserved (RTT $\geq 79.6$ ms and loss $\geq 0.0078$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **64**
- Underserved (top quartile RTT + loss): **6** (9.4%)
- Thresholds: RTT $\geq 79.6$ ms, loss $\geq 0.0078$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 56 | 59.9 | 8.9 | 0.0013 | 6 |
| [AS36962](https://asrank.caida.org/asns/36962) | 8 | 46.8 | 5.2 | 0.0004 | 0 |

### June 2026

Only 9.1% of schools (6 of 66) are underserved (RTT $\geq 72.2$ ms and loss $\geq 0.0511$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **66**
- Underserved (top quartile RTT + loss): **6** (9.1%)
- Thresholds: RTT $\geq 72.2$ ms, loss $\geq 0.0511$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 53 | 59.8 | 6.1 | 0.0028 | 6 |
| [AS36962](https://asrank.caida.org/asns/36962) | 10 | 47.9 | 5.0 | 0.0031 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 2 | 25.6 | 3.2 | 0.0000 | 0 |
| [AS328570](https://asrank.caida.org/asns/328570) | 1 | 25.2 | 5.5 | 0.0012 | 0 |

### July 2026

10.0% of schools (11 of 110) are underserved (RTT $\geq 85.5$ ms and loss $\geq 0.0155$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **110**
- Underserved (top quartile RTT + loss): **11** (10.0%)
- Thresholds: RTT $\geq 85.5$ ms, loss $\geq 0.0155$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 88 | 68.6 | 8.8 | 0.0016 | 11 |
| [AS36962](https://asrank.caida.org/asns/36962) | 19 | 49.1 | 8.9 | 0.0038 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 3 | 26.4 | 4.5 | 0.0000 | 0 |

### August 2026

Only 8.8% of schools (5 of 57) are underserved (RTT $\geq 79.9$ ms and loss $\geq 0.0130$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **57**
- Underserved (top quartile RTT + loss): **5** (8.8%)
- Thresholds: RTT $\geq 79.9$ ms, loss $\geq 0.0130$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 37 | 78.0 | 12.6 | 0.0062 | 5 |
| [AS36962](https://asrank.caida.org/asns/36962) | 18 | 53.0 | 8.3 | 0.0009 | 0 |
| [AS37532](https://asrank.caida.org/asns/37532) | 1 | 42.4 | 1.7 | 0.0000 | 0 |
| [AS328570](https://asrank.caida.org/asns/328570) | 1 | 27.0 | 5.6 | 0.0104 | 0 |

### September 2026

Only 4.8% of schools (4 of 84) are underserved (RTT $\geq 89.8$ ms and loss $\geq 0.0254$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **84**
- Underserved (top quartile RTT + loss): **4** (4.8%)
- Thresholds: RTT $\geq 89.8$ ms, loss $\geq 0.0254$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 53 | 81.1 | 8.6 | 0.0028 | 3 |
| [AS36962](https://asrank.caida.org/asns/36962) | 24 | 47.6 | 8.8 | 0.0034 | 1 |
| [AS37154](https://asrank.caida.org/asns/37154) | 3 | 33.1 | 3.5 | 0.0000 | 0 |
| [AS36959](https://asrank.caida.org/asns/36959) | 1 | 36.1 | 30.3 | 0.0423 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 1 | 39.7 | 12.0 | 0.0042 | 0 |
| [AS37532](https://asrank.caida.org/asns/37532) | 1 | 40.7 | 4.4 | 0.0000 | 0 |
| [AS328570](https://asrank.caida.org/asns/328570) | 1 | 29.2 | 3.6 | 0.0000 | 0 |

### October 2026

Only 1.4% of schools (1 of 69) are underserved (RTT $\geq 101.7$ ms and loss $\geq 0.0625$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **69**
- Underserved (top quartile RTT + loss): **1** (1.4%)
- Thresholds: RTT $\geq 101.7$ ms, loss $\geq 0.0625$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 55 | 80.2 | 9.1 | 0.0113 | 1 |
| [AS36962](https://asrank.caida.org/asns/36962) | 6 | 70.5 | 3.5 | 0.0015 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 3 | 27.3 | 8.0 | 0.0000 | 0 |
| [AS37532](https://asrank.caida.org/asns/37532) | 2 | 39.6 | 3.9 | 0.0000 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 1 | 101.7 | 1.5 | 0.0061 | 0 |
| [AS36959](https://asrank.caida.org/asns/36959) | 1 | 25.1 | 6.7 | 0.0021 | 0 |
| [AS328570](https://asrank.caida.org/asns/328570) | 1 | 26.7 | 6.7 | 0.0000 | 0 |

### November 2026

14.0% of schools (8 of 57) are underserved (RTT $\geq 124.8$ ms and loss $\geq 0.0190$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **57**
- Underserved (top quartile RTT + loss): **8** (14.0%)
- Thresholds: RTT $\geq 124.8$ ms, loss $\geq 0.0190$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37287](https://asrank.caida.org/asns/37287) | 39 | 102.2 | 5.9 | 0.0079 | 8 |
| [AS36962](https://asrank.caida.org/asns/36962) | 10 | 84.4 | 3.4 | 0.0010 | 0 |
| [AS37154](https://asrank.caida.org/asns/37154) | 4 | 32.6 | 5.8 | 0.0000 | 0 |
| [AS37532](https://asrank.caida.org/asns/37532) | 2 | 40.4 | 8.6 | 0.0000 | 0 |
| [AS36959](https://asrank.caida.org/asns/36959) | 1 | 24.4 | 7.7 | 0.0016 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 84.0 | 110.5 | 0.0013 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 969 of 1,235 traceroutes (78.5%) were attributed to a school, covering 31 of 31 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 458 client IPs carry 31 schools: counting IPs overstates the school count by $14.77\times$. 45 IPs (9.8%) serve more than one school (up to 4), and 30 schools (96.8%) appear on more than one IP (up to 51). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 28 schools with at least 5 attributed tests, median RTT across schools is 92 ms and 5 (17.9%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 68.4% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.42$ | $0.026$ | 28 | yes |
| AS path length vs median RTT | $-0.53$ | $0.003$ | 28 | yes |
| Transit countries vs median RTT | $-0.34$ | $0.072$ | 28 | no |
| Path churn vs median loss | $-0.27$ | $0.166$ | 28 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 5 distinct IXPs; 657 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 466 | 48.1% | 29 | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)), AfriConnect Zambia Ltd ([AS37154](https://asrank.caida.org/asns/37154)) |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 173 | 17.9% | 17 | MTN Zambia ([AS36962](https://asrank.caida.org/asns/36962)), Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 15 | 1.5% | 12 | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2 | 0.2% | 1 |  ([AS328570](https://asrank.caida.org/asns/328570)),  ([AS36959](https://asrank.caida.org/asns/36959)) |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | 0.1% | 1 | AfriConnect Zambia Ltd ([AS37154](https://asrank.caida.org/asns/37154)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `6365a45b` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Ndola-Copperbelt-ZM | 10 | 299 | 0.2 | 0.187 | 80% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | yes |
| `6088689f` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Lusaka-Lusaka-ZM | 61 | 287 | 1.7 | 0.041 | 64% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | yes |
| `defaa8f8` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Lusaka-Lusaka-ZM | 32 | 125 | 12.0 | 0.027 | 56% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | yes |
| `4465277e` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Ndola-Copperbelt-ZM | 31 | 118 | 11.0 | 0.001 | 55% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 |  |
| `2801b956` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Lusaka-Lusaka-ZM | 59 | 118 | 0.7 | 0.024 | 61% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | yes |
| `bec25ee7` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Chililabombwe-Copperbelt-ZM | 33 | 116 | 22.3 | 0.030 | 70% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | yes |
| `9e419dd7` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Kitwe-Copperbelt-ZM | 22 | 109 | 5.0 | 0.001 | 59% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 |  |
| `f15769e6` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Kitwe-Copperbelt-ZM | 27 | 109 | 4.9 | 0.000 | 56% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 |  |
| `c6203c4a` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Lusaka-Lusaka-ZM | 7 | 102 | 2.5 | 0.004 | 86% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 |  |
| `05bb6bd1` | Zain Zambia PLC ([AS37287](https://asrank.caida.org/asns/37287)) | Kitwe-Copperbelt-ZM | 10 | 102 | 16.9 | 0.002 | 70% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Zain Zambia PLC | [AS37287](https://asrank.caida.org/asns/37287) | 25 | 93 | 26 | 66% ± 9% | 5 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 767 of 969 attributed tests (79.2%) reported a Wi-Fi link, across 25 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **11% of Wi-Fi tests (86, across 11 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.11 km from the school GIGA has registered, but 26 km at the 90th percentile and 26 km at worst, with 67 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 24 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 24 | 100% |
| Band | 2.4 GHz | 24 | 100% |
| Security | WPA2 | 24 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 7.1 Mb/s — a ratio of 0.06. Only 2.0% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

1 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.20$ | $0.344$ | 24 | no |
| Signal strength vs RTT | $+0.24$ | $0.252$ | 24 | no |
| Signal strength vs loss | $-0.03$ | $0.877$ | 24 | no |
| Radio rate vs throughput | $+0.14$ | $0.523$ | 24 | no |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 24 | 6.7 | 144 | -50 | 88 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 24 | 6.7 | 144 | 88 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._


### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **77.1 ms** between the best hour (23:00, 38.8 ms) and the worst (20:00, 115.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (50 tests); quietest: 00:00 (1)
- Median RTT: best at 23:00 (38.8 ms), worst at 20:00 (115.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 2 | 40.7 | 5.3 | 0.2037 |
| Wednesday | 14 | 60.0 | 5.3 | 0.0310 |
| Thursday | 3 | 113.5 | 0.9 | 0.1195 |
| Friday | 120 | 68.3 | 10.2 | 0.0088 |
| Saturday | 26 | 68.6 | 9.3 | 0.0046 |
| Sunday | 40 | 60.6 | 5.8 | 0.0010 |

- Tests/day: mean=15, min=1, max=118
- IPs/day: mean=5

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **27.0 ms** between the best hour (23:00, 39.3 ms) and the worst (06:00, 66.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (204 tests); quietest: 04:00 (1)
- Median RTT: best at 23:00 (39.3 ms), worst at 06:00 (66.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 308 | 60.8 | 6.9 | 0.0008 |
| Tuesday | 254 | 64.8 | 6.8 | 0.0029 |
| Wednesday | 263 | 57.4 | 8.9 | 0.0019 |
| Thursday | 207 | 57.9 | 7.1 | 0.0018 |
| Friday | 172 | 53.0 | 7.6 | 0.0035 |
| Saturday | 121 | 54.5 | 7.2 | 0.0030 |
| Sunday | 105 | 58.0 | 3.7 | 0.0041 |

- Tests/day: mean=42, min=1, max=148
- IPs/day: mean=18

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **43.8 ms** between the best hour (02:00, 4.6 ms) and the worst (10:00, 48.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (267 tests); quietest: 05:00 (43)
- Median RTT: best at 02:00 (4.6 ms), worst at 10:00 (48.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 515 | 35.6 | 21.1 | 0.0018 |
| Tuesday | 504 | 34.3 | 19.9 | 0.0013 |
| Wednesday | 522 | 38.2 | 28.0 | 0.0021 |
| Thursday | 535 | 44.8 | 28.5 | 0.0022 |
| Friday | 598 | 38.3 | 12.2 | 0.0033 |
| Saturday | 408 | 32.9 | 28.4 | 0.0015 |
| Sunday | 366 | 10.8 | 29.6 | 0.0077 |

- Tests/day: mean=88, min=3, max=158
- IPs/day: mean=32

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **49.8 ms** between the best hour (01:00, 3.7 ms) and the worst (09:00, 53.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (261 tests); quietest: 02:00 (8)
- Median RTT: best at 01:00 (3.7 ms), worst at 09:00 (53.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 383 | 48.8 | 11.7 | 0.0009 |
| Tuesday | 379 | 49.3 | 10.2 | 0.0010 |
| Wednesday | 365 | 48.2 | 12.5 | 0.0007 |
| Thursday | 342 | 49.9 | 12.0 | 0.0014 |
| Friday | 302 | 47.8 | 15.3 | 0.0014 |
| Saturday | 183 | 46.5 | 10.1 | 0.0109 |
| Sunday | 253 | 48.0 | 6.4 | 0.0135 |

- Tests/day: mean=63, min=8, max=120
- IPs/day: mean=28

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **31.4 ms** between the best hour (23:00, 30.0 ms) and the worst (14:00, 61.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (200 tests); quietest: 01:00 (4)
- Median RTT: best at 23:00 (30.0 ms), worst at 14:00 (61.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 446 | 52.2 | 8.8 | 0.0020 |
| Tuesday | 441 | 49.6 | 10.9 | 0.0049 |
| Wednesday | 284 | 53.4 | 9.0 | 0.0015 |
| Thursday | 275 | 52.1 | 10.1 | 0.0012 |
| Friday | 234 | 53.0 | 13.7 | 0.0017 |
| Saturday | 152 | 43.9 | 11.6 | 0.0209 |
| Sunday | 145 | 48.8 | 7.7 | 0.0023 |

- Tests/day: mean=52, min=4, max=195
- IPs/day: mean=21

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **190.4 ms** between the best hour (01:00, 39.5 ms) and the worst (22:00, 229.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (91 tests); quietest: 03:00 (1)
- Median RTT: best at 01:00 (39.5 ms), worst at 22:00 (229.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 107 | 57.0 | 6.4 | 0.0023 |
| Tuesday | 145 | 57.8 | 7.6 | 0.0049 |
| Wednesday | 183 | 53.9 | 6.8 | 0.0036 |
| Thursday | 188 | 49.8 | 7.5 | 0.0019 |
| Friday | 104 | 54.9 | 9.2 | 0.0008 |
| Saturday | 78 | 66.1 | 4.1 | 0.0037 |
| Sunday | 51 | 62.2 | 6.5 | 0.0010 |

- Tests/day: mean=28, min=1, max=60
- IPs/day: mean=16

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **47.1 ms** between the best hour (01:00, 44.5 ms) and the worst (19:00, 91.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (174 tests); quietest: 05:00 (1)
- Median RTT: best at 01:00 (44.5 ms), worst at 19:00 (91.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 232 | 60.6 | 5.6 | 0.0014 |
| Tuesday | 248 | 59.0 | 7.8 | 0.0019 |
| Wednesday | 275 | 58.9 | 7.8 | 0.0024 |
| Thursday | 236 | 57.9 | 7.5 | 0.0032 |
| Friday | 214 | 56.8 | 9.5 | 0.0014 |
| Saturday | 130 | 56.5 | 6.3 | 0.0019 |
| Sunday | 124 | 59.9 | 7.1 | 0.0013 |

- Tests/day: mean=42, min=1, max=93
- IPs/day: mean=22

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **42.2 ms** between the best hour (04:00, 40.6 ms) and the worst (18:00, 82.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (141 tests); quietest: 02:00 (2)
- Median RTT: best at 04:00 (40.6 ms), worst at 18:00 (82.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 319 | 56.6 | 5.3 | 0.0023 |
| Tuesday | 249 | 64.8 | 7.6 | 0.0019 |
| Wednesday | 203 | 61.6 | 7.1 | 0.0008 |
| Thursday | 154 | 59.0 | 7.2 | 0.0022 |
| Friday | 201 | 58.0 | 11.6 | 0.0016 |
| Saturday | 118 | 59.7 | 17.1 | 0.0008 |
| Sunday | 102 | 57.6 | 12.2 | 0.0010 |

- Tests/day: mean=40, min=1, max=89
- IPs/day: mean=20

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **27.4 ms** between the best hour (23:00, 53.6 ms) and the worst (19:00, 81.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (179 tests); quietest: 02:00 (16)
- Median RTT: best at 23:00 (53.6 ms), worst at 19:00 (81.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 318 | 58.5 | 8.6 | 0.0015 |
| Tuesday | 252 | 61.8 | 9.0 | 0.0026 |
| Wednesday | 336 | 55.9 | 8.8 | 0.0011 |
| Thursday | 349 | 67.6 | 8.8 | 0.0033 |
| Friday | 307 | 65.0 | 9.6 | 0.0010 |
| Saturday | 167 | 58.9 | 7.7 | 0.0013 |
| Sunday | 166 | 59.5 | 11.1 | 0.0010 |

- Tests/day: mean=49, min=2, max=136
- IPs/day: mean=22

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **28.7 ms** between the best hour (02:00, 55.1 ms) and the worst (22:00, 83.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (121 tests); quietest: 04:00 (15)
- Median RTT: best at 02:00 (55.1 ms), worst at 22:00 (83.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 201 | 68.9 | 7.4 | 0.0020 |
| Tuesday | 183 | 71.5 | 8.1 | 0.0019 |
| Wednesday | 222 | 65.3 | 8.3 | 0.0012 |
| Thursday | 200 | 63.9 | 8.6 | 0.0011 |
| Friday | 151 | 67.8 | 5.8 | 0.0061 |
| Saturday | 150 | 65.3 | 7.6 | 0.0034 |
| Sunday | 153 | 61.5 | 8.3 | 0.0014 |

- Tests/day: mean=32, min=1, max=61
- IPs/day: mean=16

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **49.5 ms** between the best hour (02:00, 36.7 ms) and the worst (20:00, 86.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (174 tests); quietest: 01:00 (11)
- Median RTT: best at 02:00 (36.7 ms), worst at 20:00 (86.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 276 | 75.3 | 7.0 | 0.0022 |
| Tuesday | 319 | 67.7 | 9.5 | 0.0032 |
| Wednesday | 306 | 70.4 | 9.2 | 0.0041 |
| Thursday | 264 | 69.8 | 9.0 | 0.0062 |
| Friday | 216 | 75.7 | 8.5 | 0.0036 |
| Saturday | 132 | 67.6 | 9.6 | 0.0043 |
| Sunday | 110 | 82.0 | 7.1 | 0.0039 |

- Tests/day: mean=44, min=3, max=101
- IPs/day: mean=21

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **129.8 ms** between the best hour (01:00, 25.2 ms) and the worst (20:00, 155.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (168 tests); quietest: 03:00 (1)
- Median RTT: best at 01:00 (25.2 ms), worst at 20:00 (155.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 179 | 74.7 | 8.7 | 0.0057 |
| Tuesday | 214 | 74.7 | 6.2 | 0.0023 |
| Wednesday | 212 | 75.5 | 6.7 | 0.0086 |
| Thursday | 278 | 71.7 | 4.0 | 0.0027 |
| Friday | 223 | 72.9 | 7.7 | 0.0010 |
| Saturday | 94 | 68.5 | 16.5 | 0.0031 |
| Sunday | 113 | 74.5 | 9.4 | 0.0048 |

- Tests/day: mean=35, min=1, max=67
- IPs/day: mean=18

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Lusaka)._

There is a pronounced diurnal RTT swing of **77.3 ms** between the best hour (04:00, 40.1 ms) and the worst (17:00, 117.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (137 tests); quietest: 04:00 (1)
- Median RTT: best at 04:00 (40.1 ms), worst at 17:00 (117.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 262 | 83.7 | 6.3 | 0.0018 |
| Tuesday | 213 | 94.8 | 7.6 | 0.0039 |
| Wednesday | 212 | 92.7 | 6.8 | 0.0022 |
| Thursday | 194 | 94.1 | 6.1 | 0.0025 |
| Friday | 166 | 93.8 | 6.8 | 0.0006 |
| Saturday | 80 | 88.3 | 3.9 | 0.0023 |
| Sunday | 108 | 83.4 | 4.2 | 0.0004 |

- Tests/day: mean=34, min=1, max=81
- IPs/day: mean=18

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

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### November 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 187 |
| jnb02 | 0.0% | 4 |
| mpm02 | 0.0% | 14 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.19, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.19 | 1.02 | 187 |
| jnb02 | 1.03 | 1.03 | 4 |
| mpm02 | 1.26 | 1.34 | 14 |

Path stability is high: 96.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 28
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 205 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is low at 0.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.7% | 1,302 |
| jnb02 | 0.0% | 81 |
| mpm02 | 0.0% | 47 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.34, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.31 | 1.02 | 1,302 |
| jnb02 | 1.85 | 1.02 | 81 |
| mpm02 | 1.30 | 1.34 | 47 |

Path stability is high: 94.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 184
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 1,430 measurements have a reverse traceroute (0.1%)

### January 2026

Reachability is low at 35.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 299 |
| ams11 | 100.0% | 13 |
| ams15830 | 49.7% | 310 |
| ams396982 | 46.9% | 392 |
| arn02 | 100.0% | 2 |
| arn03 | 100.0% | 2 |
| arn04 | 100.0% | 2 |
| arn396982 | 0.0% | 6 |
| chs02 | 100.0% | 4 |
| chs396982 | 0.0% | 202 |
| cmh396982 | 0.0% | 4 |
| doh02 | 100.0% | 53 |
| jnb01 | 1.5% | 1,451 |
| jnb02 | 0.6% | 176 |
| mia02 | 100.0% | 40 |
| mia04 | 100.0% | 37 |
| mia05 | 100.0% | 37 |
| mil05 | 100.0% | 5 |
| mil07 | 100.0% | 3 |
| mpm02 | 0.0% | 61 |
| svg01 | 100.0% | 185 |
| tlv02 | 100.0% | 5 |
| zrh02 | 100.0% | 159 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 60.92$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=60.92, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.75 | 1.04 | 299 |
| ams11 | 11.12 | 1.44 | 13 |
| ams15830 | 623.37 | 309.62 | 310 |
| ams396982 | 31.86 | 1.44 | 392 |
| arn02 | 8.51 | 8.51 | 2 |
| arn03 | 1.13 | 1.13 | 2 |
| arn04 | 1.47 | 1.47 | 2 |
| arn396982 | 1.24 | 1.13 | 6 |
| chs02 | 1.06 | 1.06 | 4 |
| chs396982 | 1.06 | 1.03 | 202 |
| cmh396982 | 1.04 | 1.04 | 4 |
| doh02 | 1.32 | 1.31 | 53 |
| jnb01 | 1.61 | 1.02 | 1,451 |
| jnb02 | 1.98 | 1.02 | 176 |
| mia02 | 1.31 | 1.30 | 40 |
| mia04 | 1.31 | 1.30 | 37 |
| mia05 | 1.06 | 1.06 | 37 |
| mil05 | 2.42 | 2.42 | 5 |
| mil07 | 1.12 | 1.12 | 3 |
| mpm02 | 1.34 | 1.34 | 61 |
| svg01 | 1.25 | 1.01 | 185 |
| tlv02 | 1.33 | 1.33 | 5 |
| zrh02 | 1.07 | 1.05 | 159 |

Path stability is high: 85.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 262
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 85.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 158 / 3,448 measurements have a reverse traceroute (4.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.2

### February 2026

Reachability is low at 17.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 17.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 92 |
| ams11 | 100.0% | 1 |
| ams15830 | 69.2% | 91 |
| ams396982 | 70.6% | 109 |
| dub01 | 100.0% | 13 |
| jnb01 | 2.0% | 1,528 |
| jnb02 | 1.1% | 177 |
| mpm02 | 0.0% | 77 |
| sof01 | 98.3% | 59 |
| sof02 | 100.0% | 60 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 24.58$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=24.58, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.66 | 1.44 | 92 |
| ams11 | 2.91 | 2.91 | 1 |
| ams15830 | 540.11 | 305.12 | 91 |
| ams396982 | 21.39 | 1.05 | 109 |
| dub01 | 2.84 | 3.66 | 13 |
| jnb01 | 1.20 | 1.02 | 1,528 |
| jnb02 | 1.38 | 1.02 | 177 |
| mpm02 | 1.32 | 1.34 | 77 |
| sof01 | 1.05 | 1.05 | 59 |
| sof02 | 5.75 | 5.75 | 60 |

Path stability is high: 93.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 226
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,207 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 17.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 17.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 5 |
| ams15830 | 100.0% | 6 |
| ams396982 | 100.0% | 16 |
| jnb01 | 2.4% | 1,505 |
| jnb02 | 0.7% | 143 |
| mpm02 | 0.0% | 14 |
| sof01 | 100.0% | 130 |
| sof02 | 99.4% | 158 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.13$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.13, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 8.51 | 10.33 | 5 |
| ams15830 | 196.15 | 196.02 | 6 |
| ams396982 | 1.32 | 1.39 | 16 |
| jnb01 | 1.17 | 1.02 | 1,505 |
| jnb02 | 1.03 | 1.02 | 143 |
| mpm02 | 1.33 | 1.34 | 14 |
| sof01 | 1.05 | 1.05 | 130 |
| sof02 | 5.75 | 5.75 | 158 |

Path stability is high: 98.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 228
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 98.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 1,977 measurements have a reverse traceroute (0.1%)

### April 2026

Reachability is low at 0.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.9% | 788 |
| jnb02 | 1.8% | 57 |
| mpm02 | 0.0% | 11 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.09, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.09 | 1.02 | 788 |
| jnb02 | 1.02 | 1.02 | 57 |
| mpm02 | 1.32 | 1.34 | 11 |

Path stability is high: 99.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 111
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 856 measurements have a reverse traceroute (0.5%)

### May 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 1,248 |
| jnb02 | 0.0% | 160 |
| mpm02 | 0.0% | 51 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.06, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.06 | 1.02 | 1,248 |
| jnb02 | 1.03 | 1.02 | 160 |
| mpm02 | 1.08 | 1.04 | 51 |

Path stability is high: 97.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 180
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,459 measurements have a reverse traceroute (0.0%)

### June 2026

Reachability is low at 1.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 1.4% | 1,231 |
| jnb02 | 0.0% | 73 |
| mpm02 | 0.0% | 42 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.09, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.08 | 1.02 | 1,231 |
| jnb02 | 1.17 | 1.02 | 73 |
| mpm02 | 1.07 | 1.08 | 42 |

Path stability is high: 97.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 173
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 97.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 21 / 1,346 measurements have a reverse traceroute (1.6%)

### July 2026

Reachability is low at 1.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 1.3% | 1,570 |
| jnb02 | 0.0% | 20 |
| jnb03 | 1.2% | 241 |
| mpm02 | 0.0% | 64 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.17, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.15 | 1.02 | 1,570 |
| jnb02 | 1.03 | 1.02 | 20 |
| jnb03 | 1.17 | 1.02 | 241 |
| mpm02 | 1.68 | 1.08 | 64 |

Path stability is high: 93.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 201
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 20 / 1,895 measurements have a reverse traceroute (1.1%)

### August 2026

Reachability is low at 1.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 2.1% | 1,038 |
| jnb03 | 0.0% | 171 |
| mpm02 | 0.0% | 51 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.07, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.07 | 1.02 | 1,038 |
| jnb03 | 1.01 | 1.00 | 171 |
| mpm02 | 1.33 | 1.33 | 51 |

Path stability is high: 93.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 130
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 93.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 13 / 1,260 measurements have a reverse traceroute (1.0%)

### September 2026

Reachability is low at 7.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 0.0% | 13 |
| jnb01 | 7.6% | 1,341 |
| jnb03 | 9.0% | 199 |
| mpm02 | 7.3% | 55 |
| nbo01 | 7.7% | 13 |
| sof02 | 100.0% | 1 |
| svg01 | 100.0% | 1 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.32, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.39 | 1.49 | 13 |
| jnb01 | 1.31 | 1.02 | 1,341 |
| jnb03 | 1.06 | 1.02 | 199 |
| mpm02 | 2.19 | 1.34 | 55 |
| nbo01 | 2.67 | 2.52 | 13 |
| sof02 | 5.55 | 5.55 | 1 |
| svg01 | 1.69 | 1.69 | 1 |

Path stability is high: 86.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.22. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 179
- Mean distinct AS paths per flow: 1.22
- Flows with a single stable path: 86.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 63 / 1,623 measurements have a reverse traceroute (3.9%)

### October 2026

Reachability is low at 8.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 0.0% | 10 |
| jnb01 | 8.7% | 1,127 |
| jnb03 | 13.2% | 114 |
| mpm02 | 7.5% | 53 |
| nbo01 | 0.0% | 9 |

The median detour ratio $\rho = 1.02$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.41, median=1.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.88 | 1.66 | 10 |
| jnb01 | 1.41 | 1.02 | 1,127 |
| jnb03 | 1.08 | 1.02 | 114 |
| mpm02 | 1.37 | 1.33 | 53 |
| nbo01 | 4.64 | 2.43 | 9 |

Path stability is high: 92.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 148
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 60 / 1,313 measurements have a reverse traceroute (4.6%)

### November 2026

Reachability is low at 20.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 71.4% | 28 |
| jnb01 | 18.1% | 1,003 |
| jnb03 | 14.6% | 130 |
| mpm02 | 19.0% | 21 |
| nbo01 | 46.9% | 49 |
| sof01 | 100.0% | 2 |
| sof02 | 100.0% | 1 |
| tnr01 | 0.0% | 1 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.28, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.44 | 1.49 | 28 |
| jnb01 | 2.40 | 2.61 | 1,003 |
| jnb03 | 1.02 | 1.00 | 130 |
| mpm02 | 1.31 | 1.33 | 21 |
| nbo01 | 3.84 | 2.84 | 49 |
| sof01 | 5.79 | 5.79 | 2 |
| sof02 | 12.54 | 12.54 | 1 |
| tnr01 | 1.64 | 1.64 | 1 |

Path stability is low: only 39.0% of flows consistently use the same AS path, averaging 1.63 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 146
- Mean distinct AS paths per flow: 1.63
- Flows with a single stable path: 39.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 97 / 1,235 measurements have a reverse traceroute (7.9%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### November 2025

The single largest RTT contributor is **AS2018**, adding a mean of **5.6 ms** per traceroute (8.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.6 | 1.6 | 8.9% | 187 |
| [AS16637](https://asrank.caida.org/asns/16637) | 39.5 | 26.4 | 57.5% | 28 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8.4 | 7.2 | 9.3% | 14 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.0 | 2.6% | 14 |
| [AS37187](https://asrank.caida.org/asns/37187) | 10.4 | 0.0 | 16.1% | 12 |
| [AS36996](https://asrank.caida.org/asns/36996) | 9.5 | 9.6 | 9.8% | 8 |
| [AS20459](https://asrank.caida.org/asns/20459) | 37.1 | 37.0 | 39.1% | 8 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.6 | 0.6 | 0.5% | 6 |
| [AS30844](https://asrank.caida.org/asns/30844) | 28.9 | 28.9 | 25.0% | 6 |
| [AS15169](https://asrank.caida.org/asns/15169) | 11.0 | 3.0 | 18.1% | 4 |

By country, **ZA** contributes the most to RTT with a mean of 4.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.3 | 0.4 | 671 |
| MZ | 2.1 | 2.0 | 14 |
| NA | 9.5 | 9.6 | 8 |
| ZM | 0.6 | 0.6 | 6 |

### December 2025

The single largest RTT contributor is **AS2018**, adding a mean of **7.0 ms** per traceroute (8.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.0 | 1.5 | 8.6% | 1,292 |
| [AS16637](https://asrank.caida.org/asns/16637) | 50.0 | 26.5 | 65.8% | 182 |
| [AS15169](https://asrank.caida.org/asns/15169) | 15.9 | 1.2 | 17.2% | 81 |
| [AS30844](https://asrank.caida.org/asns/30844) | 27.7 | 24.7 | 54.4% | 78 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.9 | 7.0 | 12.3% | 47 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.1 | 3.3% | 47 |
| [AS37662](https://asrank.caida.org/asns/37662) | 7.6 | 0.1 | 11.4% | 40 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.7 | 0.2 | 1.4% | 33 |
| [AS36996](https://asrank.caida.org/asns/36996) | 11.5 | 8.2 | 14.5% | 28 |
| [AS20459](https://asrank.caida.org/asns/20459) | 42.9 | 38.5 | 56.2% | 27 |

By country, **ZA** contributes the most to RTT with a mean of 4.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.6 | 0.4 | 4,684 |
| ZM | 4.6 | 0.5 | 123 |
| GB | 18.4 | 1.2 | 63 |
| MZ | 2.1 | 2.1 | 47 |
| NA | 9.1 | 8.2 | 30 |
| ZW | 0.4 | 0.0 | 23 |
| NL | 6.4 | 5.1 | 13 |
| PT | 2.3 | 2.3 | 1 |

### January 2026

The single largest RTT contributor is **AS2018**, adding a mean of **11.7 ms** per traceroute (12.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 11.7 | 1.8 | 12.2% | 1,436 |
| [AS15169](https://asrank.caida.org/asns/15169) | 16.5 | 4.3 | 58.0% | 741 |
| [AS208172](https://asrank.caida.org/asns/208172) | 0.0 | 0.0 | 0.0% | 384 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.9 | 1.1 | 62.6% | 345 |
| [AS1299](https://asrank.caida.org/asns/1299) | 12.8 | 0.3 | 40.6% | 286 |
| [AS1273](https://asrank.caida.org/asns/1273) | 4.9 | 1.1 | 455.4% | 257 |
| [AS6830](https://asrank.caida.org/asns/6830) | 4.0 | 0.2 | 215.9% | 173 |
| [AS29695](https://asrank.caida.org/asns/29695) | 9.3 | 9.2 | 131.2% | 161 |
| [AS16637](https://asrank.caida.org/asns/16637) | 46.1 | 26.2 | 42.2% | 159 |
| [AS174](https://asrank.caida.org/asns/174) | 20.1 | 22.0 | 71.1% | 142 |

By country, **ZA** contributes the most to RTT with a mean of 5.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 5.6 | 0.8 | 4,971 |
| NL | 2.9 | 0.2 | 2,523 |
| NO | 1.2 | 0.0 | 1,507 |
| US | 4.0 | 0.4 | 1,493 |
| GB | 4.5 | 0.1 | 866 |
| CH | 12.0 | 2.5 | 312 |
| CZ | 4.2 | 0.4 | 304 |
| DE | 5.9 | 0.9 | 254 |

### February 2026

The single largest RTT contributor is **AS2018**, adding a mean of **6.7 ms** per traceroute (10.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 6.7 | 1.4 | 10.3% | 1,509 |
| [AS15169](https://asrank.caida.org/asns/15169) | 6.4 | 1.6 | 25.0% | 222 |
| [AS16637](https://asrank.caida.org/asns/16637) | 32.8 | 24.6 | 44.2% | 127 |
| [AS9009](https://asrank.caida.org/asns/9009) | 0.0 | 0.0 | 0.0% | 113 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.9 | 1.2 | 61.4% | 107 |
| [AS37662](https://asrank.caida.org/asns/37662) | 20.5 | 24.0 | 49.6% | 99 |
| [AS43350](https://asrank.caida.org/asns/43350) | 20.0 | 6.7 | 555.2% | 87 |
| [AS1273](https://asrank.caida.org/asns/1273) | 2.6 | 1.2 | 184.3% | 77 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 3.3% | 77 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.9 | 7.0 | 11.7% | 76 |

By country, **ZA** contributes the most to RTT with a mean of 4.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.0 | 0.5 | 5,104 |
| NL | 3.2 | 0.2 | 780 |
| RO | 0.5 | 0.0 | 330 |
| GB | 4.4 | 0.1 | 163 |
| US | 2.2 | 0.3 | 131 |
| ZM | 0.4 | 0.0 | 130 |
| BG | 13.1 | 15.6 | 113 |
| MZ | 2.2 | 2.1 | 77 |

### March 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.6 ms** per traceroute (9.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.6 | 1.4 | 9.5% | 1,496 |
| [AS9009](https://asrank.caida.org/asns/9009) | 0.0 | 0.0 | 0.0% | 279 |
| [AS1299](https://asrank.caida.org/asns/1299) | 33.7 | 34.0 | 106.4% | 158 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2.9 | 1.2 | 4.7% | 143 |
| [AS3257](https://asrank.caida.org/asns/3257) | 15.2 | 8.1 | 212.2% | 122 |
| [AS16637](https://asrank.caida.org/asns/16637) | 33.1 | 24.3 | 63.4% | 96 |
| [AS36996](https://asrank.caida.org/asns/36996) | 12.8 | 7.8 | 15.2% | 37 |
| [AS20459](https://asrank.caida.org/asns/20459) | 42.0 | 38.0 | 70.4% | 36 |
| [AS30844](https://asrank.caida.org/asns/30844) | 22.8 | 22.4 | 67.2% | 27 |
| [AS43350](https://asrank.caida.org/asns/43350) | 57.1 | 11.8 | 1259.8% | 26 |

By country, **ZA** contributes the most to RTT with a mean of 3.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.1 | 0.5 | 4,774 |
| RO | 0.5 | 0.0 | 798 |
| BG | 15.6 | 15.7 | 276 |
| ZM | 0.5 | 0.0 | 186 |
| AT | 13.4 | 15.6 | 184 |
| NL | 34.1 | 5.3 | 46 |
| NA | 7.7 | 7.8 | 37 |
| US | 0.1 | 0.0 | 15 |

### April 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.0 ms** per traceroute (8.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.0 | 1.3 | 8.2% | 781 |
| [AS16637](https://asrank.caida.org/asns/16637) | 38.2 | 25.7 | 52.5% | 89 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1.6 | 1.1 | 2.2% | 55 |
| [AS20459](https://asrank.caida.org/asns/20459) | 43.4 | 37.8 | 56.2% | 17 |
| [AS36996](https://asrank.caida.org/asns/36996) | 8.1 | 9.2 | 11.2% | 17 |
| [AS37187](https://asrank.caida.org/asns/37187) | 5.5 | 0.1 | 20.4% | 14 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.1 | 7.1 | 9.9% | 11 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 3.0% | 11 |
| [AS36962](https://asrank.caida.org/asns/36962) | 1.5 | 0.9 | 5.4% | 7 |
| [AS30844](https://asrank.caida.org/asns/30844) | 20.8 | 21.1 | 39.4% | 4 |

By country, **ZA** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.5 | 0.3 | 2,429 |
| ZM | 0.5 | 0.0 | 35 |
| NA | 8.1 | 9.2 | 17 |
| MZ | 2.2 | 2.1 | 11 |

### May 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.8 ms** per traceroute (7.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.8 | 1.3 | 7.6% | 1,237 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.4 | 1.2 | 5.7% | 159 |
| [AS16637](https://asrank.caida.org/asns/16637) | 28.3 | 25.8 | 55.4% | 63 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.8 | 2.8 | 3.5% | 51 |
| [AS36994](https://asrank.caida.org/asns/36994) | 0.8 | 0.0 | 1.4% | 51 |
| [AS37187](https://asrank.caida.org/asns/37187) | 0.1 | 0.0 | 0.1% | 39 |
| [AS30844](https://asrank.caida.org/asns/30844) | 22.1 | 21.4 | 37.4% | 18 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.5 | 0.4 | 0.8% | 17 |
| [AS36996](https://asrank.caida.org/asns/36996) | 13.9 | 8.7 | 21.9% | 7 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.5 | 0.1 | 1.1% | 7 |

By country, **ZA** contributes the most to RTT with a mean of 2.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.3 | 0.2 | 4,014 |
| MZ | 2.8 | 2.8 | 51 |
| ZM | 0.4 | 0.1 | 16 |
| ZW | 0.2 | 0.0 | 7 |
| NA | 6.5 | 8.1 | 7 |
| US | 22.8 | 22.8 | 2 |
| us | 0.1 | 0.1 | 1 |

### June 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.8 ms** per traceroute (9.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.8 | 1.5 | 9.9% | 1,217 |
| [AS16637](https://asrank.caida.org/asns/16637) | 25.7 | 24.1 | 54.3% | 77 |
| [AS15169](https://asrank.caida.org/asns/15169) | 7.8 | 1.3 | 14.2% | 73 |
| [AS30844](https://asrank.caida.org/asns/30844) | 22.0 | 21.9 | 40.6% | 61 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.4 | 0.4 | 0.7% | 55 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.7 | 2.7 | 4.2% | 42 |
| [AS36994](https://asrank.caida.org/asns/36994) | 0.0 | 0.0 | 0.0% | 42 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.3 | 0.0 | 0.6% | 37 |
| [AS37187](https://asrank.caida.org/asns/37187) | 17.6 | 23.6 | 54.5% | 35 |
| [AS37100](https://asrank.caida.org/asns/37100) | 19.5 | 18.8 | 26.5% | 15 |

By country, **ZA** contributes the most to RTT with a mean of 3.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.2 | 0.3 | 3,964 |
| ZM | 1.7 | 0.2 | 120 |
| ZW | 0.3 | 0.0 | 45 |
| MZ | 2.7 | 2.7 | 42 |
| NA | 0.0 | 0.0 | 3 |
| KE | 1.1 | 1.1 | 2 |

### July 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.5 ms** per traceroute (7.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.5 | 1.4 | 7.5% | 1,562 |
| [AS15169](https://asrank.caida.org/asns/15169) | 13.7 | 2.4 | 26.6% | 261 |
| [AS16637](https://asrank.caida.org/asns/16637) | 25.8 | 25.1 | 54.9% | 257 |
| [AS37100](https://asrank.caida.org/asns/37100) | 0.3 | 0.0 | 0.2% | 99 |
| [AS30844](https://asrank.caida.org/asns/30844) | 21.1 | 22.1 | 41.6% | 71 |
| [AS37223](https://asrank.caida.org/asns/37223) | 1.8 | 1.7 | 2.4% | 64 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.4 | 0.4 | 0.8% | 61 |
| [AS36994](https://asrank.caida.org/asns/36994) | 4.8 | 0.0 | 6.3% | 59 |
| [AS37187](https://asrank.caida.org/asns/37187) | 15.6 | 23.9 | 53.9% | 40 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.2 | 0.1 | 0.4% | 31 |

By country, **ZA** contributes the most to RTT with a mean of 10.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 10.5 | 0.8 | 5,386 |
| ZM | 2.3 | 0.0 | 142 |
| MZ | 1.8 | 1.7 | 64 |
| ZW | 0.2 | 0.0 | 40 |
| US | 0.0 | 0.0 | 12 |
| KE | 0.0 | 0.0 | 10 |

### August 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.5 ms** per traceroute (6.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.5 | 1.2 | 6.5% | 1,037 |
| [AS16637](https://asrank.caida.org/asns/16637) | 22.7 | 25.2 | 43.0% | 299 |
| [AS30844](https://asrank.caida.org/asns/30844) | 28.6 | 23.3 | 52.2% | 83 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.8 | 0.5 | 1.5% | 77 |
| [AS36994](https://asrank.caida.org/asns/36994) | 0.6 | 0.6 | 0.8% | 51 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.6 | 0.0 | 1.2% | 45 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.5 | 1.5 | 3.0% | 40 |
| [AS37662](https://asrank.caida.org/asns/37662) | 5.6 | 0.8 | 10.1% | 38 |
| [AS37187](https://asrank.caida.org/asns/37187) | 10.4 | 7.2 | 9.8% | 37 |
| [AS37678](https://asrank.caida.org/asns/37678) | 30.0 | 29.3 | 110.6% | 7 |

By country, **ZA** contributes the most to RTT with a mean of 2.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.8 | 0.8 | 2,812 |
| ZM | 15.1 | 14.4 | 425 |
| ZW | 3.2 | 0.2 | 68 |
| GB | 18.3 | 0.5 | 9 |
| BW | 23.5 | 22.9 | 7 |
| MW | 0.1 | 0.1 | 2 |
| NL | 162.2 | 162.2 | 1 |

### September 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.8 ms** per traceroute (7.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.8 | 1.4 | 7.9% | 1,338 |
| [AS30844](https://asrank.caida.org/asns/30844) | 31.7 | 23.5 | 59.4% | 248 |
| [AS16637](https://asrank.caida.org/asns/16637) | 25.8 | 24.6 | 45.5% | 217 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.5 | 0.0 | 1.2% | 161 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.1 | 1.5 | 9.3% | 142 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.9 | 0.4 | 1.8% | 102 |
| [AS37662](https://asrank.caida.org/asns/37662) | 1165.4 | 15.9 | 4386.2% | 101 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8.5 | 0.9 | 7.0% | 55 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2341.3 | 0.2 | 9915.6% | 34 |
| [AS37187](https://asrank.caida.org/asns/37187) | 8.7 | 7.1 | 10.4% | 30 |

By country, **ZA** contributes the most to RTT with a mean of 39.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 39.2 | 0.8 | 4,393 |
| ZM | 1.7 | 0.0 | 718 |
| KE | 22.0 | 0.4 | 78 |
| ZW | 3.1 | 0.4 | 63 |
| GB | 40.6 | 4.1 | 26 |
| NL | 14.6 | 5.3 | 25 |
| US | 0.0 | 0.0 | 23 |
| MZ | 1.4 | 1.3 | 22 |

### October 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.2 ms** per traceroute (7.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.2 | 1.3 | 7.9% | 1,123 |
| [AS30844](https://asrank.caida.org/asns/30844) | 41.6 | 24.4 | 67.9% | 108 |
| [AS37662](https://asrank.caida.org/asns/37662) | 56.0 | 21.0 | 172.9% | 105 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.7 | 1.5 | 9.2% | 98 |
| [AS37146](https://asrank.caida.org/asns/37146) | 5.5 | 0.5 | 12.3% | 76 |
| [AS16637](https://asrank.caida.org/asns/16637) | 23.9 | 25.5 | 57.3% | 58 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.5 | 7.3 | 9.6% | 52 |
| [AS37223](https://asrank.caida.org/asns/37223) | 1.3 | 1.3 | 1.7% | 49 |
| [AS36944](https://asrank.caida.org/asns/36944) | 2.6 | 0.1 | 2.3% | 35 |
| [AS37532](https://asrank.caida.org/asns/37532) | 0.0 | 0.0 | 0.0% | 33 |

By country, **ZA** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 11.0 | 0.8 | 3,226 |
| ZM | 2.8 | 0.0 | 537 |
| KE | 25.3 | 0.5 | 53 |
| MZ | 1.3 | 1.3 | 50 |
| US | 0.0 | 0.0 | 25 |
| NL | 8.4 | 5.5 | 20 |
| GB | 58.0 | 0.3 | 18 |
| PT | 24.7 | 0.0 | 11 |

### November 2026

The single largest RTT contributor is **AS2018**, adding a mean of **16.1 ms** per traceroute (17.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 16.1 | 16.6 | 17.1% | 1,003 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1.5 | 0.5 | 1.0% | 532 |
| [AS36962](https://asrank.caida.org/asns/36962) | 3.5 | 0.2 | 4.3% | 160 |
| [AS30844](https://asrank.caida.org/asns/30844) | 65.1 | 27.2 | 76.3% | 148 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.7 | 0.0 | 1.1% | 107 |
| [AS37662](https://asrank.caida.org/asns/37662) | 30.4 | 12.0 | 44.3% | 104 |
| [AS16637](https://asrank.caida.org/asns/16637) | 26.3 | 23.6 | 30.6% | 79 |
| [AS14593](https://asrank.caida.org/asns/14593) | 12308.3 | 686.2 | 36401.8% | 54 |
| [AS36914](https://asrank.caida.org/asns/36914) | 8.7 | 0.4 | 2.4% | 49 |
| [AS36944](https://asrank.caida.org/asns/36944) | 8.2 | 1.4 | 4.7% | 23 |

By country, **ZA** contributes the most to RTT with a mean of 62.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 62.3 | 0.9 | 4,290 |
| ZM | 6.6 | 0.2 | 711 |
| KE | 18.4 | 0.4 | 245 |
| GB | 13.0 | 1.6 | 63 |
| NL | 12.6 | 0.6 | 40 |
| ZW | 4.1 | 0.7 | 39 |
| FR | 7.5 | 9.1 | 14 |
| NA | 12.6 | 8.9 | 11 |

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

