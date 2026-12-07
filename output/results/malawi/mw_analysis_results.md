# Malawi School Traceroute Analysis Results

**Country:** Malawi (MW)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 3,761 | 8,314 | 1,622 | 1,390 | 2,231 | 2,294 | 2,118 | 2,761 | 3,391 | 4,319 | 4,351 | 6,705 | 3,787 | 6,850 | 4,767 | 5,478 | 6,339 | 5,995 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 3,761 (100.0%) | 8,314 (100.0%) | 1,622 (100.0%) | 1,390 (100.0%) | 2,231 (100.0%) | 2,294 (100.0%) | 2,118 (100.0%) | 2,761 (100.0%) | 3,391 (100.0%) | 4,319 (100.0%) | 4,351 (100.0%) | 6,705 (100.0%) | 3,787 (100.0%) | 6,850 (100.0%) | 4,767 (100.0%) | 5,478 (100.0%) | 6,339 (100.0%) | 5,995 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 3,761 | 8,314 | 1,622 | 1,390 | 2,231 | 2,294 | 2,118 | 2,761 | 3,391 | 4,319 | 4,351 | 6,705 | 3,787 | 6,850 | 4,767 | 5,478 | 6,339 | 5,995 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 339 | 808 | 566 | 565 | 791 | 785 | 781 | 908 | 685 | 543 | 577 | 869 | 754 | 904 | 611 | 761 | 957 | 1,032 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 74 | 95 | 106 | 60 | 1 | 198 | 747 | 673 | 886 | 252 | 328 | 367 | 451 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 315 | 0 | 46 | 19 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 3,761 | 8,314 | 1,622 | 1,390 | 2,231 | 1,490 | 822 | 1,022 | 1,688 | 2,675 | 2,677 | 3,343 | 446 | 3,025 | 758 | 527 | 594 | 575 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

9 tests geolocated here were dropped because their IP is listed by more than one country in the same month.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2025-06. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2025-06. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2025-06. Schools that changed address since then are not counted.

> **April 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-04, so this period is filtered with the IPs listed through 2025-06. Schools that changed address since then are not counted.

> **May 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-05, so this period is filtered with the IPs listed through 2025-06. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpt01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 983 | 2,142 | 2,335 | 2,810 | -- | 2,497 | 279 | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 29.0% | 49.6% | 53.7% | 41.9% | 0.0% | 36.5% | 5.9% | 0.0% | 0.0% | 0.0% |
| fra03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 14 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra174 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb01 | -- | -- | -- | -- | -- | 1 | 40 | 5 | 14 | 14 | 266 | 12 | 22 | 62 | 16 | 25 | 142 | 94 | 103 | 29 | 4 | 30 | 521 | -- | -- | -- | -- | -- | 0.0% | 0.5% | 0.3% | 1.0% | 0.6% | 11.6% | 0.6% | 0.8% | 1.8% | 0.4% | 0.6% | 2.1% | 2.5% | 1.5% | 0.6% | 0.1% | 0.5% | 8.7% |
| jnb02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 38 | -- | -- | -- | 1 | 2 | 12 | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | 1 | -- | 1 | 75 | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 1.3% |
| lhr04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 8 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mpm02 (Maputo) | -- | -- | -- | -- | -- | 3,695 | 8,162 | 1,591 | 1,373 | 2,212 | 1,888 | 1,998 | 2,641 | 2,279 | 2,156 | 1,984 | 3,624 | 3,537 | 4,049 | 4,233 | 5,164 | 6,009 | 1,968 | -- | -- | -- | -- | -- | 98.2% | 98.2% | 98.1% | 98.8% | 99.1% | 82.3% | 94.3% | 95.7% | 67.2% | 49.9% | 45.6% | 54.0% | 93.4% | 59.1% | 88.8% | 94.3% | 94.8% | 32.8% |
| nbo01 | -- | -- | -- | -- | -- | 55 | 46 | 26 | 3 | 3 | 77 | 52 | 52 | 48 | 4 | 5 | 117 | 156 | 184 | 225 | 308 | 294 | 3,408 | -- | -- | -- | -- | -- | 1.5% | 0.6% | 1.6% | 0.2% | 0.1% | 3.4% | 2.5% | 1.9% | 1.4% | 0.1% | 0.1% | 1.7% | 4.1% | 2.7% | 4.7% | 5.6% | 4.6% | 56.8% |
| nbo328977 | -- | -- | -- | -- | -- | 10 | 66 | -- | -- | 2 | 25 | 56 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.3% | 0.8% | 0.0% | 0.0% | 0.1% | 1.1% | 2.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tnr01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 5 | 23 | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.4% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 698 | 51 | 920 | 87 | 248 | 85 | 128 | 58 | 367 | 117 | 448 | 140 | 683 | 167 | 863 | 193 | 1,873 | 155 | 2,977 | 105 | 3,630 | 228 | 5,716 | 436 | 3,057 | 412 | 6,046 | 522 | 3,816 | 290 | 4,227 | 366 | 4,668 | 383 | 4,297 | 430 |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1,671 | 178 | 3,450 | 456 | 700 | 293 | 625 | 291 | 954 | 435 | 678 | 345 | 627 | 293 | 746 | 377 | 545 | 260 | 428 | 176 | 324 | 170 | 570 | 254 | 426 | 221 | 505 | 231 | 437 | 195 | 464 | 196 | 510 | 250 | 674 | 279 |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 756 | 86 | 1,792 | 230 | 393 | 171 | 438 | 191 | 419 | 202 | 710 | 273 | 630 | 300 | 819 | 315 | 618 | 248 | 565 | 241 | 397 | 179 | 414 | 177 | 304 | 121 | 299 | 151 | 193 | 97 | 365 | 160 | 709 | 279 | 679 | 297 |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 160 | 6 | 1,100 | 6 | 84 | 4 | -- | -- | 82 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | 27 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 178 | 3 | 38 | 4 | 61 | 4 | 26 | 3 |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 463 | 17 | 821 | 21 | 165 | 11 | 183 | 24 | 409 | 33 | 143 | 25 | 178 | 21 | 287 | 22 | 336 | 21 | 306 | 17 | -- | -- | 5 | 2 | -- | -- | -- | -- | 30 | 1 | 25 | 3 | 30 | 2 | 22 | 1 |
| [AS328916](https://asrank.caida.org/asns/328916) | MUBVUMELA CORPORATION PTY LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 281 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS329220](https://asrank.caida.org/asns/329220) | Department of E-Government | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 66 | 11 | 244 | 17 | 203 | 18 | 151 | 15 |
| [AS36969](https://asrank.caida.org/asns/36969) | Malawi Telecommunications Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 61 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 1 | 65 | 1 | 77 | 1 | 85 | 1 |
| [AS328919](https://asrank.caida.org/asns/328919) | Open Connect Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 1 | 79 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS329434](https://asrank.caida.org/asns/329434) | Datacom.mw Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 63 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS328949](https://asrank.caida.org/asns/328949) | Converged Technology Networks Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 24 | 4 | 32 | 4 | 50 | 3 |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 46 | 1 | 19 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 34 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS37713](https://asrank.caida.org/asns/37713) | Access Communications Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 34 | 13 | 26 | 10 | 32 | 15 | 1 | 1 |
| [AS327941](https://asrank.caida.org/asns/327941) | SIMBANET MALAWI LIMITED | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 22 | 1 | 29 | 1 | 16 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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

The AS-level graph for this period contains 23 autonomous systems connected by 40 observed edges, built from 3,757 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 85 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 40 | 3,757 |
| AS-city | 85 | 153 | 3,757 |
- IXP nodes in AS-city graph: **8**

### July 2025

The AS-level graph for this period contains 35 autonomous systems connected by 70 observed edges, built from 8,289 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 119 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 35 | 70 | 8,289 |
| AS-city | 119 | 255 | 8,314 |
- IXP nodes in AS-city graph: **7**

### August 2025

The AS-level graph for this period contains 23 autonomous systems connected by 42 observed edges, built from 1,617 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 86 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 42 | 1,617 |
| AS-city | 86 | 160 | 1,622 |
- IXP nodes in AS-city graph: **6**

### September 2025

The AS-level graph for this period contains 19 autonomous systems connected by 33 observed edges, built from 1,378 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 56 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 33 | 1,378 |
| AS-city | 56 | 105 | 1,390 |
- IXP nodes in AS-city graph: **4**

### October 2025

The AS-level graph for this period contains 21 autonomous systems connected by 36 observed edges, built from 2,217 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 73 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 36 | 2,217 |
| AS-city | 73 | 132 | 2,231 |
- IXP nodes in AS-city graph: **5**

### November 2025

The AS-level graph for this period contains 27 autonomous systems connected by 55 observed edges, built from 2,246 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 120 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 55 | 2,246 |
| AS-city | 120 | 215 | 2,285 |
- IXP nodes in AS-city graph: **7**

### December 2025

The AS-level graph for this period contains 20 autonomous systems connected by 45 observed edges, built from 2,090 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 81 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 45 | 2,090 |
| AS-city | 81 | 176 | 2,092 |
- IXP nodes in AS-city graph: **8**

### January 2026

The AS-level graph for this period contains 29 autonomous systems connected by 56 observed edges, built from 2,725 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 156 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 29 | 56 | 2,725 |
| AS-city | 156 | 297 | 2,739 |
- IXP nodes in AS-city graph: **8**

### February 2026

The AS-level graph for this period contains 29 autonomous systems connected by 72 observed edges, built from 3,372 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 163 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 29 | 72 | 3,372 |
| AS-city | 163 | 318 | 3,386 |
- IXP nodes in AS-city graph: **6**

### March 2026

The AS-level graph for this period contains 24 autonomous systems connected by 49 observed edges, built from 4,317 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 138 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 49 | 4,317 |
| AS-city | 138 | 251 | 4,318 |
- IXP nodes in AS-city graph: **6**

### April 2026

The AS-level graph for this period contains 25 autonomous systems connected by 51 observed edges, built from 4,347 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 86 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 51 | 4,347 |
| AS-city | 86 | 153 | 4,347 |
- IXP nodes in AS-city graph: **7**

### May 2026

The AS-level graph for this period contains 29 autonomous systems connected by 66 observed edges, built from 6,603 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 104 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 29 | 66 | 6,603 |
| AS-city | 104 | 205 | 6,697 |
- IXP nodes in AS-city graph: **7**

### June 2026

The AS-level graph for this period contains 21 autonomous systems connected by 38 observed edges, built from 3,681 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 70 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 38 | 3,681 |
| AS-city | 70 | 131 | 3,787 |
- IXP nodes in AS-city graph: **4**

### July 2026

The AS-level graph for this period contains 27 autonomous systems connected by 67 observed edges, built from 6,705 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 129 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 67 | 6,705 |
| AS-city | 129 | 268 | 6,758 |
- IXP nodes in AS-city graph: **7**

### August 2026

The AS-level graph for this period contains 31 autonomous systems connected by 74 observed edges, built from 4,760 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 119 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 74 | 4,760 |
| AS-city | 119 | 233 | 4,767 |
- IXP nodes in AS-city graph: **7**

### September 2026

The AS-level graph for this period contains 33 autonomous systems connected by 81 observed edges, built from 5,422 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 125 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 81 | 5,422 |
| AS-city | 125 | 279 | 5,423 |
- IXP nodes in AS-city graph: **6**

### October 2026

The AS-level graph for this period contains 34 autonomous systems connected by 90 observed edges, built from 6,285 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 142 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 34 | 90 | 6,285 |
| AS-city | 142 | 327 | 6,290 |
- IXP nodes in AS-city graph: **6**

### November 2026

The AS-level graph for this period contains 33 autonomous systems connected by 93 observed edges, built from 5,765 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 146 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 93 | 5,765 |
| AS-city | 146 | 343 | 5,961 |
- IXP nodes in AS-city graph: **6**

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

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 3,927 km (median 2,584 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 9.0 | 8.3 / 9.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 3927.1 / 2584.2 | 3927.1 / 2584.2 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **8.7 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 4,409 km (median 2,607 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.7 / 9.0 | 8.7 / 9.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 4409.5 / 2606.9 | 4409.5 / 2606.9 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 3,459 km (median 1,964 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 7.0 | 7.7 / 7.0 |
| **AS Path Length** | 3.6 / 3.0 | 3.6 / 3.0 |
| **Geographic Distance (km)** | 3459.1 / 1963.6 | 3459.1 / 1963.6 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 3,039 km (median 1,963 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 6.0 | 7.1 / 6.0 |
| **AS Path Length** | 3.6 / 3.0 | 3.6 / 3.0 |
| **Geographic Distance (km)** | 3039.5 / 1963.4 | 3039.5 / 1963.4 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **4.0 autonomous systems** on average. The mean geographic path distance is 2,871 km (median 1,963 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 7.0 | 7.2 / 7.0 |
| **AS Path Length** | 4.0 / 4.0 | 4.0 / 4.0 |
| **Geographic Distance (km)** | 2870.8 / 1963.4 | 2870.8 / 1963.4 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **6.6 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 2,761 km (median 1,963 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.6 / 6.0 | 6.6 / 6.0 |
| **AS Path Length** | 3.5 / 3.0 | 3.5 / 3.0 |
| **Geographic Distance (km)** | 2761.2 / 1963.4 | 2761.2 / 1963.4 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 3,724 km (median 1,963 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 7.0 | 7.1 / 7.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 3724.1 / 1963.4 | 3724.1 / 1963.4 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **3.7 autonomous systems** on average. The mean geographic path distance is 4,296 km (median 1,964 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 7.0 | 7.7 / 7.0 |
| **AS Path Length** | 3.7 / 4.0 | 3.7 / 4.0 |
| **Geographic Distance (km)** | 4296.4 / 1964.3 | 4296.4 / 1964.3 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 7,677 km (median 2,772 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 7.0 | 7.7 / 7.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 7676.5 / 2771.9 | 7676.5 / 2771.9 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 4,166 km (median 2,772 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 7.0 | 7.7 / 7.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 4165.9 / 2771.9 | 4165.9 / 2771.9 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 5,568 km (median 2,772 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 8.0 | 8.0 / 8.0 |
| **AS Path Length** | 3.1 / 2.0 | 3.1 / 2.0 |
| **Geographic Distance (km)** | 5568.4 / 2771.9 | 5568.4 / 2771.9 |
| **Countries Traversed** | 1.9 / 1.0 | 1.9 / 1.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 6,335 km (median 2,772 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.2 / 7.0 | 6.2 / 7.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 6335.2 / 2771.9 | 6335.2 / 2771.9 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 7,625 km (median 1,504 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.1 / 3.0 | 5.1 / 3.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 7624.9 / 1504.1 | 7624.9 / 1504.1 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 8,034 km (median 2,772 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 7.0 | 7.4 / 7.0 |
| **AS Path Length** | 3.0 / 2.0 | 3.0 / 2.0 |
| **Geographic Distance (km)** | 8034.5 / 2771.9 | 8034.5 / 2771.9 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **10.2 IP hops** and cross **4.7 autonomous systems** on average. The mean geographic path distance is 3,072 km (median 1,964 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.2 / 10.0 | 10.2 / 10.0 |
| **AS Path Length** | 4.7 / 5.0 | 4.7 / 5.0 |
| **Geographic Distance (km)** | 3072.5 / 1963.6 | 3072.5 / 1963.6 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **9.6 IP hops** and cross **4.2 autonomous systems** on average. The mean geographic path distance is 4,414 km (median 1,964 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.6 / 9.0 | 9.6 / 9.0 |
| **AS Path Length** | 4.2 / 4.0 | 4.2 / 4.0 |
| **Geographic Distance (km)** | 4413.5 / 1963.6 | 4413.5 / 1963.6 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **9.2 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 4,754 km (median 1,964 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.2 / 9.0 | 9.2 / 9.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 4754.0 / 1963.6 | 4754.0 / 1963.6 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **11.7 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 5,552 km (median 5,418 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.7 / 12.0 | 11.7 / 12.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 5551.8 / 5418.1 | 5551.8 / 5418.1 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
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

A crossing rate this high ($f_{\text{IXP}} = 3,518 / 3,761 = 93.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 93.5% of tests cross at least one IXP (3,518 / 3,761)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 1 |
| mpm02 (Maputo) | 95.0% | 0.95 | 3,695 |
| nbo01 | 10.9% | 0.11 | 55 |
| nbo328977 | 0.0% | 0.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 463 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS328919](https://asrank.caida.org/asns/328919) | Open Connect Limited | **100.0%** | 13 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.4%** | 698 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (98.7%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.6%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.1%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **97.6%** | 756 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (88.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.7%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **89.4%** | 160 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (86.2%), [LINX LON2](https://www.peeringdb.com/search?q=LINX%20LON2) (1.9%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (1.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.6%), [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (0.6%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **87.8%** | 1,671 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (74.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (13.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2,529 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 911 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 65 | ZA | mpm02, nbo01 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 5 | ZA | mpm02 |
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 4 | KE | nbo01 |
| [LINX LON2](https://www.peeringdb.com/search?q=LINX%20LON2) | 3 | GB | mpm02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 3 | NL | mpm02 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 1 | KE | nbo01 |

### July 2025

A crossing rate this high ($f_{\text{IXP}} = 7,814 / 8,314 = 94.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 94.0% of tests cross at least one IXP (7,814 / 8,314)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 22.5% | 0.23 | 40 |
| mpm02 (Maputo) | 95.6% | 0.96 | 8,162 |
| nbo01 | 2.2% | 0.02 | 46 |
| nbo328977 | 0.0% | 0.00 | 66 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 920 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (99.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.5%) |
| [AS36969](https://asrank.caida.org/asns/36969) | Malawi Telecommunications Limited | **100.0%** | 61 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (63.9%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (24.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (11.5%) |
| [AS327941](https://asrank.caida.org/asns/327941) | SIMBANET MALAWI LIMITED | **100.0%** | 22 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.4%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (13.6%) |
| [AS328919](https://asrank.caida.org/asns/328919) | Open Connect Limited | **100.0%** | 79 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (82.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (17.7%) |
| [AS329434](https://asrank.caida.org/asns/329434) | Datacom.mw Limited | **100.0%** | 63 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (61.9%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (20.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (17.5%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **99.8%** | 1,792 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (34.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (20.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (15.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.8%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (14.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (0.4%), +1 more |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **97.9%** | 821 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (72.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.8%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **93.2%** | 1,100 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (41.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (22.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%), [CINX](https://www.peeringdb.com/search?q=CINX) (0.3%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **88.3%** | 3,450 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (47.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (21.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (19.2%) |
| [AS66001](https://asrank.caida.org/asns/66001) |  | **83.3%** | 6 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (50.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (33.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 3,469 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 2,043 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,490 | ZA | jnb01, mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 524 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 277 | ZA | jnb01, mpm02, nbo01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 11 | ZA | mpm02 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 2 | GB | mpm02 |

### August 2025

A crossing rate this high ($f_{\text{IXP}} = 1,475 / 1,622 = 90.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 90.9% of tests cross at least one IXP (1,475 / 1,622)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 0.0% | 0.00 | 5 |
| mpm02 (Maputo) | 92.3% | 0.92 | 1,591 |
| nbo01 | 26.9% | 0.27 | 26 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **100.0%** | 84 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (94.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (4.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.2%) |
| [AS37098](https://asrank.caida.org/asns/37098) | globe internet limited | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327941](https://asrank.caida.org/asns/327941) | SIMBANET MALAWI LIMITED | **100.0%** | 29 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **98.8%** | 248 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (96.4%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.4%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **98.2%** | 165 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (10.9%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **96.2%** | 393 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (66.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (20.1%), [CINX](https://www.peeringdb.com/search?q=CINX) (5.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.3%), [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (0.3%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **82.0%** | 700 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (81.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,083 | ZA | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 280 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 80 | ZA | mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 25 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 6 | KE | nbo01 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 1 | KE | nbo01 |

### September 2025

A crossing rate this high ($f_{\text{IXP}} = 1,300 / 1,390 = 93.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 93.5% of tests cross at least one IXP (1,300 / 1,390)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 14.3% | 0.14 | 14 |
| mpm02 (Maputo) | 94.5% | 0.95 | 1,373 |
| nbo01 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 128 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (100.0%) |
| [AS327941](https://asrank.caida.org/asns/327941) | SIMBANET MALAWI LIMITED | **100.0%** | 16 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **99.8%** | 438 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (73.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (12.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (11.6%), [CINX](https://www.peeringdb.com/search?q=CINX) (2.3%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **99.5%** | 183 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.3%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.2%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **85.9%** | 625 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,053 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 183 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 54 | ZA | mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 10 | ZA | mpm02 |

### October 2025

A crossing rate this high ($f_{\text{IXP}} = 2,121 / 2,231 = 95.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 95.1% of tests cross at least one IXP (2,121 / 2,231)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 0.0% | 0.00 | 14 |
| mpm02 (Maputo) | 95.8% | 0.96 | 2,212 |
| nbo01 | 0.0% | 0.00 | 3 |
| nbo328977 | 50.0% | 0.50 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 367 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (75.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (24.3%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **100.0%** | 82 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 409 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.9%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **99.8%** | 419 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (7.6%), [CINX](https://www.peeringdb.com/search?q=CINX) (1.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.2%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **88.6%** | 954 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,931 | ZA | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 150 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 35 | ZA | mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 4 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1 | KE | nbo328977 |

### November 2025

A crossing rate this high ($f_{\text{IXP}} = 2,065 / 2,294 = 90.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 90.0% of tests cross at least one IXP (2,065 / 2,294)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 86.5% | 0.86 | 266 |
| jnb02 | 92.1% | 0.92 | 38 |
| mpm02 (Maputo) | 90.7% | 0.91 | 1,888 |
| nbo01 | 92.2% | 0.92 | 77 |
| nbo328977 | 68.0% | 0.68 | 25 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 143 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (94.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.6%) |
| [AS328916](https://asrank.caida.org/asns/328916) | MUBVUMELA CORPORATION PTY LTD | **100.0%** | 281 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **99.2%** | 710 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (80.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (10.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.4%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **95.8%** | 448 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.8%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (14.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.8%), [LINX Nairobi](https://www.peeringdb.com/search?q=LINX%20Nairobi) (0.9%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.4%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **74.9%** | 678 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (73.6%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.3%) |
| [AS37105](https://asrank.caida.org/asns/37105) | Neology (Pty) Ltd | 0.0% | 34 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,832 | ZA | jnb01, jnb02, mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 83 | KE | nbo01, nbo328977 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 71 | ZA | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 49 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 25 | ZA | mpm02 |
| [LINX Nairobi](https://www.peeringdb.com/search?q=LINX%20Nairobi) | 4 | KE | nbo328977 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2 | ZA | mpm02, nbo328977 |

### December 2025

A crossing rate this high ($f_{\text{IXP}} = 1,868 / 2,118 = 88.2\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 88.2% of tests cross at least one IXP (1,868 / 2,118)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 83.3% | 0.83 | 12 |
| mpm02 (Maputo) | 89.7% | 0.90 | 1,998 |
| nbo01 | 92.3% | 0.92 | 52 |
| nbo328977 | 32.1% | 0.32 | 56 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 178 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.8%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **99.5%** | 630 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (72.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (10.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (7.9%), [CINX](https://www.peeringdb.com/search?q=CINX) (7.3%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **91.2%** | 683 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (78.2%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (8.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.2%), [LINX Nairobi](https://www.peeringdb.com/search?q=LINX%20Nairobi) (0.3%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **70.2%** | 627 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (68.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,596 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 78 | ZA | jnb01, mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 64 | KE | nbo01, nbo328977 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 50 | ZA | mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 46 | ZA | mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 29 | DE | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 3 | ZA | jnb01 |
| [LINX Nairobi](https://www.peeringdb.com/search?q=LINX%20Nairobi) | 2 | KE | nbo328977 |

### January 2026

A crossing rate this high ($f_{\text{IXP}} = 2,593 / 2,761 = 93.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 93.9% of tests cross at least one IXP (2,593 / 2,761)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra03 | 0.0% | 0.00 | 6 |
| fra04 | 0.0% | 0.00 | 14 |
| fra15830 | 100.0% | 1.00 | 9 |
| fra174 | 0.0% | 0.00 | 5 |
| fra396982 | 0.0% | 0.00 | 12 |
| jnb01 | 36.4% | 0.36 | 22 |
| mpm02 (Maputo) | 96.2% | 0.96 | 2,641 |
| nbo01 | 67.3% | 0.67 | 52 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **99.0%** | 819 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (69.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (22.0%), [CINX](https://www.peeringdb.com/search?q=CINX) (6.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.4%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **97.2%** | 287 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (9.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **93.7%** | 863 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.9%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.0%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **91.8%** | 746 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (63.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (27.6%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.7%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 19.6% | 46 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (19.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,043 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 232 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 180 | ZA | mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 51 | DE | fra15830, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 49 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 34 | KE | nbo01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 3 | ZA | jnb01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | nbo01 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 3,103 / 3,391 = 91.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 91.5% of tests cross at least one IXP (3,103 / 3,391)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 99.9% | 1.00 | 983 |
| jnb01 | 91.9% | 0.92 | 62 |
| lhr04 | 0.0% | 0.00 | 8 |
| lhr07 | 0.0% | 0.00 | 6 |
| lhr396982 | 0.0% | 0.00 | 5 |
| mpm02 (Maputo) | 88.8% | 0.89 | 2,279 |
| nbo01 | 85.4% | 0.85 | 48 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **97.9%** | 336 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (94.9%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **97.7%** | 1,873 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (6.1%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **97.1%** | 545 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (64.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (30.8%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.0%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **67.2%** | 618 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (41.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (22.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.6%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 0.0% | 19 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,424 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 366 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 139 | ZA | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 119 | ZA | cpt01, jnb01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 41 | KE | nbo01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 14 | DE | mpm02 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 4,082 / 4,319 = 94.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 94.5% of tests cross at least one IXP (4,082 / 4,319)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 2,142 |
| jnb01 | 93.8% | 0.94 | 16 |
| jnb02 | 0.0% | 0.00 | 1 |
| mpm02 (Maputo) | 89.2% | 0.89 | 2,156 |
| nbo01 | 50.0% | 0.50 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 2,977 | [JINX](https://www.peeringdb.com/search?q=JINX) (68.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.9%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.0%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **100.0%** | 27 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (70.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.6%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 306 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (73.9%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (26.1%) |
| [AS66001](https://asrank.caida.org/asns/66001) |  | **100.0%** | 7 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (57.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (42.9%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **100.0%** | 9 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (88.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (11.1%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **94.9%** | 428 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (51.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (43.7%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **61.9%** | 565 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.0%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (22.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (10.3%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2,025 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,572 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 423 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 58 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3 | KE | mpm02, nbo01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | mpm02 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 4,090 / 4,351 = 94.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 94.0% of tests cross at least one IXP (4,090 / 4,351)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 2,335 |
| jnb01 | 100.0% | 1.00 | 25 |
| jnb02 | 0.0% | 0.00 | 2 |
| mpm02 (Maputo) | 86.9% | 0.87 | 1,984 |
| nbo01 | 100.0% | 1.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **96.3%** | 324 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (65.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (30.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **96.1%** | 3,630 | [JINX](https://www.peeringdb.com/search?q=JINX) (65.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.6%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.1%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **73.0%** | 397 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (47.9%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (14.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (10.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.5%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2,360 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,355 | ZA | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 269 | ZA | mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 64 | DE | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 43 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 5 | KE | nbo01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 3 | NL | mpm02 |

### May 2026

With a crossing rate of $f_{\text{IXP}} = 3,648 / 6,705 = 54.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 54.4% of tests cross at least one IXP (3,648 / 6,705)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 99.9% | 1.00 | 2,810 |
| jnb01 | 100.0% | 1.00 | 142 |
| jnb02 | 0.0% | 0.00 | 12 |
| mpm02 (Maputo) | 16.3% | 0.16 | 3,624 |
| nbo01 | 92.3% | 0.92 | 117 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **60.9%** | 5,716 | [JINX](https://www.peeringdb.com/search?q=JINX) (51.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.2%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.5%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.0%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | 21.1% | 570 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (14.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.6%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.2%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | 10.9% | 414 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.7%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.4%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | 0.0% | 5 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2,948 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 404 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 108 | KE | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 96 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 84 | DE | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 7 | ZA | mpm02 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 1 | FR | mpm02 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 399 / 3,787 = 10.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 10.5% of tests cross at least one IXP (399 / 3,787)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 94 |
| mpm02 (Maputo) | 4.3% | 0.04 | 3,537 |
| nbo01 | 97.4% | 0.97 | 156 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 12.7% | 3,057 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.9%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (4.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (3.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.1%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | 1.9% | 426 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.9%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | 1.0% | 304 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 152 | KE | nbo01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 150 | DE | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 94 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 | ZA | mpm02 |

### July 2026

A crossing rate this high ($f_{\text{IXP}} = 4,971 / 6,850 = 72.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 72.6% of tests cross at least one IXP (4,971 / 6,850)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 99.4% | 0.99 | 2,497 |
| jnb01 | 93.2% | 0.93 | 103 |
| jnb02 | 0.0% | 0.00 | 5 |
| jnb03 | 0.0% | 0.00 | 12 |
| mpm02 (Maputo) | 56.6% | 0.57 | 4,049 |
| nbo01 | 55.4% | 0.56 | 184 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **75.8%** | 6,046 | [JINX](https://www.peeringdb.com/search?q=JINX) (35.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (9.4%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.1%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **59.5%** | 299 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (16.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.3%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | 42.2% | 505 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (39.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2,149 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,114 | ZA | cpt01, jnb01, mpm02, nbo01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 570 | DE | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 62 | KE | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 61 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 9 | ZA | mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 7 | ZA | mpm02, nbo01 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 4,531 / 4,767 = 95.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 95.0% of tests cross at least one IXP (4,531 / 4,767)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 279 |
| jnb01 | 72.4% | 0.72 | 29 |
| jnb03 | 0.0% | 0.00 | 1 |
| mpm02 (Maputo) | 97.7% | 0.98 | 4,233 |
| nbo01 | 42.2% | 0.43 | 225 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36969](https://asrank.caida.org/asns/36969) | Malawi Telecommunications Limited | **100.0%** | 13 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 30 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (90.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.0%) |
| [AS37713](https://asrank.caida.org/asns/37713) | Access Communications Ltd | **100.0%** | 34 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **97.4%** | 193 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (47.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (37.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (10.9%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.1%) |
| [AS329220](https://asrank.caida.org/asns/329220) | Department of E-Government | **97.0%** | 66 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (51.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (45.5%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **96.6%** | 178 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (73.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (12.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **95.1%** | 3,816 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (5.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.2%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.0%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **92.0%** | 437 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.6%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3,807 | ZA | cpt01, jnb01, mpm02, nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 284 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 190 | ZA | cpt01, jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 171 | DE | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 44 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 36 | ZA | mpm02 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 1 | FR | mpm02 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 5,142 / 5,478 = 93.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 93.9% of tests cross at least one IXP (5,142 / 5,478)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 50.0% | 0.50 | 4 |
| mpm02 (Maputo) | 97.5% | 0.98 | 5,164 |
| nbo01 | 32.8% | 0.35 | 308 |
| tnr01 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 25 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (88.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (12.0%) |
| [AS37713](https://asrank.caida.org/asns/37713) | Access Communications Ltd | **100.0%** | 26 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328949](https://asrank.caida.org/asns/328949) | Converged Technology Networks Limi. | **100.0%** | 24 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (41.7%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (33.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.0%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **98.6%** | 365 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (72.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (19.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.6%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.2%) |
| [AS329220](https://asrank.caida.org/asns/329220) | Department of E-Government | **97.5%** | 244 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.5%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **97.4%** | 38 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (81.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (13.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **94.3%** | 4,227 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.3%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.3%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **90.9%** | 464 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (74.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (15.3%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.1%) |
| [AS36969](https://asrank.caida.org/asns/36969) | Malawi Telecommunications Limited | 36.9% | 65 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (30.8%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (6.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 4,656 | ZA | jnb01, mpm02, nbo01, tnr01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 224 | DE | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 196 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 40 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 25 | ZA | mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 8 | GB | nbo01 |

### October 2026

A crossing rate this high ($f_{\text{IXP}} = 5,992 / 6,339 = 94.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 94.5% of tests cross at least one IXP (5,992 / 6,339)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 83.3% | 0.83 | 30 |
| jnb03 | 100.0% | 1.00 | 1 |
| mpm02 (Maputo) | 98.1% | 0.98 | 6,009 |
| nbo01 | 23.5% | 0.27 | 294 |
| tnr01 | 100.0% | 1.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36969](https://asrank.caida.org/asns/36969) | Malawi Telecommunications Limited | **100.0%** | 77 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **100.0%** | 30 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (96.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%) |
| [AS37713](https://asrank.caida.org/asns/37713) | Access Communications Ltd | **100.0%** | 32 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **100.0%** | 17 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (100.0%) |
| [AS328949](https://asrank.caida.org/asns/328949) | Converged Technology Networks Limi. | **100.0%** | 32 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (93.8%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (6.2%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **98.4%** | 61 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (63.9%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (16.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.6%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **97.6%** | 709 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (59.0%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (22.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (15.1%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **96.3%** | 510 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (58.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.0%) |
| [AS329220](https://asrank.caida.org/asns/329220) | Department of E-Government | **95.6%** | 203 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (92.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **93.6%** | 4,668 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.4%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 5,062 | ZA | jnb01, jnb03, mpm02, nbo01, tnr01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 549 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 233 | DE | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 108 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 48 | KE | nbo01 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 1 | FR | mpm02 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 4,973 / 5,995 = 83.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 83.0% of tests cross at least one IXP (4,973 / 5,995)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 60.1% | 0.60 | 521 |
| jnb03 | 0.0% | 0.00 | 75 |
| mpm02 (Maputo) | 97.6% | 0.98 | 1,968 |
| nbo01 | 79.7% | 0.80 | 3,408 |
| tnr01 | 100.0% | 1.00 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37713](https://asrank.caida.org/asns/37713) | Access Communications Ltd | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328949](https://asrank.caida.org/asns/328949) | Converged Technology Networks Limi. | **100.0%** | 50 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (88.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.0%) |
| [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | **90.9%** | 22 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (59.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.6%** | 4,297 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (78.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (6.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | **81.4%** | 679 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.9%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (22.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (17.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.8%) |
| [AS36969](https://asrank.caida.org/asns/36969) | Malawi Telecommunications Limited | **78.8%** | 85 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (40.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (38.8%) |
| [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | **65.1%** | 674 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (36.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (18.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.9%) |
| [AS36913](https://asrank.caida.org/asns/36913) | TELEKOM NETWORKS MALAWI LTD | **57.7%** | 26 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (42.3%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (15.4%) |
| [AS329220](https://asrank.caida.org/asns/329220) | Department of E-Government | 41.1% | 151 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (41.1%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | 20.0% | 10 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (20.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3,811 | ZA | jnb01, mpm02, nbo01, tnr01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 767 | KE | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 256 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 107 | DE | mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 28 | GB | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 21 | ZA | jnb01, mpm02 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025


### February 2025


### March 2025


### April 2025


### May 2025


### June 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 99.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.7% **DOMINANT** | 3,749 |
| KE | 30.0% | 1,130 |
| ZM | 6.8% | 254 |
| NG | 3.8% | 144 |
| NA | 1.6% | 59 |
| TZ | 0.7% | 28 |
| ZW | 0.7% | 26 |
| NL | 0.6% | 23 |
| GB | 0.6% | 23 |
| UG | 0.2% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.3% **DOMINANT** | 3,697 |
| MU | 70.5% **DOMINANT** | 2,651 |
| US | 18.5% | 695 |
| GB | 17.8% | 671 |
| IN | 5.2% | 195 |
| ZM | 4.0% | 152 |
| NA | 1.7% | 64 |
| NG | 0.3% | 10 |
| BG | 0.1% | 3 |

### July 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 99.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.5% **DOMINANT** | 8,273 |
| KE | 23.5% | 1,955 |
| ZM | 11.4% | 950 |
| NA | 3.0% | 250 |
| NG | 3.0% | 248 |
| US | 1.2% | 100 |
| TZ | 1.1% | 92 |
| PT | 0.8% | 66 |
| ZW | 0.4% | 34 |
| NL | 0.3% | 25 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.2% **DOMINANT** | 8,166 |
| MU | 63.7% **DOMINANT** | 5,294 |
| GB | 24.0% | 1,998 |
| US | 12.2% | 1,016 |
| ZM | 5.3% | 441 |
| NA | 3.1% | 261 |
| IL | 1.4% | 120 |
| IN | 1.3% | 107 |
| NG | 0.5% | 42 |
| KE | 0.1% | 11 |

### August 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 99.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.1% **DOMINANT** | 1,607 |
| KE | 22.2% | 360 |
| ZM | 7.8% | 126 |
| TZ | 4.0% | 65 |
| NA | 2.3% | 38 |
| ZW | 1.8% | 30 |
| GB | 0.7% | 12 |
| NL | 0.4% | 7 |
| FR | 0.2% | 3 |
| ES | 0.2% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.2% **DOMINANT** | 1,592 |
| MU | 63.1% **DOMINANT** | 1,024 |
| GB | 16.9% | 274 |
| US | 15.5% | 251 |
| NA | 4.7% | 76 |
| ZM | 3.5% | 57 |
| IN | 0.3% | 5 |
| EU | 0.1% | 2 |
| IL | 0.1% | 1 |

### September 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 99.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.0% **DOMINANT** | 1,376 |
| KE | 14.9% | 207 |
| ZM | 8.3% | 116 |
| TZ | 4.2% | 58 |
| NA | 3.9% | 54 |
| ZW | 1.9% | 26 |
| BW | 1.1% | 15 |
| GB | 0.2% | 3 |
| NL | 0.1% | 1 |
| DE | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.8% **DOMINANT** | 1,373 |
| MU | 53.5% **DOMINANT** | 744 |
| GB | 20.4% | 283 |
| US | 9.3% | 129 |
| NA | 3.9% | 54 |
| ZM | 3.3% | 46 |
| IL | 1.4% | 20 |

### October 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 99.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.3% **DOMINANT** | 2,216 |
| KE | 13.9% | 309 |
| ZM | 5.3% | 118 |
| TZ | 4.8% | 106 |
| BW | 4.0% | 89 |
| NA | 1.5% | 34 |
| ZW | 1.2% | 26 |
| NL | 0.1% | 3 |
| GB | 0.1% | 3 |
| PT | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.2% **DOMINANT** | 2,213 |
| MU | 37.7% | 841 |
| GB | 17.3% | 386 |
| US | 16.5% | 368 |
| ZM | 2.2% | 49 |
| NA | 1.6% | 35 |
| IL | 0.6% | 14 |
| IN | 0.6% | 13 |
| SE | 0.0% | 1 |

### November 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 82.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 82.7% **DOMINANT** | 1,897 |
| ZM | 12.3% | 283 |
| TZ | 7.6% | 174 |
| KE | 4.1% | 93 |
| ZW | 1.6% | 36 |
| US | 1.5% | 35 |
| NA | 1.0% | 22 |
| PT | 0.3% | 8 |
| NG | 0.2% | 5 |
| FR | 0.2% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 82.7% **DOMINANT** | 1,897 |
| GB | 27.6% | 633 |
| MU | 23.1% | 530 |
| US | 20.6% | 472 |
| ZM | 3.9% | 89 |
| NA | 1.2% | 28 |
| IL | 0.5% | 12 |
| EU | 0.0% | 1 |

### December 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 94.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 94.6% **DOMINANT** | 2,004 |
| ZM | 7.1% | 150 |
| TZ | 7.0% | 149 |
| KE | 5.3% | 113 |
| US | 2.5% | 54 |
| DE | 2.5% | 53 |
| FR | 2.5% | 53 |
| NA | 2.2% | 46 |
| ZW | 1.4% | 30 |
| UG | 0.4% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 94.6% **DOMINANT** | 2,004 |
| MU | 55.5% **DOMINANT** | 1,175 |
| US | 31.3% | 662 |
| GB | 19.9% | 421 |
| ZM | 2.5% | 52 |
| NA | 2.2% | 46 |
| IL | 0.4% | 9 |
| KE | 0.1% | 3 |

### January 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 96.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 96.6% **DOMINANT** | 2,668 |
| TZ | 11.6% | 321 |
| KE | 10.9% | 302 |
| NA | 6.7% | 185 |
| ZM | 4.7% | 129 |
| DE | 3.6% | 100 |
| FR | 3.4% | 93 |
| US | 2.2% | 62 |
| UG | 0.8% | 22 |
| GB | 0.7% | 20 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 95.8% **DOMINANT** | 2,645 |
| MU | 65.8% **DOMINANT** | 1,817 |
| US | 32.4% | 895 |
| GB | 19.6% | 541 |
| NA | 6.7% | 186 |
| ZM | 3.3% | 92 |
| IN | 0.6% | 17 |
| NL | 0.3% | 9 |
| KE | 0.3% | 9 |
| EU | 0.2% | 6 |

### February 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 68.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 68.2% **DOMINANT** | 2,312 |
| US | 13.1% | 444 |
| KE | 10.8% | 366 |
| NA | 7.6% | 257 |
| FR | 7.2% | 245 |
| PT | 6.0% | 205 |
| ES | 6.0% | 202 |
| DE | 4.6% | 155 |
| TZ | 2.0% | 68 |
| ZM | 1.9% | 65 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 67.2% **DOMINANT** | 2,279 |
| US | 61.0% **DOMINANT** | 2,070 |
| MU | 46.7% | 1,584 |
| GB | 5.4% | 182 |
| NA | 4.9% | 167 |
| ZZ | 4.8% | 164 |
| ZM | 1.2% | 39 |
| IT | 0.4% | 14 |
| KE | 0.3% | 10 |
| DE | 0.3% | 10 |

### March 2026

By IP geolocation, **ZA** is the most common transit country (50.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 50.0% | 2,159 |
| NA | 6.0% | 260 |
| KE | 5.7% | 245 |
| FR | 5.0% | 214 |
| PT | 4.9% | 213 |
| ES | 4.9% | 213 |
| US | 2.5% | 110 |
| TZ | 2.2% | 94 |
| ZM | 0.7% | 32 |
| DE | 0.1% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 73.9% **DOMINANT** | 3,190 |
| ZA | 49.9% | 2,157 |
| MU | 34.2% | 1,478 |
| ZZ | 3.1% | 132 |
| GB | 2.7% | 116 |
| NA | 2.3% | 99 |
| RW | 0.9% | 40 |
| ZM | 0.6% | 25 |
| EU | 0.0% | 2 |

### April 2026

By IP geolocation, **ZA** is the most common transit country (45.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 45.6% | 1,983 |
| US | 6.4% | 278 |
| PT | 6.2% | 271 |
| FR | 6.0% | 261 |
| KE | 4.8% | 208 |
| DE | 4.3% | 187 |
| ES | 2.4% | 106 |
| TZ | 2.2% | 94 |
| NA | 1.8% | 79 |
| ZM | 0.9% | 37 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 85.7% **DOMINANT** | 3,729 |
| ZA | 45.2% | 1,967 |
| MU | 34.7% | 1,508 |
| GB | 3.8% | 164 |
| NA | 1.9% | 82 |
| ZM | 0.7% | 31 |
| DE | 0.3% | 11 |
| EU | 0.0% | 1 |

### May 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 54.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 54.2% **DOMINANT** | 3,631 |
| US | 8.2% | 548 |
| DE | 6.9% | 463 |
| PT | 6.7% | 448 |
| FR | 5.9% | 396 |
| KE | 1.2% | 82 |
| ES | 0.5% | 34 |
| MU | 0.5% | 33 |
| NA | 0.3% | 21 |
| DJ | 0.3% | 17 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 58.5% **DOMINANT** | 3,920 |
| ZA | 48.4% | 3,244 |
| MU | 15.2% | 1,022 |
| DE | 0.8% | 53 |
| NA | 0.3% | 21 |
| GB | 0.3% | 19 |
| ZM | 0.0% | 3 |
| EU | 0.0% | 2 |

### June 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 94.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 94.2% **DOMINANT** | 3,568 |
| US | 11.3% | 428 |
| PT | 11.1% | 422 |
| DE | 10.2% | 386 |
| FR | 8.7% | 328 |
| DJ | 0.5% | 20 |
| MU | 0.4% | 14 |
| TZ | 0.2% | 7 |
| ZM | 0.1% | 3 |
| ES | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 83.3% **DOMINANT** | 3,155 |
| US | 16.7% | 631 |
| MU | 14.3% | 540 |
| DE | 2.3% | 86 |
| EU | 1.8% | 68 |
| GB | 0.1% | 4 |
| ZM | 0.1% | 2 |
| NA | 0.0% | 1 |

### July 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 59.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 59.8% **DOMINANT** | 4,095 |
| KE | 20.5% | 1,407 |
| US | 9.2% | 630 |
| DE | 8.3% | 571 |
| PT | 7.9% | 544 |
| FR | 6.1% | 418 |
| ZM | 1.4% | 93 |
| TZ | 0.4% | 28 |
| NA | 0.4% | 24 |
| DJ | 0.3% | 22 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 62.7% **DOMINANT** | 4,293 |
| ZA | 56.6% **DOMINANT** | 3,876 |
| MU | 36.9% | 2,531 |
| GB | 2.4% | 166 |
| DE | 1.3% | 86 |
| NA | 0.9% | 62 |
| ZZ | 0.5% | 33 |
| ZM | 0.3% | 22 |

### August 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 92.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 92.7% **DOMINANT** | 4,421 |
| FR | 3.8% | 180 |
| PT | 3.7% | 177 |
| DE | 3.6% | 173 |
| ZM | 3.1% | 149 |
| ES | 1.9% | 92 |
| KE | 1.0% | 47 |
| TZ | 0.9% | 44 |
| NA | 0.8% | 37 |
| ZW | 0.3% | 15 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 89.3% **DOMINANT** | 4,259 |
| MU | 87.0% **DOMINANT** | 4,145 |
| US | 77.1% **DOMINANT** | 3,675 |
| GB | 6.6% | 316 |
| ZM | 1.1% | 51 |
| NA | 1.0% | 49 |
| IN | 0.4% | 20 |
| SE | 0.1% | 3 |

### September 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 98.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.8% **DOMINANT** | 5,412 |
| ZM | 9.3% | 507 |
| DE | 4.1% | 224 |
| US | 3.6% | 197 |
| KE | 1.8% | 96 |
| SG | 1.6% | 89 |
| TZ | 1.1% | 59 |
| PT | 0.8% | 43 |
| NA | 0.7% | 39 |
| ZW | 0.7% | 37 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 93.6% **DOMINANT** | 5,126 |
| MU | 80.1% **DOMINANT** | 4,390 |
| US | 65.0% **DOMINANT** | 3,562 |
| GB | 16.4% | 900 |
| ZM | 5.7% | 314 |
| NA | 1.8% | 98 |
| RW | 0.2% | 11 |
| IN | 0.0% | 2 |
| FR | 0.0% | 1 |

### October 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 98.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.5% **DOMINANT** | 6,242 |
| ZM | 8.9% | 562 |
| KE | 6.8% | 429 |
| US | 4.8% | 306 |
| DE | 3.7% | 234 |
| TZ | 1.8% | 117 |
| NA | 1.6% | 104 |
| PT | 0.9% | 58 |
| FR | 0.8% | 52 |
| ES | 0.5% | 30 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 94.6% **DOMINANT** | 5,999 |
| MU | 79.1% **DOMINANT** | 5,017 |
| US | 59.4% **DOMINANT** | 3,765 |
| GB | 13.9% | 883 |
| NA | 4.9% | 313 |
| ZM | 4.2% | 266 |
| RW | 1.4% | 90 |
| SE | 0.0% | 3 |
| EU | 0.0% | 1 |

### November 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 84.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 84.7% **DOMINANT** | 5,076 |
| ZM | 6.6% | 398 |
| FR | 4.7% | 279 |
| PT | 4.5% | 271 |
| ES | 4.4% | 266 |
| KE | 2.6% | 157 |
| MU | 2.6% | 155 |
| DE | 2.2% | 134 |
| TZ | 2.1% | 128 |
| US | 1.5% | 89 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 68.7% **DOMINANT** | 4,120 |
| MU | 67.7% **DOMINANT** | 4,061 |
| GB | 50.2% **DOMINANT** | 3,010 |
| ZA | 35.8% | 2,149 |
| ZM | 3.4% | 201 |
| NA | 2.1% | 126 |
| RW | 0.6% | 36 |
| SE | 0.1% | 7 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from MW is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### June 2025

3,761 of 3,761 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 59.3% | 2,229 |
| `MW -> KE -> ZA -> MZ` | 24.8% | 932 |
| `MW -> ZM -> ZA -> MZ` | 6.0% | 224 |
| `MW -> KE -> NG -> ZA -> MZ` | 3.8% | 144 |
| `MW -> NA -> ZA -> MZ` | 1.6% | 59 |
| `MW -> ZA -> KE -> MZ` | 1.2% | 46 |
| `MW -> TZ -> ZA -> MZ` | 0.7% | 25 |
| `MW -> ZA -> KE` | 0.6% | 21 |
| `MW -> ZA -> GB -> NL -> KE` | 0.5% | 20 |
| `MW -> KE` | 0.3% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 96.4% | 3,625 |
| MW → ZA | 62.1% | 2,336 |
| MW → KE | 28.9% | 1,087 |
| KE → ZA | 24.8% | 932 |
| MW → ZM | 6.7% | 251 |
| ZM → ZA | 6.4% | 242 |
| KE → NG | 3.8% | 144 |
| NG → ZA | 3.8% | 144 |
| ZA → KE | 2.2% | 84 |
| MW → NA | 1.6% | 59 |
| NA → ZA | 1.6% | 59 |
| KE → MZ | 1.2% | 46 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,750 | 8 | MW (62%) *(first hop)* | -- |
| MZ | 3,695 | 4 | ZA (98%) **gated** | ZA |
| KE | 1,195 | 6 | MW (91%) *(first hop)* | -- |
| ZM | 254 | 2 | MW (99%) *(first hop)* | -- |
| NG | 144 | 1 | KE (100%) **gated** | KE |
| NA | 59 | 1 | MW (100%) *(first hop)* | -- |
| TZ | 28 | 1 | MW (100%) *(first hop)* | -- |
| ZW | 26 | 2 | ZA (62%) | -- |
| GB | 23 | 2 | ZA (87%) **gated** | -- |
| NL | 23 | 1 | GB (100%) **gated** | GB |
| UG | 8 | 1 | KE (100%) **gated** | KE, ZA |
| PT | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **ZA** (98%), **NG** behind **KE** (100%), **GB** behind **ZA** (87%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

8,314 of 8,314 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 60.2% | 5,008 |
| `MW -> KE -> ZA -> MZ` | 12.6% | 1,047 |
| `MW -> ZM -> ZA -> MZ` | 10.8% | 896 |
| `MW -> ZA -> KE -> MZ` | 5.8% | 482 |
| `MW -> KE -> NG -> ZA -> MZ` | 3.0% | 246 |
| `MW -> NA -> ZA -> MZ` | 2.2% | 181 |
| `MW -> US -> KE -> ZA -> MZ` | 1.2% | 96 |
| `MW -> ZA -> KE` | 0.7% | 62 |
| `MW -> NA -> PT -> ZA -> MZ` | 0.6% | 48 |
| `MW -> ZA -> TZ -> KE -> MZ` | 0.5% | 39 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 91.4% | 7,595 |
| MW → ZA | 68.4% | 5,687 |
| MW → KE | 15.6% | 1,293 |
| KE → ZA | 14.0% | 1,163 |
| MW → ZM | 11.3% | 943 |
| ZM → ZA | 11.0% | 913 |
| ZA → KE | 7.0% | 580 |
| KE → MZ | 6.4% | 529 |
| MW → NA | 3.0% | 247 |
| KE → NG | 3.0% | 246 |
| NG → ZA | 3.0% | 246 |
| NA → ZA | 2.4% | 198 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 8,313 | 10 | MW (68%) *(first hop)* | -- |
| MZ | 8,162 | 7 | ZA (93%) **gated** | ZA |
| KE | 2,067 | 8 | MW (63%) *(first hop)* | -- |
| ZM | 950 | 3 | MW (99%) *(first hop)* | -- |
| NA | 250 | 2 | MW (99%) *(first hop)* | -- |
| NG | 248 | 2 | KE (99%) **gated** | -- |
| US | 100 | 1 | MW (100%) *(first hop)* | -- |
| TZ | 92 | 2 | ZA (61%) | -- |
| PT | 66 | 2 | NA (74%) | -- |
| ZW | 34 | 1 | ZM (100%) **gated** | ZM |
| NL | 25 | 3 | GB (72%) | -- |
| FR | 22 | 3 | TZ (77%) | -- |

Gated relationships found: **MZ** behind **ZA** (93%), **NG** behind **KE** (99%), **ZW** behind **ZM** (100%), **GB** behind **ZA** (82%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

1,622 of 1,622 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 64.7% | 1,049 |
| `MW -> KE -> ZA -> MZ` | 16.6% | 270 |
| `MW -> ZM -> ZA -> MZ` | 5.8% | 94 |
| `MW -> ZA -> KE -> MZ` | 2.7% | 44 |
| `MW -> NA -> ZA -> MZ` | 2.3% | 38 |
| `MW -> ZM -> ZW -> ZA -> MZ` | 1.8% | 29 |
| `MW -> TZ -> KE -> ZA -> MZ` | 1.3% | 21 |
| `MW -> ZA -> TZ -> KE -> MZ` | 1.2% | 19 |
| `MW -> TZ -> ZA -> MZ` | 1.0% | 17 |
| `MW -> KE` | 0.4% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 94.0% | 1,524 |
| MW → ZA | 70.0% | 1,135 |
| KE → ZA | 18.0% | 292 |
| MW → KE | 17.1% | 278 |
| MW → ZM | 7.8% | 126 |
| ZM → ZA | 5.9% | 95 |
| KE → MZ | 3.9% | 63 |
| ZA → KE | 3.3% | 54 |
| TZ → KE | 2.7% | 43 |
| MW → TZ | 2.5% | 40 |
| MW → NA | 2.3% | 38 |
| NA → ZA | 2.3% | 38 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,612 | 9 | MW (70%) *(first hop)* | -- |
| MZ | 1,591 | 3 | ZA (96%) **gated** | ZA |
| KE | 386 | 6 | MW (72%) *(first hop)* | -- |
| ZM | 126 | 1 | MW (100%) *(first hop)* | -- |
| TZ | 65 | 4 | MW (62%) *(first hop)* | -- |
| NA | 38 | 1 | MW (100%) *(first hop)* | -- |
| ZW | 30 | 1 | ZM (100%) **gated** | ZM |
| GB | 12 | 3 | ZA (83%) **gated** | -- |
| NL | 7 | 1 | GB (100%) **gated** | GB, ZA |
| ES | 3 | 2 | PT (67%) | -- |
| FR | 3 | 1 | ES (100%) **gated** | ES |
| PT | 2 | 1 | MW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (96%), **ZW** behind **ZM** (100%), **GB** behind **ZA** (83%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

1,390 of 1,390 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 68.0% | 945 |
| `MW -> KE -> ZA -> MZ` | 9.7% | 135 |
| `MW -> ZM -> ZA -> MZ` | 6.4% | 89 |
| `MW -> ZA -> KE -> MZ` | 4.7% | 66 |
| `MW -> NA -> ZA -> MZ` | 3.8% | 53 |
| `MW -> TZ -> ZA -> MZ` | 2.7% | 37 |
| `MW -> ZM -> ZW -> ZA -> MZ` | 1.9% | 26 |
| `MW -> TZ -> ZA -> BW -> MZ` | 1.1% | 15 |
| `MW -> ZA` | 0.9% | 13 |
| `MW -> TZ -> KE -> ZA -> MZ` | 0.3% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 92.8% | 1,290 |
| MW → ZA | 74.0% | 1,029 |
| KE → ZA | 10.0% | 139 |
| MW → KE | 9.7% | 135 |
| MW → ZM | 8.3% | 116 |
| ZM → ZA | 6.5% | 90 |
| KE → MZ | 4.9% | 68 |
| ZA → KE | 4.7% | 66 |
| MW → TZ | 4.0% | 56 |
| NA → ZA | 3.9% | 54 |
| MW → NA | 3.8% | 53 |
| TZ → ZA | 3.7% | 52 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,390 | 6 | MW (74%) *(first hop)* | -- |
| MZ | 1,373 | 3 | ZA (94%) **gated** | ZA |
| KE | 210 | 5 | MW (64%) *(first hop)* | -- |
| ZM | 116 | 1 | MW (100%) *(first hop)* | -- |
| TZ | 58 | 2 | MW (97%) *(first hop)* | -- |
| NA | 54 | 2 | MW (98%) *(first hop)* | -- |
| ZW | 26 | 1 | ZM (100%) **gated** | ZM |
| BW | 15 | 1 | ZA (100%) **gated** | TZ, ZA |
| GB | 3 | 1 | ZA (100%) **gated** | ZA |
| NL | 1 | 1 | GB (100%) **gated** | GB, ZA |
| DE | 1 | 1 | MW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (94%), **ZW** behind **ZM** (100%), **BW** behind **ZA** (100%), **GB** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

2,231 of 2,231 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 74.2% | 1,656 |
| `MW -> ZA -> KE -> MZ` | 8.4% | 187 |
| `MW -> KE -> ZA -> MZ` | 5.0% | 111 |
| `MW -> ZM -> ZA -> MZ` | 4.1% | 92 |
| `MW -> TZ -> BW -> ZA -> MZ` | 3.9% | 88 |
| `MW -> NA -> ZA -> MZ` | 1.5% | 34 |
| `MW -> ZM -> ZW -> ZA -> MZ` | 1.2% | 26 |
| `MW -> ZA` | 0.6% | 14 |
| `MW -> ZA -> TZ -> KE -> MZ` | 0.5% | 11 |
| `MW -> TZ -> ZA -> MZ` | 0.2% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 90.2% | 2,013 |
| MW → ZA | 83.9% | 1,872 |
| KE → MZ | 8.9% | 198 |
| ZA → KE | 8.4% | 188 |
| MW → ZM | 5.3% | 118 |
| MW → KE | 5.0% | 111 |
| KE → ZA | 5.0% | 111 |
| MW → TZ | 4.3% | 95 |
| ZM → ZA | 4.1% | 92 |
| TZ → BW | 3.9% | 88 |
| BW → ZA | 3.9% | 88 |
| MW → NA | 1.5% | 34 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,230 | 8 | MW (84%) *(first hop)* | -- |
| MZ | 2,212 | 3 | ZA (91%) **gated** | ZA |
| KE | 314 | 5 | ZA (60%) | -- |
| ZM | 118 | 1 | MW (100%) *(first hop)* | -- |
| TZ | 106 | 2 | MW (90%) *(first hop)* | -- |
| BW | 89 | 2 | TZ (99%) **gated** | TZ |
| NA | 34 | 1 | MW (100%) *(first hop)* | -- |
| ZW | 26 | 1 | ZM (100%) **gated** | ZM |
| GB | 3 | 1 | ZA (100%) **gated** | ZA |
| NL | 3 | 1 | GB (100%) **gated** | GB, ZA |
| PT | 1 | 1 | MW (100%) *(first hop)* | -- |
| ES | 1 | 1 | PT (100%) **gated** | PT |

Gated relationships found: **MZ** behind **ZA** (91%), **BW** behind **TZ** (99%), **ZW** behind **ZM** (100%), **GB** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

2,294 of 2,294 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 59.5% | 1,364 |
| `MW -> ZA` | 13.3% | 304 |
| `MW -> TZ -> ZA -> MZ` | 7.1% | 162 |
| `MW -> ZM -> ZA -> MZ` | 5.6% | 128 |
| `MW -> KE` | 3.3% | 76 |
| `MW -> ZA -> ZM -> MZ` | 2.5% | 57 |
| `MW -> ZA -> ZM -> KE -> MZ` | 2.4% | 55 |
| `MW -> ZM -> ZW -> ZA -> MZ` | 1.6% | 36 |
| `MW -> KE -> ZA -> MZ` | 1.0% | 24 |
| `MW -> NA -> ZA -> MZ` | 0.9% | 21 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 78.3% | 1,796 |
| ZA → MZ | 76.9% | 1,764 |
| MW → ZM | 7.4% | 170 |
| MW → TZ | 7.3% | 167 |
| TZ → ZA | 7.1% | 162 |
| ZM → ZA | 5.7% | 130 |
| ZA → ZM | 4.9% | 113 |
| MW → KE | 4.4% | 100 |
| KE → MZ | 2.8% | 64 |
| ZM → KE | 2.6% | 60 |
| ZM → MZ | 2.5% | 57 |
| ZM → ZW | 1.6% | 36 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,201 | 10 | MW (82%) *(first hop)* | -- |
| MZ | 1,888 | 5 | ZA (93%) **gated** | -- |
| ZM | 283 | 2 | MW (60%) *(first hop)* | -- |
| KE | 195 | 7 | MW (51%) *(first hop)* | -- |
| TZ | 174 | 2 | MW (96%) *(first hop)* | -- |
| ZW | 36 | 1 | ZM (100%) **gated** | ZM |
| US | 35 | 1 | MW (100%) *(first hop)* | -- |
| NA | 22 | 1 | MW (100%) *(first hop)* | -- |
| PT | 8 | 3 | NG (62%) | -- |
| NG | 5 | 1 | ZA (100%) **gated** | ZA |
| FR | 5 | 1 | PT (100%) **gated** | NG, PT, ZA |
| DJ | 4 | 1 | FR (100%) **gated** | FR, NG, PT, ZA |

Gated relationships found: **MZ** behind **ZA** (93%), **ZW** behind **ZM** (100%), **NG** behind **ZA** (100%), **FR** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

2,118 of 2,118 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 71.5% | 1,514 |
| `MW -> TZ -> ZA -> MZ` | 6.6% | 139 |
| `MW -> ZM -> ZA -> MZ` | 4.1% | 86 |
| `MW -> KE` | 3.4% | 71 |
| `MW -> ZA -> KE -> MZ` | 3.2% | 68 |
| `MW -> NA -> ZA -> MZ` | 2.1% | 45 |
| `MW -> ZA -> FR -> DE -> MZ` | 1.5% | 32 |
| `MW -> US -> KE` | 1.4% | 30 |
| `MW -> ZM -> ZW -> ZA -> MZ` | 1.4% | 29 |
| `MW -> ZA -> FR -> DE -> US -> MZ` | 1.0% | 21 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 86.7% | 1,836 |
| MW → ZA | 79.7% | 1,687 |
| MW → TZ | 6.8% | 145 |
| TZ → ZA | 6.8% | 143 |
| MW → ZM | 5.8% | 122 |
| ZM → ZA | 4.1% | 87 |
| KE → MZ | 4.1% | 86 |
| MW → KE | 4.0% | 85 |
| ZA → KE | 3.8% | 80 |
| ZA → FR | 2.5% | 53 |
| FR → DE | 2.5% | 53 |
| MW → NA | 2.2% | 46 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,016 | 8 | MW (84%) *(first hop)* | -- |
| MZ | 1,998 | 6 | ZA (92%) **gated** | ZA |
| KE | 221 | 7 | MW (38%) *(first hop)* | -- |
| ZM | 150 | 2 | MW (81%) *(first hop)* | -- |
| TZ | 149 | 2 | MW (97%) *(first hop)* | -- |
| US | 54 | 2 | MW (61%) *(first hop)* | -- |
| FR | 53 | 1 | ZA (100%) **gated** | ZA |
| DE | 53 | 1 | FR (100%) **gated** | FR, ZA |
| NA | 46 | 1 | MW (100%) *(first hop)* | -- |
| ZW | 30 | 1 | ZM (100%) **gated** | ZM |
| UG | 9 | 2 | KE (78%) | ZA |
| GB | 2 | 2 | ZA (50%) | -- |

Gated relationships found: **MZ** behind **ZA** (92%), **FR** behind **ZA** (100%), **DE** behind **FR** (100%), **ZW** behind **ZM** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

2,761 of 2,761 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 59.7% | 1,649 |
| `MW -> TZ -> ZA -> MZ` | 10.5% | 290 |
| `MW -> KE -> ZA -> MZ` | 7.2% | 198 |
| `MW -> NA -> ZA -> MZ` | 6.4% | 178 |
| `MW -> ZM -> ZA -> MZ` | 4.1% | 113 |
| `MW -> ZA -> KE -> MZ` | 1.8% | 51 |
| `MW -> ZA -> FR -> DE -> MZ` | 1.5% | 42 |
| `MW -> ZA -> FR -> DE -> US -> MZ` | 1.2% | 33 |
| `MW -> DE` | 0.9% | 26 |
| `MW -> TZ -> KE -> ZA -> MZ` | 0.8% | 21 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 89.4% | 2,468 |
| MW → ZA | 66.8% | 1,843 |
| MW → TZ | 11.6% | 320 |
| TZ → ZA | 10.6% | 292 |
| KE → ZA | 8.0% | 220 |
| MW → KE | 7.6% | 210 |
| MW → NA | 6.7% | 185 |
| NA → ZA | 6.4% | 178 |
| MW → ZM | 4.7% | 129 |
| ZM → ZA | 4.2% | 116 |
| FR → DE | 3.3% | 91 |
| ZA → FR | 3.2% | 89 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,690 | 13 | MW (69%) *(first hop)* | -- |
| MZ | 2,641 | 8 | ZA (93%) **gated** | -- |
| KE | 354 | 8 | MW (59%) *(first hop)* | -- |
| TZ | 321 | 2 | MW (100%) *(first hop)* | -- |
| NA | 185 | 1 | MW (100%) *(first hop)* | -- |
| DE | 141 | 6 | FR (65%) | -- |
| ZM | 129 | 1 | MW (100%) *(first hop)* | -- |
| FR | 98 | 4 | ZA (91%) **gated** | -- |
| US | 62 | 3 | DE (53%) | -- |
| UG | 22 | 1 | KE (100%) **gated** | KE |
| GB | 20 | 5 | ZA (40%) | -- |
| MU | 18 | 3 | ZA (56%) | -- |

Gated relationships found: **MZ** behind **ZA** (93%), **FR** behind **ZA** (91%), **UG** behind **KE** (100%), **ZW** behind **ZM** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

3,391 of 3,391 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 41.4% | 1,404 |
| `MW -> ZA` | 19.2% | 650 |
| `MW -> US -> ZA` | 11.5% | 391 |
| `MW -> KE -> ZA -> MZ` | 9.9% | 336 |
| `MW -> NA -> ZA -> MZ` | 4.1% | 138 |
| `MW -> NA -> PT -> ES -> FR -> ZA -> MZ` | 2.8% | 94 |
| `MW -> DE -> PT -> ES -> FR -> ZA -> MZ` | 2.5% | 86 |
| `MW -> ZM -> ZA -> MZ` | 1.8% | 62 |
| `MW -> TZ -> ZA -> MZ` | 1.7% | 58 |
| `MW -> US -> ZA -> FR -> DE -> MZ` | 1.4% | 46 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 65.2% | 2,211 |
| MW → ZA | 61.8% | 2,096 |
| MW → US | 13.1% | 443 |
| US → ZA | 13.1% | 443 |
| MW → KE | 10.3% | 350 |
| KE → ZA | 10.2% | 346 |
| MW → NA | 7.5% | 256 |
| PT → ES | 5.9% | 201 |
| FR → ZA | 5.8% | 195 |
| ES → FR | 5.7% | 193 |
| NA → ZA | 4.2% | 141 |
| DE → PT | 3.1% | 105 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,357 | 10 | MW (62%) *(first hop)* | -- |
| MZ | 2,279 | 6 | ZA (97%) **gated** | -- |
| US | 444 | 2 | MW (100%) *(first hop)* | -- |
| KE | 414 | 8 | MW (85%) *(first hop)* | -- |
| NA | 257 | 2 | MW (100%) *(first hop)* | -- |
| FR | 245 | 5 | ES (79%) | -- |
| PT | 205 | 4 | DE (51%) | -- |
| ES | 202 | 2 | PT (100%) **gated** | -- |
| DE | 155 | 5 | MW (57%) *(first hop)* | -- |
| TZ | 68 | 2 | MW (93%) *(first hop)* | -- |
| ZM | 65 | 1 | MW (100%) *(first hop)* | -- |
| GB | 27 | 4 | MW (41%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (97%), **ES** behind **PT** (100%), **UG** behind **KE** (90%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

4,319 of 4,319 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA` | 48.2% | 2,081 |
| `MW -> ZA -> MZ` | 35.5% | 1,534 |
| `MW -> KE -> ZA -> MZ` | 5.1% | 220 |
| `MW -> NA -> PT -> ES -> FR -> ZA -> MZ` | 4.2% | 180 |
| `MW -> US -> ZA` | 1.8% | 78 |
| `MW -> TZ -> ZA -> MZ` | 1.7% | 75 |
| `MW -> NA -> ZA -> MZ` | 1.3% | 58 |
| `MW -> ZM -> ZA -> MZ` | 0.7% | 29 |
| `MW -> ZA -> TZ -> KE -> MZ` | 0.4% | 19 |
| `MW -> NA -> US -> PT -> ES -> FR -> ZA -> MZ` | 0.4% | 19 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 84.3% | 3,639 |
| ZA → MZ | 49.4% | 2,132 |
| MW → NA | 6.0% | 260 |
| MW → KE | 5.1% | 222 |
| KE → ZA | 5.1% | 220 |
| ES → FR | 4.9% | 213 |
| PT → ES | 4.9% | 212 |
| FR → ZA | 4.9% | 211 |
| NA → PT | 4.2% | 181 |
| MW → US | 2.1% | 91 |
| US → ZA | 1.8% | 79 |
| MW → TZ | 1.7% | 75 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,318 | 9 | MW (84%) *(first hop)* | -- |
| MZ | 2,156 | 2 | ZA (99%) **gated** | ZA |
| NA | 260 | 1 | MW (100%) *(first hop)* | -- |
| KE | 249 | 4 | MW (89%) *(first hop)* | -- |
| FR | 214 | 2 | ES (100%) **gated** | -- |
| PT | 213 | 3 | NA (85%) **gated** | -- |
| ES | 213 | 2 | PT (100%) **gated** | -- |
| US | 110 | 2 | MW (83%) *(first hop)* | -- |
| TZ | 94 | 2 | MW (80%) *(first hop)* | -- |
| ZM | 32 | 2 | MW (97%) *(first hop)* | -- |
| DE | 3 | 2 | NA (67%) | -- |
| DJ | 1 | 1 | FR (100%) **gated** | FR, PT, US, ZA |

Gated relationships found: **MZ** behind **ZA** (99%), **FR** behind **ES** (100%), **PT** behind **NA** (85%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

4,351 of 4,351 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA` | 54.3% | 2,362 |
| `MW -> ZA -> MZ` | 29.9% | 1,302 |
| `MW -> KE -> ZA -> MZ` | 4.7% | 205 |
| `MW -> US -> ZA -> PT -> FR -> DE -> MZ` | 3.4% | 150 |
| `MW -> TZ -> ZA -> MZ` | 2.1% | 93 |
| `MW -> US -> PT -> ES -> FR -> ZA -> MZ` | 1.6% | 68 |
| `MW -> NA -> ZA -> MZ` | 1.0% | 42 |
| `MW -> ZM -> ZA -> MZ` | 0.9% | 37 |
| `MW -> NA -> US -> PT -> ES -> FR -> ZA -> MZ` | 0.7% | 29 |
| `MW -> US -> ZA -> PT -> DE -> MZ` | 0.3% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 84.3% | 3,669 |
| ZA → MZ | 41.5% | 1,804 |
| MW → US | 5.5% | 239 |
| MW → KE | 4.8% | 208 |
| KE → ZA | 4.8% | 208 |
| US → ZA | 4.1% | 177 |
| ZA → PT | 3.8% | 167 |
| DE → MZ | 3.8% | 166 |
| PT → FR | 3.5% | 154 |
| FR → DE | 3.5% | 151 |
| PT → ES | 2.4% | 105 |
| ES → FR | 2.4% | 105 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,345 | 9 | MW (84%) *(first hop)* | -- |
| MZ | 1,984 | 7 | ZA (91%) **gated** | -- |
| US | 278 | 4 | MW (86%) *(first hop)* | -- |
| PT | 271 | 4 | ZA (62%) | -- |
| FR | 261 | 3 | PT (59%) | -- |
| KE | 213 | 4 | MW (98%) *(first hop)* | -- |
| DE | 187 | 5 | FR (81%) **gated** | -- |
| ES | 106 | 2 | PT (99%) **gated** | -- |
| TZ | 94 | 2 | MW (99%) *(first hop)* | -- |
| NA | 79 | 2 | MW (99%) *(first hop)* | -- |
| ZM | 37 | 1 | MW (100%) *(first hop)* | -- |
| GB | 6 | 2 | DE (50%) | -- |

Gated relationships found: **MZ** behind **ZA** (91%), **DE** behind **FR** (81%), **ES** behind **PT** (99%), **MU** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

6,705 of 6,705 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA` | 44.2% | 2,963 |
| `MW -> ZA -> MZ` | 43.5% | 2,918 |
| `MW -> US -> ZA -> PT -> FR -> DE -> MZ` | 3.7% | 246 |
| `MW -> US -> ZA -> PT -> DE -> MZ` | 1.9% | 128 |
| `MW -> MZ` | 1.4% | 97 |
| `MW -> KE -> ZA -> MZ` | 1.2% | 81 |
| `MW -> US -> ZA -> FR -> DE -> MZ` | 1.2% | 78 |
| `MW -> ZA -> KE` | 0.5% | 31 |
| `MW -> ZA -> MU -> KE` | 0.4% | 26 |
| `MW -> US -> PT -> ES -> FR -> ZA -> MZ` | 0.3% | 17 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 88.7% | 5,944 |
| ZA → MZ | 45.5% | 3,052 |
| MW → US | 8.0% | 535 |
| US → ZA | 7.6% | 511 |
| DE → MZ | 6.8% | 453 |
| ZA → PT | 6.2% | 414 |
| FR → DE | 4.9% | 330 |
| PT → FR | 4.2% | 282 |
| PT → DE | 1.9% | 129 |
| MW → MZ | 1.4% | 97 |
| MW → KE | 1.3% | 90 |
| ZA → FR | 1.2% | 82 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 6,595 | 12 | MW (90%) *(first hop)* | -- |
| MZ | 3,624 | 7 | ZA (84%) **gated** | -- |
| US | 548 | 3 | MW (98%) *(first hop)* | -- |
| DE | 463 | 4 | FR (71%) | -- |
| PT | 448 | 2 | ZA (92%) **gated** | -- |
| FR | 396 | 4 | PT (71%) | -- |
| KE | 199 | 7 | MW (45%) *(first hop)* | -- |
| ES | 34 | 1 | PT (100%) **gated** | PT, US |
| MU | 33 | 1 | ZA (100%) **gated** | ZA |
| NA | 21 | 1 | MW (100%) *(first hop)* | -- |
| DJ | 17 | 1 | FR (100%) **gated** | FR, PT, US, ZA |
| TZ | 15 | 3 | MW (80%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (84%), **PT** behind **ZA** (92%), **ES** behind **PT** (100%), **MU** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

3,787 of 3,787 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 79.8% | 3,022 |
| `MW -> US -> ZA -> PT -> FR -> DE -> MZ` | 4.2% | 160 |
| `MW -> MZ` | 2.8% | 106 |
| `MW -> ZA -> KE` | 2.5% | 95 |
| `MW -> ZA` | 2.5% | 94 |
| `MW -> ZA -> US -> PT -> FR -> DE -> MZ` | 2.5% | 93 |
| `MW -> US -> ZA -> PT -> DE -> MZ` | 1.5% | 58 |
| `MW -> ZA -> US -> PT -> DE -> MZ` | 1.1% | 42 |
| `MW -> US -> ZA -> PT -> FR -> DJ -> KE` | 0.4% | 15 |
| `MW -> US -> ZA -> PT -> DE -> FR -> MZ` | 0.4% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 89.4% | 3,385 |
| ZA → MZ | 79.9% | 3,025 |
| DE → MZ | 9.5% | 359 |
| PT → FR | 7.8% | 295 |
| MW → US | 7.1% | 270 |
| US → ZA | 7.1% | 268 |
| ZA → PT | 6.9% | 262 |
| FR → DE | 6.8% | 256 |
| US → PT | 4.2% | 160 |
| ZA → US | 4.2% | 158 |
| PT → DE | 3.3% | 124 |
| MW → MZ | 2.8% | 106 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,662 | 7 | MW (92%) *(first hop)* | -- |
| MZ | 3,537 | 4 | ZA (86%) **gated** | -- |
| US | 428 | 2 | MW (63%) *(first hop)* | -- |
| PT | 422 | 2 | ZA (62%) | -- |
| DE | 386 | 4 | FR (66%) | -- |
| FR | 328 | 4 | PT (90%) **gated** | -- |
| KE | 156 | 6 | ZA (67%) | -- |
| DJ | 20 | 1 | FR (100%) **gated** | FR, PT, US, ZA |
| MU | 14 | 1 | ZA (100%) **gated** | ZA |
| TZ | 7 | 3 | ZA (71%) | -- |
| ZM | 3 | 1 | MW (100%) *(first hop)* | -- |
| ES | 1 | 1 | PT (100%) **gated** | PT, US, ZA |

Gated relationships found: **MZ** behind **ZA** (86%), **FR** behind **PT** (90%), **DJ** behind **FR** (100%), **MU** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

6,850 of 6,850 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 37.1% | 2,544 |
| `MW -> ZA` | 35.2% | 2,408 |
| `MW -> ZA -> KE -> MZ` | 8.5% | 585 |
| `MW -> US -> ZA -> KE -> PT -> FR -> DE -> MZ` | 4.0% | 276 |
| `MW -> KE -> ZA` | 3.0% | 206 |
| `MW -> US -> ZA -> KE -> PT -> DE -> MZ` | 1.8% | 124 |
| `MW -> KE -> ZA -> MZ` | 1.7% | 115 |
| `MW -> MZ` | 1.5% | 105 |
| `MW -> ZA -> KE` | 1.1% | 77 |
| `MW -> ZM -> ZA -> MZ` | 1.0% | 66 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 83.5% | 5,719 |
| ZA → MZ | 40.7% | 2,791 |
| ZA → KE | 16.7% | 1,142 |
| KE → MZ | 8.6% | 592 |
| DE → MZ | 8.2% | 561 |
| MW → US | 7.9% | 540 |
| US → ZA | 7.9% | 540 |
| KE → PT | 7.1% | 488 |
| FR → DE | 5.7% | 388 |
| PT → FR | 5.6% | 383 |
| MW → KE | 5.0% | 344 |
| KE → ZA | 4.7% | 323 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 6,712 | 7 | MW (85%) *(first hop)* | -- |
| MZ | 4,049 | 4 | ZA (69%) | -- |
| KE | 1,591 | 7 | ZA (72%) | -- |
| US | 630 | 2 | MW (86%) *(first hop)* | -- |
| DE | 571 | 4 | FR (68%) | -- |
| PT | 544 | 4 | KE (90%) **gated** | -- |
| FR | 418 | 4 | PT (92%) **gated** | ZA |
| ZM | 93 | 2 | MW (74%) *(first hop)* | -- |
| TZ | 28 | 2 | MW (89%) *(first hop)* | -- |
| NA | 24 | 1 | MW (100%) *(first hop)* | -- |
| DJ | 22 | 1 | FR (100%) **gated** | FR, PT, US, ZA |
| ES | 2 | 1 | PT (100%) **gated** | PT |

Gated relationships found: **PT** behind **KE** (90%), **FR** behind **PT** (92%), **DJ** behind **FR** (100%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

4,767 of 4,767 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 81.1% | 3,866 |
| `MW -> ZA` | 6.5% | 308 |
| `MW -> ZA -> KE` | 3.6% | 172 |
| `MW -> ZA -> PT -> ES -> FR -> DE -> MZ` | 1.9% | 91 |
| `MW -> ZA -> PT -> FR -> DE -> MZ` | 1.6% | 74 |
| `MW -> ZM -> ZA -> MZ` | 1.4% | 69 |
| `MW -> NA -> ZM -> ZA -> MZ` | 0.7% | 33 |
| `MW -> KE` | 0.7% | 31 |
| `MW -> TZ -> ZA -> MZ` | 0.6% | 30 |
| `MW -> ZM -> KE -> ZA -> MZ` | 0.5% | 25 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 94.9% | 4,524 |
| ZA → MZ | 85.2% | 4,063 |
| ZA → KE | 3.8% | 179 |
| ZA → PT | 3.7% | 176 |
| FR → DE | 3.5% | 169 |
| DE → MZ | 3.5% | 168 |
| MW → ZM | 2.3% | 112 |
| ZM → ZA | 2.2% | 107 |
| PT → ES | 1.9% | 92 |
| ES → FR | 1.9% | 91 |
| PT → FR | 1.8% | 84 |
| MW → KE | 1.1% | 53 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,730 | 9 | MW (96%) *(first hop)* | -- |
| MZ | 4,233 | 4 | ZA (96%) **gated** | ZA |
| KE | 272 | 7 | ZA (66%) | -- |
| FR | 180 | 5 | ES (51%) | -- |
| PT | 177 | 2 | ZA (99%) **gated** | -- |
| DE | 173 | 4 | FR (98%) **gated** | -- |
| ZM | 149 | 2 | MW (75%) *(first hop)* | -- |
| ES | 92 | 1 | PT (100%) **gated** | PT, ZA |
| TZ | 44 | 2 | MW (80%) *(first hop)* | -- |
| NA | 37 | 1 | MW (100%) *(first hop)* | -- |
| ZW | 15 | 1 | ZM (100%) **gated** | ZM |
| DJ | 6 | 1 | FR (100%) **gated** | FR, PT, ZA |

Gated relationships found: **MZ** behind **ZA** (96%), **PT** behind **ZA** (99%), **DE** behind **FR** (98%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

5,478 of 5,478 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 78.0% | 4,273 |
| `MW -> ZM -> ZA -> MZ` | 7.0% | 384 |
| `MW -> ZA -> KE` | 2.8% | 154 |
| `MW -> US -> ZA -> DE -> MZ` | 1.4% | 75 |
| `MW -> KE -> ZA -> MZ` | 1.3% | 73 |
| `MW -> US -> ZA -> KE` | 1.0% | 57 |
| `MW -> TZ -> ZA -> MZ` | 1.0% | 55 |
| `MW -> ZM -> ZA -> KE` | 0.9% | 49 |
| `MW -> MZ` | 0.8% | 46 |
| `MW -> SG -> ZA -> DE -> MZ` | 0.8% | 44 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 88.9% | 4,870 |
| MW → ZA | 82.9% | 4,539 |
| MW → ZM | 8.7% | 475 |
| ZM → ZA | 8.6% | 470 |
| ZA → KE | 5.2% | 285 |
| DE → MZ | 4.1% | 224 |
| ZA → DE | 3.4% | 188 |
| MW → US | 3.2% | 175 |
| US → ZA | 3.0% | 163 |
| MW → KE | 1.6% | 87 |
| KE → ZA | 1.3% | 73 |
| SG → ZA | 1.3% | 70 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 5,416 | 9 | MW (84%) *(first hop)* | -- |
| MZ | 5,164 | 5 | ZA (94%) **gated** | -- |
| ZM | 507 | 2 | MW (94%) *(first hop)* | -- |
| KE | 404 | 10 | ZA (71%) | -- |
| DE | 224 | 4 | ZA (84%) **gated** | ZA |
| US | 197 | 3 | MW (89%) *(first hop)* | -- |
| SG | 89 | 3 | MW (65%) *(first hop)* | -- |
| TZ | 59 | 2 | MW (98%) *(first hop)* | -- |
| PT | 43 | 1 | ZA (100%) **gated** | ZA |
| NA | 39 | 1 | MW (100%) *(first hop)* | -- |
| ZW | 37 | 1 | ZM (100%) **gated** | ZM |
| FR | 36 | 4 | ES (61%) | -- |

Gated relationships found: **MZ** behind **ZA** (94%), **DE** behind **ZA** (84%), **PT** behind **ZA** (100%), **ZW** behind **ZM** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

6,339 of 6,339 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> MZ` | 72.5% | 4,597 |
| `MW -> ZM -> ZA -> MZ` | 7.7% | 488 |
| `MW -> KE -> ZA -> MZ` | 5.2% | 330 |
| `MW -> ZA -> KE` | 2.7% | 170 |
| `MW -> US -> ZA -> DE -> MZ` | 2.2% | 139 |
| `MW -> TZ -> ZA -> MZ` | 1.6% | 102 |
| `MW -> ZA -> KE -> MZ` | 1.3% | 81 |
| `MW -> NA -> ZA -> MZ` | 1.0% | 63 |
| `MW -> US -> ZA -> KE` | 0.7% | 46 |
| `MW -> MZ` | 0.6% | 35 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 89.2% | 5,656 |
| MW → ZA | 77.9% | 4,941 |
| ZM → ZA | 8.8% | 557 |
| MW → ZM | 8.3% | 526 |
| MW → KE | 5.8% | 370 |
| KE → ZA | 5.5% | 348 |
| ZA → KE | 5.1% | 322 |
| US → ZA | 4.0% | 252 |
| MW → US | 4.0% | 251 |
| DE → MZ | 3.7% | 232 |
| ZA → DE | 2.6% | 166 |
| MW → TZ | 1.8% | 115 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 6,273 | 11 | MW (79%) *(first hop)* | -- |
| MZ | 6,009 | 7 | ZA (94%) **gated** | -- |
| KE | 723 | 7 | MW (51%) *(first hop)* | -- |
| ZM | 562 | 3 | MW (94%) *(first hop)* | -- |
| US | 306 | 6 | MW (82%) *(first hop)* | -- |
| DE | 234 | 5 | ZA (71%) | -- |
| TZ | 117 | 2 | MW (98%) *(first hop)* | -- |
| NA | 104 | 4 | MW (94%) *(first hop)* | -- |
| PT | 58 | 5 | ZA (71%) | -- |
| FR | 52 | 4 | ES (46%) | -- |
| ES | 30 | 2 | PT (97%) **gated** | -- |
| DJ | 16 | 1 | FR (100%) **gated** | FR, PT, ZA |

Gated relationships found: **MZ** behind **ZA** (94%), **ES** behind **PT** (97%), **DJ** behind **FR** (100%), **ZW** behind **ZM** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

5,978 of 5,995 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MW -> ZA -> KE` | 43.2% | 2,580 |
| `MW -> ZA -> MZ` | 25.8% | 1,545 |
| `MW -> ZA` | 8.1% | 483 |
| `MW -> KE` | 4.2% | 249 |
| `MW -> ZA -> MU -> PT -> ES -> FR -> KE` | 2.6% | 155 |
| `MW -> KE -> ZA -> MZ` | 2.1% | 127 |
| `MW -> ZM -> ZA -> MZ` | 2.0% | 120 |
| `MW -> ZA -> PT -> ES -> FR -> KE` | 1.8% | 109 |
| `MW -> ZM -> ZA -> KE` | 1.3% | 77 |
| `MW -> US -> ZA -> DE -> MZ` | 1.2% | 72 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MW → ZA | 82.8% | 4,949 |
| ZA → KE | 46.3% | 2,768 |
| ZA → MZ | 31.1% | 1,860 |
| MW → KE | 6.5% | 388 |
| MW → ZM | 5.5% | 330 |
| ZM → ZA | 4.9% | 295 |
| FR → KE | 4.7% | 279 |
| PT → ES | 4.4% | 265 |
| ES → FR | 4.4% | 264 |
| KE → ZA | 2.6% | 157 |
| ZA → MU | 2.6% | 155 |
| MU → PT | 2.6% | 155 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 5,655 | 12 | MW (88%) *(first hop)* | -- |
| KE | 3,565 | 11 | ZA (78%) | -- |
| MZ | 2,005 | 4 | ZA (93%) **gated** | -- |
| ZM | 398 | 3 | MW (83%) *(first hop)* | -- |
| FR | 279 | 2 | ES (95%) **gated** | ZA |
| PT | 271 | 4 | MU (57%) | -- |
| ES | 266 | 2 | PT (100%) **gated** | -- |
| MU | 155 | 1 | ZA (100%) **gated** | ZA |
| DE | 134 | 3 | ZA (71%) | -- |
| TZ | 128 | 3 | MW (95%) *(first hop)* | -- |
| US | 89 | 2 | MW (81%) *(first hop)* | -- |
| ZW | 74 | 1 | ZM (100%) **gated** | ZM |

Gated relationships found: **MZ** behind **ZA** (93%), **FR** behind **ES** (95%), **ES** behind **PT** (100%), **MU** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### June 2025

Chokepoint coverage: **98.2%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.969$, top operator AS36994 carries 98.5% of tests (8 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.969$, top operator AS36994 carries 98.5% of tests (8 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.980$, top operator AS36994 carries 99.0% of tests (28 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3,695 | 98.2% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 2,651 | 70.5% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 671 | 17.8% |
| 4 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 195 | 5.2% |
| 5 | [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | MW | 156 | 4.1% |
| 6 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 155 | 4.1% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 152 | 4.0% |
| 8 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 64 | 1.7% |
| 9 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 64 | 1.7% |
| 10 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 20 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 698 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 160 | 0.79 | [AS36994](https://asrank.caida.org/asns/36994) (88%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 463 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 756 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 1,671 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS328919](https://asrank.caida.org/asns/328919) (Open Connect Limited) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### July 2025

Chokepoint coverage: **98.2%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.971$, top operator AS36994 carries 98.5% of tests (31 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.971$, top operator AS36994 carries 98.5% of tests (31 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.976$, top operator AS36994 carries 98.8% of tests (50 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 8,162 | 98.2% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 5,294 | 63.7% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 1,998 | 24.0% |
| 4 | [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | MW | 1,089 | 13.1% |
| 5 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 525 | 6.3% |
| 6 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 441 | 5.3% |
| 7 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 368 | 4.4% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 261 | 3.1% |
| 9 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 196 | 2.4% |
| 10 | [AS20598](https://asrank.caida.org/asns/20598) | Cyber Space | IL | 120 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 920 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 1,100 | 0.88 | [AS36994](https://asrank.caida.org/asns/36994) (93%) |
| [AS36969](https://asrank.caida.org/asns/36969) (Malawi Telecommunication.) | 61 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 821 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 1,792 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 3,450 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS66001](https://asrank.caida.org/asns/66001) | 6 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327941](https://asrank.caida.org/asns/327941) (SIMBANET MALAWI LIMITED) | 22 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328919](https://asrank.caida.org/asns/328919) (Open Connect Limited) | 79 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS329434](https://asrank.caida.org/asns/329434) (Datacom.mw) | 63 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### August 2025

Chokepoint coverage: **98.1%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.975$, top operator AS36994 carries 98.8% of tests (11 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.975$, top operator AS36994 carries 98.8% of tests (11 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.988$, top operator AS36994 carries 99.4% of tests (21 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,591 | 98.1% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1,024 | 63.1% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 288 | 17.8% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 274 | 16.9% |
| 5 | [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | MW | 83 | 5.1% |
| 6 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 76 | 4.7% |
| 7 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 76 | 4.7% |
| 8 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 57 | 3.5% |
| 9 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 56 | 3.5% |
| 10 | [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | MW | 29 | 1.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 248 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (96%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 84 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 165 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 393 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 700 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS327941](https://asrank.caida.org/asns/327941) (SIMBANET MALAWI LIMITED) | 29 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### September 2025

Chokepoint coverage: **98.8%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.993$, top operator AS36994 carries 99.6% of tests (12 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.993$, top operator AS36994 carries 99.6% of tests (12 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.997$, top operator AS36994 carries 99.9% of tests (15 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,373 | 98.8% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 744 | 53.5% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 318 | 22.9% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 283 | 20.4% |
| 5 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 174 | 12.5% |
| 6 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 54 | 3.9% |
| 7 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 54 | 3.9% |
| 8 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 46 | 3.3% |
| 9 | [AS20598](https://asrank.caida.org/asns/20598) | Cyber Space | IL | 20 | 1.4% |
| 10 | [AS37440](https://asrank.caida.org/asns/37440) | Airtel Malawi Ltd | MW | 16 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 128 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 183 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 438 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 625 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS327941](https://asrank.caida.org/asns/327941) (SIMBANET MALAWI LIMITED) | 16 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### October 2025

Chokepoint coverage: **99.1%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.995$, top operator AS36994 carries 99.8% of tests (14 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.995$, top operator AS36994 carries 99.8% of tests (14 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.998$, top operator AS36994 carries 99.9% of tests (17 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,212 | 99.1% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 1,106 | 49.6% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 841 | 37.7% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 417 | 18.7% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 386 | 17.3% |
| 6 | [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | MW | 82 | 3.7% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 49 | 2.2% |
| 8 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 35 | 1.6% |
| 9 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 34 | 1.5% |
| 10 | [AS20598](https://asrank.caida.org/asns/20598) | Cyber Space | IL | 14 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 367 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 82 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 409 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 419 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 954 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |


### November 2025

Chokepoint coverage: **82.2%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.967$, top operator AS36994 carries 98.3% of tests (376 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.967$, top operator AS36994 carries 98.3% of tests (376 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.967$, top operator AS36994 carries 98.3% of tests (376 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,886 | 82.2% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 839 | 36.6% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 633 | 27.6% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 571 | 24.9% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 530 | 23.1% |
| 6 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 89 | 3.9% |
| 7 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 25 | 1.1% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 24 | 1.0% |
| 9 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 13 | 0.6% |
| 10 | [AS20598](https://asrank.caida.org/asns/20598) | Cyber Space | IL | 12 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 448 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (83%) |
| [AS37105](https://asrank.caida.org/asns/37105) (Neology (Pty) Ltd) | 34 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (3%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 143 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 710 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 678 | 0.97 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS328916](https://asrank.caida.org/asns/328916) (MUBVUMELA) | 281 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (6%) |


### December 2025

Chokepoint coverage: **94.3%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.979$, top operator AS36994 carries 99.0% of tests (99 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.979$, top operator AS36994 carries 99.0% of tests (99 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.979$, top operator AS36994 carries 99.0% of tests (99 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,998 | 94.3% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1,121 | 52.9% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 446 | 21.1% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 421 | 19.9% |
| 5 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 176 | 8.3% |
| 6 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 63 | 3.0% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 52 | 2.5% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 46 | 2.2% |
| 9 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 45 | 2.1% |
| 10 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 23 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 683 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (86%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 178 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 630 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 627 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |


### January 2026

Chokepoint coverage: **95.4%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.941$, top operator AS36994 carries 97.0% of tests (47 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.941$, top operator AS36994 carries 97.0% of tests (47 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.947$, top operator AS36994 carries 97.3% of tests (55 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,633 | 95.4% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1,711 | 62.0% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 541 | 19.6% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 527 | 19.1% |
| 5 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 185 | 6.7% |
| 6 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 179 | 6.5% |
| 7 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 139 | 5.0% |
| 8 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 92 | 3.3% |
| 9 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 56 | 2.0% |
| 10 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 17 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 46 | 0.57 | [AS6453](https://asrank.caida.org/asns/6453) (28%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 863 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 287 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 819 | 0.93 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 746 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |


### February 2026

Chokepoint coverage: **67.0%** of international tests traverse the single most-used transit AS (AS36994), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.825$, top operator AS36994 carries 90.6% of tests (883 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.825$, top operator AS36994 carries 90.6% of tests (883 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.829$, top operator AS36994 carries 90.8% of tests (889 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,272 | 67.0% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1,519 | 44.8% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 318 | 9.4% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 230 | 6.8% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 204 | 6.0% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 196 | 5.8% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 182 | 5.4% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 167 | 4.9% |
| 9 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 164 | 4.8% |
| 10 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 138 | 4.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 19 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (42%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,873 | 0.68 | [AS36994](https://asrank.caida.org/asns/36994) (43%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 336 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 618 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 545 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |


### March 2026

Chokepoint coverage: **49.9%** of international tests traverse the single most-used transit AS (AS36994), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.888$, top operator AS36994 carries 94.1% of tests (2,027 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.888$, top operator AS36994 carries 94.1% of tests (2,027 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.888$, top operator AS36994 carries 94.1% of tests (2,027 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2,156 | 49.9% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1,478 | 34.2% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 1,042 | 24.1% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 213 | 4.9% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 213 | 4.9% |
| 6 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 132 | 3.1% |
| 7 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 130 | 3.0% |
| 8 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 116 | 2.7% |
| 9 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 99 | 2.3% |
| 10 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 60 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,977 | 0.76 | [AS36994](https://asrank.caida.org/asns/36994) (28%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 27 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 306 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 565 | 0.99 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 428 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS66001](https://asrank.caida.org/asns/66001) | 7 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327708](https://asrank.caida.org/asns/327708) (Airtel Rwanda Ltd.) | 9 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### April 2026

Chokepoint coverage: **45.2%** of international tests traverse the single most-used transit AS (AS36994), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.982$, top operator AS36994 carries 99.1% of tests (2,366 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.982$, top operator AS36994 carries 99.1% of tests (2,366 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.982$, top operator AS36994 carries 99.1% of tests (2,366 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,967 | 45.2% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1,503 | 34.5% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 1,165 | 26.8% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 189 | 4.3% |
| 5 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 176 | 4.0% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 164 | 3.8% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 107 | 2.5% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 105 | 2.4% |
| 9 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 79 | 1.8% |
| 10 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 49 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 3,630 | 0.97 | [AS36994](https://asrank.caida.org/asns/36994) (34%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 397 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 324 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### May 2026

Chokepoint coverage: **48.3%** of international tests traverse the single most-used transit AS (AS36994), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.794$, top operator AS36994 carries 88.9% of tests (3,062 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.794$, top operator AS36994 carries 88.9% of tests (3,062 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.794$, top operator AS36994 carries 88.9% of tests (3,062 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3,238 | 48.3% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 865 | 12.9% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 416 | 6.2% |
| 4 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 387 | 5.8% |
| 5 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 157 | 2.3% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 70 | 1.0% |
| 7 | [AS60380](https://asrank.caida.org/asns/60380) | Michael Rottmann trading as P. | DE | 53 | 0.8% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 29 | 0.4% |
| 9 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 21 | 0.3% |
| 10 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 19 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 5,716 | 0.74 | [AS36994](https://asrank.caida.org/asns/36994) (40%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 5 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 414 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 570 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |


### June 2026

Chokepoint coverage: **83.2%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.776$, top operator AS36994 carries 87.9% of tests (200 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.776$, top operator AS36994 carries 87.9% of tests (200 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.776$, top operator AS36994 carries 87.9% of tests (200 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3,152 | 83.2% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 423 | 11.2% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 421 | 11.1% |
| 4 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 117 | 3.1% |
| 5 | [AS60380](https://asrank.caida.org/asns/60380) | Michael Rottmann trading as P. | DE | 86 | 2.3% |
| 6 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 68 | 1.8% |
| 7 | [AS329101](https://asrank.caida.org/asns/329101) | Icon Fiber Solutions | KE | 10 | 0.3% |
| 8 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 8 | 0.2% |
| 9 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 4 | 0.1% |
| 10 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 3 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 3,057 | 0.73 | [AS36994](https://asrank.caida.org/asns/36994) (80%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 304 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 426 | 0.96 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |


### July 2026

Chokepoint coverage: **56.5%** of international tests traverse the single most-used transit AS (AS36994), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.722$, top operator AS36994 carries 84.3% of tests (2,258 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.722$, top operator AS36994 carries 84.3% of tests (2,258 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.724$, top operator AS36994 carries 84.4% of tests (2,262 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3,872 | 56.5% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 2,471 | 36.1% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 1,965 | 28.7% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 545 | 8.0% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 166 | 2.4% |
| 6 | [AS60380](https://asrank.caida.org/asns/60380) | Michael Rottmann trading as P. | DE | 86 | 1.3% |
| 7 | [AS6389](https://asrank.caida.org/asns/6389) | AT&T Enterprises | US | 64 | 0.9% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 61 | 0.9% |
| 9 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 61 | 0.9% |
| 10 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 60 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 6,046 | 0.68 | [AS36994](https://asrank.caida.org/asns/36994) (51%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 299 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 505 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (96%) |


### August 2026

Chokepoint coverage: **88.8%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.860$, top operator AS36994 carries 92.6% of tests (198 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.860$, top operator AS36994 carries 92.6% of tests (198 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.860$, top operator AS36994 carries 92.6% of tests (198 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 4,233 | 88.8% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 4,110 | 86.2% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 3,677 | 77.1% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 316 | 6.6% |
| 5 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 238 | 5.0% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 182 | 3.8% |
| 7 | [AS37294](https://asrank.caida.org/asns/37294) | TELEKOM NETWORKS MALAWI LTD | MW | 178 | 3.7% |
| 8 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 100 | 2.1% |
| 9 | [AS329434](https://asrank.caida.org/asns/329434) | Datacom.mw | MW | 66 | 1.4% |
| 10 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 51 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 3,816 | 0.85 | [AS36994](https://asrank.caida.org/asns/36994) (88%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 178 | 0.73 | [AS36994](https://asrank.caida.org/asns/36994) (84%) |
| [AS36969](https://asrank.caida.org/asns/36969) (Malawi Telecommunication.) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 30 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 193 | 0.89 | [AS36994](https://asrank.caida.org/asns/36994) (94%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 437 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (96%) |
| [AS37713](https://asrank.caida.org/asns/37713) (Access Communications Ltd) | 34 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS329220](https://asrank.caida.org/asns/329220) (Department of E-Governme.) | 66 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |


### September 2026

Chokepoint coverage: **93.4%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.894$, top operator AS36994 carries 94.4% of tests (58 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.894$, top operator AS36994 carries 94.4% of tests (58 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.894$, top operator AS36994 carries 94.4% of tests (58 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 5,118 | 93.4% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 4,350 | 79.4% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband Corporation Ltd | MW | 1,616 | 29.5% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 900 | 16.4% |
| 5 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 314 | 5.7% |
| 6 | [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecom SA | ZA | 197 | 3.6% |
| 7 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 183 | 3.3% |
| 8 | [AS329434](https://asrank.caida.org/asns/329434) | Datacom.mw | MW | 124 | 2.3% |
| 9 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 112 | 2.0% |
| 10 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 98 | 1.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 4,227 | 0.90 | [AS36994](https://asrank.caida.org/asns/36994) (94%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 38 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS36969](https://asrank.caida.org/asns/36969) (Malawi Telecommunication.) | 65 | 0.51 | [AS30844](https://asrank.caida.org/asns/30844) (65%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 25 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 365 | 0.92 | [AS36994](https://asrank.caida.org/asns/36994) (96%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 464 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (93%) |
| [AS37713](https://asrank.caida.org/asns/37713) (Access Communications Ltd) | 26 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328949](https://asrank.caida.org/asns/328949) (Converged Technology Net.) | 24 | 0.35 | [AS37100](https://asrank.caida.org/asns/37100) (42%) |
| [AS329220](https://asrank.caida.org/asns/329220) (Department of E-Governme.) | 244 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (98%) |


### October 2026

Chokepoint coverage: **94.2%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.907$, top operator AS36994 carries 95.1% of tests (60 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.812$, top operator AS36994 carries 89.9% of tests (60 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.907$, top operator AS36994 carries 95.1% of tests (60 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 5,974 | 94.2% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 4,977 | 78.5% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 883 | 13.9% |
| 4 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 312 | 4.9% |
| 5 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 304 | 4.8% |
| 6 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 266 | 4.2% |
| 7 | [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecom SA | ZA | 197 | 3.1% |
| 8 | [AS6389](https://asrank.caida.org/asns/6389) | AT&T Enterprises | US | 186 | 2.9% |
| 9 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 177 | 2.8% |
| 10 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | RW | 73 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 4,668 | 0.90 | [AS36994](https://asrank.caida.org/asns/36994) (94%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 61 | 0.70 | [AS36994](https://asrank.caida.org/asns/36994) (82%) |
| [AS36969](https://asrank.caida.org/asns/36969) (Malawi Telecommunication.) | 77 | 0.81 | [AS36994](https://asrank.caida.org/asns/36994) (90%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 30 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 709 | 0.90 | [AS36994](https://asrank.caida.org/asns/36994) (95%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 510 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (95%) |
| [AS37713](https://asrank.caida.org/asns/37713) (Access Communications Ltd) | 32 | 0.94 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS327708](https://asrank.caida.org/asns/327708) (Airtel Rwanda Ltd.) | 17 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328949](https://asrank.caida.org/asns/328949) (Converged Technology Net.) | 32 | 0.88 | [AS36994](https://asrank.caida.org/asns/36994) (94%) |
| [AS329220](https://asrank.caida.org/asns/329220) (Department of E-Governme.) | 203 | 0.92 | [AS36994](https://asrank.caida.org/asns/36994) (96%) |


### November 2026

Chokepoint coverage: **66.1%** of international tests traverse the single most-used transit AS (AS37662), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.355$, top operator AS30844 carries 47.9% of tests (301 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.359$, top operator AS30844 carries 51.0% of tests (303 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.356$, top operator AS30844 carries 47.9% of tests (303 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 3,965 | 66.1% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 3,010 | 50.2% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,968 | 32.8% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 306 | 5.1% |
| 5 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 247 | 4.1% |
| 6 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 201 | 3.4% |
| 7 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 187 | 3.1% |
| 8 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 163 | 2.7% |
| 9 | [AS329434](https://asrank.caida.org/asns/329434) | Datacom.mw | MW | 151 | 2.5% |
| 10 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 125 | 2.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 4,297 | 0.44 | [AS30844](https://asrank.caida.org/asns/30844) (56%) |
| [AS36913](https://asrank.caida.org/asns/36913) (TELEKOM NETWORKS MALAWI .) | 26 | 0.38 | [AS30844](https://asrank.caida.org/asns/30844) (42%) |
| [AS36969](https://asrank.caida.org/asns/36969) (Malawi Telecommunication.) | 85 | 0.34 | [AS37100](https://asrank.caida.org/asns/37100) (39%) |
| [AS37187](https://asrank.caida.org/asns/37187) (Skyband Corporation Ltd) | 22 | 0.57 | [AS36944](https://asrank.caida.org/asns/36944) (68%) |
| [AS37294](https://asrank.caida.org/asns/37294) (TELEKOM NETWORKS MALAWI .) | 679 | 0.29 | [AS36994](https://asrank.caida.org/asns/36994) (35%) |
| [AS37440](https://asrank.caida.org/asns/37440) (Airtel Malawi Ltd) | 674 | 0.46 | [AS36926](https://asrank.caida.org/asns/36926) (37%) |
| [AS327708](https://asrank.caida.org/asns/327708) (Airtel Rwanda Ltd.) | 10 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (20%) |
| [AS328949](https://asrank.caida.org/asns/328949) (Converged Technology Net.) | 50 | 0.78 | [AS37100](https://asrank.caida.org/asns/37100) (88%) |
| [AS329220](https://asrank.caida.org/asns/329220) (Department of E-Governme.) | 151 | 0.52 | [AS30844](https://asrank.caida.org/asns/30844) (61%) |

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

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1703), and lowest for **2 AS hops** (mean loss 0.0311). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 4 | 0.0208 | 0.0311 | [0.0149, 0.0370] |
| 3 | 25 | 0.1373 | 0.1143 | [0.0128, 0.1891] |
| 4 | 1,398 | 0.0960 | 0.1030 | [0.0144, 0.1533] |
| 5 | 237 | 0.0968 | 0.0976 | [0.0298, 0.1344] |
| 6 | 8 | 0.1116 | 0.1703 | [0.0689, 0.2457] |
| 7 | 51 | 0.0432 | 0.0951 | [0.0000, 0.1070] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0808), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,584 | 1,964 | 0.0277 | 0.0718 |
| $>5{,}000$ km | 1,177 | 5,606 | 0.0815 | 0.0808 |

### July 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1737), and lowest for **5 AS hops** (mean loss 0.0802). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6 | 0.1232 | 0.1244 | [0.0916, 0.1575] |
| 3 | 17 | 0.1692 | 0.1737 | [0.0994, 0.2548] |
| 4 | 2,268 | 0.0994 | 0.1037 | [0.0146, 0.1548] |
| 5 | 863 | 0.0630 | 0.0802 | [0.0085, 0.1248] |
| 6 | 279 | 0.1059 | 0.1207 | [0.0412, 0.1773] |
| 7 | 226 | 0.0636 | 0.0887 | [0.0094, 0.1315] |
| 8+ | 64 | 0.1144 | 0.1635 | [0.0562, 0.2420] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0744), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 5,924 | 1,964 | 0.0192 | 0.0623 |
| $>5{,}000$ km | 2,294 | 6,189 | 0.0495 | 0.0744 |

### August 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0949), and lowest for **7 AS hops** (mean loss 0.0022). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6 | 0.0298 | 0.0444 | [0.0079, 0.0808] |
| 3 | 6 | 0.0103 | 0.0542 | [0.0047, 0.1021] |
| 4 | 426 | 0.0836 | 0.0949 | [0.0159, 0.1365] |
| 5 | 76 | 0.0611 | 0.0754 | [0.0009, 0.1178] |
| 6 | 42 | 0.0812 | 0.0929 | [0.0131, 0.1391] |
| 7 | 2 | 0.0022 | 0.0022 | [0.0011, 0.0034] |
| 8+ | 28 | 0.0187 | 0.0655 | [0.0005, 0.0864] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0719), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,229 | 1,963 | 0.0065 | 0.0535 |
| $>5{,}000$ km | 392 | 5,522 | 0.0451 | 0.0719 |

### September 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2883), and lowest for **6 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.2883 | 0.2883 | [0.2883, 0.2883] |
| 4 | 236 | 0.0864 | 0.0938 | [0.0228, 0.1284] |
| 5 | 135 | 0.0476 | 0.0664 | [0.0018, 0.1101] |
| 6 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 7 | 5 | 0.0009 | 0.0032 | [0.0000, 0.0061] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0773), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,138 | 1,963 | 0.0038 | 0.0419 |
| $>5{,}000$ km | 252 | 5,769 | 0.0662 | 0.0773 |

### October 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2394), and lowest for **8+ AS hops** (mean loss 0.0259). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 2 | 0.2394 | 0.2394 | [0.2305, 0.2483] |
| 4 | 119 | 0.1150 | 0.1231 | [0.0811, 0.1584] |
| 5 | 768 | 0.0616 | 0.0776 | [0.0042, 0.1178] |
| 6 | 69 | 0.0180 | 0.0419 | [0.0000, 0.0525] |
| 8+ | 12 | 0.0055 | 0.0259 | [0.0000, 0.0265] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0975), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,895 | 1,963 | 0.0061 | 0.0455 |
| $>5{,}000$ km | 336 | 7,476 | 0.0922 | 0.0975 |

### November 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1340), and lowest for **7 AS hops** (mean loss 0.0019). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 328 | 0.0083 | 0.0340 | [0.0020, 0.0520] |
| 3 | 21 | 0.0134 | 0.0290 | [0.0020, 0.0538] |
| 4 | 42 | 0.1106 | 0.1340 | [0.0359, 0.2064] |
| 5 | 580 | 0.0120 | 0.0599 | [0.0003, 0.0951] |
| 6 | 2 | 0.1270 | 0.1270 | [0.0640, 0.1900] |
| 7 | 2 | 0.0019 | 0.0019 | [0.0010, 0.0029] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0941), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 287 | 25 | 0.0084 | 0.0334 |
| 50–200 km | 11 | 72 | 0.0781 | 0.0736 |
| 200–1,000 km | 17 | 481 | 0.0127 | 0.0271 |
| 1,000–5,000 km | 1,798 | 1,963 | 0.0028 | 0.0428 |
| $>5{,}000$ km | 166 | 7,693 | 0.0673 | 0.0941 |

### December 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0612), and lowest for **6 AS hops** (mean loss 0.0004). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 71 | 0.0087 | 0.0364 | [0.0026, 0.0667] |
| 3 | 2 | 0.0223 | 0.0223 | [0.0111, 0.0334] |
| 4 | 665 | 0.0262 | 0.0612 | [0.0023, 0.0953] |
| 5 | 185 | 0.0077 | 0.0355 | [0.0007, 0.0465] |
| 6 | 3 | 0.0000 | 0.0004 | [0.0000, 0.0006] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0552), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,852 | 1,963 | 0.0045 | 0.0376 |
| $>5{,}000$ km | 226 | 7,484 | 0.0176 | 0.0552 |

### January 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1138), and lowest for **2 AS hops** (mean loss 0.0063). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 11 | 0.0004 | 0.0063 | [0.0000, 0.0031] |
| 3 | 26 | 0.0441 | 0.1138 | [0.0091, 0.1824] |
| 4 | 1,107 | 0.0333 | 0.0656 | [0.0021, 0.1045] |
| 5 | 55 | 0.0000 | 0.0219 | [0.0000, 0.0041] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0678), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 31 | 12 | 0.0002 | 0.0011 |
| 1,000–5,000 km | 2,281 | 1,963 | 0.0059 | 0.0450 |
| $>5{,}000$ km | 398 | 6,664 | 0.0131 | 0.0678 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0732), and lowest for **1 AS hops** (mean loss 0.0017). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 5 | 0.0005 | 0.0017 | [0.0000, 0.0030] |
| 2 | 864 | 0.0005 | 0.0108 | [0.0001, 0.0016] |
| 3 | 205 | 0.0004 | 0.0289 | [0.0001, 0.0024] |
| 4 | 776 | 0.0408 | 0.0732 | [0.0050, 0.1132] |
| 5 | 355 | 0.0350 | 0.0728 | [0.0041, 0.1102] |
| 6 | 7 | 0.0000 | 0.0037 | [0.0000, 0.0002] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0460), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 5 | 34 | 0.0005 | 0.0017 |
| 50–200 km | 6 | 58 | 0.0002 | 0.0009 |
| 1,000–5,000 km | 2,459 | 1,964 | 0.0043 | 0.0460 |
| $>5{,}000$ km | 868 | 19,081 | 0.0006 | 0.0283 |

### March 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1585), and lowest for **8+ AS hops** (mean loss 0.0007). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,025 | 0.0007 | 0.0141 | [0.0002, 0.0033] |
| 3 | 132 | 0.0003 | 0.0012 | [0.0001, 0.0007] |
| 4 | 121 | 0.1171 | 0.1585 | [0.0370, 0.2529] |
| 5 | 1,090 | 0.0279 | 0.0707 | [0.0025, 0.1006] |
| 6 | 27 | 0.0023 | 0.0160 | [0.0004, 0.0194] |
| 8+ | 5 | 0.0000 | 0.0007 | [0.0000, 0.0009] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0556), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3,873 | 2,772 | 0.0015 | 0.0329 |
| $>5{,}000$ km | 444 | 19,063 | 0.0007 | 0.0556 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0466), and lowest for **6 AS hops** (mean loss 0.0151). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,362 | 0.0008 | 0.0196 | [0.0002, 0.0069] |
| 3 | 5 | 0.0059 | 0.0466 | [0.0051, 0.0966] |
| 4 | 12 | 0.0029 | 0.0152 | [0.0009, 0.0179] |
| 5 | 1,228 | 0.0210 | 0.0420 | [0.0028, 0.0608] |
| 6 | 11 | 0.0020 | 0.0151 | [0.0005, 0.0042] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0427), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3,896 | 2,772 | 0.0018 | 0.0279 |
| $>5{,}000$ km | 283 | 7,045 | 0.0047 | 0.0427 |

### May 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0554), and lowest for **6 AS hops** (mean loss 0.0189). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,960 | 0.0009 | 0.0233 | [0.0002, 0.0646] |
| 3 | 121 | 0.0189 | 0.0554 | [0.0004, 0.0915] |
| 4 | 228 | 0.0014 | 0.0266 | [0.0001, 0.0102] |
| 5 | 545 | 0.0135 | 0.0402 | [0.0007, 0.0587] |
| 6 | 36 | 0.0008 | 0.0189 | [0.0001, 0.0026] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0515), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 6,048 | 1,963 | 0.0028 | 0.0311 |
| $>5{,}000$ km | 144 | 7,764 | 0.0053 | 0.0515 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1030), and lowest for **2 AS hops** (mean loss 0.0232). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 94 | 0.0013 | 0.0232 | [0.0003, 0.0164] |
| 3 | 111 | 0.1016 | 0.1030 | [0.0469, 0.1458] |
| 4 | 175 | 0.0013 | 0.0253 | [0.0001, 0.0127] |
| 5 | 211 | 0.0018 | 0.0262 | [0.0002, 0.0176] |
| 6 | 36 | 0.0033 | 0.0348 | [0.0013, 0.0356] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0906), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3,264 | 1,504 | 0.0192 | 0.0395 |
| $>5{,}000$ km | 95 | 5,768 | 0.0918 | 0.0906 |

### July 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0500), and lowest for **6 AS hops** (mean loss 0.0158). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,113 | 0.0015 | 0.0269 | [0.0004, 0.0753] |
| 3 | 78 | 0.0220 | 0.0500 | [0.0038, 0.0765] |
| 4 | 496 | 0.0038 | 0.0354 | [0.0009, 0.0790] |
| 5 | 1,526 | 0.0125 | 0.0326 | [0.0020, 0.0474] |
| 6 | 23 | 0.0036 | 0.0158 | [0.0001, 0.0100] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0385), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 5,269 | 1,950 | 0.0055 | 0.0331 |
| $>5{,}000$ km | 950 | 7,804 | 0.0168 | 0.0385 |

### August 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.1248), and lowest for **8+ AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 191 | 0.0853 | 0.0850 | [0.0774, 0.0929] |
| 3 | 88 | 0.0148 | 0.0448 | [0.0033, 0.0533] |
| 4 | 146 | 0.0843 | 0.0766 | [0.0679, 0.0914] |
| 5 | 3,400 | 0.0083 | 0.0266 | [0.0028, 0.0355] |
| 6 | 163 | 0.0001 | 0.0311 | [0.0000, 0.0164] |
| 7 | 2 | 0.1248 | 0.1248 | [0.0993, 0.1504] |
| 8+ | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0478), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4,411 | 1,950 | 0.0094 | 0.0333 |
| $>5{,}000$ km | 353 | 19,417 | 0.0086 | 0.0478 |

### September 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.1990), and lowest for **4 AS hops** (mean loss 0.0176). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2 | 0.0182 | 0.0182 | [0.0139, 0.0224] |
| 3 | 43 | 0.0100 | 0.0420 | [0.0022, 0.0631] |
| 4 | 1,770 | 0.0059 | 0.0176 | [0.0023, 0.0149] |
| 5 | 1,792 | 0.0059 | 0.0241 | [0.0022, 0.0187] |
| 6 | 67 | 0.0406 | 0.0905 | [0.0029, 0.1467] |
| 7 | 12 | 0.1691 | 0.1990 | [0.1430, 0.2499] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0667), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4,949 | 1,964 | 0.0063 | 0.0304 |
| $>5{,}000$ km | 285 | 5,347 | 0.0155 | 0.0667 |

### October 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.1419), and lowest for **8+ AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6 | 0.0063 | 0.0167 | [0.0051, 0.0081] |
| 3 | 8 | 0.0678 | 0.0872 | [0.0302, 0.1405] |
| 4 | 3,362 | 0.0058 | 0.0193 | [0.0021, 0.0157] |
| 5 | 328 | 0.0362 | 0.0695 | [0.0032, 0.1197] |
| 6 | 50 | 0.0038 | 0.0357 | [0.0002, 0.0468] |
| 7 | 21 | 0.1221 | 0.1419 | [0.0963, 0.1786] |
| 8+ | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0511), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 5,498 | 1,964 | 0.0060 | 0.0294 |
| $>5{,}000$ km | 556 | 5,418 | 0.0091 | 0.0511 |

### November 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.1791), and lowest for **4 AS hops** (mean loss 0.0251). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 69 | 0.0132 | 0.0459 | [0.0031, 0.0775] |
| 3 | 527 | 0.0094 | 0.0363 | [0.0021, 0.0509] |
| 4 | 3,505 | 0.0059 | 0.0251 | [0.0018, 0.0203] |
| 5 | 226 | 0.0122 | 0.0605 | [0.0001, 0.0994] |
| 6 | 53 | 0.0005 | 0.0492 | [0.0000, 0.0343] |
| 7 | 11 | 0.2385 | 0.1791 | [0.0796, 0.2634] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0347), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,900 | 1,945 | 0.0061 | 0.0347 |
| $>5{,}000$ km | 2,992 | 5,490 | 0.0061 | 0.0335 |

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

Only 5.0% of schools (11 of 222) are underserved (RTT $\geq 115.1$ ms and loss $\geq 0.0967$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **222**
- Underserved (top quartile RTT + loss): **11** (5.0%)
- Thresholds: RTT $\geq 115.1$ ms, loss $\geq 0.0967$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37440](https://asrank.caida.org/asns/37440) | 106 | 89.1 | 4.1 | 0.0037 | 6 |
| [AS37294](https://asrank.caida.org/asns/37294) | 58 | 100.4 | 8.9 | 0.0606 | 5 |
| [AS14593](https://asrank.caida.org/asns/14593) | 40 | 108.4 | 16.1 | 0.0520 | 0 |
| [AS37187](https://asrank.caida.org/asns/37187) | 12 | 54.0 | 20.9 | 0.1096 | 0 |
| [AS36913](https://asrank.caida.org/asns/36913) | 5 | 56.8 | 0.6 | 0.0526 | 0 |
| [AS328919](https://asrank.caida.org/asns/328919) | 1 | 76.1 | 11.5 | 0.1597 | 0 |

### July 2025

Only 6.0% of schools (25 of 417) are underserved (RTT $\geq 113.8$ ms and loss $\geq 0.0739$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **417**
- Underserved (top quartile RTT + loss): **25** (6.0%)
- Thresholds: RTT $\geq 113.8$ ms, loss $\geq 0.0739$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37440](https://asrank.caida.org/asns/37440) | 216 | 90.0 | 5.8 | 0.0028 | 13 |
| [AS37294](https://asrank.caida.org/asns/37294) | 123 | 84.7 | 7.4 | 0.0321 | 10 |
| [AS14593](https://asrank.caida.org/asns/14593) | 51 | 108.4 | 19.1 | 0.0515 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 16 | 62.4 | 6.2 | 0.1051 | 0 |
| [AS36913](https://asrank.caida.org/asns/36913) | 6 | 63.8 | 1.6 | 0.0941 | 1 |
| [AS36969](https://asrank.caida.org/asns/36969) | 1 | 49.1 | 2.8 | 0.1454 | 0 |
| [AS66001](https://asrank.caida.org/asns/66001) | 1 | 109.9 | 0.5 | 0.0000 | 0 |
| [AS327941](https://asrank.caida.org/asns/327941) | 1 | 79.5 | 1.4 | 0.2315 | 0 |
| [AS328919](https://asrank.caida.org/asns/328919) | 1 | 66.6 | 16.7 | 0.1211 | 0 |
| [AS329434](https://asrank.caida.org/asns/329434) | 1 | 63.7 | 26.3 | 0.0002 | 0 |

### August 2025

Only 4.8% of schools (3 of 63) are underserved (RTT $\geq 98.1$ ms and loss $\geq 0.1038$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **63**
- Underserved (top quartile RTT + loss): **3** (4.8%)
- Thresholds: RTT $\geq 98.1$ ms, loss $\geq 0.1038$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37440](https://asrank.caida.org/asns/37440) | 26 | 83.6 | 5.0 | 0.0029 | 1 |
| [AS37294](https://asrank.caida.org/asns/37294) | 13 | 79.5 | 4.9 | 0.0040 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 12 | 101.4 | 29.2 | 0.0475 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 7 | 60.6 | 7.9 | 0.1070 | 0 |
| [AS36913](https://asrank.caida.org/asns/36913) | 4 | 127.2 | 2.4 | 0.0980 | 1 |
| [AS327941](https://asrank.caida.org/asns/327941) | 1 | 71.0 | 3.1 | 0.1940 | 0 |

### September 2025

Only 4.0% of schools (2 of 50) are underserved (RTT $\geq 96.7$ ms and loss $\geq 0.0826$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **50**
- Underserved (top quartile RTT + loss): **2** (4.0%)
- Thresholds: RTT $\geq 96.7$ ms, loss $\geq 0.0826$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37294](https://asrank.caida.org/asns/37294) | 19 | 73.2 | 2.3 | 0.0011 | 0 |
| [AS37440](https://asrank.caida.org/asns/37440) | 16 | 92.5 | 2.3 | 0.0065 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 10 | 55.3 | 9.0 | 0.0585 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 95.5 | 35.8 | 0.1334 | 1 |
| [AS327941](https://asrank.caida.org/asns/327941) | 1 | 57.2 | 17.8 | 0.1402 | 0 |

### October 2025

Only 6.8% of schools (5 of 73) are underserved (RTT $\geq 86.3$ ms and loss $\geq 0.0704$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **73**
- Underserved (top quartile RTT + loss): **5** (6.8%)
- Thresholds: RTT $\geq 86.3$ ms, loss $\geq 0.0704$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37440](https://asrank.caida.org/asns/37440) | 27 | 84.6 | 2.4 | 0.0100 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 20 | 41.7 | 22.9 | 0.0086 | 3 |
| [AS37187](https://asrank.caida.org/asns/37187) | 13 | 58.3 | 8.0 | 0.0946 | 0 |
| [AS37294](https://asrank.caida.org/asns/37294) | 9 | 67.4 | 10.7 | 0.0000 | 0 |
| [AS36913](https://asrank.caida.org/asns/36913) | 4 | 53.6 | 1.3 | 0.0125 | 0 |

### November 2025

Only 8.3% of schools (7 of 84) are underserved (RTT $\geq 90.1$ ms and loss $\geq 0.0518$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **84**
- Underserved (top quartile RTT + loss): **7** (8.3%)
- Thresholds: RTT $\geq 90.1$ ms, loss $\geq 0.0518$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37294](https://asrank.caida.org/asns/37294) | 30 | 73.6 | 10.2 | 0.0000 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 22 | 40.4 | 18.3 | 0.0042 | 2 |
| [AS37440](https://asrank.caida.org/asns/37440) | 18 | 100.8 | 2.1 | 0.0094 | 4 |
| [AS37187](https://asrank.caida.org/asns/37187) | 12 | 61.4 | 8.0 | 0.1198 | 0 |
| [AS37105](https://asrank.caida.org/asns/37105) | 1 | 9.6 | 29.2 | 0.0646 | 0 |
| [AS328916](https://asrank.caida.org/asns/328916) | 1 | 4.1 | 72.2 | 0.0072 | 0 |

### December 2025

Only 5.1% of schools (4 of 79) are underserved (RTT $\geq 86.3$ ms and loss $\geq 0.0547$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **79**
- Underserved (top quartile RTT + loss): **4** (5.1%)
- Thresholds: RTT $\geq 86.3$ ms, loss $\geq 0.0547$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 31 | 40.9 | 24.9 | 0.0152 | 0 |
| [AS37440](https://asrank.caida.org/asns/37440) | 20 | 95.1 | 3.1 | 0.0123 | 3 |
| [AS37294](https://asrank.caida.org/asns/37294) | 17 | 80.5 | 3.6 | 0.0000 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 11 | 60.6 | 8.9 | 0.0971 | 0 |

### January 2026

Only 6.9% of schools (7 of 102) are underserved (RTT $\geq 95.3$ ms and loss $\geq 0.0595$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **102**
- Underserved (top quartile RTT + loss): **7** (6.9%)
- Thresholds: RTT $\geq 95.3$ ms, loss $\geq 0.0595$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37294](https://asrank.caida.org/asns/37294) | 36 | 87.6 | 3.0 | 0.0010 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 33 | 45.6 | 10.7 | 0.0190 | 1 |
| [AS37440](https://asrank.caida.org/asns/37440) | 19 | 97.9 | 5.8 | 0.0015 | 2 |
| [AS37187](https://asrank.caida.org/asns/37187) | 13 | 62.2 | 8.7 | 0.1196 | 0 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 0.9 | 2.1 | 0.0001 | 0 |

### February 2026

Only 6.8% of schools (9 of 133) are underserved (RTT $\geq 86.2$ ms and loss $\geq 0.0525$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **133**
- Underserved (top quartile RTT + loss): **9** (6.8%)
- Thresholds: RTT $\geq 86.2$ ms, loss $\geq 0.0525$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 77 | 41.8 | 68.6 | 0.0022 | 0 |
| [AS37294](https://asrank.caida.org/asns/37294) | 29 | 92.8 | 2.4 | 0.0000 | 2 |
| [AS37187](https://asrank.caida.org/asns/37187) | 13 | 58.6 | 8.1 | 0.1308 | 0 |
| [AS37440](https://asrank.caida.org/asns/37440) | 13 | 143.7 | 4.3 | 0.0525 | 7 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 1.9 | 1.5 | 0.0005 | 0 |

### March 2026

Only 5.2% of schools (7 of 135) are underserved (RTT $\geq 78.3$ ms and loss $\geq 0.0268$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **135**
- Underserved (top quartile RTT + loss): **7** (5.2%)
- Thresholds: RTT $\geq 78.3$ ms, loss $\geq 0.0268$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 82 | 42.5 | 87.4 | 0.0012 | 0 |
| [AS37294](https://asrank.caida.org/asns/37294) | 22 | 117.3 | 2.9 | 0.0000 | 2 |
| [AS37440](https://asrank.caida.org/asns/37440) | 16 | 117.8 | 3.3 | 0.0137 | 5 |
| [AS37187](https://asrank.caida.org/asns/37187) | 13 | 60.1 | 7.6 | 0.1346 | 0 |
| [AS36913](https://asrank.caida.org/asns/36913) | 1 | 54.7 | 63.0 | 0.0024 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1 | 88.6 | 7.5 | 0.0225 | 0 |

### April 2026

Only 5.2% of schools (7 of 134) are underserved (RTT $\geq 63.4$ ms and loss $\geq 0.0430$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **134**
- Underserved (top quartile RTT + loss): **7** (5.2%)
- Thresholds: RTT $\geq 63.4$ ms, loss $\geq 0.0430$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 111 | 43.2 | 76.0 | 0.0064 | 2 |
| [AS37294](https://asrank.caida.org/asns/37294) | 15 | 198.6 | 1.3 | 0.0005 | 1 |
| [AS37440](https://asrank.caida.org/asns/37440) | 8 | 147.5 | 1.2 | 0.0288 | 4 |

### May 2026

Only 3.4% of schools (6 of 175) are underserved (RTT $\geq 87.1$ ms and loss $\geq 0.0466$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **175**
- Underserved (top quartile RTT + loss): **6** (3.4%)
- Thresholds: RTT $\geq 87.1$ ms, loss $\geq 0.0466$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 143 | 43.2 | 55.6 | 0.0176 | 0 |
| [AS37440](https://asrank.caida.org/asns/37440) | 17 | 140.2 | 0.9 | 0.0079 | 4 |
| [AS37294](https://asrank.caida.org/asns/37294) | 15 | 88.6 | 5.1 | 0.0000 | 2 |

### June 2026

Only 3.0% of schools (5 of 165) are underserved (RTT $\geq 57.5$ ms and loss $\geq 0.0462$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **165**
- Underserved (top quartile RTT + loss): **5** (3.0%)
- Thresholds: RTT $\geq 57.5$ ms, loss $\geq 0.0462$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 141 | 41.7 | 32.0 | 0.0306 | 1 |
| [AS37294](https://asrank.caida.org/asns/37294) | 15 | 93.4 | 5.0 | 0.0000 | 3 |
| [AS37440](https://asrank.caida.org/asns/37440) | 9 | 99.1 | 4.7 | 0.0066 | 1 |

### July 2026

Only 0.0% of schools (0 of 218) are underserved (RTT $\geq 59.1$ ms and loss $\geq 0.0382$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **218**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 59.1$ ms, loss $\geq 0.0382$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 191 | 40.7 | 53.9 | 0.0150 | 0 |
| [AS37440](https://asrank.caida.org/asns/37440) | 18 | 85.6 | 6.0 | 0.0001 | 0 |
| [AS37294](https://asrank.caida.org/asns/37294) | 9 | 91.3 | 6.0 | 0.0006 | 0 |

### August 2026

11.9% of schools (25 of 210) are underserved (RTT $\geq 42.2$ ms and loss $\geq 0.0202$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **210**
- Underserved (top quartile RTT + loss): **25** (11.9%)
- Thresholds: RTT $\geq 42.2$ ms, loss $\geq 0.0202$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 182 | 38.6 | 133.0 | 0.0089 | 12 |
| [AS37440](https://asrank.caida.org/asns/37440) | 14 | 106.3 | 5.2 | 0.0003 | 6 |
| [AS37294](https://asrank.caida.org/asns/37294) | 6 | 70.0 | 6.8 | 0.0051 | 2 |
| [AS36913](https://asrank.caida.org/asns/36913) | 3 | 54.7 | 26.3 | 0.0015 | 1 |
| [AS329220](https://asrank.caida.org/asns/329220) | 2 | 112.2 | 4.4 | 0.1393 | 2 |
| [AS36969](https://asrank.caida.org/asns/36969) | 1 | 74.1 | 0.8 | 0.2730 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1 | 45.8 | 10.3 | 0.1381 | 1 |
| [AS37713](https://asrank.caida.org/asns/37713) | 1 | 167.4 | 0.6 | 0.0163 | 0 |

### September 2026

14.3% of schools (36 of 252) are underserved (RTT $\geq 50.6$ ms and loss $\geq 0.0113$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **252**
- Underserved (top quartile RTT + loss): **36** (14.3%)
- Thresholds: RTT $\geq 50.6$ ms, loss $\geq 0.0113$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 200 | 38.2 | 200.0 | 0.0063 | 6 |
| [AS329220](https://asrank.caida.org/asns/329220) | 17 | 63.6 | 2.1 | 0.1730 | 16 |
| [AS37294](https://asrank.caida.org/asns/37294) | 15 | 78.9 | 4.7 | 0.0044 | 6 |
| [AS37440](https://asrank.caida.org/asns/37440) | 13 | 104.4 | 9.1 | 0.0024 | 5 |
| [AS36913](https://asrank.caida.org/asns/36913) | 2 | 53.2 | 48.5 | 0.0020 | 0 |
| [AS328949](https://asrank.caida.org/asns/328949) | 2 | 322.8 | 6.9 | 0.0520 | 2 |
| [AS36969](https://asrank.caida.org/asns/36969) | 1 | 93.4 | 2.3 | 0.1968 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1 | 46.1 | 13.2 | 0.1186 | 0 |
| [AS37713](https://asrank.caida.org/asns/37713) | 1 | 0.0 | 0.0 | 0.0000 | 0 |

### October 2026

12.3% of schools (34 of 276) are underserved (RTT $\geq 66.5$ ms and loss $\geq 0.0128$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **276**
- Underserved (top quartile RTT + loss): **34** (12.3%)
- Thresholds: RTT $\geq 66.5$ ms, loss $\geq 0.0128$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 204 | 37.9 | 192.3 | 0.0060 | 8 |
| [AS37294](https://asrank.caida.org/asns/37294) | 33 | 79.2 | 7.1 | 0.0000 | 6 |
| [AS37440](https://asrank.caida.org/asns/37440) | 16 | 151.0 | 4.5 | 0.0285 | 9 |
| [AS329220](https://asrank.caida.org/asns/329220) | 11 | 64.7 | 8.3 | 0.1251 | 3 |
| [AS328949](https://asrank.caida.org/asns/328949) | 4 | 80.0 | 15.1 | 0.0637 | 4 |
| [AS36913](https://asrank.caida.org/asns/36913) | 3 | 55.7 | 68.4 | 0.0005 | 1 |
| [AS37713](https://asrank.caida.org/asns/37713) | 2 | 482.8 | 0.1 | 0.0869 | 2 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1 | 46.5 | 12.7 | 0.1402 | 0 |
| [AS36969](https://asrank.caida.org/asns/36969) | 1 | 63.4 | 2.8 | 0.1240 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1 | 145.6 | 5.3 | 0.1644 | 1 |

### November 2026

11.8% of schools (32 of 271) are underserved (RTT $\geq 87.0$ ms and loss $\geq 0.0131$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **271**
- Underserved (top quartile RTT + loss): **32** (11.8%)
- Thresholds: RTT $\geq 87.0$ ms, loss $\geq 0.0131$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 205 | 82.8 | 144.4 | 0.0059 | 11 |
| [AS37440](https://asrank.caida.org/asns/37440) | 29 | 145.2 | 8.0 | 0.0017 | 8 |
| [AS37294](https://asrank.caida.org/asns/37294) | 20 | 80.5 | 6.3 | 0.0015 | 2 |
| [AS329220](https://asrank.caida.org/asns/329220) | 10 | 102.3 | 1.7 | 0.1750 | 7 |
| [AS36913](https://asrank.caida.org/asns/36913) | 2 | 71.6 | 39.6 | 0.0006 | 0 |
| [AS328949](https://asrank.caida.org/asns/328949) | 2 | 251.1 | 10.9 | 0.0812 | 2 |
| [AS36969](https://asrank.caida.org/asns/36969) | 1 | 220.6 | 1.1 | 0.2189 | 1 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1 | 318.7 | 4.6 | 0.1398 | 1 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1 | 65.5 | 8.1 | 0.1225 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 5,637 of 5,995 traceroutes (94.0%) were attributed to a school, covering 130 of 132 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 1012 client IPs carry 130 schools: counting IPs overstates the school count by $7.78\times$. 221 IPs (21.8%) serve more than one school (up to 15), and 110 schools (84.6%) appear on more than one IP (up to 62). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 118 schools with at least 5 attributed tests, median RTT across schools is 84 ms and 12 (10.2%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 79.4% of their tests on average, and take a median of 6 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 14% of the variance in school median RTT (log scale; 4 ISPs, 112 schools), leaving 86% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.11$ | $0.252$ | 118 | no |
| AS path length vs median RTT | $-0.34$ | $1.4\times 10^{-4}$ | 118 | yes |
| Transit countries vs median RTT | $+0.20$ | $0.031$ | 118 | yes |
| Path churn vs median loss | $+0.11$ | $0.256$ | 118 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 6 distinct IXPs; 4,688 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3,610 | 64.0% | 107 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), TELEKOM NETWORKS MALAWI LTD ([AS37294](https://asrank.caida.org/asns/37294)) |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 712 | 12.6% | 60 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 234 | 4.2% | 35 | TELEKOM NETWORKS MALAWI LTD ([AS37294](https://asrank.caida.org/asns/37294)), Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 103 | 1.8% | 11 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 24 | 0.4% | 6 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), Skyband Corporation Ltd ([AS37187](https://asrank.caida.org/asns/37187)) |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 21 | 0.4% | 10 | TELEKOM NETWORKS MALAWI LTD ([AS37294](https://asrank.caida.org/asns/37294)), Space Exploration Technologies Corporation ([AS328949](https://asrank.caida.org/asns/328949)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `269de241` | Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) | Lilongwe-Lilongwe-MW | 7 | 435 | 0.1 | 0.004 | 86% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `0d26c968` | Skyband Corporation Ltd ([AS37187](https://asrank.caida.org/asns/37187)) | Lilongwe-Lilongwe-MW | 18 | 318 | 5.3 | 0.186 | 89% | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 5 | yes |
| `43341409` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Lilongwe-Lilongwe-MW | 13 | 316 | 42.0 | 0.004 | 92% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 |  |
| `0e36e26f` | Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) | Lilongwe-Lilongwe-MW | 7 | 287 | 10.6 | 0.084 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 | yes |
| `0c05ebbf` | Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) | Lilongwe-Lilongwe-MW | 18 | 258 | 37.8 | 0.001 | 67% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `0a62c029` | Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) | Lilongwe-Lilongwe-MW | 34 | 257 | 29.3 | 0.002 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `70701279` | Airtel Malawi Ltd ([AS37440](https://asrank.caida.org/asns/37440)) | Lilongwe-Lilongwe-MW | 29 | 248 | 6.9 | 0.001 | 90% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `f4a98ce2` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Lilongwe-Lilongwe-MW | 48 | 232 | 6.0 | 0.070 | 88% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 | yes |
| `c79379e3` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Lilongwe-Lilongwe-MW | 35 | 228 | 1.9 | 0.026 | 94% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 | yes |
| `c2599652` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Lilongwe-Lilongwe-MW | 22 | 227 | 12.1 | 0.063 | 86% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 | yes |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 68 | 83 | 21 | 87% ± 18% | 4 |
| Airtel Malawi Ltd | [AS37440](https://asrank.caida.org/asns/37440) | 21 | 143 | 93 | 67% ± 26% | 5 |
| TELEKOM NETWORKS MALAWI LTD | [AS37294](https://asrank.caida.org/asns/37294) | 18 | 86 | 39 | 81% ± 14% | 1 |
| TELEKOM NETWORKS MALAWI LTD | [AS329220](https://asrank.caida.org/asns/329220) | 5 | 102 | 42 | 49% ± 20% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,127 of 5,637 attributed tests (20.0%) reported a Wi-Fi link, across 34 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **9% of Wi-Fi tests (105, across 11 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.03 km from the school GIGA has registered, but 0 km at the 90th percentile and 6 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 31 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 23 | 74% |
| Generation | 802.11ac | 6 | 19% |
| Generation | 802.11ax | 2 | 6% |
| Band | 2.4 GHz | 24 | 77% |
| Band | 5 GHz | 7 | 23% |
| Security | WPA2 | 31 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 90 Mb/s against a median measured 7.7 Mb/s — a ratio of 0.06. Only 1.2% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

3 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.01$ | $0.940$ | 31 | no |
| Signal strength vs RTT | $-0.09$ | $0.632$ | 31 | no |
| Signal strength vs loss | $-0.23$ | $0.207$ | 31 | no |
| Radio rate vs throughput | $+0.41$ | $0.021$ | 31 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 19% (2 groups, 31 schools); Wi-Fi generation explains 20% (2 groups, 29 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 24 | 5.9 | 72 | -53 | 119 |
| 5 GHz | 7 | 29.4 | 600 | -52 | 102 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 23 | 5.7 | 72 | 117 |
| 802.11ac | 6 | 27.8 | 542 | 96 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._


### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._


### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._


### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._


### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._


### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **259.0 ms** between the best hour (01:00, 68.8 ms) and the worst (21:00, 327.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (476 tests); quietest: 02:00 (3)
- Median RTT: best at 01:00 (68.8 ms), worst at 21:00 (327.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 769 | 92.9 | 5.7 | 0.0522 |
| Tuesday | 717 | 92.3 | 6.5 | 0.0261 |
| Wednesday | 673 | 88.1 | 4.7 | 0.0331 |
| Thursday | 726 | 95.7 | 4.7 | 0.0685 |
| Friday | 636 | 92.2 | 7.7 | 0.0420 |
| Saturday | 147 | 105.0 | 8.2 | 0.0176 |
| Sunday | 93 | 81.5 | 8.7 | 0.0484 |

- Tests/day: mean=111, min=1, max=407
- IPs/day: mean=16

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **46.7 ms** between the best hour (03:00, 69.9 ms) and the worst (01:00, 116.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (997 tests); quietest: 02:00 (13)
- Median RTT: best at 03:00 (69.9 ms), worst at 01:00 (116.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,314 | 82.9 | 5.7 | 0.0465 |
| Tuesday | 1,834 | 89.6 | 5.1 | 0.0253 |
| Wednesday | 1,532 | 82.0 | 6.4 | 0.0226 |
| Thursday | 1,413 | 87.1 | 5.5 | 0.0214 |
| Friday | 1,209 | 90.0 | 4.6 | 0.0178 |
| Saturday | 602 | 92.8 | 3.9 | 0.0167 |
| Sunday | 410 | 83.7 | 4.1 | 0.0182 |

- Tests/day: mean=219, min=2, max=612
- IPs/day: mean=36

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **35.9 ms** between the best hour (03:00, 65.8 ms) and the worst (19:00, 101.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (214 tests); quietest: 02:00 (2)
- Median RTT: best at 03:00 (65.8 ms), worst at 19:00 (101.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 240 | 89.2 | 5.6 | 0.0058 |
| Tuesday | 286 | 81.5 | 7.3 | 0.0151 |
| Wednesday | 247 | 88.1 | 7.0 | 0.0159 |
| Thursday | 275 | 85.5 | 5.1 | 0.0279 |
| Friday | 297 | 82.0 | 5.7 | 0.0062 |
| Saturday | 175 | 84.9 | 5.9 | 0.0186 |
| Sunday | 102 | 86.6 | 3.5 | 0.0235 |

- Tests/day: mean=43, min=1, max=91
- IPs/day: mean=21

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **758.9 ms** between the best hour (22:00, 61.9 ms) and the worst (04:00, 820.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (176 tests); quietest: 04:00 (2)
- Median RTT: best at 22:00 (61.9 ms), worst at 04:00 (820.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 249 | 77.2 | 6.5 | 0.0042 |
| Tuesday | 268 | 78.9 | 5.3 | 0.0064 |
| Wednesday | 208 | 79.4 | 4.6 | 0.0102 |
| Thursday | 252 | 74.7 | 5.0 | 0.0098 |
| Friday | 230 | 80.0 | 5.3 | 0.0161 |
| Saturday | 95 | 80.9 | 5.1 | 0.0064 |
| Sunday | 88 | 81.7 | 2.9 | 0.0122 |

- Tests/day: mean=46, min=1, max=94
- IPs/day: mean=24

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **23.8 ms** between the best hour (03:00, 59.7 ms) and the worst (22:00, 83.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (268 tests); quietest: 23:00 (2)
- Median RTT: best at 03:00 (59.7 ms), worst at 22:00 (83.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 379 | 72.1 | 6.7 | 0.0237 |
| Tuesday | 373 | 72.2 | 6.8 | 0.0082 |
| Wednesday | 389 | 74.6 | 7.1 | 0.0110 |
| Thursday | 450 | 71.3 | 6.2 | 0.0097 |
| Friday | 393 | 76.0 | 6.5 | 0.0118 |
| Saturday | 123 | 69.8 | 7.5 | 0.0137 |
| Sunday | 124 | 72.0 | 6.2 | 0.0101 |

- Tests/day: mean=72, min=21, max=116
- IPs/day: mean=36

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **72.8 ms** between the best hour (22:00, 6.3 ms) and the worst (11:00, 79.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (301 tests); quietest: 01:00 (2)
- Median RTT: best at 22:00 (6.3 ms), worst at 11:00 (79.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 359 | 73.9 | 9.4 | 0.0055 |
| Tuesday | 398 | 73.3 | 6.9 | 0.0061 |
| Wednesday | 428 | 74.3 | 7.0 | 0.0035 |
| Thursday | 326 | 70.5 | 8.8 | 0.0023 |
| Friday | 389 | 71.5 | 8.3 | 0.0045 |
| Saturday | 235 | 73.7 | 8.3 | 0.0120 |
| Sunday | 159 | 66.1 | 8.0 | 0.0032 |

- Tests/day: mean=76, min=19, max=137
- IPs/day: mean=35

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **38.9 ms** between the best hour (16:00, 63.6 ms) and the worst (23:00, 102.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (268 tests); quietest: 02:00 (4)
- Median RTT: best at 16:00 (63.6 ms), worst at 23:00 (102.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 442 | 73.1 | 6.6 | 0.0030 |
| Tuesday | 374 | 74.9 | 8.1 | 0.0068 |
| Wednesday | 420 | 81.8 | 3.9 | 0.0138 |
| Thursday | 353 | 69.5 | 6.6 | 0.0055 |
| Friday | 318 | 70.2 | 5.2 | 0.0038 |
| Saturday | 116 | 87.4 | 5.9 | 0.0044 |
| Sunday | 95 | 79.0 | 3.9 | 0.0016 |

- Tests/day: mean=54, min=1, max=146
- IPs/day: mean=27

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **131.6 ms** between the best hour (01:00, 1.1 ms) and the worst (23:00, 132.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (367 tests); quietest: 02:00 (3)
- Median RTT: best at 01:00 (1.1 ms), worst at 23:00 (132.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 463 | 86.1 | 6.6 | 0.0075 |
| Tuesday | 460 | 86.7 | 4.7 | 0.0131 |
| Wednesday | 452 | 82.7 | 6.6 | 0.0031 |
| Thursday | 407 | 84.2 | 5.9 | 0.0063 |
| Friday | 553 | 80.5 | 7.1 | 0.0059 |
| Saturday | 233 | 86.9 | 3.6 | 0.0055 |
| Sunday | 193 | 80.7 | 4.6 | 0.0014 |

- Tests/day: mean=75, min=1, max=143
- IPs/day: mean=36

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **34.4 ms** between the best hour (23:00, 41.2 ms) and the worst (11:00, 75.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (321 tests); quietest: 23:00 (43)
- Median RTT: best at 23:00 (41.2 ms), worst at 11:00 (75.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 537 | 60.8 | 9.8 | 0.0024 |
| Tuesday | 565 | 60.4 | 11.5 | 0.0040 |
| Wednesday | 568 | 57.7 | 11.1 | 0.0017 |
| Thursday | 628 | 54.8 | 13.3 | 0.0025 |
| Friday | 543 | 59.3 | 14.7 | 0.0018 |
| Saturday | 312 | 46.5 | 66.4 | 0.0009 |
| Sunday | 238 | 45.6 | 30.1 | 0.0017 |

- Tests/day: mean=97, min=1, max=195
- IPs/day: mean=34

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **22.0 ms** between the best hour (03:00, 41.3 ms) and the worst (10:00, 63.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (333 tests); quietest: 01:00 (91)
- Median RTT: best at 03:00 (41.3 ms), worst at 10:00 (63.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 943 | 47.6 | 34.8 | 0.0019 |
| Tuesday | 816 | 45.3 | 73.7 | 0.0012 |
| Wednesday | 565 | 45.7 | 73.0 | 0.0018 |
| Thursday | 572 | 46.1 | 37.1 | 0.0018 |
| Friday | 551 | 45.3 | 39.9 | 0.0014 |
| Saturday | 403 | 44.0 | 85.1 | 0.0011 |
| Sunday | 469 | 43.0 | 91.0 | 0.0009 |

- Tests/day: mean=111, min=8, max=398
- IPs/day: mean=28

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

RTT variation across the day is modest (14.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (323 tests); quietest: 22:00 (102)
- Median RTT: best at 03:00 (41.3 ms), worst at 11:00 (55.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 647 | 46.2 | 74.5 | 0.0024 |
| Tuesday | 641 | 44.3 | 74.3 | 0.0027 |
| Wednesday | 746 | 44.8 | 67.6 | 0.0029 |
| Thursday | 727 | 44.6 | 75.6 | 0.0018 |
| Friday | 536 | 43.9 | 80.4 | 0.0012 |
| Saturday | 517 | 44.7 | 80.4 | 0.0024 |
| Sunday | 537 | 42.6 | 86.1 | 0.0012 |

- Tests/day: mean=140, min=16, max=213
- IPs/day: mean=37

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **23.2 ms** between the best hour (03:00, 40.8 ms) and the worst (08:00, 64.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (460 tests); quietest: 22:00 (130)
- Median RTT: best at 03:00 (40.8 ms), worst at 08:00 (64.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 975 | 48.0 | 52.7 | 0.0043 |
| Tuesday | 988 | 47.4 | 55.8 | 0.0034 |
| Wednesday | 981 | 44.4 | 62.5 | 0.0021 |
| Thursday | 896 | 44.1 | 67.4 | 0.0021 |
| Friday | 1,051 | 45.2 | 66.3 | 0.0022 |
| Saturday | 913 | 43.7 | 76.0 | 0.0028 |
| Sunday | 901 | 43.0 | 77.3 | 0.0019 |

- Tests/day: mean=176, min=1, max=276
- IPs/day: mean=50

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **38.8 ms** between the best hour (22:00, 40.0 ms) and the worst (08:00, 78.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (370 tests); quietest: 22:00 (11)
- Median RTT: best at 22:00 (40.0 ms), worst at 08:00 (78.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 693 | 64.7 | 25.2 | 0.0143 |
| Tuesday | 674 | 53.2 | 29.7 | 0.0154 |
| Wednesday | 533 | 51.3 | 23.5 | 0.0144 |
| Thursday | 514 | 52.8 | 24.1 | 0.0189 |
| Friday | 555 | 64.4 | 19.4 | 0.0160 |
| Saturday | 411 | 45.9 | 32.0 | 0.0177 |
| Sunday | 407 | 51.5 | 31.4 | 0.0187 |

- Tests/day: mean=118, min=1, max=164
- IPs/day: mean=57

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

RTT variation across the day is modest (4.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (540 tests); quietest: 23:00 (116)
- Median RTT: best at 02:00 (41.2 ms), worst at 16:00 (45.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 976 | 43.5 | 63.1 | 0.0097 |
| Tuesday | 1,037 | 43.5 | 56.7 | 0.0061 |
| Wednesday | 1,200 | 42.9 | 58.1 | 0.0078 |
| Thursday | 1,109 | 43.3 | 61.9 | 0.0061 |
| Friday | 1,035 | 43.2 | 67.6 | 0.0060 |
| Saturday | 783 | 42.5 | 76.0 | 0.0045 |
| Sunday | 710 | 42.7 | 77.1 | 0.0040 |

- Tests/day: mean=176, min=11, max=316
- IPs/day: mean=52

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **39.6 ms** between the best hour (02:00, 37.4 ms) and the worst (20:00, 77.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (441 tests); quietest: 22:00 (21)
- Median RTT: best at 02:00 (37.4 ms), worst at 20:00 (77.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 771 | 41.0 | 63.5 | 0.0085 |
| Tuesday | 667 | 49.8 | 56.2 | 0.0110 |
| Wednesday | 626 | 45.1 | 64.8 | 0.0121 |
| Thursday | 679 | 41.9 | 59.4 | 0.0074 |
| Friday | 637 | 40.0 | 66.8 | 0.0094 |
| Saturday | 713 | 39.7 | 77.9 | 0.0102 |
| Sunday | 674 | 40.8 | 79.7 | 0.0078 |

- Tests/day: mean=122, min=5, max=187
- IPs/day: mean=52

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **37.9 ms** between the best hour (04:00, 36.8 ms) and the worst (16:00, 74.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (513 tests); quietest: 23:00 (10)
- Median RTT: best at 04:00 (36.8 ms), worst at 16:00 (74.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 795 | 41.0 | 110.9 | 0.0069 |
| Tuesday | 980 | 47.2 | 88.5 | 0.0072 |
| Wednesday | 986 | 50.3 | 100.2 | 0.0078 |
| Thursday | 778 | 40.9 | 120.1 | 0.0061 |
| Friday | 751 | 50.0 | 117.9 | 0.0066 |
| Saturday | 594 | 37.7 | 189.6 | 0.0056 |
| Sunday | 594 | 37.3 | 170.0 | 0.0064 |

- Tests/day: mean=157, min=1, max=237
- IPs/day: mean=71

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **47.2 ms** between the best hour (02:00, 37.0 ms) and the worst (12:00, 84.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (579 tests); quietest: 23:00 (6)
- Median RTT: best at 02:00 (37.0 ms), worst at 12:00 (84.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 955 | 40.1 | 94.0 | 0.0056 |
| Tuesday | 921 | 41.0 | 83.6 | 0.0071 |
| Wednesday | 916 | 41.2 | 89.3 | 0.0064 |
| Thursday | 1,108 | 40.0 | 91.0 | 0.0063 |
| Friday | 1,084 | 46.8 | 92.1 | 0.0066 |
| Saturday | 790 | 38.4 | 173.1 | 0.0061 |
| Sunday | 565 | 38.1 | 171.6 | 0.0052 |

- Tests/day: mean=171, min=1, max=266
- IPs/day: mean=77

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Blantyre)._

There is a pronounced diurnal RTT swing of **55.2 ms** between the best hour (23:00, 40.6 ms) and the worst (08:00, 95.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (541 tests); quietest: 23:00 (7)
- Median RTT: best at 23:00 (40.6 ms), worst at 08:00 (95.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,068 | 83.8 | 66.8 | 0.0070 |
| Tuesday | 984 | 83.7 | 72.8 | 0.0064 |
| Wednesday | 852 | 84.4 | 77.7 | 0.0068 |
| Thursday | 967 | 86.4 | 68.2 | 0.0077 |
| Friday | 893 | 85.0 | 77.0 | 0.0051 |
| Saturday | 667 | 83.9 | 123.7 | 0.0049 |
| Sunday | 564 | 84.0 | 104.1 | 0.0054 |

- Tests/day: mean=187, min=1, max=265
- IPs/day: mean=85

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

Reachability is low at 45.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 45.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 1 |
| mpm02 (Maputo) | 45.7% | 3,695 |
| nbo01 | 52.7% | 55 |
| nbo328977 | 60.0% | 10 |

The median detour ratio $\rho = 1.94$ indicates moderate routing inefficiency. Typical paths are about 94\% longer than the geographic optimum.

The mean is $\rho = 3.03$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.03, median=1.94
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.74 | 1.74 | 1 |
| mpm02 (Maputo) | 2.98 | 1.94 | 3,695 |
| nbo01 | 6.60 | 3.71 | 55 |
| nbo328977 | 2.14 | 2.65 | 10 |

Path stability is high: 83.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.21. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 299
- Mean distinct AS paths per flow: 1.21
- Flows with a single stable path: 83.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3,761 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 44.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 44.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 30.0% | 40 |
| mpm02 (Maputo) | 44.4% | 8,162 |
| nbo01 | 47.8% | 46 |
| nbo328977 | 95.5% | 66 |

The median detour ratio $\rho = 2.00$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.46$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.46, median=2.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.52 | 1.03 | 40 |
| mpm02 (Maputo) | 3.44 | 1.98 | 8,162 |
| nbo01 | 6.88 | 3.25 | 46 |
| nbo328977 | 5.18 | 2.82 | 66 |

Path stability is high: 80.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.27. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 667
- Mean distinct AS paths per flow: 1.27
- Flows with a single stable path: 80.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 8,314 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 36.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 36.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 5 |
| mpm02 (Maputo) | 36.1% | 1,591 |
| nbo01 | 46.2% | 26 |

The median detour ratio $\rho = 1.60$ indicates moderate routing inefficiency. Typical paths are about 60\% longer than the geographic optimum.

The mean is $\rho = 2.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.67, median=1.60
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.02 | 1.02 | 5 |
| mpm02 (Maputo) | 2.62 | 1.60 | 1,591 |
| nbo01 | 5.93 | 3.27 | 26 |

Path stability is moderate: 67.9% of flows use a single AS path, with an average of 1.37 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 196
- Mean distinct AS paths per flow: 1.37
- Flows with a single stable path: 67.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,622 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 27.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 27.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 7.1% | 14 |
| mpm02 (Maputo) | 27.4% | 1,373 |
| nbo01 | 33.3% | 3 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 2.30$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.30, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.06 | 1.03 | 14 |
| mpm02 (Maputo) | 2.29 | 1.47 | 1,373 |
| nbo01 | 12.69 | 12.15 | 3 |

Path stability is moderate: 63.7% of flows use a single AS path, with an average of 1.41 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 179
- Mean distinct AS paths per flow: 1.41
- Flows with a single stable path: 63.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 1,390 measurements have a reverse traceroute (0.1%)

### October 2025

Reachability is low at 43.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 43.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 14 |
| mpm02 (Maputo) | 43.9% | 2,212 |
| nbo01 | 0.0% | 3 |
| nbo328977 | 0.0% | 2 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.18, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.02 | 1.02 | 14 |
| mpm02 (Maputo) | 2.17 | 1.47 | 2,212 |
| nbo01 | 12.15 | 12.15 | 3 |
| nbo328977 | 2.94 | 2.94 | 2 |

Path stability is moderate: 69.8% of flows use a single AS path, with an average of 1.33 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 262
- Mean distinct AS paths per flow: 1.33
- Flows with a single stable path: 69.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,231 measurements have a reverse traceroute (0.0%)

### November 2025

Reachability is low at 42.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 86.5% | 266 |
| jnb02 | 92.1% | 38 |
| mpm02 (Maputo) | 33.8% | 1,888 |
| nbo01 | 75.3% | 77 |
| nbo328977 | 52.0% | 25 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 2.25$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.25, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.25 | 1.17 | 266 |
| jnb02 | 1.22 | 1.17 | 38 |
| mpm02 (Maputo) | 2.26 | 1.47 | 1,888 |
| nbo01 | 2.62 | 1.04 | 77 |
| nbo328977 | 12.14 | 22.10 | 25 |

Path stability is moderate: 69.0% of flows use a single AS path, with an average of 1.31 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 213
- Mean distinct AS paths per flow: 1.31
- Flows with a single stable path: 69.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 71 / 2,294 measurements have a reverse traceroute (3.1%)

### December 2025

Reachability is low at 43.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 43.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 12 |
| mpm02 (Maputo) | 42.7% | 1,998 |
| nbo01 | 82.7% | 52 |
| nbo328977 | 53.6% | 56 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 2.82$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.82, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.88 | 1.40 | 12 |
| mpm02 (Maputo) | 2.60 | 1.47 | 1,998 |
| nbo01 | 1.87 | 1.04 | 52 |
| nbo328977 | 11.50 | 18.31 | 56 |

Path stability is moderate: 53.1% of flows use a single AS path, with an average of 1.51 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 209
- Mean distinct AS paths per flow: 1.51
- Flows with a single stable path: 53.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 2,118 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is low at 43.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 43.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra03 | 0.0% | 6 |
| fra04 | 0.0% | 14 |
| fra15830 | 100.0% | 9 |
| fra174 | 20.0% | 5 |
| fra396982 | 8.3% | 12 |
| jnb01 | 4.5% | 22 |
| mpm02 (Maputo) | 44.0% | 2,641 |
| nbo01 | 50.0% | 52 |

The median detour ratio $\rho = 1.56$ indicates moderate routing inefficiency. Typical paths are about 56\% longer than the geographic optimum.

The mean is $\rho = 8.16$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.16, median=1.56
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra03 | 87.34 | 130.51 | 6 |
| fra04 | 1.01 | 1.01 | 14 |
| fra15830 | 886.31 | 1328.96 | 9 |
| fra174 | 1.01 | 1.01 | 5 |
| fra396982 | 420.79 | 1.01 | 12 |
| jnb01 | 1.33 | 1.03 | 22 |
| mpm02 (Maputo) | 3.22 | 1.56 | 2,641 |
| nbo01 | 8.09 | 4.52 | 52 |

Path stability is high: 82.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 279
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 82.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,761 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 65.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 65.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 99.9% | 983 |
| jnb01 | 74.2% | 62 |
| lhr04 | 0.0% | 8 |
| lhr07 | 0.0% | 6 |
| lhr396982 | 100.0% | 5 |
| mpm02 (Maputo) | 50.5% | 2,279 |
| nbo01 | 58.3% | 48 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 4.93$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.93, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 4.66 | 1.03 | 983 |
| jnb01 | 7.44 | 1.03 | 62 |
| lhr04 | 214.52 | 214.52 | 8 |
| lhr07 | 4.84 | 4.84 | 6 |
| lhr396982 | 4.84 | 4.84 | 5 |
| mpm02 (Maputo) | 4.17 | 1.56 | 2,279 |
| nbo01 | 8.82 | 5.33 | 48 |

Path stability is moderate: 70.9% of flows use a single AS path, with an average of 1.35 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 299
- Mean distinct AS paths per flow: 1.35
- Flows with a single stable path: 70.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 3,391 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability stands at 78.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 78.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 2,142 |
| jnb01 | 93.8% | 16 |
| jnb02 | 0.0% | 1 |
| mpm02 (Maputo) | 57.6% | 2,156 |
| nbo01 | 25.0% | 4 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 2.46$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.46, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 1.38 | 1.03 | 2,142 |
| jnb01 | 2.13 | 1.02 | 16 |
| jnb02 | 1.02 | 1.02 | 1 |
| mpm02 (Maputo) | 3.54 | 1.47 | 2,156 |
| nbo01 | 2.66 | 2.89 | 4 |

Path stability is high: 87.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 280
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 87.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,319 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability stands at 83.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 83.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 2,335 |
| jnb01 | 100.0% | 25 |
| jnb02 | 100.0% | 2 |
| mpm02 (Maputo) | 63.1% | 1,984 |
| nbo01 | 100.0% | 5 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.64$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.64, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 1.03 | 1.03 | 2,335 |
| jnb01 | 1.02 | 1.02 | 25 |
| jnb02 | 1.02 | 1.02 | 2 |
| mpm02 (Maputo) | 6.72 | 1.47 | 1,984 |
| nbo01 | 15.78 | 21.36 | 5 |

Path stability is high: 90.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.12. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 286
- Mean distinct AS paths per flow: 1.12
- Flows with a single stable path: 90.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,351 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 58.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 99.9% | 2,810 |
| jnb01 | 99.3% | 142 |
| jnb02 | 100.0% | 12 |
| mpm02 (Maputo) | 23.0% | 3,624 |
| nbo01 | 82.9% | 117 |

The median detour ratio $\rho = 1.08$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 4.30$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.30, median=1.08
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 1.03 | 1.03 | 2,810 |
| jnb01 | 1.03 | 1.02 | 142 |
| jnb02 | 2.50 | 1.02 | 12 |
| mpm02 (Maputo) | 6.65 | 1.08 | 3,624 |
| nbo01 | 14.18 | 5.56 | 117 |

Path stability is moderate: 57.2% of flows use a single AS path, with an average of 1.60 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 444
- Mean distinct AS paths per flow: 1.60
- Flows with a single stable path: 57.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 6,705 measurements have a reverse traceroute (0.0%)

### June 2026

Reachability is low at 16.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 100.0% | 94 |
| mpm02 (Maputo) | 11.3% | 3,537 |
| nbo01 | 86.5% | 156 |

The median detour ratio $\rho = 1.13$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.68$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.68, median=1.13
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.02 | 1.02 | 94 |
| mpm02 (Maputo) | 5.60 | 1.13 | 3,537 |
| nbo01 | 10.32 | 3.91 | 156 |

Path stability is moderate: 76.5% of flows use a single AS path, with an average of 1.39 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 328
- Mean distinct AS paths per flow: 1.39
- Flows with a single stable path: 76.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3,787 measurements have a reverse traceroute (0.0%)

### July 2026

Reachability is low at 61.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 61.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 96.7% | 2,497 |
| jnb01 | 83.5% | 103 |
| jnb02 | 100.0% | 5 |
| jnb03 | 91.7% | 12 |
| mpm02 (Maputo) | 40.1% | 4,049 |
| nbo01 | 52.2% | 184 |

The median detour ratio $\rho = 1.13$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.55$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.55, median=1.13
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 1.19 | 1.03 | 2,497 |
| jnb01 | 1.52 | 1.02 | 103 |
| jnb02 | 1.02 | 1.02 | 5 |
| jnb03 | 1.02 | 1.02 | 12 |
| mpm02 (Maputo) | 7.85 | 1.46 | 4,049 |
| nbo01 | 16.52 | 7.83 | 184 |

Path stability is low: only 34.3% of flows consistently use the same AS path, averaging 2.04 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 455
- Mean distinct AS paths per flow: 2.04
- Flows with a single stable path: 34.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 6,850 measurements have a reverse traceroute (0.0%)

### August 2026

Reachability stands at 83.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 83.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 99.3% | 279 |
| jnb01 | 69.0% | 29 |
| jnb03 | 100.0% | 1 |
| mpm02 (Maputo) | 83.3% | 4,233 |
| nbo01 | 75.1% | 225 |

The median detour ratio $\rho = 1.46$ indicates moderate routing inefficiency. Typical paths are about 46\% longer than the geographic optimum.

The mean is $\rho = 2.24$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.24, median=1.46
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 1.03 | 1.03 | 279 |
| jnb01 | 1.27 | 1.02 | 29 |
| jnb03 | 1.02 | 1.02 | 1 |
| mpm02 (Maputo) | 2.25 | 1.46 | 4,233 |
| nbo01 | 3.62 | 3.27 | 225 |

Path stability is moderate: 73.9% of flows use a single AS path, with an average of 1.29 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 341
- Mean distinct AS paths per flow: 1.29
- Flows with a single stable path: 73.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 4,767 measurements have a reverse traceroute (0.1%)

### September 2026

Reachability is low at 67.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 67.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 75.0% | 4 |
| mpm02 (Maputo) | 68.4% | 5,164 |
| nbo01 | 48.7% | 308 |
| tnr01 | 100.0% | 2 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 3.27$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.27, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 2.09 | 1.94 | 4 |
| mpm02 (Maputo) | 2.95 | 1.47 | 5,164 |
| nbo01 | 8.71 | 3.53 | 308 |
| tnr01 | 10.98 | 10.98 | 2 |

Path stability is low: only 24.9% of flows consistently use the same AS path, averaging 2.37 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 386
- Mean distinct AS paths per flow: 2.37
- Flows with a single stable path: 24.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 5,478 measurements have a reverse traceroute (0.0%)

### October 2026

Reachability is low at 59.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 30.0% | 30 |
| jnb03 | 100.0% | 1 |
| mpm02 (Maputo) | 61.7% | 6,009 |
| nbo01 | 18.7% | 294 |
| tnr01 | 100.0% | 5 |

The median detour ratio $\rho = 1.47$ indicates moderate routing inefficiency. Typical paths are about 47\% longer than the geographic optimum.

The mean is $\rho = 3.54$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.54, median=1.47
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 3.28 | 2.11 | 30 |
| jnb03 | 1.05 | 1.05 | 1 |
| mpm02 (Maputo) | 3.28 | 1.47 | 6,009 |
| nbo01 | 8.79 | 3.27 | 294 |
| tnr01 | 16.69 | 20.64 | 5 |

Path stability is low: only 37.8% of flows consistently use the same AS path, averaging 1.73 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 431
- Mean distinct AS paths per flow: 1.73
- Flows with a single stable path: 37.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 12 / 6,339 measurements have a reverse traceroute (0.2%)

### November 2026

Reachability is low at 73.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 73.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 47.2% | 521 |
| jnb03 | 45.3% | 75 |
| mpm02 (Maputo) | 77.7% | 1,968 |
| nbo01 | 75.5% | 3,408 |
| tnr01 | 30.4% | 23 |

The median detour ratio $\rho = 3.79$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.93, median=3.79
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.36 | 1.03 | 521 |
| jnb03 | 1.24 | 1.02 | 75 |
| mpm02 (Maputo) | 3.52 | 1.46 | 1,968 |
| nbo01 | 4.63 | 3.79 | 3,408 |
| tnr01 | 2.67 | 2.37 | 23 |

Path stability is moderate: 64.6% of flows use a single AS path, with an average of 1.45 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 560
- Mean distinct AS paths per flow: 1.45
- Flows with a single stable path: 64.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 49 / 5,995 measurements have a reverse traceroute (0.8%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### June 2025

The single largest RTT contributor is **AS36994**, adding a mean of **10.2 ms** per traceroute (11.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36994](https://asrank.caida.org/asns/36994) | 10.2 | 7.2 | 11.0% | 3,642 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 2.4% | 3,642 |
| [AS37662](https://asrank.caida.org/asns/37662) | 35.8 | 35.3 | 35.3% | 2,609 |
| [AS14593](https://asrank.caida.org/asns/14593) | 7.2 | 0.0 | 6.5% | 694 |
| [AS30844](https://asrank.caida.org/asns/30844) | 53.2 | 36.0 | 53.8% | 665 |
| [AS37187](https://asrank.caida.org/asns/37187) | 5.1 | 2.1 | 8.5% | 444 |
| [AS37440](https://asrank.caida.org/asns/37440) | 43.2 | 28.6 | 45.0% | 317 |
| [AS37294](https://asrank.caida.org/asns/37294) | 140.9 | 37.5 | 145.6% | 249 |
| [AS9498](https://asrank.caida.org/asns/9498) | 86.2 | 20.2 | 32.1% | 195 |
| [AS16637](https://asrank.caida.org/asns/16637) | 128.4 | 32.9 | 104.5% | 154 |

By country, **ZA** contributes the most to RTT with a mean of 14.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.0 | 6.9 | 11,404 |
| KE | 11.1 | 2.3 | 4,519 |
| MZ | 2.2 | 2.2 | 3,652 |
| MW | 22.0 | 0.1 | 2,358 |
| ZM | 3.5 | 0.5 | 314 |
| NG | 19.8 | 20.3 | 144 |
| NA | 17.6 | 14.8 | 68 |
| TZ | 15.3 | 23.8 | 37 |

### July 2025

The single largest RTT contributor is **AS37223**, adding a mean of **2.2 ms** per traceroute (2.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 2.6% | 8,117 |
| [AS36994](https://asrank.caida.org/asns/36994) | 13.0 | 7.9 | 14.4% | 8,117 |
| [AS37662](https://asrank.caida.org/asns/37662) | 31.1 | 34.1 | 36.3% | 5,279 |
| [AS30844](https://asrank.caida.org/asns/30844) | 59.3 | 35.9 | 58.9% | 1,976 |
| [AS37294](https://asrank.caida.org/asns/37294) | 181.6 | 26.6 | 145.6% | 1,411 |
| [AS36913](https://asrank.caida.org/asns/36913) | 27.0 | 0.0 | 32.1% | 1,049 |
| [AS14593](https://asrank.caida.org/asns/14593) | 11.4 | 0.0 | 9.2% | 920 |
| [AS37187](https://asrank.caida.org/asns/37187) | 5.3 | 0.9 | 8.3% | 812 |
| [AS37440](https://asrank.caida.org/asns/37440) | 42.8 | 24.3 | 51.4% | 554 |
| [AS327996](https://asrank.caida.org/asns/327996) | 15.9 | 0.8 | 18.1% | 515 |

By country, **ZA** contributes the most to RTT with a mean of 14.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.2 | 7.0 | 28,875 |
| MZ | 2.3 | 2.1 | 8,301 |
| MW | 47.0 | 0.1 | 6,636 |
| KE | 8.7 | 0.5 | 6,508 |
| ZM | 7.1 | 1.8 | 1,534 |
| NA | 24.2 | 35.2 | 330 |
| NG | 4.0 | 0.0 | 248 |
| PT | 8.3 | 0.0 | 166 |

### August 2025

The single largest RTT contributor is **AS37223**, adding a mean of **2.2 ms** per traceroute (2.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 2.6% | 1,583 |
| [AS36994](https://asrank.caida.org/asns/36994) | 10.5 | 7.2 | 12.0% | 1,583 |
| [AS37662](https://asrank.caida.org/asns/37662) | 25.4 | 0.1 | 30.7% | 1,021 |
| [AS327996](https://asrank.caida.org/asns/327996) | 10.4 | 0.4 | 12.9% | 287 |
| [AS30844](https://asrank.caida.org/asns/30844) | 59.3 | 40.8 | 68.5% | 274 |
| [AS14593](https://asrank.caida.org/asns/14593) | 9.4 | 0.3 | 8.7% | 247 |
| [AS37187](https://asrank.caida.org/asns/37187) | 15.3 | 1.7 | 26.4% | 164 |
| [AS37294](https://asrank.caida.org/asns/37294) | 97.1 | 0.0 | 88.2% | 151 |
| [AS36913](https://asrank.caida.org/asns/36913) | 20.7 | 0.0 | 19.3% | 84 |
| [AS20459](https://asrank.caida.org/asns/20459) | 41.6 | 38.8 | 45.7% | 74 |

By country, **ZA** contributes the most to RTT with a mean of 14.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.2 | 7.0 | 4,648 |
| MZ | 2.5 | 2.1 | 1,602 |
| KE | 7.5 | 0.2 | 1,456 |
| MW | 24.5 | 0.1 | 783 |
| ZM | 6.1 | 0.8 | 273 |
| TZ | 13.1 | 0.1 | 107 |
| NA | 8.5 | 0.0 | 37 |
| ZW | 0.1 | 0.0 | 34 |

### September 2025

The single largest RTT contributor is **AS37223**, adding a mean of **2.2 ms** per traceroute (2.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 2.7% | 1,360 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.4 | 7.2 | 11.3% | 1,360 |
| [AS37662](https://asrank.caida.org/asns/37662) | 21.1 | 6.7 | 27.6% | 735 |
| [AS37187](https://asrank.caida.org/asns/37187) | 14.8 | 0.5 | 25.5% | 351 |
| [AS327996](https://asrank.caida.org/asns/327996) | 12.4 | 0.3 | 16.0% | 315 |
| [AS30844](https://asrank.caida.org/asns/30844) | 50.4 | 35.5 | 55.0% | 280 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3.6 | 0.0 | 3.8% | 128 |
| [AS37294](https://asrank.caida.org/asns/37294) | 12.7 | 1.5 | 9.5% | 66 |
| [AS20459](https://asrank.caida.org/asns/20459) | 40.4 | 38.6 | 45.2% | 53 |
| [AS36996](https://asrank.caida.org/asns/36996) | 3.9 | 0.0 | 4.1% | 53 |

By country, **ZA** contributes the most to RTT with a mean of 11.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 11.1 | 6.7 | 4,156 |
| MZ | 3.4 | 2.2 | 1,431 |
| KE | 5.5 | 0.1 | 728 |
| MW | 17.8 | 0.6 | 214 |
| ZM | 5.3 | 0.3 | 188 |
| TZ | 3.1 | 0.0 | 64 |
| NA | 3.8 | 0.0 | 55 |
| ZW | 0.2 | 0.0 | 32 |

### October 2025

The single largest RTT contributor is **AS37223**, adding a mean of **2.2 ms** per traceroute (3.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 3.1% | 2,196 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8.8 | 7.1 | 12.4% | 2,196 |
| [AS37187](https://asrank.caida.org/asns/37187) | 9.4 | 0.0 | 15.2% | 1,510 |
| [AS37662](https://asrank.caida.org/asns/37662) | 40.9 | 9.4 | 60.4% | 837 |
| [AS327996](https://asrank.caida.org/asns/327996) | 17.1 | 0.4 | 24.2% | 408 |
| [AS30844](https://asrank.caida.org/asns/30844) | 39.6 | 32.0 | 48.8% | 377 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2.8 | 0.0 | 3.4% | 366 |
| [AS37294](https://asrank.caida.org/asns/37294) | 147.2 | 1.4 | 242.5% | 141 |
| [AS36913](https://asrank.caida.org/asns/36913) | 20.2 | 0.0 | 24.4% | 74 |
| [AS37440](https://asrank.caida.org/asns/37440) | 35.2 | 25.3 | 40.8% | 47 |

By country, **ZA** contributes the most to RTT with a mean of 9.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 9.4 | 2.9 | 7,246 |
| MZ | 2.6 | 2.2 | 2,239 |
| KE | 29.4 | 2.5 | 715 |
| MW | 45.9 | 0.1 | 590 |
| ZM | 4.2 | 0.5 | 211 |
| TZ | 3.4 | 0.0 | 152 |
| BW | 1.1 | 0.9 | 89 |
| NA | 2.3 | 0.0 | 44 |

### November 2025

The single largest RTT contributor is **AS37223**, adding a mean of **2.4 ms** per traceroute (3.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.4 | 2.1 | 3.1% | 1,867 |
| [AS36994](https://asrank.caida.org/asns/36994) | 10.9 | 7.3 | 13.5% | 1,865 |
| [AS37187](https://asrank.caida.org/asns/37187) | 6.2 | 0.0 | 9.4% | 965 |
| [AS30844](https://asrank.caida.org/asns/30844) | 39.8 | 28.0 | 46.9% | 630 |
| [AS327996](https://asrank.caida.org/asns/327996) | 15.6 | 0.3 | 20.6% | 569 |
| [AS37662](https://asrank.caida.org/asns/37662) | 11.9 | 0.4 | 17.0% | 516 |
| [AS14593](https://asrank.caida.org/asns/14593) | 7.2 | 0.0 | 6.9% | 418 |
| [AS328916](https://asrank.caida.org/asns/328916) | 0.1 | 0.1 | 1.4% | 278 |
| [AS2018](https://asrank.caida.org/asns/2018) | 4.9 | 1.3 | 114.4% | 263 |
| [AS37294](https://asrank.caida.org/asns/37294) | 17.9 | 5.6 | 23.6% | 119 |

By country, **ZA** contributes the most to RTT with a mean of 9.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 9.0 | 1.0 | 7,025 |
| MZ | 2.7 | 2.1 | 1,905 |
| KE | 11.0 | 0.4 | 576 |
| TZ | 4.3 | 0.0 | 383 |
| ZM | 2.3 | 0.2 | 354 |
| MW | 19.3 | 0.2 | 231 |
| ZW | 0.9 | 0.0 | 44 |
| NA | 6.1 | 0.0 | 40 |

### December 2025

The single largest RTT contributor is **AS36994**, adding a mean of **13.9 ms** per traceroute (13.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36994](https://asrank.caida.org/asns/36994) | 13.9 | 7.2 | 13.9% | 1,980 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.1 | 3.0% | 1,980 |
| [AS37662](https://asrank.caida.org/asns/37662) | 16.4 | 0.3 | 31.7% | 1,112 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13.4 | 0.0 | 13.4% | 654 |
| [AS327996](https://asrank.caida.org/asns/327996) | 16.0 | 0.4 | 21.6% | 442 |
| [AS30844](https://asrank.caida.org/asns/30844) | 44.4 | 31.2 | 46.6% | 415 |
| [AS37187](https://asrank.caida.org/asns/37187) | 9.5 | 0.3 | 11.6% | 354 |
| [AS37294](https://asrank.caida.org/asns/37294) | 5.7 | 0.2 | 6.5% | 87 |
| [AS37100](https://asrank.caida.org/asns/37100) | 69.2 | 19.8 | 28.8% | 62 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.6% | 56 |

By country, **ZA** contributes the most to RTT with a mean of 12.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 12.6 | 2.8 | 6,679 |
| MZ | 2.7 | 2.1 | 2,011 |
| KE | 5.2 | 0.4 | 510 |
| MW | 6.1 | 0.0 | 481 |
| TZ | 2.4 | 0.0 | 364 |
| ZM | 1.9 | 0.3 | 200 |
| DE | 13.2 | 0.0 | 82 |
| NA | 3.9 | 0.0 | 73 |

### January 2026

The single largest RTT contributor is **AS37223**, adding a mean of **2.9 ms** per traceroute (3.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.9 | 2.1 | 3.0% | 2,626 |
| [AS36994](https://asrank.caida.org/asns/36994) | 15.8 | 7.3 | 14.7% | 2,618 |
| [AS37662](https://asrank.caida.org/asns/37662) | 96.1 | 0.4 | 152.0% | 1,705 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13.4 | 0.0 | 14.2% | 844 |
| [AS30844](https://asrank.caida.org/asns/30844) | 51.9 | 60.1 | 57.8% | 537 |
| [AS327996](https://asrank.caida.org/asns/327996) | 10.7 | 0.2 | 14.0% | 523 |
| [AS37187](https://asrank.caida.org/asns/37187) | 6.6 | 1.8 | 9.5% | 285 |
| [AS36996](https://asrank.caida.org/asns/36996) | 4.8 | 0.0 | 4.2% | 184 |
| [AS20459](https://asrank.caida.org/asns/20459) | 44.9 | 36.8 | 44.1% | 178 |
| [AS37100](https://asrank.caida.org/asns/37100) | 234.9 | 20.3 | 98.4% | 139 |

By country, **ZA** contributes the most to RTT with a mean of 31.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 31.1 | 6.2 | 9,341 |
| MZ | 2.9 | 2.1 | 2,634 |
| MW | 2.1 | 0.0 | 967 |
| KE | 12.0 | 0.3 | 832 |
| TZ | 3.1 | 0.0 | 666 |
| DE | 7.5 | 0.0 | 233 |
| NA | 4.3 | 0.0 | 208 |
| ZM | 6.0 | 0.7 | 192 |

### February 2026

The single largest RTT contributor is **AS37223**, adding a mean of **2.7 ms** per traceroute (3.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 2.7 | 2.1 | 3.1% | 2,257 |
| [AS36994](https://asrank.caida.org/asns/36994) | 26.8 | 7.5 | 20.1% | 2,250 |
| [AS14593](https://asrank.caida.org/asns/14593) | 7.2 | 0.1 | 14.4% | 1,847 |
| [AS37662](https://asrank.caida.org/asns/37662) | 85.2 | 9.0 | 153.8% | 1,503 |
| [AS2018](https://asrank.caida.org/asns/2018) | 19.1 | 16.6 | 45.6% | 1,045 |
| [AS37187](https://asrank.caida.org/asns/37187) | 6.7 | 0.5 | 10.2% | 644 |
| [AS327996](https://asrank.caida.org/asns/327996) | 18.9 | 0.8 | 24.8% | 230 |
| [AS174](https://asrank.caida.org/asns/174) | 23.4 | 21.1 | 10.9% | 201 |
| [AS3356](https://asrank.caida.org/asns/3356) | 18.1 | 23.2 | 8.4% | 194 |
| [AS30844](https://asrank.caida.org/asns/30844) | 39.8 | 36.8 | 46.9% | 182 |

By country, **ZA** contributes the most to RTT with a mean of 20.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 20.6 | 0.5 | 13,601 |
| MZ | 2.6 | 2.1 | 2,266 |
| KE | 8.8 | 0.2 | 1,000 |
| MW | 1.5 | 0.1 | 714 |
| US | 0.7 | 0.0 | 450 |
| ES | 2.7 | 0.3 | 448 |
| PT | 2.6 | 0.0 | 344 |
| NA | 14.4 | 6.5 | 260 |

### March 2026

The single largest RTT contributor is **AS14593**, adding a mean of **49.6 ms** per traceroute (112.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 49.6 | 0.2 | 112.6% | 2,965 |
| [AS2018](https://asrank.caida.org/asns/2018) | 20.4 | 17.0 | 48.1% | 2,158 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 3.1% | 2,139 |
| [AS36994](https://asrank.caida.org/asns/36994) | 23.9 | 7.3 | 19.2% | 2,139 |
| [AS37662](https://asrank.caida.org/asns/37662) | 84.7 | 6.4 | 145.8% | 1,464 |
| [AS37187](https://asrank.caida.org/asns/37187) | 5.0 | 0.0 | 8.2% | 1,335 |
| [AS3356](https://asrank.caida.org/asns/3356) | 7.6 | 7.1 | 3.4% | 212 |
| [AS174](https://asrank.caida.org/asns/174) | 32.0 | 30.1 | 14.2% | 212 |
| [AS327999](https://asrank.caida.org/asns/327999) | 7.5 | 0.2 | 19.1% | 132 |
| [AS327996](https://asrank.caida.org/asns/327996) | 7.5 | 0.4 | 10.9% | 129 |

By country, **ZA** contributes the most to RTT with a mean of 18.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 18.1 | 0.3 | 21,417 |
| MZ | 2.2 | 2.1 | 2,258 |
| MW | 7.5 | 0.0 | 566 |
| KE | 8.8 | 0.2 | 425 |
| PT | 2.1 | 0.0 | 395 |
| NA | 13.5 | 10.1 | 282 |
| ES | 11.9 | 12.5 | 242 |
| FR | 7.7 | 7.1 | 219 |

### April 2026

The single largest RTT contributor is **AS14593**, adding a mean of **26.6 ms** per traceroute (60.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 26.6 | 0.2 | 60.3% | 3,593 |
| [AS2018](https://asrank.caida.org/asns/2018) | 22.4 | 17.7 | 51.6% | 2,359 |
| [AS37223](https://asrank.caida.org/asns/37223) | 3.7 | 2.1 | 4.0% | 1,971 |
| [AS36994](https://asrank.caida.org/asns/36994) | 32.1 | 7.4 | 23.5% | 1,954 |
| [AS37662](https://asrank.caida.org/asns/37662) | 85.9 | 0.4 | 102.3% | 1,497 |
| [AS37187](https://asrank.caida.org/asns/37187) | 0.1 | 0.0 | 0.1% | 1,161 |
| [AS6939](https://asrank.caida.org/asns/6939) | 46.0 | 27.6 | 19.2% | 189 |
| [AS327996](https://asrank.caida.org/asns/327996) | 9.7 | 0.5 | 9.8% | 170 |
| [AS30844](https://asrank.caida.org/asns/30844) | 55.8 | 69.7 | 54.8% | 159 |
| [AS3356](https://asrank.caida.org/asns/3356) | 6.9 | 6.3 | 3.2% | 107 |

By country, **ZA** contributes the most to RTT with a mean of 15.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 15.1 | 0.2 | 23,439 |
| MZ | 3.7 | 2.1 | 2,019 |
| US | 7.1 | 0.5 | 505 |
| PT | 1.8 | 0.0 | 374 |
| KE | 4.0 | 1.1 | 313 |
| FR | 14.6 | 18.9 | 263 |
| DE | 12.8 | 9.2 | 256 |
| TZ | 1.5 | 0.0 | 184 |

### May 2026

The single largest RTT contributor is **AS14593**, adding a mean of **83.6 ms** per traceroute (199.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 83.6 | 0.2 | 199.5% | 3,881 |
| [AS37223](https://asrank.caida.org/asns/37223) | 17.4 | 2.8 | 10.6% | 3,606 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12.1 | 0.0 | 7.2% | 3,220 |
| [AS2018](https://asrank.caida.org/asns/2018) | 19.4 | 16.6 | 45.4% | 2,952 |
| [AS37662](https://asrank.caida.org/asns/37662) | 99.1 | 2.1 | 86.0% | 856 |
| [AS6939](https://asrank.caida.org/asns/6939) | 39.2 | 29.2 | 17.8% | 415 |
| [AS37187](https://asrank.caida.org/asns/37187) | 0.2 | 0.2 | 0.4% | 387 |
| [AS37100](https://asrank.caida.org/asns/37100) | 453.7 | 122.6 | 175.5% | 157 |
| [AS36914](https://asrank.caida.org/asns/36914) | 9.1 | 0.7 | 4.0% | 117 |
| [AS174](https://asrank.caida.org/asns/174) | 37.5 | 37.0 | 18.1% | 69 |

By country, **ZA** contributes the most to RTT with a mean of 23.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 23.2 | 0.1 | 24,742 |
| MZ | 15.0 | 2.7 | 4,196 |
| US | 2.4 | 0.0 | 1,021 |
| KE | 13.7 | 0.4 | 734 |
| DE | 11.5 | 9.0 | 670 |
| PT | 2.1 | 0.0 | 477 |
| FR | 18.6 | 19.5 | 423 |
| MU | 1.1 | 0.0 | 39 |

### June 2026

The single largest RTT contributor is **AS37223**, adding a mean of **18.3 ms** per traceroute (11.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 18.3 | 2.6 | 11.6% | 3,526 |
| [AS36994](https://asrank.caida.org/asns/36994) | 4.7 | 0.0 | 2.2% | 3,141 |
| [AS14593](https://asrank.caida.org/asns/14593) | 39.2 | 0.3 | 152.6% | 627 |
| [AS37662](https://asrank.caida.org/asns/37662) | 754.2 | 3.5 | 343.0% | 423 |
| [AS6939](https://asrank.caida.org/asns/6939) | 39.7 | 29.2 | 18.2% | 421 |
| [AS36914](https://asrank.caida.org/asns/36914) | 2.1 | 0.7 | 1.0% | 156 |
| [AS37100](https://asrank.caida.org/asns/37100) | 949.3 | 181.5 | 422.8% | 117 |
| [AS2018](https://asrank.caida.org/asns/2018) | 6.5 | 1.4 | 23.4% | 94 |
| [AS60380](https://asrank.caida.org/asns/60380) | 19.2 | 19.0 | 8.7% | 86 |
| [AS1273](https://asrank.caida.org/asns/1273) | 19.4 | 18.2 | 8.8% | 68 |

By country, **ZA** contributes the most to RTT with a mean of 71.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 71.5 | 0.0 | 6,466 |
| MZ | 15.7 | 2.6 | 4,110 |
| KE | 12.3 | 0.4 | 880 |
| US | 0.6 | 0.0 | 681 |
| DE | 12.5 | 11.0 | 639 |
| PT | 8.6 | 0.0 | 422 |
| FR | 17.2 | 19.0 | 393 |
| DJ | 66.8 | 67.0 | 20 |

### July 2026

The single largest RTT contributor is **AS14593**, adding a mean of **991.8 ms** per traceroute (2418.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 991.8 | 0.2 | 2418.1% | 4,225 |
| [AS37223](https://asrank.caida.org/asns/37223) | 19.0 | 2.0 | 10.9% | 4,043 |
| [AS36994](https://asrank.caida.org/asns/36994) | 11.2 | 7.0 | 11.4% | 3,866 |
| [AS2018](https://asrank.caida.org/asns/2018) | 19.8 | 16.7 | 46.5% | 2,600 |
| [AS37662](https://asrank.caida.org/asns/37662) | 6327.7 | 2.4 | 11983.2% | 2,467 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1.9 | 0.0 | 4.5% | 1,963 |
| [AS6939](https://asrank.caida.org/asns/6939) | 44.9 | 33.2 | 19.6% | 544 |
| [AS36914](https://asrank.caida.org/asns/36914) | 2.3 | 0.8 | 2.1% | 184 |
| [AS30844](https://asrank.caida.org/asns/30844) | 2573.4 | 108.7 | 2646.8% | 166 |
| [AS60380](https://asrank.caida.org/asns/60380) | 18.1 | 17.9 | 8.0% | 85 |

By country, **ZA** contributes the most to RTT with a mean of 746.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 746.8 | 0.2 | 27,443 |
| MZ | 16.1 | 1.9 | 4,777 |
| KE | 6.7 | 0.0 | 2,404 |
| DE | 16.1 | 15.3 | 1,263 |
| US | 3.1 | 0.0 | 958 |
| PT | 1.9 | 0.0 | 543 |
| FR | 23.9 | 22.0 | 447 |
| ZM | 4.4 | 0.0 | 103 |

### August 2026

The single largest RTT contributor is **AS36994**, adding a mean of **7.2 ms** per traceroute (4.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36994](https://asrank.caida.org/asns/36994) | 7.2 | 0.6 | 4.3% | 4,233 |
| [AS37662](https://asrank.caida.org/asns/37662) | 8.1 | 0.8 | 15.7% | 4,110 |
| [AS37187](https://asrank.caida.org/asns/37187) | 10.8 | 7.2 | 22.2% | 3,707 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1650.8 | 0.4 | 3701.8% | 3,665 |
| [AS30844](https://asrank.caida.org/asns/30844) | 63.4 | 64.4 | 72.4% | 316 |
| [AS2018](https://asrank.caida.org/asns/2018) | 18.0 | 16.5 | 41.2% | 308 |
| [AS37294](https://asrank.caida.org/asns/37294) | 6.1 | 1.0 | 9.2% | 240 |
| [AS23058](https://asrank.caida.org/asns/23058) | 22.5 | 22.3 | 38.5% | 238 |
| [AS36914](https://asrank.caida.org/asns/36914) | 0.7 | 0.3 | 0.8% | 225 |
| [AS36913](https://asrank.caida.org/asns/36913) | 15.8 | 8.0 | 20.5% | 195 |

By country, **ZA** contributes the most to RTT with a mean of 226.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 226.7 | 0.5 | 24,716 |
| MW | 10.6 | 1.1 | 1,364 |
| KE | 7.4 | 0.4 | 993 |
| DE | 87.0 | 51.5 | 343 |
| PT | 15.9 | 14.3 | 254 |
| ZM | 14.4 | 0.2 | 216 |
| FR | 13.8 | 9.2 | 188 |
| ES | 3.4 | 4.0 | 92 |

### September 2026

The single largest RTT contributor is **AS36994**, adding a mean of **10.1 ms** per traceroute (13.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36994](https://asrank.caida.org/asns/36994) | 10.1 | 7.0 | 13.3% | 5,107 |
| [AS37662](https://asrank.caida.org/asns/37662) | 3702.8 | 4.0 | 9244.1% | 4,348 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2957.7 | 0.2 | 6685.8% | 3,502 |
| [AS37223](https://asrank.caida.org/asns/37223) | 7.4 | 1.3 | 5.3% | 2,777 |
| [AS37187](https://asrank.caida.org/asns/37187) | 12.2 | 7.3 | 24.9% | 1,641 |
| [AS30844](https://asrank.caida.org/asns/30844) | 985.1 | 34.9 | 1127.0% | 895 |
| [AS37146](https://asrank.caida.org/asns/37146) | 4.1 | 0.0 | 5.1% | 311 |
| [AS36914](https://asrank.caida.org/asns/36914) | 5.4 | 0.7 | 2.4% | 308 |
| [AS36937](https://asrank.caida.org/asns/36937) | 8018.7 | 2.2 | 3529.2% | 196 |
| [AS327996](https://asrank.caida.org/asns/327996) | 9.4 | 7.8 | 13.4% | 183 |

By country, **ZA** contributes the most to RTT with a mean of 1108.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 1108.3 | 0.5 | 25,598 |
| MZ | 6.9 | 1.3 | 2,991 |
| KE | 12.5 | 0.4 | 1,606 |
| ZM | 5.2 | 0.2 | 1,064 |
| MW | 335.4 | 1.9 | 863 |
| DE | 64.8 | 40.2 | 315 |
| US | 895.4 | 0.0 | 222 |
| TZ | 3.3 | 0.0 | 158 |

### October 2026

The single largest RTT contributor is **AS36994**, adding a mean of **11.6 ms** per traceroute (19.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36994](https://asrank.caida.org/asns/36994) | 11.6 | 7.5 | 19.3% | 5,961 |
| [AS37223](https://asrank.caida.org/asns/37223) | 6.1 | 1.3 | 4.8% | 5,650 |
| [AS37662](https://asrank.caida.org/asns/37662) | 4875.6 | 17.0 | 11835.4% | 4,974 |
| [AS14593](https://asrank.caida.org/asns/14593) | 87.0 | 0.0 | 194.8% | 3,599 |
| [AS30844](https://asrank.caida.org/asns/30844) | 1234.6 | 35.8 | 1415.1% | 878 |
| [AS36996](https://asrank.caida.org/asns/36996) | 11.8 | 0.0 | 11.4% | 309 |
| [AS20459](https://asrank.caida.org/asns/20459) | 45.3 | 48.7 | 55.9% | 301 |
| [AS36914](https://asrank.caida.org/asns/36914) | 3.4 | 0.9 | 3.5% | 294 |
| [AS37146](https://asrank.caida.org/asns/37146) | 5.8 | 0.4 | 8.7% | 266 |
| [AS36937](https://asrank.caida.org/asns/36937) | 11565.4 | 196.6 | 5090.0% | 196 |

By country, **ZA** contributes the most to RTT with a mean of 1024.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 1024.8 | 0.4 | 27,285 |
| MZ | 5.9 | 1.2 | 6,037 |
| KE | 11.1 | 0.4 | 2,059 |
| ZM | 6.8 | 0.4 | 1,024 |
| MW | 6.7 | 0.0 | 986 |
| US | 36.5 | 0.0 | 449 |
| DE | 30.9 | 34.9 | 336 |
| TZ | 2.0 | 0.0 | 322 |

### November 2026

The single largest RTT contributor is **AS14593**, adding a mean of **9842.5 ms** per traceroute (15632.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 9842.5 | 35.8 | 15632.3% | 4,041 |
| [AS37662](https://asrank.caida.org/asns/37662) | 83.0 | 67.9 | 99.3% | 3,965 |
| [AS36914](https://asrank.caida.org/asns/36914) | 1.5 | 0.4 | 1.0% | 3,408 |
| [AS30844](https://asrank.caida.org/asns/30844) | 104.2 | 110.5 | 115.8% | 3,010 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.1 | 0.6 | 4.9% | 1,968 |
| [AS2018](https://asrank.caida.org/asns/2018) | 6.4 | 1.4 | 11.6% | 521 |
| [AS6939](https://asrank.caida.org/asns/6939) | 159.0 | 164.0 | 62.9% | 306 |
| [AS36926](https://asrank.caida.org/asns/36926) | 0.2 | 0.3 | 0.1% | 247 |
| [AS37294](https://asrank.caida.org/asns/37294) | 8.0 | 2.6 | 10.4% | 226 |
| [AS37146](https://asrank.caida.org/asns/37146) | 0.7 | 0.0 | 0.8% | 201 |

By country, **ZA** contributes the most to RTT with a mean of 1263.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 1263.8 | 0.9 | 27,923 |
| KE | 11.2 | 0.4 | 15,423 |
| MW | 46.3 | 14.9 | 1,595 |
| ZM | 16.0 | 0.1 | 766 |
| FR | 36.7 | 21.5 | 568 |
| PT | 22.5 | 16.4 | 540 |
| TZ | 13.1 | 0.0 | 352 |
| ES | 7.3 | 5.5 | 267 |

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

