# Trinidad and Tobago School Traceroute Analysis Results

**Country:** Trinidad and Tobago (TT)  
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
| School measurements | 1,071 | 3,104 | 4,537 | 2,402 | 3,948 | 3,278 | 2,587 | 766 | 726 | 768 | 808 | 430 | 723 | 1,030 | 342 | 280 | 834 | 339 | 488 | 309 | 693 | 931 | 628 |
| …with a usable traceroute | 1,071 (100.0%) | 3,104 (100.0%) | 4,537 (100.0%) | 2,402 (100.0%) | 3,948 (100.0%) | 3,278 (100.0%) | 2,587 (100.0%) | 766 (100.0%) | 726 (100.0%) | 768 (100.0%) | 808 (100.0%) | 430 (100.0%) | 723 (100.0%) | 1,030 (100.0%) | 342 (100.0%) | 280 (100.0%) | 834 (100.0%) | 339 (100.0%) | 488 (100.0%) | 309 (100.0%) | 693 (100.0%) | 931 (100.0%) | 628 (100.0%) |
| Total rows | 1,071 | 3,104 | 4,537 | 2,402 | 3,948 | 3,278 | 2,587 | 766 | 726 | 768 | 808 | 430 | 723 | 1,030 | 342 | 280 | 834 | 339 | 488 | 309 | 693 | 931 | 628 |
| Unique school IPs | 25 | 27 | 32 | 24 | 29 | 35 | 36 | 22 | 25 | 25 | 35 | 47 | 38 | 41 | 33 | 30 | 32 | 20 | 27 | 14 | 28 | 38 | 31 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 33 | 37 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 237 | 187 | 0 | 172 | 0 | 158 | 0 | 1 | 109 | 15 | 38 | 109 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 1,071 | 3,104 | 4,537 | 2,402 | 3,948 | 3,278 | 2,587 | 766 | 726 | 768 | 523 | 131 | 306 | 342 | 136 | 72 | 350 | 51 | 20 | 7 | 85 | 141 | 42 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | -- | 133 | 47 | -- | 7 | -- | -- | -- | -- | 29 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.1% | 1.8% | 0.0% | 1.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | -- | -- | -- | 12 | 26 | -- | 7 | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 1.0% | 0.0% | 1.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 33 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 46 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams54825 | -- | -- | -- | -- | -- | 92 | 114 | -- | 40 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.8% | 4.4% | 0.0% | 5.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bog02 | 500 | 1,554 | 2,285 | 1,027 | 1,873 | 1,374 | 1,008 | 314 | 256 | 323 | 278 | 184 | 277 | 448 | 159 | 101 | 322 | 75 | 99 | 120 | 315 | 397 | 249 | 46.7% | 50.1% | 50.4% | 42.8% | 47.4% | 41.9% | 39.0% | 41.0% | 35.3% | 42.1% | 34.4% | 42.8% | 38.3% | 43.5% | 46.5% | 36.1% | 38.6% | 22.1% | 20.3% | 38.8% | 45.5% | 42.6% | 39.6% |
| bog05 | 571 | 1,550 | 2,141 | 1,205 | 1,953 | 1,375 | 1,046 | 344 | 257 | 331 | 309 | 208 | 308 | 388 | 136 | 130 | 308 | 239 | 332 | 135 | 276 | 414 | 254 | 53.3% | 49.9% | 47.2% | 50.2% | 49.5% | 41.9% | 40.4% | 44.9% | 35.4% | 43.1% | 38.2% | 48.4% | 42.6% | 37.7% | 39.8% | 46.4% | 36.9% | 70.5% | 68.0% | 43.7% | 39.8% | 44.5% | 40.4% |
| bvb1916 | -- | -- | 111 | 170 | 119 | 128 | 183 | 65 | 21 | 61 | 39 | 30 | 77 | 44 | 15 | 8 | 54 | 19 | 24 | 24 | 46 | 61 | 59 | 0.0% | 0.0% | 2.4% | 7.1% | 3.0% | 3.9% | 7.1% | 8.5% | 2.9% | 7.9% | 4.8% | 7.0% | 10.7% | 4.3% | 4.4% | 2.9% | 6.5% | 5.6% | 4.9% | 7.8% | 6.6% | 6.6% | 9.4% |
| mao1916 | -- | -- | -- | -- | 3 | 164 | 163 | 43 | 20 | 53 | 24 | 5 | 50 | 41 | 17 | 3 | 41 | 6 | 33 | 30 | 54 | 59 | 66 | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 5.0% | 6.3% | 5.6% | 2.8% | 6.9% | 3.0% | 1.2% | 6.9% | 4.0% | 5.0% | 1.1% | 4.9% | 1.8% | 6.8% | 9.7% | 7.8% | 6.3% | 10.5% |
| mcp1916 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 10 | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% |
| mex01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 81 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mex04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 77 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | 38 | -- | -- | -- | -- | -- | 8 | 12 | 38 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 4.3% | 4.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | 48 | -- | -- | -- | 1 | -- | 4 | 9 | 36 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.6% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 1.2% | 3.2% | 4.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | 32 | -- | -- | -- | -- | -- | 3 | 17 | 35 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 6.1% | 4.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad Limite. | 819 | 16 | 2,286 | 17 | 2,755 | 15 | 1,172 | 13 | 1,967 | 14 | 1,605 | 15 | 1,335 | 19 | 367 | 10 | 268 | 15 | 413 | 16 | 351 | 12 | 192 | 12 | 336 | 22 | 345 | 14 | 163 | 13 | 64 | 8 | 184 | 8 | 120 | 8 | 179 | 6 | 135 | 5 | 180 | 8 | 209 | 7 | 154 | 6 |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trinidad . | 206 | 5 | 556 | 5 | 1,190 | 7 | 684 | 5 | 1,702 | 4 | 1,275 | 4 | 869 | 4 | 337 | 2 | 271 | 4 | 341 | 4 | 253 | 4 | 169 | 8 | 369 | 9 | 501 | 13 | 101 | 7 | 156 | 11 | 450 | 10 | 207 | 10 | 226 | 10 | 161 | 6 | 409 | 12 | 595 | 8 | 359 | 8 |
| [AS27789](https://asrank.caida.org/asns/27789) | GREENDOT | 29 | 1 | 149 | 1 | 197 | 1 | 407 | 1 | 49 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | -- | -- | 101 | 1 | 323 | 3 | 106 | 1 | 140 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11 | 1 | 61 | 6 | 20 | 4 | 69 | 5 | 12 | 2 | 44 | 3 | 11 | 2 | 52 | 2 | 77 | 7 | 57 | 1 |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 237 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 109 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 15 | 2 | 10 | 2 | 69 | 5 | 15 | 3 | 85 | 8 | 157 | 14 | 193 | 11 | 62 | 10 | 15 | 4 | 12 | 4 | 46 | 18 | 66 | 26 | 3 | 1 | 52 | 11 | 2 | 1 | -- | -- | 2 | 2 | -- | -- | 39 | 8 | -- | -- | 38 | 4 | 12 | 5 | 8 | 2 |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 187 | 1 | -- | -- | 54 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS396356](https://asrank.caida.org/asns/396356) | Datavox Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 158 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 118 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 6 | 38 | 6 | 109 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | -- | -- | 2 | 1 | 3 | 1 | 18 | 1 | 5 | 1 | 4 | 1 | 3 | 1 | -- | -- | -- | -- | 2 | 1 | -- | -- | 3 | 1 | 4 | 1 | 12 | 1 | -- | -- | 2 | 1 | 20 | 1 | -- | -- | -- | -- | -- | -- | 14 | 2 | 38 | 11 | 50 | 14 |
| [AS266792](https://asrank.caida.org/asns/266792) | NOVO COMMUNICATIONS LIMITED | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS263222](https://asrank.caida.org/asns/263222) | RVR INTERNATIONAL LIMITED | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- |
| [AS29802](https://asrank.caida.org/asns/29802) | HIVELOCITY VENTURES CORP | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 13 autonomous systems connected by 17 observed edges, built from 1,066 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 17 | 1,066 |
| AS-city | 39 | 65 | 1,071 |
- IXP nodes in AS-city graph: **0**

### February 2025

The AS-level graph for this period contains 14 autonomous systems connected by 19 observed edges, built from 3,104 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 19 | 3,104 |
| AS-city | 41 | 71 | 3,104 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 18 autonomous systems connected by 33 observed edges, built from 4,403 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 33 | 4,403 |
| AS-city | 68 | 136 | 4,511 |
- IXP nodes in AS-city graph: **0**

### April 2025

The AS-level graph for this period contains 15 autonomous systems connected by 23 observed edges, built from 2,402 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 23 | 2,402 |
| AS-city | 59 | 115 | 2,402 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 17 autonomous systems connected by 31 observed edges, built from 3,942 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 31 | 3,942 |
| AS-city | 73 | 164 | 3,948 |
- IXP nodes in AS-city graph: **0**

### June 2025

The AS-level graph for this period contains 22 autonomous systems connected by 37 observed edges, built from 3,248 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 37 | 3,248 |
| AS-city | 78 | 154 | 3,275 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 23 autonomous systems connected by 37 observed edges, built from 2,472 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 79 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 37 | 2,472 |
| AS-city | 79 | 170 | 2,582 |
- IXP nodes in AS-city graph: **1**

### August 2025

The AS-level graph for this period contains 15 autonomous systems connected by 28 observed edges, built from 709 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 28 | 709 |
| AS-city | 71 | 152 | 756 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 22 autonomous systems connected by 33 observed edges, built from 707 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 33 | 707 |
| AS-city | 69 | 119 | 725 |
- IXP nodes in AS-city graph: **1**

### October 2025

The AS-level graph for this period contains 13 autonomous systems connected by 18 observed edges, built from 747 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 18 | 747 |
| AS-city | 59 | 116 | 767 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 19 autonomous systems connected by 33 observed edges, built from 765 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 33 | 765 |
| AS-city | 100 | 182 | 805 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 16 autonomous systems connected by 28 observed edges, built from 418 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 67 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 28 | 418 |
| AS-city | 67 | 134 | 430 |
- IXP nodes in AS-city graph: **1**

### January 2026

The AS-level graph for this period contains 15 autonomous systems connected by 25 observed edges, built from 671 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 25 | 671 |
| AS-city | 126 | 238 | 717 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 25 autonomous systems connected by 40 observed edges, built from 896 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 166 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 40 | 896 |
| AS-city | 166 | 315 | 984 |
- IXP nodes in AS-city graph: **2**

### March 2026

The AS-level graph for this period contains 12 autonomous systems connected by 19 observed edges, built from 306 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 19 | 306 |
| AS-city | 107 | 174 | 332 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 10 autonomous systems connected by 16 observed edges, built from 228 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 47 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 16 | 228 |
| AS-city | 47 | 84 | 241 |
- IXP nodes in AS-city graph: **1**

### May 2026

The AS-level graph for this period contains 14 autonomous systems connected by 24 observed edges, built from 662 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 24 | 662 |
| AS-city | 68 | 130 | 829 |
- IXP nodes in AS-city graph: **1**

### June 2026

The AS-level graph for this period contains 10 autonomous systems connected by 15 observed edges, built from 319 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 15 | 319 |
| AS-city | 56 | 107 | 339 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 15 autonomous systems connected by 30 observed edges, built from 438 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 30 | 438 |
| AS-city | 110 | 213 | 486 |
- IXP nodes in AS-city graph: **0**

### August 2026

The AS-level graph for this period contains 10 autonomous systems connected by 17 observed edges, built from 293 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 17 | 293 |
| AS-city | 45 | 96 | 308 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 15 autonomous systems connected by 26 observed edges, built from 679 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 26 | 679 |
| AS-city | 67 | 148 | 693 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 13 autonomous systems connected by 22 observed edges, built from 894 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 22 | 894 |
| AS-city | 62 | 137 | 931 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 16 autonomous systems connected by 26 observed edges, built from 617 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 74 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 26 | 617 |
| AS-city | 74 | 152 | 628 |
- IXP nodes in AS-city graph: **3**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **10.7 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 8,154 km (median 6,136 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.7 / 11.0 | 10.7 / 11.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 8153.6 / 6136.2 | 8153.6 / 6136.2 |
| **Countries Traversed** | 3.5 / 3.0 | 3.5 / 3.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **3.4 autonomous systems** on average. The mean geographic path distance is 6,882 km (median 6,107 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 11.0 | 10.6 / 11.0 |
| **AS Path Length** | 3.4 / 3.0 | 3.4 / 3.0 |
| **Geographic Distance (km)** | 6882.4 / 6107.3 | 6882.4 / 6107.3 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 7,545 km (median 6,283 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 11.0 | 10.6 / 11.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 7545.3 / 6283.1 | 7545.3 / 6283.1 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **3.4 autonomous systems** on average. The mean geographic path distance is 8,765 km (median 6,575 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 11.0 | 11.1 / 11.0 |
| **AS Path Length** | 3.4 / 3.0 | 3.4 / 3.0 |
| **Geographic Distance (km)** | 8765.2 / 6575.2 | 8765.2 / 6575.2 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **11.3 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 9,716 km (median 8,345 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.3 / 12.0 | 11.3 / 12.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 9716.5 / 8344.8 | 9716.5 / 8344.8 |
| **Countries Traversed** | 3.5 / 3.0 | 3.5 / 3.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **11.4 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 10,310 km (median 8,414 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.4 / 12.0 | 11.4 / 12.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 10309.7 / 8414.4 | 10309.7 / 8414.4 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **11.0 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 12,607 km (median 13,848 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.0 / 12.0 | 11.0 / 12.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 12606.5 / 13847.7 | 12606.5 / 13847.7 |
| **Countries Traversed** | 3.6 / 4.0 | 3.6 / 4.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 12,089 km (median 12,315 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 12.0 | 10.9 / 12.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 12088.8 / 12315.1 | 12088.8 / 12315.1 |
| **Countries Traversed** | 3.8 / 4.0 | 3.8 / 4.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **10.8 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 9,706 km (median 8,970 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.8 / 12.0 | 10.8 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 9706.3 / 8970.3 | 9706.3 / 8970.3 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **12.3 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 10,748 km (median 8,260 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.3 / 13.0 | 12.3 / 13.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 10748.3 / 8260.2 | 10748.3 / 8260.2 |
| **Countries Traversed** | 3.5 / 3.0 | 3.5 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 8,948 km (median 7,365 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 10.5 | 11.1 / 10.5 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 8947.7 / 7365.2 | 8947.7 / 7365.2 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **11.9 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 12,062 km (median 8,258 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.9 / 13.0 | 11.9 / 13.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 12062.0 / 8258.2 | 12062.0 / 8258.2 |
| **Countries Traversed** | 3.7 / 4.0 | 3.7 / 4.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **12.0 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 9,529 km (median 8,246 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.0 / 13.0 | 12.0 / 13.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 9529.1 / 8246.2 | 9529.1 / 8246.2 |
| **Countries Traversed** | 3.5 / 3.0 | 3.5 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 6,989 km (median 6,094 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 12.0 | 10.9 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 6988.7 / 6094.0 | 6988.7 / 6094.0 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 6,080 km (median 5,257 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 10.0 | 9.4 / 10.0 |
| **AS Path Length** | 3.2 / 4.0 | 3.2 / 4.0 |
| **Geographic Distance (km)** | 6080.0 / 5257.3 | 6080.0 / 5257.3 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **9.2 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 5,576 km (median 5,079 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.2 / 9.0 | 9.2 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 5575.6 / 5078.9 | 5575.6 / 5078.9 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 6,437 km (median 5,267 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 9.0 | 9.5 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 6436.8 / 5267.2 | 6436.8 / 5267.2 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **9.6 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 6,884 km (median 6,100 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.6 / 9.0 | 9.6 / 9.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 6883.7 / 6099.7 | 6883.7 / 6099.7 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 7,044 km (median 5,306 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 9.0 | 9.4 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 7044.2 / 5305.7 | 7044.2 / 5305.7 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **11.4 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 6,522 km (median 6,175 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.4 / 12.0 | 11.4 / 12.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 6522.0 / 6175.4 | 6522.0 / 6175.4 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **11.8 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 7,493 km (median 6,241 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.8 / 12.0 | 11.8 / 12.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 7492.9 / 6241.1 | 7492.9 / 6241.1 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **11.4 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 7,644 km (median 6,059 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.4 / 12.0 | 11.4 / 12.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 7643.8 / 6058.6 | 7643.8 / 6058.6 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **11.9 IP hops** and cross **3.4 autonomous systems** on average. The mean geographic path distance is 6,615 km (median 6,059 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.9 / 12.0 | 11.9 / 12.0 |
| **AS Path Length** | 3.4 / 3.0 | 3.4 / 3.0 |
| **Geographic Distance (km)** | 6615.4 / 6059.3 | 6615.4 / 6059.3 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,071 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,071)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 500 |
| bog05 | 0.0% | 0.00 | 571 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 206 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 819 | -- |
| [AS27789](https://asrank.caida.org/asns/27789) | GREENDOT | 0.0% | 29 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 15 | -- |
| [AS263222](https://asrank.caida.org/asns/263222) | RVR INTERNATIONAL LIMITED | 0.0% | 2 | -- |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 3,104 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 3,104)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 1,554 |
| bog05 | 0.0% | 0.00 | 1,550 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 556 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 2,286 | -- |
| [AS27789](https://asrank.caida.org/asns/27789) | GREENDOT | 0.0% | 149 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 10 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 101 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 2 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 4,537 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 4,537)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 2,285 |
| bog05 | 0.0% | 0.00 | 2,141 |
| bvb1916 | 0.0% | 0.00 | 111 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 1,190 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 2,755 | -- |
| [AS27789](https://asrank.caida.org/asns/27789) | GREENDOT | 0.0% | 197 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 69 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 323 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 3 | -- |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2,402 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,402)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 1,027 |
| bog05 | 0.0% | 0.00 | 1,205 |
| bvb1916 | 0.0% | 0.00 | 170 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 684 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 1,172 | -- |
| [AS27789](https://asrank.caida.org/asns/27789) | GREENDOT | 0.0% | 407 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 15 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 106 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 18 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 3,948 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 3,948)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 1,873 |
| bog05 | 0.0% | 0.00 | 1,953 |
| bvb1916 | 0.0% | 0.00 | 119 |
| mao1916 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 1,702 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 1,967 | -- |
| [AS27789](https://asrank.caida.org/asns/27789) | GREENDOT | 0.0% | 49 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 85 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 140 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 5 | -- |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 3,278 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 3,278)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 133 |
| ams11 | 0.0% | 0.00 | 12 |
| ams54825 | 0.0% | 0.00 | 92 |
| bog02 | 0.0% | 0.00 | 1,374 |
| bog05 | 0.0% | 0.00 | 1,375 |
| bvb1916 | 0.0% | 0.00 | 128 |
| mao1916 | 0.0% | 0.00 | 164 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 1,275 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 1,605 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 157 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 4 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 237 | -- |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 114 / 2,587 = 4.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 4.4% of tests cross at least one IXP (114 / 2,587)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 47 |
| ams11 | 0.0% | 0.00 | 26 |
| ams54825 | 100.0% | 1.00 | 114 |
| bog02 | 0.0% | 0.00 | 1,008 |
| bog05 | 0.0% | 0.00 | 1,046 |
| bvb1916 | 0.0% | 0.00 | 183 |
| mao1916 | 0.0% | 0.00 | 163 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | **61.0%** | 187 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (61.0%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 869 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 1,335 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 193 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 114 | NL | ams54825 |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 766 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 766)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 314 |
| bog05 | 0.0% | 0.00 | 344 |
| bvb1916 | 0.0% | 0.00 | 65 |
| mao1916 | 0.0% | 0.00 | 43 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 337 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 367 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 62 | -- |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 40 / 726 = 5.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 5.5% of tests cross at least one IXP (40 / 726)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 7 |
| ams11 | 0.0% | 0.00 | 7 |
| ams54825 | 100.0% | 1.00 | 40 |
| bog02 | 0.0% | 0.00 | 256 |
| bog05 | 0.0% | 0.00 | 257 |
| bvb1916 | 0.0% | 0.00 | 21 |
| mao1916 | 0.0% | 0.00 | 20 |
| mia02 | 0.0% | 0.00 | 38 |
| mia04 | 0.0% | 0.00 | 48 |
| mia05 | 0.0% | 0.00 | 32 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | **74.1%** | 54 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (74.1%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 271 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 268 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 15 | -- |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 118 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 40 | NL | ams54825 |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 768 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 768)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 323 |
| bog05 | 0.0% | 0.00 | 331 |
| bvb1916 | 0.0% | 0.00 | 61 |
| mao1916 | 0.0% | 0.00 | 53 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 341 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 413 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 12 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 2 | -- |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 808 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 808)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 278 |
| bog05 | 0.0% | 0.00 | 309 |
| bvb1916 | 0.0% | 0.00 | 39 |
| mao1916 | 0.0% | 0.00 | 24 |
| mex01 | 0.0% | 0.00 | 81 |
| mex04 | 0.0% | 0.00 | 77 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 253 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 351 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 46 | -- |
| [AS396356](https://asrank.caida.org/asns/396356) | Datavox Inc. | 0.0% | 158 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 1 / 430 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (1 / 430)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 184 |
| bog05 | 0.0% | 0.00 | 208 |
| bvb1916 | 3.3% | 0.03 | 30 |
| mao1916 | 0.0% | 0.00 | 5 |
| mcp1916 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 1.5% | 66 | [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) (1.5%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 169 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 192 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) | 1 | BR | bvb1916 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 723 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 723)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 277 |
| bog05 | 0.0% | 0.00 | 308 |
| bvb1916 | 0.0% | 0.00 | 77 |
| mao1916 | 0.0% | 0.00 | 50 |
| mcp1916 | 0.0% | 0.00 | 10 |
| mia04 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 369 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 336 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 3 | -- |
| [AS29802](https://asrank.caida.org/asns/29802) | HIVELOCITY VENTURES CORP | 0.0% | 1 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 4 | -- |
| [AS266792](https://asrank.caida.org/asns/266792) | NOVO COMMUNICATIONS LIMITED | 0.0% | 10 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 35 / 1,030 = 3.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 3.4% of tests cross at least one IXP (35 / 1,030)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 29 |
| ams11 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 33 |
| ams396982 | 0.0% | 0.00 | 46 |
| bog02 | 0.0% | 0.00 | 448 |
| bog05 | 0.0% | 0.00 | 388 |
| bvb1916 | 4.5% | 0.05 | 44 |
| mao1916 | 0.0% | 0.00 | 41 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 30.3% | 109 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (30.3%) |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 18.2% | 11 | [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (18.2%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 501 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 345 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 52 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 12 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 33 | NL | ams15830 |
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 2 | US | bvb1916 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 342 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 342)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 159 |
| bog05 | 0.0% | 0.00 | 136 |
| bvb1916 | 0.0% | 0.00 | 15 |
| mao1916 | 0.0% | 0.00 | 17 |
| mia02 | 0.0% | 0.00 | 8 |
| mia04 | 0.0% | 0.00 | 4 |
| mia05 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 101 | -- |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 15 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 163 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 2 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 61 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 280 = 0.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.4% of tests cross at least one IXP (1 / 280)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 101 |
| bog05 | 0.0% | 0.00 | 130 |
| bvb1916 | 12.5% | 0.12 | 8 |
| mao1916 | 0.0% | 0.00 | 3 |
| mia02 | 0.0% | 0.00 | 12 |
| mia04 | 0.0% | 0.00 | 9 |
| mia05 | 0.0% | 0.00 | 17 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 5.0% | 20 | [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (5.0%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 156 | -- |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 38 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 64 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 1 | US | bvb1916 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 8 / 834 = 1.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.0% of tests cross at least one IXP (8 / 834)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 322 |
| bog05 | 0.0% | 0.00 | 308 |
| bvb1916 | 3.7% | 0.04 | 54 |
| mao1916 | 14.6% | 0.15 | 41 |
| mia02 | 0.0% | 0.00 | 38 |
| mia04 | 0.0% | 0.00 | 36 |
| mia05 | 0.0% | 0.00 | 35 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 11.6% | 69 | [FL-IX](https://www.peeringdb.com/search?q=FL-IX) (11.6%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 450 | -- |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 109 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 184 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 2 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 20 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [FL-IX](https://www.peeringdb.com/search?q=FL-IX) | 8 | US | bvb1916, mao1916 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 339 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 339)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 75 |
| bog05 | 0.0% | 0.00 | 239 |
| bvb1916 | 0.0% | 0.00 | 19 |
| mao1916 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 207 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 120 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 12 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 488 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 488)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 99 |
| bog05 | 0.0% | 0.00 | 332 |
| bvb1916 | 0.0% | 0.00 | 24 |
| mao1916 | 0.0% | 0.00 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 226 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 179 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 39 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 44 | -- |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 309 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 309)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 120 |
| bog05 | 0.0% | 0.00 | 135 |
| bvb1916 | 0.0% | 0.00 | 24 |
| mao1916 | 0.0% | 0.00 | 30 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 161 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 135 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 11 | -- |
| [AS263222](https://asrank.caida.org/asns/263222) | RVR INTERNATIONAL LIMITED | 0.0% | 2 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 693 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 693)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 315 |
| bog05 | 0.0% | 0.00 | 276 |
| bvb1916 | 0.0% | 0.00 | 46 |
| mao1916 | 0.0% | 0.00 | 54 |
| mcp1916 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 409 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 180 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 38 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 52 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 14 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 931 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 931)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 397 |
| bog05 | 0.0% | 0.00 | 414 |
| bvb1916 | 0.0% | 0.00 | 61 |
| mao1916 | 0.0% | 0.00 | 59 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 595 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 209 | -- |
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 0.0% | 12 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 77 | -- |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 0.0% | 38 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 7 / 628 = 1.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.1% of tests cross at least one IXP (7 / 628)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 249 |
| bog05 | 0.0% | 0.00 | 254 |
| bvb1916 | 5.1% | 0.05 | 59 |
| mao1916 | 6.1% | 0.06 | 66 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS27800](https://asrank.caida.org/asns/27800) | Digicel Trinidad and Tobago Ltd. | 25.0% | 8 | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) (25.0%) |
| [AS61478](https://asrank.caida.org/asns/61478) | AIR LINK COMMUNICATIONS | 10.0% | 50 | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) (6.0%), [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) (2.0%), [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) (2.0%) |
| [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of Trin. | 0.0% | 359 | -- |
| [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trinidad L. | 0.0% | 154 | -- |
| [AS27924](https://asrank.caida.org/asns/27924) | Massy Communications Ltd | 0.0% | 57 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 5 | BR | bvb1916, mao1916 |
| [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) | 1 | BR | bvb1916 |
| [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) | 1 | BR | bvb1916 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,071 |
| ES | 15.6% | 167 |
| PR | 14.9% | 160 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.5% **DOMINANT** | 1,066 |
| IT | 53.3% **DOMINANT** | 571 |
| ES | 46.7% | 500 |
| SE | 39.4% | 422 |
| NL | 4.2% | 45 |
| JM | 1.4% | 15 |

### February 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 3,104 |
| PR | 13.4% | 416 |
| ES | 5.1% | 158 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.7% **DOMINANT** | 3,003 |
| ES | 50.1% **DOMINANT** | 1,554 |
| IT | 49.9% | 1,550 |
| SE | 41.6% | 1,292 |
| NL | 3.3% | 103 |
| JM | 0.3% | 10 |

### March 2025

By IP geolocation, **US** is the dominant transit country, appearing in 99.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.4% **DOMINANT** | 4,511 |
| CW | 10.4% | 472 |
| ES | 7.8% | 352 |
| PR | 3.4% | 154 |
| CO | 0.8% | 36 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.6% **DOMINANT** | 4,112 |
| ES | 50.4% **DOMINANT** | 2,285 |
| IT | 47.3% | 2,145 |
| SE | 38.4% | 1,740 |
| JM | 1.3% | 59 |
| NL | 0.1% | 3 |

### April 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 2,402 |
| CL | 7.5% | 181 |
| ES | 6.5% | 157 |
| CO | 1.7% | 40 |
| CW | 1.0% | 23 |
| RU | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.1% **DOMINANT** | 2,308 |
| IT | 51.1% **DOMINANT** | 1,228 |
| ES | 42.8% | 1,028 |
| SE | 41.9% | 1,007 |
| JM | 0.4% | 10 |

### May 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 3,948 |
| CL | 15.1% | 596 |
| CW | 3.3% | 129 |
| IT | 2.7% | 107 |
| ES | 1.4% | 55 |
| CH | 1.1% | 42 |
| JM | 0.7% | 26 |
| CO | 0.5% | 18 |
| SG | 0.3% | 13 |
| CA | 0.1% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.3% **DOMINANT** | 3,802 |
| IT | 49.5% | 1,953 |
| ES | 47.4% | 1,873 |
| SE | 19.3% | 760 |
| JM | 1.4% | 54 |

### June 2025

By IP geolocation, **US** is the dominant transit country, appearing in 94.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.5% **DOMINANT** | 3,099 |
| ES | 12.1% | 395 |
| JM | 4.7% | 153 |
| CW | 4.3% | 142 |
| PR | 2.2% | 73 |
| JP | 2.0% | 64 |
| CO | 1.1% | 36 |
| GB | 0.9% | 31 |
| SE | 0.9% | 28 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 92.8% **DOMINANT** | 3,043 |
| IT | 41.9% | 1,375 |
| ES | 41.9% | 1,374 |
| SE | 20.3% | 667 |
| GB | 4.4% | 145 |
| EU | 4.1% | 133 |
| JM | 3.6% | 118 |

### July 2025

By IP geolocation, **US** is the dominant transit country, appearing in 95.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.6% **DOMINANT** | 2,474 |
| ES | 37.6% | 972 |
| PR | 10.5% | 272 |
| CW | 10.2% | 265 |
| GB | 2.7% | 70 |
| JM | 0.9% | 23 |
| CO | 0.6% | 15 |
| CZ | 0.5% | 12 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 89.3% **DOMINANT** | 2,311 |
| IT | 40.4% | 1,046 |
| ES | 39.0% | 1,008 |
| SE | 13.5% | 348 |
| JM | 4.8% | 124 |
| NL | 2.9% | 76 |
| EU | 1.8% | 47 |

### August 2025

By IP geolocation, **US** is the dominant transit country, appearing in 98.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.7% **DOMINANT** | 756 |
| ES | 36.3% | 278 |
| CW | 21.3% | 163 |
| PR | 14.0% | 107 |
| JM | 3.1% | 24 |
| CO | 2.0% | 15 |
| CA | 0.4% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 92.6% **DOMINANT** | 709 |
| IT | 46.2% | 354 |
| ES | 41.0% | 314 |
| NL | 11.2% | 86 |
| JM | 6.4% | 49 |
| SE | 0.3% | 2 |

### September 2025

By IP geolocation, **US** is the dominant transit country, appearing in 80.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 80.3% **DOMINANT** | 583 |
| ES | 18.2% | 132 |
| CW | 16.1% | 117 |
| CZ | 11.8% | 86 |
| GB | 3.3% | 24 |
| CO | 1.2% | 9 |
| JM | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 74.7% **DOMINANT** | 542 |
| IT | 35.4% | 257 |
| ES | 35.3% | 256 |
| GB | 16.3% | 118 |
| SE | 8.1% | 59 |
| JM | 1.8% | 13 |
| EU | 1.0% | 7 |
| NL | 0.3% | 2 |

### October 2025

By IP geolocation, **US** is the dominant transit country, appearing in 99.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.9% **DOMINANT** | 767 |
| CW | 31.1% | 239 |
| ES | 22.1% | 170 |
| JM | 1.4% | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.3% **DOMINANT** | 747 |
| IT | 43.1% | 331 |
| ES | 42.1% | 323 |
| SE | 11.3% | 87 |
| JM | 1.6% | 12 |

### November 2025

By IP geolocation, **US** is the dominant transit country, appearing in 79.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 79.6% **DOMINANT** | 643 |
| ES | 18.3% | 148 |
| CW | 13.6% | 110 |
| PR | 9.2% | 74 |
| MX | 4.0% | 32 |
| DE | 2.5% | 20 |
| JM | 0.7% | 6 |
| CO | 0.5% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.6% **DOMINANT** | 764 |
| IT | 38.4% | 310 |
| ES | 34.4% | 278 |
| SE | 13.9% | 112 |
| JM | 2.5% | 20 |
| NL | 0.2% | 2 |

### December 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 430 |
| ES | 33.3% | 143 |
| CW | 20.5% | 88 |
| PR | 6.5% | 28 |
| MX | 4.4% | 19 |
| DE | 2.3% | 10 |
| KN | 0.9% | 4 |
| JM | 0.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.0% **DOMINANT** | 417 |
| IT | 48.4% | 208 |
| ES | 42.8% | 184 |
| SE | 22.8% | 98 |
| JM | 11.2% | 48 |

### January 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.0% **DOMINANT** | 716 |
| CW | 26.1% | 189 |
| ES | 11.6% | 84 |
| KN | 1.7% | 12 |
| DO | 1.2% | 9 |
| CO | 1.0% | 7 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 92.1% **DOMINANT** | 666 |
| IT | 43.2% | 312 |
| ES | 38.3% | 277 |
| SE | 21.7% | 157 |
| JM | 0.4% | 3 |

### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 89.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 89.5% **DOMINANT** | 922 |
| CW | 20.0% | 206 |
| GB | 3.2% | 33 |
| CZ | 2.9% | 30 |
| KN | 0.4% | 4 |
| CO | 0.2% | 2 |
| ES | 0.1% | 1 |
| JM | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 86.5% **DOMINANT** | 891 |
| ES | 43.5% | 448 |
| IT | 37.7% | 388 |
| SE | 8.3% | 86 |
| JM | 4.2% | 43 |
| GB | 2.9% | 30 |
| EU | 2.8% | 29 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 95.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.3% **DOMINANT** | 326 |
| CW | 19.9% | 68 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 75.1% **DOMINANT** | 257 |
| ES | 46.5% | 159 |
| IT | 39.8% | 136 |
| SE | 2.6% | 9 |
| JM | 0.6% | 2 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 86.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 86.1% **DOMINANT** | 241 |
| CW | 11.4% | 32 |
| PR | 1.1% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 76.8% **DOMINANT** | 215 |
| IT | 49.3% | 138 |
| ES | 36.1% | 101 |
| SE | 7.9% | 22 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 83.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 83.1% **DOMINANT** | 693 |
| CW | 11.9% | 99 |
| PR | 2.4% | 20 |
| CO | 0.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.9% **DOMINANT** | 608 |
| ES | 39.1% | 326 |
| IT | 37.3% | 311 |
| NL | 10.1% | 84 |
| SE | 2.5% | 21 |
| JM | 0.1% | 1 |

### June 2026

By IP geolocation, **US** is the dominant transit country, appearing in 98.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.8% **DOMINANT** | 335 |
| CW | 10.6% | 36 |
| CO | 1.2% | 4 |
| PR | 1.2% | 4 |
| VE | 0.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.6% **DOMINANT** | 307 |
| IT | 74.0% **DOMINANT** | 251 |
| ES | 25.1% | 85 |
| NL | 9.4% | 32 |
| SE | 5.0% | 17 |

### July 2026

By IP geolocation, **US** is the dominant transit country, appearing in 98.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.6% **DOMINANT** | 481 |
| CW | 8.8% | 43 |
| PR | 2.9% | 14 |
| ES | 2.9% | 14 |
| CO | 0.8% | 4 |
| VE | 0.8% | 4 |
| BB | 0.4% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 85.5% **DOMINANT** | 417 |
| IT | 68.0% **DOMINANT** | 332 |
| ES | 20.9% | 102 |
| JM | 6.4% | 31 |
| SE | 1.8% | 9 |

### August 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.4% **DOMINANT** | 307 |
| PR | 6.1% | 19 |
| CW | 4.2% | 13 |
| VE | 1.0% | 3 |
| KN | 1.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 91.6% **DOMINANT** | 283 |
| IT | 43.7% | 135 |
| ES | 38.8% | 120 |
| SE | 0.3% | 1 |

### September 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.4% **DOMINANT** | 689 |
| CW | 6.3% | 44 |
| VI | 2.6% | 18 |
| KN | 2.6% | 18 |
| JM | 0.4% | 3 |
| PA | 0.3% | 2 |
| CO | 0.3% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.2% **DOMINANT** | 625 |
| ES | 46.0% | 319 |
| IT | 39.8% | 276 |
| JM | 4.6% | 32 |

### October 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.9% **DOMINANT** | 930 |
| VE | 4.1% | 38 |
| AG | 1.7% | 16 |
| ES | 1.7% | 16 |
| KN | 1.4% | 13 |
| CW | 0.4% | 4 |
| VI | 0.3% | 3 |
| CO | 0.2% | 2 |
| PA | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 88.3% **DOMINANT** | 822 |
| IT | 44.5% | 414 |
| ES | 42.7% | 398 |
| JM | 0.2% | 2 |

### November 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.2% **DOMINANT** | 623 |
| PA | 21.2% | 133 |
| VE | 8.8% | 55 |
| CW | 4.8% | 30 |
| JM | 2.5% | 16 |
| VI | 1.8% | 11 |
| AG | 0.8% | 5 |
| BS | 0.6% | 4 |
| KN | 0.3% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 89.2% **DOMINANT** | 560 |
| IT | 40.4% | 254 |
| ES | 39.6% | 249 |
| JM | 1.3% | 8 |
| NL | 0.5% | 3 |
| SE | 0.3% | 2 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from TT is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

1,071 of 1,071 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 72.1% | 772 |
| `TT -> US -> ES -> CO` | 13.0% | 139 |
| `TT -> PR -> US -> CO` | 12.3% | 132 |
| `TT -> PR -> US -> ES -> CO` | 2.6% | 28 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 85.1% | 911 |
| US → CO | 84.4% | 904 |
| US → ES | 15.6% | 167 |
| ES → CO | 15.6% | 167 |
| TT → PR | 14.9% | 160 |
| PR → US | 14.9% | 160 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,071 | 2 | TT (85%) *(first hop)* | -- |
| CO | 1,071 | 2 | US (84%) **gated** | US |
| ES | 167 | 1 | US (100%) **gated** | US |
| PR | 160 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (84%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

3,104 of 3,104 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 81.7% | 2,537 |
| `TT -> PR -> US -> CO` | 13.2% | 409 |
| `TT -> US -> ES -> CO` | 4.9% | 151 |
| `TT -> PR -> US -> ES -> CO` | 0.2% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 94.9% | 2,946 |
| TT → US | 86.6% | 2,688 |
| TT → PR | 13.4% | 416 |
| PR → US | 13.4% | 416 |
| US → ES | 5.1% | 158 |
| ES → CO | 5.1% | 158 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 3,104 | 2 | TT (87%) *(first hop)* | -- |
| CO | 3,104 | 2 | US (95%) **gated** | US |
| PR | 416 | 1 | TT (100%) *(first hop)* | -- |
| ES | 158 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (95%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

4,537 of 4,537 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 75.8% | 3,437 |
| `TT -> CW -> US -> CO` | 10.1% | 457 |
| `TT -> US -> ES -> CO` | 7.7% | 348 |
| `TT -> PR -> US -> CO` | 3.4% | 154 |
| `TT -> US -> BR` | 1.4% | 64 |
| `TT -> CO -> US -> BR` | 0.8% | 36 |
| `TT -> CO` | 0.6% | 26 |
| `TT -> CW -> US -> BR` | 0.2% | 11 |
| `TT -> CW -> US -> ES -> CO` | 0.1% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 89.2% | 4,048 |
| TT → US | 84.8% | 3,849 |
| TT → CW | 10.4% | 472 |
| CW → US | 10.4% | 472 |
| US → ES | 7.8% | 352 |
| ES → CO | 7.8% | 352 |
| TT → PR | 3.4% | 154 |
| PR → US | 3.4% | 154 |
| US → BR | 2.4% | 111 |
| TT → CO | 1.4% | 62 |
| CO → US | 0.8% | 36 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 4,511 | 4 | TT (85%) *(first hop)* | -- |
| CO | 4,462 | 3 | US (91%) **gated** | -- |
| CW | 472 | 1 | TT (100%) *(first hop)* | -- |
| ES | 352 | 1 | US (100%) **gated** | US |
| PR | 154 | 1 | TT (100%) *(first hop)* | -- |
| BR | 111 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (91%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

2,402 of 2,402 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 80.0% | 1,921 |
| `TT -> US -> BR` | 5.4% | 130 |
| `TT -> US -> CL -> CO` | 5.4% | 129 |
| `TT -> US -> ES -> CO` | 4.6% | 110 |
| `TT -> US -> CL -> ES -> CO` | 2.0% | 47 |
| `TT -> CO -> US -> BR` | 1.7% | 40 |
| `TT -> CW -> US -> CO` | 0.8% | 20 |
| `TT -> CW -> US -> CL -> CO` | 0.1% | 3 |
| `TT -> US -> RU -> CL -> CO` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 97.4% | 2,339 |
| US → CO | 80.8% | 1,941 |
| US → CL | 7.5% | 179 |
| US → BR | 7.1% | 170 |
| ES → CO | 6.5% | 157 |
| CL → CO | 5.6% | 134 |
| US → ES | 4.6% | 110 |
| CL → ES | 2.0% | 47 |
| TT → CO | 1.7% | 40 |
| CO → US | 1.7% | 40 |
| TT → CW | 1.0% | 23 |
| CW → US | 1.0% | 23 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,402 | 3 | TT (97%) *(first hop)* | -- |
| CO | 2,272 | 4 | US (85%) **gated** | -- |
| CL | 181 | 2 | US (99%) **gated** | US |
| BR | 170 | 1 | US (100%) **gated** | US |
| ES | 157 | 2 | US (70%) | US |
| CW | 23 | 1 | TT (100%) *(first hop)* | -- |
| RU | 2 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (85%), **CL** behind **US** (99%), **BR** behind **US** (100%), **RU** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

3,948 of 3,948 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 76.5% | 3,020 |
| `TT -> US -> CL -> CO` | 12.7% | 502 |
| `TT -> US -> BR` | 2.6% | 103 |
| `TT -> CW -> US -> CO` | 1.7% | 66 |
| `TT -> US -> IT -> CO` | 1.4% | 57 |
| `TT -> JM -> US -> CO` | 0.7% | 26 |
| `TT -> US -> ES -> CO` | 0.6% | 24 |
| `TT -> CW -> US -> CL -> CO` | 0.5% | 21 |
| `TT -> US -> IT -> CL -> CO` | 0.5% | 20 |
| `TT -> CO -> US -> BR` | 0.5% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 95.6% | 3,775 |
| US → CO | 79.1% | 3,122 |
| CL → CO | 14.4% | 567 |
| US → CL | 14.0% | 552 |
| TT → CW | 3.3% | 129 |
| US → BR | 3.1% | 121 |
| US → IT | 2.7% | 107 |
| CW → US | 2.2% | 87 |
| IT → CO | 1.7% | 69 |
| ES → CO | 1.4% | 55 |
| CW → CH | 1.1% | 42 |
| CH → US | 1.1% | 42 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 3,948 | 5 | TT (96%) *(first hop)* | -- |
| CO | 3,844 | 7 | US (81%) **gated** | -- |
| CL | 596 | 5 | US (93%) **gated** | US |
| CW | 129 | 1 | TT (100%) *(first hop)* | -- |
| BR | 122 | 2 | US (99%) **gated** | US |
| IT | 107 | 1 | US (100%) **gated** | US |
| ES | 55 | 2 | CL (53%) | US |
| CH | 42 | 1 | CW (100%) **gated** | CW |
| JM | 26 | 1 | TT (100%) *(first hop)* | -- |
| SG | 13 | 1 | US (100%) **gated** | US |
| CA | 4 | 1 | US (100%) **gated** | US |
| RU | 3 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (81%), **CL** behind **US** (93%), **BR** behind **US** (99%), **IT** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

3,278 of 3,278 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 64.5% | 2,113 |
| `TT -> US -> ES -> CO` | 8.9% | 293 |
| `TT -> US -> BR` | 7.0% | 228 |
| `TT -> JM -> US -> CO` | 4.6% | 151 |
| `TT -> NL` | 4.4% | 145 |
| `TT -> CW -> US -> ES -> CO` | 2.0% | 66 |
| `TT -> CW -> US -> CO` | 1.8% | 60 |
| `TT -> JP -> US -> NL` | 1.1% | 37 |
| `TT -> CO -> US -> BR` | 1.1% | 36 |
| `TT -> PR -> US -> ES -> CO` | 1.1% | 36 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 80.4% | 2,634 |
| US → CO | 71.7% | 2,351 |
| US → ES | 12.1% | 395 |
| ES → CO | 12.1% | 395 |
| US → BR | 8.9% | 292 |
| TT → JM | 4.7% | 153 |
| JM → US | 4.7% | 153 |
| TT → NL | 4.4% | 145 |
| TT → CW | 4.3% | 142 |
| CW → US | 4.3% | 142 |
| TT → PR | 2.2% | 73 |
| PR → US | 2.2% | 73 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 3,099 | 7 | TT (85%) *(first hop)* | -- |
| CO | 2,785 | 3 | US (84%) **gated** | -- |
| ES | 395 | 1 | US (100%) **gated** | US |
| BR | 292 | 1 | US (100%) **gated** | US |
| NL | 237 | 3 | TT (61%) *(first hop)* | -- |
| JM | 153 | 1 | TT (100%) *(first hop)* | -- |
| CW | 142 | 1 | TT (100%) *(first hop)* | -- |
| PR | 73 | 1 | TT (100%) *(first hop)* | -- |
| JP | 64 | 1 | TT (100%) *(first hop)* | -- |
| GB | 31 | 2 | JP (87%) **gated** | -- |
| SE | 28 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (84%), **ES** behind **US** (100%), **BR** behind **US** (100%), **GB** behind **JP** (87%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

2,587 of 2,587 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 31.5% | 816 |
| `TT -> US -> ES -> CO` | 28.8% | 746 |
| `TT -> US -> BR` | 9.9% | 257 |
| `TT -> PR -> US -> CO` | 5.3% | 138 |
| `TT -> CW -> US -> CO` | 4.7% | 121 |
| `TT -> CW -> US -> ES -> CO` | 4.4% | 114 |
| `TT -> PR -> US -> ES -> CO` | 3.7% | 95 |
| `TT -> NL` | 2.4% | 61 |
| `TT -> US -> NL` | 1.7% | 44 |
| `TT -> US -> GB -> NL` | 1.5% | 39 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 73.8% | 1,909 |
| US → CO | 41.6% | 1,075 |
| ES → CO | 37.6% | 972 |
| US → ES | 37.2% | 963 |
| US → BR | 13.4% | 346 |
| TT → PR | 10.5% | 272 |
| PR → US | 10.4% | 270 |
| TT → CW | 10.2% | 265 |
| CW → US | 10.2% | 265 |
| GB → NL | 2.7% | 70 |
| TT → NL | 2.4% | 61 |
| US → NL | 1.7% | 44 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,474 | 5 | TT (77%) *(first hop)* | -- |
| CO | 2,069 | 4 | US (52%) | -- |
| ES | 972 | 3 | US (99%) **gated** | -- |
| BR | 346 | 1 | US (100%) **gated** | US |
| PR | 272 | 1 | TT (100%) *(first hop)* | -- |
| CW | 265 | 1 | TT (100%) *(first hop)* | -- |
| NL | 187 | 4 | GB (37%) | -- |
| GB | 70 | 2 | US (56%) | -- |
| JM | 23 | 4 | TT (57%) *(first hop)* | -- |
| CZ | 12 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (99%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

766 of 766 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 34.7% | 266 |
| `TT -> US -> ES -> CO` | 18.0% | 138 |
| `TT -> CW -> US -> ES -> CO` | 11.7% | 90 |
| `TT -> CW -> US -> CO` | 8.1% | 62 |
| `TT -> US -> BR` | 7.8% | 60 |
| `TT -> PR -> US -> CO` | 5.2% | 40 |
| `TT -> PR -> US -> ES -> CO` | 3.9% | 30 |
| `TT -> PR -> US -> BR` | 2.5% | 19 |
| `TT -> PR -> JM -> US -> ES -> CO` | 1.8% | 14 |
| `TT -> CO -> US -> BR` | 1.7% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 61.5% | 471 |
| US → CO | 48.2% | 369 |
| ES → CO | 36.3% | 278 |
| US → ES | 35.5% | 272 |
| TT → CW | 21.3% | 163 |
| CW → US | 21.3% | 163 |
| US → BR | 14.1% | 108 |
| TT → PR | 14.0% | 107 |
| PR → US | 11.6% | 89 |
| TT → CO | 3.3% | 25 |
| JM → US | 2.6% | 20 |
| PR → JM | 2.3% | 18 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 756 | 5 | TT (62%) *(first hop)* | -- |
| CO | 673 | 4 | US (55%) | -- |
| ES | 278 | 3 | US (98%) **gated** | US |
| CW | 163 | 1 | TT (100%) *(first hop)* | -- |
| BR | 108 | 1 | US (100%) **gated** | US |
| PR | 107 | 1 | TT (100%) *(first hop)* | -- |
| JM | 24 | 3 | PR (75%) | -- |
| CA | 3 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (98%), **BR** behind **US** (100%), **CA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

726 of 726 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 42.0% | 305 |
| `TT -> US -> ES -> CO` | 13.1% | 95 |
| `TT -> CZ -> US` | 11.8% | 86 |
| `TT -> CW -> US -> CO` | 10.3% | 75 |
| `TT -> CW -> US -> ES -> CO` | 5.1% | 37 |
| `TT -> US` | 4.4% | 32 |
| `TT -> US -> BR` | 3.7% | 27 |
| `TT -> US -> NL` | 2.2% | 16 |
| `TT -> NL` | 1.9% | 14 |
| `TT -> US -> GB -> NL` | 1.9% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 67.4% | 489 |
| US → CO | 52.3% | 380 |
| US → ES | 18.2% | 132 |
| ES → CO | 18.2% | 132 |
| TT → CW | 16.1% | 117 |
| CW → US | 16.1% | 117 |
| TT → CZ | 11.8% | 86 |
| CZ → US | 11.8% | 86 |
| US → BR | 5.6% | 41 |
| GB → NL | 3.3% | 24 |
| US → NL | 2.2% | 16 |
| TT → NL | 1.9% | 14 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 701 | 5 | TT (70%) *(first hop)* | -- |
| CO | 522 | 3 | US (73%) | -- |
| ES | 132 | 1 | US (100%) **gated** | US |
| CW | 117 | 1 | TT (100%) *(first hop)* | -- |
| CZ | 86 | 1 | TT (100%) *(first hop)* | -- |
| NL | 54 | 3 | GB (44%) | -- |
| BR | 41 | 1 | US (100%) **gated** | US |
| GB | 24 | 2 | US (58%) | -- |
| JM | 1 | 1 | CO (100%) **gated** | CO |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%), **JM** behind **CO** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

768 of 768 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 46.0% | 353 |
| `TT -> CW -> US -> CO` | 15.9% | 122 |
| `TT -> US -> ES -> CO` | 11.7% | 90 |
| `TT -> CW -> US -> ES -> CO` | 10.2% | 78 |
| `TT -> US -> BR` | 9.6% | 74 |
| `TT -> CW -> US -> BR` | 5.1% | 39 |
| `TT -> US -> JM -> CO` | 1.0% | 8 |
| `TT -> US -> JM -> ES -> CO` | 0.3% | 2 |
| `TT -> CO` | 0.1% | 1 |
| `TT -> US -> JM -> BR` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 68.8% | 528 |
| US → CO | 61.8% | 475 |
| TT → CW | 31.1% | 239 |
| CW → US | 31.1% | 239 |
| ES → CO | 22.1% | 170 |
| US → ES | 21.9% | 168 |
| US → BR | 14.7% | 113 |
| US → JM | 1.4% | 11 |
| JM → CO | 1.0% | 8 |
| JM → ES | 0.3% | 2 |
| TT → CO | 0.1% | 1 |
| JM → BR | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 767 | 2 | TT (69%) *(first hop)* | -- |
| CO | 654 | 4 | US (73%) | -- |
| CW | 239 | 1 | TT (100%) *(first hop)* | -- |
| ES | 170 | 2 | US (99%) **gated** | US |
| BR | 114 | 2 | US (99%) **gated** | US |
| JM | 11 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (99%), **BR** behind **US** (99%), **JM** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

808 of 808 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 37.6% | 304 |
| `TT -> MX` | 19.6% | 158 |
| `TT -> US -> ES -> CO` | 11.4% | 92 |
| `TT -> CW -> US -> CO` | 7.2% | 58 |
| `TT -> PR -> US -> CO` | 4.6% | 37 |
| `TT -> US -> BR` | 4.2% | 34 |
| `TT -> CW -> US -> ES -> CO` | 3.3% | 27 |
| `TT -> PR -> MX -> US -> CO` | 1.6% | 13 |
| `TT -> CW -> US -> BR` | 1.6% | 13 |
| `TT -> DE -> US -> CO` | 1.5% | 12 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 55.2% | 446 |
| US → CO | 52.5% | 424 |
| TT → MX | 19.6% | 158 |
| ES → CO | 18.3% | 148 |
| US → ES | 17.5% | 141 |
| TT → CW | 12.1% | 98 |
| CW → US | 12.1% | 98 |
| TT → PR | 9.2% | 74 |
| US → BR | 7.7% | 62 |
| PR → US | 5.2% | 42 |
| PR → MX | 4.0% | 32 |
| MX → US | 4.0% | 32 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 643 | 7 | TT (69%) *(first hop)* | -- |
| CO | 591 | 6 | US (72%) | -- |
| MX | 190 | 2 | TT (83%) *(first hop)* | -- |
| ES | 148 | 4 | US (95%) **gated** | -- |
| CW | 110 | 2 | TT (89%) *(first hop)* | -- |
| PR | 74 | 1 | TT (100%) *(first hop)* | -- |
| BR | 63 | 2 | US (98%) **gated** | US |
| DE | 20 | 1 | TT (100%) *(first hop)* | -- |
| JM | 6 | 2 | US (67%) | -- |

Gated relationships found: **ES** behind **US** (95%), **BR** behind **US** (98%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

430 of 430 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 39.5% | 170 |
| `TT -> US -> ES -> CO` | 22.6% | 97 |
| `TT -> CW -> US -> CO` | 12.3% | 53 |
| `TT -> US -> BR` | 7.4% | 32 |
| `TT -> CW -> US -> ES -> CO` | 6.7% | 29 |
| `TT -> PR -> MX -> US -> CO` | 2.6% | 11 |
| `TT -> PR -> US -> CO` | 2.1% | 9 |
| `TT -> PR -> MX -> US -> ES -> CO` | 1.9% | 8 |
| `TT -> CW -> US -> BR` | 1.4% | 6 |
| `TT -> DE -> US -> CO` | 1.2% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 70.7% | 304 |
| US → CO | 57.9% | 249 |
| ES → CO | 33.3% | 143 |
| US → ES | 32.1% | 138 |
| TT → CW | 20.5% | 88 |
| CW → US | 20.5% | 88 |
| US → BR | 8.8% | 38 |
| TT → PR | 6.5% | 28 |
| PR → MX | 4.4% | 19 |
| MX → US | 4.4% | 19 |
| PR → US | 2.1% | 9 |
| TT → DE | 2.1% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 430 | 6 | TT (71%) *(first hop)* | -- |
| CO | 392 | 2 | US (64%) | US |
| ES | 143 | 3 | US (97%) **gated** | US |
| CW | 88 | 1 | TT (100%) *(first hop)* | -- |
| BR | 38 | 1 | US (100%) **gated** | US |
| PR | 28 | 1 | TT (100%) *(first hop)* | -- |
| MX | 19 | 1 | PR (100%) **gated** | PR |
| DE | 10 | 2 | TT (90%) *(first hop)* | -- |
| KN | 4 | 1 | US (100%) **gated** | US |
| JM | 1 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (97%), **BR** behind **US** (100%), **MX** behind **PR** (100%), **KN** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

723 of 723 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 47.4% | 343 |
| `TT -> CW -> US -> CO` | 18.4% | 133 |
| `TT -> US -> BR` | 13.7% | 99 |
| `TT -> US -> ES -> CO` | 7.9% | 57 |
| `TT -> CW -> US -> BR` | 4.3% | 31 |
| `TT -> CW -> US -> ES -> CO` | 2.1% | 15 |
| `TT -> US -> KN -> ES -> CO` | 1.7% | 12 |
| `TT -> US -> CW -> CO` | 1.4% | 10 |
| `TT -> DO -> US -> CO` | 1.2% | 9 |
| `TT -> CO -> US -> BR` | 1.0% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 72.2% | 522 |
| US → CO | 67.1% | 485 |
| TT → CW | 24.8% | 179 |
| CW → US | 24.8% | 179 |
| US → BR | 18.9% | 137 |
| ES → CO | 11.6% | 84 |
| US → ES | 10.0% | 72 |
| TT → CO | 1.8% | 13 |
| US → KN | 1.7% | 12 |
| KN → ES | 1.7% | 12 |
| US → CW | 1.4% | 10 |
| CW → CO | 1.4% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 717 | 4 | TT (73%) *(first hop)* | -- |
| CO | 592 | 4 | US (82%) **gated** | -- |
| CW | 189 | 2 | TT (95%) *(first hop)* | -- |
| BR | 137 | 1 | US (100%) **gated** | US |
| ES | 84 | 2 | US (86%) **gated** | US |
| KN | 12 | 1 | US (100%) **gated** | US |
| DO | 9 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (82%), **BR** behind **US** (100%), **ES** behind **US** (86%), **KN** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

1,030 of 1,030 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 59.8% | 616 |
| `TT -> CW -> US -> CO` | 16.9% | 174 |
| `TT -> US -> BR` | 5.7% | 59 |
| `TT -> NL` | 4.5% | 46 |
| `TT -> GB -> US -> NL` | 3.2% | 33 |
| `TT -> CO` | 3.0% | 31 |
| `TT -> CZ -> NL` | 2.9% | 30 |
| `TT -> CW -> US -> BR` | 2.1% | 22 |
| `TT -> US -> CW -> CO` | 1.0% | 10 |
| `TT -> KN -> US -> CO` | 0.4% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 77.1% | 794 |
| TT → US | 66.6% | 686 |
| TT → CW | 19.0% | 196 |
| CW → US | 19.0% | 196 |
| US → BR | 8.2% | 84 |
| TT → NL | 4.5% | 46 |
| TT → CO | 3.2% | 33 |
| TT → GB | 3.2% | 33 |
| GB → US | 3.2% | 33 |
| US → NL | 3.2% | 33 |
| TT → CZ | 2.9% | 30 |
| CZ → NL | 2.9% | 30 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 922 | 6 | TT (74%) *(first hop)* | -- |
| CO | 838 | 4 | US (95%) **gated** | -- |
| CW | 206 | 2 | TT (95%) *(first hop)* | -- |
| NL | 109 | 3 | TT (42%) *(first hop)* | -- |
| BR | 85 | 2 | US (99%) **gated** | -- |
| GB | 33 | 1 | TT (100%) *(first hop)* | -- |
| CZ | 30 | 1 | TT (100%) *(first hop)* | -- |
| KN | 4 | 1 | TT (100%) *(first hop)* | -- |
| ES | 1 | 1 | US (100%) **gated** | US |
| JM | 1 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (95%), **BR** behind **US** (99%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

342 of 342 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 69.0% | 236 |
| `TT -> CW -> US -> CO` | 17.0% | 58 |
| `TT -> US -> BR` | 6.4% | 22 |
| `TT -> US` | 4.4% | 15 |
| `TT -> CW -> US -> BR` | 2.9% | 10 |
| `TT -> CO` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 86.0% | 294 |
| TT → US | 79.8% | 273 |
| TT → CW | 19.9% | 68 |
| CW → US | 19.9% | 68 |
| US → BR | 9.4% | 32 |
| TT → CO | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 341 | 2 | TT (80%) *(first hop)* | -- |
| CO | 295 | 2 | US (100%) **gated** | -- |
| CW | 68 | 1 | TT (100%) *(first hop)* | -- |
| BR | 32 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

280 of 280 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 70.0% | 196 |
| `TT -> US` | 13.6% | 38 |
| `TT -> CW -> US -> CO` | 11.1% | 31 |
| `TT -> US -> BR` | 3.6% | 10 |
| `TT -> US -> PR -> CO` | 1.1% | 3 |
| `TT -> CO` | 0.4% | 1 |
| `TT -> CW -> US -> BR` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 88.2% | 247 |
| US → CO | 81.1% | 227 |
| TT → CW | 11.4% | 32 |
| CW → US | 11.4% | 32 |
| US → BR | 3.9% | 11 |
| US → PR | 1.1% | 3 |
| PR → CO | 1.1% | 3 |
| TT → CO | 0.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 279 | 2 | TT (89%) *(first hop)* | -- |
| CO | 231 | 3 | US (98%) **gated** | -- |
| CW | 32 | 1 | TT (100%) *(first hop)* | -- |
| BR | 11 | 1 | US (100%) **gated** | US |
| PR | 3 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (100%), **PR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

834 of 834 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 58.9% | 491 |
| `TT -> US` | 13.1% | 109 |
| `TT -> CW -> US -> CO` | 10.7% | 89 |
| `TT -> US -> BR` | 9.8% | 82 |
| `TT -> CO` | 3.8% | 32 |
| `TT -> US -> PR -> CO` | 2.2% | 18 |
| `TT -> CW -> US -> BR` | 1.2% | 10 |
| `TT -> CO -> US -> BR` | 0.1% | 1 |
| `TT -> US -> PR -> BR` | 0.1% | 1 |
| `TT -> CO -> PR -> US -> BR` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 84.1% | 701 |
| US → CO | 69.5% | 580 |
| TT → CW | 11.9% | 99 |
| CW → US | 11.9% | 99 |
| US → BR | 11.3% | 94 |
| TT → CO | 4.1% | 34 |
| US → PR | 2.3% | 19 |
| PR → CO | 2.2% | 18 |
| CO → US | 0.1% | 1 |
| PR → BR | 0.1% | 1 |
| CO → PR | 0.1% | 1 |
| PR → US | 0.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 802 | 4 | TT (87%) *(first hop)* | -- |
| CO | 632 | 3 | US (92%) **gated** | -- |
| CW | 99 | 1 | TT (100%) *(first hop)* | -- |
| BR | 95 | 2 | US (99%) **gated** | US |
| PR | 20 | 2 | US (95%) **gated** | -- |

Gated relationships found: **CO** behind **US** (92%), **BR** behind **US** (99%), **PR** behind **US** (95%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

339 of 339 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 80.5% | 273 |
| `TT -> CW -> US -> CO` | 9.7% | 33 |
| `TT -> US -> BR` | 5.0% | 17 |
| `TT -> CO -> US -> BR` | 1.2% | 4 |
| `TT -> CO` | 1.2% | 4 |
| `TT -> PR -> US -> CO` | 1.2% | 4 |
| `TT -> CW -> US -> BR` | 0.9% | 3 |
| `TT -> VE -> US -> BR` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 91.4% | 310 |
| TT → US | 85.5% | 290 |
| TT → CW | 10.6% | 36 |
| CW → US | 10.6% | 36 |
| US → BR | 7.4% | 25 |
| TT → CO | 2.4% | 8 |
| CO → US | 1.2% | 4 |
| TT → PR | 1.2% | 4 |
| PR → US | 1.2% | 4 |
| TT → VE | 0.3% | 1 |
| VE → US | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 335 | 5 | TT (87%) *(first hop)* | -- |
| CO | 318 | 2 | US (97%) **gated** | -- |
| CW | 36 | 1 | TT (100%) *(first hop)* | -- |
| BR | 25 | 1 | US (100%) **gated** | US |
| PR | 4 | 1 | TT (100%) *(first hop)* | -- |
| VE | 1 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (97%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

488 of 488 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 73.6% | 359 |
| `TT -> US -> BR` | 8.8% | 43 |
| `TT -> CW -> US -> CO` | 7.4% | 36 |
| `TT -> PR -> US -> CO` | 2.7% | 13 |
| `TT -> US -> ES -> CO` | 2.7% | 13 |
| `TT -> CW -> US -> BR` | 1.4% | 7 |
| `TT -> VE -> US -> CO` | 0.8% | 4 |
| `TT -> CO -> US -> BR` | 0.6% | 3 |
| `TT -> BR` | 0.6% | 3 |
| `TT -> CO` | 0.6% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 85.0% | 415 |
| US → CO | 84.8% | 414 |
| US → BR | 11.1% | 54 |
| TT → CW | 8.8% | 43 |
| CW → US | 8.8% | 43 |
| PR → US | 2.9% | 14 |
| ES → CO | 2.9% | 14 |
| TT → PR | 2.7% | 13 |
| US → ES | 2.7% | 13 |
| TT → CO | 1.4% | 7 |
| TT → VE | 0.8% | 4 |
| VE → US | 0.8% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 481 | 6 | TT (86%) *(first hop)* | -- |
| CO | 435 | 3 | US (95%) **gated** | -- |
| BR | 57 | 2 | US (95%) **gated** | -- |
| CW | 43 | 1 | TT (100%) *(first hop)* | -- |
| PR | 14 | 2 | TT (93%) *(first hop)* | -- |
| ES | 14 | 2 | US (93%) **gated** | -- |
| VE | 4 | 1 | TT (100%) *(first hop)* | -- |
| BB | 2 | 1 | TT (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (95%), **BR** behind **US** (95%), **ES** behind **US** (93%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

309 of 309 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 73.8% | 228 |
| `TT -> US -> BR` | 13.3% | 41 |
| `TT -> PR -> US -> CO` | 3.9% | 12 |
| `TT -> CW -> US -> CO` | 3.9% | 12 |
| `TT -> PR -> US -> BR` | 2.3% | 7 |
| `TT -> VE -> US -> BR` | 1.0% | 3 |
| `TT -> US -> KN -> CO` | 1.0% | 3 |
| `TT -> BR` | 0.6% | 2 |
| `TT -> CW -> US -> BR` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 88.0% | 272 |
| US → CO | 81.6% | 252 |
| US → BR | 16.8% | 52 |
| TT → PR | 6.1% | 19 |
| PR → US | 6.1% | 19 |
| TT → CW | 4.2% | 13 |
| CW → US | 4.2% | 13 |
| TT → VE | 1.0% | 3 |
| VE → US | 1.0% | 3 |
| US → KN | 1.0% | 3 |
| KN → CO | 1.0% | 3 |
| TT → BR | 0.6% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 307 | 4 | TT (89%) *(first hop)* | -- |
| CO | 255 | 2 | US (99%) **gated** | US |
| BR | 54 | 2 | US (96%) **gated** | -- |
| PR | 19 | 1 | TT (100%) *(first hop)* | -- |
| CW | 13 | 1 | TT (100%) *(first hop)* | -- |
| VE | 3 | 1 | TT (100%) *(first hop)* | -- |
| KN | 3 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (96%), **KN** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

693 of 693 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 76.6% | 531 |
| `TT -> US -> BR` | 12.4% | 86 |
| `TT -> CW -> US -> CO` | 5.3% | 37 |
| `TT -> VI -> KN -> US -> CO` | 1.3% | 9 |
| `TT -> CW -> US -> BR` | 1.0% | 7 |
| `TT -> US -> VI -> KN -> CO` | 0.9% | 6 |
| `TT -> BR` | 0.6% | 4 |
| `TT -> US -> VI -> BR` | 0.4% | 3 |
| `TT -> JM -> US -> CO` | 0.4% | 3 |
| `TT -> US -> KN -> CO` | 0.4% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 91.1% | 631 |
| US → CO | 83.7% | 580 |
| US → BR | 13.7% | 95 |
| TT → CW | 6.3% | 44 |
| CW → US | 6.3% | 44 |
| VI → KN | 2.2% | 15 |
| TT → VI | 1.3% | 9 |
| KN → US | 1.3% | 9 |
| US → VI | 1.3% | 9 |
| KN → CO | 1.3% | 9 |
| TT → BR | 0.6% | 4 |
| VI → BR | 0.4% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 689 | 5 | TT (92%) *(first hop)* | -- |
| CO | 593 | 4 | US (98%) **gated** | -- |
| BR | 102 | 3 | US (93%) **gated** | -- |
| CW | 44 | 1 | TT (100%) *(first hop)* | -- |
| VI | 18 | 2 | TT (50%) *(first hop)* | -- |
| KN | 18 | 2 | VI (83%) **gated** | -- |
| JM | 3 | 1 | TT (100%) *(first hop)* | -- |
| PA | 2 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (93%), **KN** behind **VI** (83%), **PA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

931 of 931 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 81.3% | 757 |
| `TT -> US -> BR` | 11.7% | 109 |
| `TT -> VE -> US -> CO` | 1.9% | 18 |
| `TT -> VE -> US -> ES -> CO` | 1.3% | 12 |
| `TT -> AG -> KN -> US -> CO` | 1.1% | 10 |
| `TT -> AG -> US -> BR` | 0.4% | 4 |
| `TT -> VE -> US -> BR` | 0.4% | 4 |
| `TT -> US -> ES -> CO` | 0.4% | 4 |
| `TT -> VI -> KN -> US -> CO` | 0.3% | 3 |
| `TT -> VE -> AG -> US -> CO` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 93.6% | 871 |
| US → CO | 85.3% | 794 |
| US → BR | 12.8% | 119 |
| TT → VE | 4.1% | 38 |
| VE → US | 3.7% | 34 |
| US → ES | 1.7% | 16 |
| ES → CO | 1.7% | 16 |
| TT → AG | 1.5% | 14 |
| KN → US | 1.4% | 13 |
| AG → KN | 1.1% | 10 |
| AG → US | 0.6% | 6 |
| CW → US | 0.4% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 930 | 6 | TT (94%) *(first hop)* | -- |
| CO | 813 | 4 | US (98%) **gated** | -- |
| BR | 120 | 2 | US (99%) **gated** | -- |
| VE | 38 | 1 | TT (100%) *(first hop)* | -- |
| AG | 16 | 2 | TT (88%) *(first hop)* | -- |
| ES | 16 | 1 | US (100%) **gated** | US |
| KN | 13 | 2 | AG (77%) | -- |
| CW | 4 | 2 | TT (50%) *(first hop)* | -- |
| VI | 3 | 1 | TT (100%) *(first hop)* | -- |
| PA | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (99%), **ES** behind **US** (100%), **PA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

628 of 628 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TT -> US -> CO` | 48.1% | 302 |
| `TT -> US -> PA -> CO` | 19.1% | 120 |
| `TT -> US -> BR` | 15.6% | 98 |
| `TT -> VE -> US -> CO` | 4.5% | 28 |
| `TT -> CW -> US -> CO` | 3.0% | 19 |
| `TT -> JM -> US -> CO` | 1.3% | 8 |
| `TT -> VE -> US -> BR` | 1.1% | 7 |
| `TT -> VE -> US -> PA -> CO` | 1.0% | 6 |
| `TT -> VE -> CW -> US -> CO` | 0.8% | 5 |
| `TT -> BR` | 0.8% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TT → US | 83.4% | 524 |
| US → CO | 58.6% | 368 |
| US → PA | 21.2% | 133 |
| PA → CO | 21.2% | 133 |
| US → BR | 18.5% | 116 |
| TT → VE | 8.8% | 55 |
| VE → US | 6.8% | 43 |
| CW → US | 4.5% | 28 |
| TT → CW | 3.5% | 22 |
| TT → JM | 2.5% | 16 |
| JM → US | 1.9% | 12 |
| VI → US | 1.4% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 623 | 7 | TT (84%) *(first hop)* | -- |
| CO | 503 | 3 | US (73%) | US |
| PA | 133 | 1 | US (100%) **gated** | US |
| BR | 125 | 3 | US (93%) **gated** | -- |
| VE | 55 | 1 | TT (100%) *(first hop)* | -- |
| CW | 30 | 3 | TT (73%) *(first hop)* | -- |
| JM | 16 | 1 | TT (100%) *(first hop)* | -- |
| VI | 11 | 3 | TT (45%) *(first hop)* | -- |
| AG | 5 | 2 | VE (80%) **gated** | -- |
| BS | 4 | 1 | US (100%) **gated** | US |
| KN | 2 | 1 | VI (100%) **gated** | JM, VI |

Gated relationships found: **PA** behind **US** (100%), **BR** behind **US** (93%), **AG** behind **VE** (80%), **BS** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **78.9%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.310$, top operator AS1299 carries 39.6% of tests (5 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.310$, top operator AS1299 carries 39.6% of tests (5 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.310$, top operator AS1299 carries 39.6% of tests (5 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 845 | 78.9% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 422 | 39.4% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 315 | 29.4% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 45 | 4.2% |
| 5 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 31 | 2.9% |
| 6 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 15 | 1.4% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 15 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 206 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 819 | 0.36 | [AS1299](https://asrank.caida.org/asns/1299) (48%) |
| [AS27789](https://asrank.caida.org/asns/27789) (GREENDOT) | 29 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (100%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 15 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### February 2025

Chokepoint coverage: **78.5%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.337$, top operator AS1299 carries 43.0% of tests (101 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.337$, top operator AS1299 carries 43.0% of tests (101 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.337$, top operator AS1299 carries 43.0% of tests (101 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 2,437 | 78.5% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,292 | 41.6% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 597 | 19.2% |
| 4 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 151 | 4.9% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 103 | 3.3% |
| 6 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 10 | 0.3% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 10 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 556 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 2,286 | 0.44 | [AS1299](https://asrank.caida.org/asns/1299) (50%) |
| [AS27789](https://asrank.caida.org/asns/27789) (GREENDOT) | 149 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (100%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 10 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 101 | 0.00 | direct |


### March 2025

Chokepoint coverage: **62.4%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.311$, top operator AS1299 carries 42.3% of tests (425 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.311$, top operator AS1299 carries 42.3% of tests (425 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.311$, top operator AS1299 carries 42.3% of tests (425 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 2,831 | 62.4% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,740 | 38.4% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,073 | 23.6% |
| 4 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 222 | 4.9% |
| 5 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 191 | 4.2% |
| 6 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 59 | 1.3% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 34 | 0.7% |
| 8 | [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of. | TT | 28 | 0.6% |
| 9 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 25 | 0.6% |
| 10 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 7 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 1,190 | 0.73 | [AS174](https://asrank.caida.org/asns/174) (84%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 2,755 | 0.50 | [AS1299](https://asrank.caida.org/asns/1299) (58%) |
| [AS27789](https://asrank.caida.org/asns/27789) (GREENDOT) | 197 | 0.76 | [AS1299](https://asrank.caida.org/asns/1299) (78%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 69 | 0.37 | [AS3257](https://asrank.caida.org/asns/3257) (49%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 323 | 0.78 | [AS701](https://asrank.caida.org/asns/701) (9%) |


### April 2025

Chokepoint coverage: **66.7%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.350$, top operator AS1299 carries 43.4% of tests (82 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.350$, top operator AS1299 carries 43.4% of tests (82 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.350$, top operator AS1299 carries 43.4% of tests (82 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,602 | 66.7% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,007 | 41.9% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 795 | 33.1% |
| 4 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 430 | 17.9% |
| 5 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 23 | 1.0% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 16 | 0.7% |
| 7 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 10 | 0.4% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 10 | 0.4% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 684 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 1,172 | 0.45 | [AS1299](https://asrank.caida.org/asns/1299) (53%) |
| [AS27789](https://asrank.caida.org/asns/27789) (GREENDOT) | 407 | 0.85 | [AS1299](https://asrank.caida.org/asns/1299) (92%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 15 | 0.33 | [AS2914](https://asrank.caida.org/asns/2914) (33%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 106 | 0.46 | [AS6762](https://asrank.caida.org/asns/6762) (11%) |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 18 | 0.51 | [AS1299](https://asrank.caida.org/asns/1299) (56%) |


### May 2025

Chokepoint coverage: **52.8%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.397$, top operator AS174 carries 54.8% of tests (146 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.397$, top operator AS174 carries 54.8% of tests (146 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.397$, top operator AS174 carries 54.8% of tests (146 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,086 | 52.8% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 2,046 | 51.8% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 760 | 19.3% |
| 4 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 79 | 2.0% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 53 | 1.3% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 31 | 0.8% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 23 | 0.6% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 0.1% |
| 9 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 1,702 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 1,967 | 0.37 | [AS23520](https://asrank.caida.org/asns/23520) (45%) |
| [AS27789](https://asrank.caida.org/asns/27789) (GREENDOT) | 49 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (100%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 85 | 0.32 | [AS6461](https://asrank.caida.org/asns/6461) (34%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 140 | 0.00 | direct |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 5 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |


### June 2025

Chokepoint coverage: **51.0%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.370$, top operator AS174 carries 53.9% of tests (175 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.370$, top operator AS174 carries 53.9% of tests (175 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.370$, top operator AS174 carries 53.9% of tests (175 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,673 | 51.0% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,618 | 49.4% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 667 | 20.3% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 110 | 3.4% |
| 5 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 72 | 2.2% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 69 | 2.1% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 49 | 1.5% |
| 8 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 35 | 1.1% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 14 | 0.4% |
| 10 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 10 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 1,275 | 0.98 | [AS174](https://asrank.caida.org/asns/174) (99%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 1,605 | 0.34 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 157 | 0.33 | [AS3257](https://asrank.caida.org/asns/3257) (44%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 237 | 0.66 | [AS15830](https://asrank.caida.org/asns/15830) (30%) |


### July 2025

Chokepoint coverage: **51.5%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.304$, top operator AS174 carries 47.1% of tests (141 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.304$, top operator AS174 carries 47.1% of tests (141 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.304$, top operator AS174 carries 47.1% of tests (141 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,333 | 51.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,153 | 44.6% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 348 | 13.5% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 123 | 4.8% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 118 | 4.6% |
| 6 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 114 | 4.4% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 99 | 3.8% |
| 8 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 56 | 2.2% |
| 9 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 25 | 1.0% |
| 10 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 15 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 869 | 0.93 | [AS174](https://asrank.caida.org/asns/174) (95%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 1,335 | 0.32 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 193 | 0.36 | [AS6461](https://asrank.caida.org/asns/6461) (46%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 187 | 0.59 | [AS15830](https://asrank.caida.org/asns/15830) (61%) |


### August 2025

Chokepoint coverage: **58.7%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.361$, top operator AS174 carries 52.2% of tests (57 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.361$, top operator AS174 carries 52.2% of tests (57 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.361$, top operator AS174 carries 52.2% of tests (57 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 450 | 58.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 370 | 48.3% |
| 3 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 86 | 11.2% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 49 | 6.4% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 31 | 4.0% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 18 | 2.3% |
| 7 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 12 | 1.6% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 10 | 1.3% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 4 | 0.5% |
| 10 | [AS701](https://asrank.caida.org/asns/701) | Verizon | US | 3 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 337 | 0.55 | [AS174](https://asrank.caida.org/asns/174) (68%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 367 | 0.38 | [AS174](https://asrank.caida.org/asns/174) (39%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 62 | 0.35 | [AS6461](https://asrank.caida.org/asns/6461) (48%) |


### September 2025

Chokepoint coverage: **52.9%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.437$, top operator AS174 carries 62.5% of tests (112 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.437$, top operator AS174 carries 62.5% of tests (112 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.437$, top operator AS174 carries 62.5% of tests (112 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 384 | 52.9% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 251 | 34.6% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 59 | 8.1% |
| 4 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 40 | 5.5% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 12 | 1.7% |
| 6 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 9 | 1.2% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 8 | 1.1% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 5 | 0.7% |
| 9 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 2 | 0.3% |
| 10 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 271 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 268 | 0.40 | [AS174](https://asrank.caida.org/asns/174) (42%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 15 | 0.35 | [AS6461](https://asrank.caida.org/asns/6461) (47%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 54 | 0.75 | [AS15830](https://asrank.caida.org/asns/15830) (74%) |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 118 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (27%) |


### October 2025

Chokepoint coverage: **62.6%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.478$, top operator AS174 carries 64.4% of tests (21 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.478$, top operator AS174 carries 64.4% of tests (21 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.478$, top operator AS174 carries 64.4% of tests (21 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 481 | 62.6% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 397 | 51.7% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 87 | 11.3% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 12 | 1.6% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 12 | 1.6% |
| 6 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 2 | 0.3% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 341 | 0.99 | [AS174](https://asrank.caida.org/asns/174) (99%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 413 | 0.35 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 12 | 0.85 | [AS6461](https://asrank.caida.org/asns/6461) (92%) |


### November 2025

Chokepoint coverage: **39.1%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.337$, top operator AS174 carries 48.6% of tests (201 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.337$, top operator AS174 carries 48.6% of tests (201 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.337$, top operator AS174 carries 48.6% of tests (201 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 316 | 39.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 295 | 36.5% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 112 | 13.9% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 28 | 3.5% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 20 | 2.5% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 15 | 1.9% |
| 7 | [AS3301](https://asrank.caida.org/asns/3301) | Telia Sweden | SE | 3 | 0.4% |
| 8 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 2 | 0.2% |
| 9 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 2 | 0.2% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 253 | 0.96 | [AS174](https://asrank.caida.org/asns/174) (98%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 351 | 0.39 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 46 | 0.53 | [AS3257](https://asrank.caida.org/asns/3257) (61%) |
| [AS396356](https://asrank.caida.org/asns/396356) (Datavox Inc.) | 158 | 1.00 | [AS6762](https://asrank.caida.org/asns/6762) (1%) |


### December 2025

Chokepoint coverage: **52.1%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.263$, top operator AS174 carries 36.4% of tests (12 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.263$, top operator AS174 carries 36.4% of tests (12 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.263$, top operator AS174 carries 36.4% of tests (12 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 224 | 52.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 152 | 35.3% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 98 | 22.8% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 48 | 11.2% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 31 | 7.2% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 28 | 6.5% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 6 | 1.4% |
| 8 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 5 | 1.2% |
| 9 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 1 | 0.2% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 169 | 0.68 | [AS174](https://asrank.caida.org/asns/174) (81%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 192 | 0.43 | [AS23520](https://asrank.caida.org/asns/23520) (45%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 66 | 0.37 | [AS3257](https://asrank.caida.org/asns/3257) (41%) |


### January 2026

Chokepoint coverage: **56.2%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.371$, top operator AS174 carries 50.8% of tests (52 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.371$, top operator AS174 carries 50.8% of tests (52 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.371$, top operator AS174 carries 50.8% of tests (52 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 406 | 56.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 341 | 47.2% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 157 | 21.7% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 9 | 1.2% |
| 5 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 8 | 1.1% |
| 6 | [AS264811](https://asrank.caida.org/asns/264811) | Air Link Communications DC | TT | 4 | 0.6% |
| 7 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 4 | 0.6% |
| 8 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 3 | 0.4% |
| 9 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 3 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 369 | 0.68 | [AS174](https://asrank.caida.org/asns/174) (79%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 336 | 0.36 | [AS1299](https://asrank.caida.org/asns/1299) (36%) |
| [AS266792](https://asrank.caida.org/asns/266792) (NOVO COMMUNICATIONS LIMI.) | 10 | 0.52 | [AS1299](https://asrank.caida.org/asns/1299) (60%) |


### February 2026

Chokepoint coverage: **52.1%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.438$, top operator AS174 carries 62.8% of tests (175 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.438$, top operator AS174 carries 62.8% of tests (175 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.438$, top operator AS174 carries 62.8% of tests (175 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 537 | 52.1% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 441 | 42.8% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 86 | 8.3% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 43 | 4.2% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 36 | 3.5% |
| 6 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 33 | 3.2% |
| 7 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 33 | 3.2% |
| 8 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 33 | 3.2% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 11 | 1.1% |
| 10 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 9 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 501 | 0.79 | [AS174](https://asrank.caida.org/asns/174) (82%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 345 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (37%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 52 | 0.48 | [AS6461](https://asrank.caida.org/asns/6461) (63%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 11 | 0.00 | direct |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 12 | 0.52 | [AS2914](https://asrank.caida.org/asns/2914) (50%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 109 | 1.00 | [AS54825](https://asrank.caida.org/asns/54825) (30%) |


### March 2026

Chokepoint coverage: **67.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.611$, top operator AS174 carries 75.4% of tests (82 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.611$, top operator AS174 carries 75.4% of tests (82 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.611$, top operator AS174 carries 75.4% of tests (82 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 232 | 67.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 196 | 57.3% |
| 3 | [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of. | TT | 11 | 3.2% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 9 | 2.6% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 2 | 0.6% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 2 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 101 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 15 | 0.00 | direct |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 163 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (58%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 61 | 0.83 | [AS23520](https://asrank.caida.org/asns/23520) (16%) |


### April 2026

Chokepoint coverage: **64.6%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.460$, top operator AS174 carries 62.8% of tests (65 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.460$, top operator AS174 carries 62.8% of tests (65 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.460$, top operator AS174 carries 62.8% of tests (65 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 181 | 64.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 135 | 48.2% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 22 | 7.9% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 8 | 2.9% |
| 5 | [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of. | TT | 5 | 1.8% |
| 6 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 2 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 156 | 0.76 | [AS174](https://asrank.caida.org/asns/174) (85%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 38 | 0.00 | direct |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 64 | 0.34 | [AS1299](https://asrank.caida.org/asns/1299) (34%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 20 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (25%) |


### May 2026

Chokepoint coverage: **61.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.385$, top operator AS174 carries 53.8% of tests (222 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.385$, top operator AS174 carries 53.8% of tests (222 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.385$, top operator AS174 carries 53.8% of tests (222 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 515 | 61.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 329 | 39.4% |
| 3 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 84 | 10.1% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 21 | 2.5% |
| 5 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 15 | 1.8% |
| 6 | [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of. | TT | 10 | 1.2% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 4 | 0.5% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 3 | 0.4% |
| 9 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 2 | 0.2% |
| 10 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 450 | 0.44 | [AS174](https://asrank.caida.org/asns/174) (59%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 109 | 0.00 | direct |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 184 | 0.38 | [AS23520](https://asrank.caida.org/asns/23520) (32%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 69 | 0.38 | [AS23520](https://asrank.caida.org/asns/23520) (13%) |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 20 | 0.68 | [AS23520](https://asrank.caida.org/asns/23520) (60%) |


### June 2026

Chokepoint coverage: **75.2%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.319$, top operator AS174 carries 42.0% of tests (22 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.318$, top operator AS174 carries 42.1% of tests (23 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.319$, top operator AS174 carries 42.0% of tests (22 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 255 | 75.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 133 | 39.2% |
| 3 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 32 | 9.4% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 17 | 5.0% |
| 5 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 12 | 3.5% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 10 | 2.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 207 | 0.40 | [AS174](https://asrank.caida.org/asns/174) (58%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 120 | 0.61 | [AS23520](https://asrank.caida.org/asns/23520) (63%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 12 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (83%) |


### July 2026

Chokepoint coverage: **67.2%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.434$, top operator AS23520 carries 56.8% of tests (71 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.375$, top operator AS174 carries 45.7% of tests (188 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.434$, top operator AS23520 carries 56.8% of tests (71 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 328 | 67.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 137 | 28.1% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 27 | 5.5% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 22 | 4.5% |
| 5 | [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of. | TT | 15 | 3.1% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 12 | 2.5% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 9 | 1.8% |
| 8 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 4 | 0.8% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 3 | 0.6% |
| 10 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 226 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 179 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (52%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 39 | 0.38 | [AS6461](https://asrank.caida.org/asns/6461) (51%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 44 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (34%) |


### August 2026

Chokepoint coverage: **71.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.533$, top operator AS174 carries 63.4% of tests (25 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.611$, top operator AS174 carries 73.8% of tests (65 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.533$, top operator AS174 carries 63.4% of tests (25 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 222 | 71.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 180 | 58.3% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.3% |
| 4 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 1 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 161 | 0.57 | [AS174](https://asrank.caida.org/asns/174) (64%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 135 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (56%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 11 | 0.00 | direct |


### September 2026

Chokepoint coverage: **63.5%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.543$, top operator AS174 carries 69.1% of tests (66 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.626$, top operator AS174 carries 77.2% of tests (132 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.547$, top operator AS174 carries 69.3% of tests (68 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 440 | 63.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 433 | 62.5% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 32 | 4.6% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 19 | 2.7% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 13 | 1.9% |
| 6 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 12 | 1.7% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 4 | 0.6% |
| 8 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 3 | 0.4% |
| 9 | [AS264811](https://asrank.caida.org/asns/264811) | Air Link Communications DC | TT | 2 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 409 | 0.64 | [AS174](https://asrank.caida.org/asns/174) (76%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 180 | 0.56 | [AS174](https://asrank.caida.org/asns/174) (66%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 38 | 0.33 | [AS6461](https://asrank.caida.org/asns/6461) (39%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 52 | 0.00 | direct |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 14 | 0.38 | [AS174](https://asrank.caida.org/asns/174) (36%) |


### October 2026

Chokepoint coverage: **64.4%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.547$, top operator AS174 carries 66.8% of tests (109 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.684$, top operator AS174 carries 80.9% of tests (252 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.547$, top operator AS174 carries 66.8% of tests (109 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 600 | 64.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 549 | 59.0% |
| 3 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 30 | 3.2% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 10 | 1.1% |
| 5 | [AS5639](https://asrank.caida.org/asns/5639) | Telecommunication Services of. | TT | 3 | 0.3% |
| 6 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 2 | 0.2% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 2 | 0.2% |
| 8 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 595 | 0.57 | [AS174](https://asrank.caida.org/asns/174) (67%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 209 | 0.54 | [AS174](https://asrank.caida.org/asns/174) (58%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 12 | 0.71 | [AS3257](https://asrank.caida.org/asns/3257) (83%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 77 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (4%) |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 38 | 0.83 | [AS174](https://asrank.caida.org/asns/174) (74%) |


### November 2026

Chokepoint coverage: **72.5%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.534$, top operator AS174 carries 65.7% of tests (68 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.603$, top operator AS174 carries 74.0% of tests (132 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.534$, top operator AS174 carries 65.7% of tests (68 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 455 | 72.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 368 | 58.6% |
| 3 | [AS27665](https://asrank.caida.org/asns/27665) | Columbus Communications Trini. | TT | 41 | 6.5% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 8 | 1.3% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 7 | 1.1% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 6 | 1.0% |
| 7 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 3 | 0.5% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2 | 0.3% |
| 9 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 2 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) (Telecommunication Servic.) | 359 | 0.56 | [AS174](https://asrank.caida.org/asns/174) (67%) |
| [AS27665](https://asrank.caida.org/asns/27665) (Columbus Communications .) | 154 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (58%) |
| [AS27800](https://asrank.caida.org/asns/27800) (Digicel Trinidad and Tob.) | 8 | 0.62 | [AS3257](https://asrank.caida.org/asns/3257) (75%) |
| [AS27924](https://asrank.caida.org/asns/27924) (Massy Communications Ltd) | 57 | 0.00 | direct |
| [AS61478](https://asrank.caida.org/asns/61478) (AIR LINK COMMUNICATIONS) | 50 | 0.63 | [AS174](https://asrank.caida.org/asns/174) (76%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0829), and lowest for **4 AS hops** (mean loss 0.0545). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 473 | 0.0617 | 0.0829 | [0.0000, 0.1096] |
| 4 | 560 | 0.0195 | 0.0545 | [0.0000, 0.1103] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0670), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 1,071 | 6,136 | 0.0415 | 0.0670 |

### February 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0652), and lowest for **2 AS hops** (mean loss 0.0265). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 101 | 0.0097 | 0.0265 | [0.0018, 0.0294] |
| 3 | 1,552 | 0.0512 | 0.0652 | [0.0000, 0.1090] |
| 4 | 1,297 | 0.0546 | 0.0642 | [0.0000, 0.1060] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0637), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 3,104 | 6,107 | 0.0508 | 0.0637 |

### March 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0912), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 291 | 0.0133 | 0.0177 | [0.0037, 0.0250] |
| 3 | 2,156 | 0.0760 | 0.0912 | [0.0009, 0.1262] |
| 4 | 1,755 | 0.0542 | 0.0637 | [0.0000, 0.1018] |
| 5 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0845), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 26 | 1,555 | 0.0739 | 0.0845 |
| $>5{,}000$ km | 4,511 | 6,283 | 0.0631 | 0.0744 |

### April 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0798), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 82 | 0.0073 | 0.0180 | [0.0054, 0.0270] |
| 3 | 1,162 | 0.0727 | 0.0798 | [0.0166, 0.1020] |
| 4 | 710 | 0.0589 | 0.0750 | [0.0000, 0.1230] |
| 5 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0718), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 2,376 | 6,570 | 0.0575 | 0.0718 |

### May 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0802), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 140 | 0.0152 | 0.0169 | [0.0020, 0.0246] |
| 3 | 2,580 | 0.0695 | 0.0802 | [0.0048, 0.1045] |
| 4 | 1,165 | 0.0000 | 0.0360 | [0.0000, 0.0678] |
| 5 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 7 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0649), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 3,908 | 8,342 | 0.0569 | 0.0649 |

### June 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1069), and lowest for **6 AS hops** (mean loss 0.0004). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 145 | 0.0311 | 0.1026 | [0.0013, 0.1156] |
| 3 | 1,872 | 0.0859 | 0.1069 | [0.0428, 0.1651] |
| 4 | 1,117 | 0.0001 | 0.0394 | [0.0000, 0.0746] |
| 5 | 9 | 0.0000 | 0.0046 | [0.0000, 0.0000] |
| 6 | 2 | 0.0004 | 0.0004 | [0.0004, 0.0004] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.1026), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 145 | 34 | 0.0311 | 0.1026 |
| 1,000–5,000 km | 7 | 2,925 | 0.0691 | 0.0395 |
| $>5{,}000$ km | 3,113 | 8,441 | 0.0615 | 0.0809 |

### July 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0817), and lowest for **6 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 121 | 0.0425 | 0.0719 | [0.0033, 0.1154] |
| 3 | 1,398 | 0.0724 | 0.0817 | [0.0040, 0.1154] |
| 4 | 915 | 0.0000 | 0.0438 | [0.0000, 0.0938] |
| 5 | 14 | 0.0008 | 0.0026 | [0.0003, 0.0013] |
| 6 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0701), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 61 | 94 | 0.0179 | 0.0358 |
| 200–1,000 km | 23 | 788 | 0.0694 | 0.0701 |
| 1,000–5,000 km | 17 | 1,494 | 0.0591 | 0.0562 |
| $>5{,}000$ km | 2,467 | 13,879 | 0.0548 | 0.0666 |

### August 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0662), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 384 | 0.0664 | 0.0662 | [0.0367, 0.0867] |
| 4 | 320 | 0.0001 | 0.0402 | [0.0000, 0.0715] |
| 5 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0820), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 10 | 1,555 | 0.0850 | 0.0820 |
| $>5{,}000$ km | 756 | 12,353 | 0.0537 | 0.0559 |

### September 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1538), and lowest for **4 AS hops** (mean loss 0.0383). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 123 | 0.0483 | 0.1103 | [0.0110, 0.1535] |
| 3 | 417 | 0.0743 | 0.0997 | [0.0177, 0.1242] |
| 4 | 155 | 0.0000 | 0.0383 | [0.0000, 0.0716] |
| 5 | 1 | 0.1538 | 0.1538 | [0.1538, 0.1538] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.1192), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 118 | 30 | 0.0456 | 0.1192 |
| 50–200 km | 14 | 69 | 0.0001 | 0.0482 |
| 200–1,000 km | 4 | 767 | 0.0113 | 0.0987 |
| 1,000–5,000 km | 1 | 1,552 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 579 | 11,089 | 0.0603 | 0.0808 |

### October 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1109), and lowest for **4 AS hops** (mean loss 0.0494). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 503 | 0.0788 | 0.1109 | [0.0257, 0.1338] |
| 4 | 240 | 0.0003 | 0.0494 | [0.0000, 0.1009] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0886), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 1,539 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 767 | 8,260 | 0.0623 | 0.0886 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1346), and lowest for **4 AS hops** (mean loss 0.0439). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 158 | 0.1245 | 0.1346 | [0.0093, 0.2101] |
| 3 | 399 | 0.0718 | 0.1040 | [0.0111, 0.1299] |
| 4 | 176 | 0.0156 | 0.0439 | [0.0000, 0.0681] |
| 5 | 2 | 0.1010 | 0.1010 | [0.0829, 0.1191] |
| 6 | 3 | 0.1205 | 0.0984 | [0.0821, 0.1258] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1351), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 157 | 384 | 0.1259 | 0.1351 |
| 1,000–5,000 km | 4 | 1,552 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 640 | 8,256 | 0.0448 | 0.0783 |

### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0837), and lowest for **4 AS hops** (mean loss 0.0514). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 237 | 0.0731 | 0.0837 | [0.0119, 0.1166] |
| 4 | 155 | 0.0001 | 0.0514 | [0.0000, 0.0748] |
| 5 | 5 | 0.0424 | 0.0800 | [0.0198, 0.1232] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0707), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 425 | 8,256 | 0.0473 | 0.0707 |

### January 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1702), and lowest for **4 AS hops** (mean loss 0.0584). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 408 | 0.0605 | 0.0794 | [0.0010, 0.1051] |
| 4 | 238 | 0.0017 | 0.0584 | [0.0000, 0.0849] |
| 5 | 5 | 0.1329 | 0.1702 | [0.1180, 0.2539] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0808), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1 | 352 | 0.0808 | 0.0808 |
| 1,000–5,000 km | 6 | 1,564 | 0.0008 | 0.0031 |
| $>5{,}000$ km | 716 | 8,249 | 0.0327 | 0.0686 |

### February 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.2480), and lowest for **4 AS hops** (mean loss 0.0382). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 41 | 0.0270 | 0.0679 | [0.0000, 0.0611] |
| 3 | 454 | 0.0976 | 0.1398 | [0.0376, 0.1973] |
| 4 | 331 | 0.0000 | 0.0382 | [0.0000, 0.0481] |
| 5 | 1 | 0.1484 | 0.1484 | [0.1484, 0.1484] |
| 6 | 1 | 0.2480 | 0.2480 | [0.2480, 0.2480] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0893), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 45 | 12 | 0.0164 | 0.0595 |
| 1,000–5,000 km | 53 | 1,555 | 0.0000 | 0.0440 |
| $>5{,}000$ km | 921 | 7,137 | 0.0460 | 0.0893 |

### March 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1012), and lowest for **2 AS hops** (mean loss 0.0184). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 46 | 0.0011 | 0.0184 | [0.0000, 0.0347] |
| 3 | 59 | 0.0000 | 0.0330 | [0.0000, 0.0056] |
| 4 | 181 | 0.0000 | 0.0334 | [0.0000, 0.0563] |
| 5 | 1 | 0.1012 | 0.1012 | [0.1012, 0.1012] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0283), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 15 | 10 | 0.0002 | 0.0014 |
| 1,000–5,000 km | 1 | 1,552 | 0.0002 | 0.0002 |
| $>5{,}000$ km | 326 | 5,273 | 0.0000 | 0.0283 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0547), and lowest for **2 AS hops** (mean loss 0.0123). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 13 | 0.0000 | 0.0123 | [0.0000, 0.0001] |
| 3 | 77 | 0.0441 | 0.0547 | [0.0000, 0.0930] |
| 4 | 136 | 0.0000 | 0.0177 | [0.0000, 0.0020] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0297), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 29 | 10 | 0.0002 | 0.0029 |
| 50–200 km | 9 | 50 | 0.0004 | 0.0103 |
| 1,000–5,000 km | 1 | 1,555 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 241 | 5,243 | 0.0000 | 0.0297 |

### May 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0794), and lowest for **2 AS hops** (mean loss 0.0410). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 50 | 0.0011 | 0.0410 | [0.0000, 0.0426] |
| 3 | 237 | 0.0672 | 0.0794 | [0.0000, 0.1349] |
| 4 | 351 | 0.0007 | 0.0472 | [0.0000, 0.0749] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0732), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 96 | 10 | 0.0002 | 0.0018 |
| 50–200 km | 13 | 50 | 0.0002 | 0.0034 |
| 1,000–5,000 km | 32 | 1,555 | 0.0853 | 0.0732 |
| $>5{,}000$ km | 693 | 7,619 | 0.0135 | 0.0573 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0441), and lowest for **2 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 3 | 175 | 0.0003 | 0.0441 | [0.0000, 0.0728] |
| 4 | 142 | 0.0000 | 0.0388 | [0.0000, 0.0580] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0415), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4 | 1,566 | 0.0000 | 0.0001 |
| $>5{,}000$ km | 335 | 6,116 | 0.0000 | 0.0415 |

### July 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0436), and lowest for **5 AS hops** (mean loss 0.0199). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 21 | 0.0296 | 0.0436 | [0.0000, 0.0649] |
| 3 | 275 | 0.0000 | 0.0250 | [0.0000, 0.0378] |
| 4 | 133 | 0.0000 | 0.0221 | [0.0000, 0.0167] |
| 5 | 6 | 0.0006 | 0.0199 | [0.0000, 0.0090] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0262), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3 | 2,135 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 485 | 5,306 | 0.0000 | 0.0262 |

### August 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0624), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 9 | 0.0486 | 0.0624 | [0.0010, 0.0698] |
| 3 | 163 | 0.0007 | 0.0437 | [0.0000, 0.0670] |
| 4 | 117 | 0.0000 | 0.0191 | [0.0000, 0.0089] |
| 5 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.3086), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1 | 903 | 0.0698 | 0.0698 |
| 1,000–5,000 km | 1 | 1,547 | 0.3086 | 0.3086 |
| $>5{,}000$ km | 307 | 6,175 | 0.0004 | 0.0343 |

### September 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1463), and lowest for **2 AS hops** (mean loss 0.0185). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 52 | 0.0000 | 0.0185 | [0.0000, 0.0002] |
| 3 | 306 | 0.0518 | 0.0721 | [0.0000, 0.1127] |
| 4 | 299 | 0.0000 | 0.0438 | [0.0000, 0.0844] |
| 5 | 10 | 0.1533 | 0.1463 | [0.1084, 0.1866] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0559), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 693 | 6,241 | 0.0020 | 0.0559 |

### October 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0746), and lowest for **2 AS hops** (mean loss 0.0111). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 72 | 0.0000 | 0.0111 | [0.0000, 0.0004] |
| 3 | 452 | 0.0054 | 0.0640 | [0.0000, 0.1165] |
| 4 | 316 | 0.0000 | 0.0246 | [0.0000, 0.0072] |
| 5 | 24 | 0.0690 | 0.0746 | [0.0301, 0.1255] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0454), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 931 | 6,059 | 0.0002 | 0.0454 |

### November 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1697), and lowest for **4 AS hops** (mean loss 0.0366). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 57 | 0.0003 | 0.0392 | [0.0000, 0.0610] |
| 3 | 254 | 0.0004 | 0.0402 | [0.0000, 0.0681] |
| 4 | 243 | 0.0000 | 0.0366 | [0.0000, 0.0331] |
| 5 | 34 | 0.0647 | 0.0737 | [0.0270, 0.1115] |
| 6 | 5 | 0.1488 | 0.1697 | [0.1229, 0.2250] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1725), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2 | 875 | 0.1439 | 0.1439 |
| 1,000–5,000 km | 3 | 1,547 | 0.1949 | 0.1725 |
| $>5{,}000$ km | 623 | 6,060 | 0.0004 | 0.0414 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

15.8% of schools (3 of 19) are underserved (RTT $\geq 124.5$ ms and loss $\geq 0.1184$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **19**
- Underserved (top quartile RTT + loss): **3** (15.8%)
- Thresholds: RTT $\geq 124.5$ ms, loss $\geq 0.1184$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 13 | 110.6 | 46.8 | 0.0466 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 3 | 149.3 | 58.5 | 0.0973 | 1 |
| [AS27800](https://asrank.caida.org/asns/27800) | 2 | 165.1 | 24.3 | 0.1455 | 2 |
| [AS27789](https://asrank.caida.org/asns/27789) | 1 | 110.0 | 102.6 | 0.0427 | 0 |

### February 2025

Only 9.1% of schools (2 of 22) are underserved (RTT $\geq 114.5$ ms and loss $\geq 0.1044$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **2** (9.1%)
- Thresholds: RTT $\geq 114.5$ ms, loss $\geq 0.1044$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 15 | 107.8 | 52.8 | 0.0585 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 125.1 | 54.5 | 0.0971 | 1 |
| [AS27789](https://asrank.caida.org/asns/27789) | 1 | 105.5 | 99.5 | 0.0637 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 1 | 174.9 | 40.3 | 0.1376 | 1 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 112.1 | 16.1 | 0.0097 | 0 |

### March 2025

Only 6.9% of schools (2 of 29) are underserved (RTT $\geq 124.7$ ms and loss $\geq 0.1168$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **29**
- Underserved (top quartile RTT + loss): **2** (6.9%)
- Thresholds: RTT $\geq 124.7$ ms, loss $\geq 0.1168$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 14 | 108.3 | 55.9 | 0.0590 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 6 | 124.4 | 73.1 | 0.0926 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 5 | 143.3 | 60.5 | 0.1167 | 2 |
| [AS27924](https://asrank.caida.org/asns/27924) | 3 | 114.5 | 23.9 | 0.0075 | 0 |
| [AS27789](https://asrank.caida.org/asns/27789) | 1 | 105.7 | 114.5 | 0.0506 | 0 |

### April 2025

10.0% of schools (2 of 20) are underserved (RTT $\geq 118.7$ ms and loss $\geq 0.0790$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **20**
- Underserved (top quartile RTT + loss): **2** (10.0%)
- Thresholds: RTT $\geq 118.7$ ms, loss $\geq 0.0790$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 11 | 107.8 | 78.9 | 0.0024 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 127.1 | 63.6 | 0.0785 | 2 |
| [AS27800](https://asrank.caida.org/asns/27800) | 2 | 168.0 | 57.9 | 0.0144 | 0 |
| [AS27789](https://asrank.caida.org/asns/27789) | 1 | 104.8 | 115.8 | 0.0443 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 107.1 | 27.9 | 0.0147 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 108.1 | 80.8 | 0.0979 | 0 |

### May 2025

14.3% of schools (4 of 28) are underserved (RTT $\geq 128.3$ ms and loss $\geq 0.0887$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **28**
- Underserved (top quartile RTT + loss): **4** (14.3%)
- Thresholds: RTT $\geq 128.3$ ms, loss $\geq 0.0887$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 14 | 108.0 | 84.1 | 0.0111 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 7 | 146.2 | 51.2 | 0.1015 | 4 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 126.2 | 54.5 | 0.0801 | 0 |
| [AS27789](https://asrank.caida.org/asns/27789) | 1 | 104.8 | 119.6 | 0.0308 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 107.8 | 27.5 | 0.0152 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 105.8 | 89.3 | 0.0852 | 0 |

### June 2025

Only 0.0% of schools (0 of 30) are underserved (RTT $\geq 138.8$ ms and loss $\geq 0.0861$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **30**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 138.8$ ms, loss $\geq 0.0861$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 15 | 109.1 | 65.0 | 0.0344 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 10 | 142.9 | 34.8 | 0.0000 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 124.4 | 66.3 | 0.1130 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 1 | 1.0 | 86.5 | 0.0324 | 0 |

### July 2025

Only 7.4% of schools (2 of 27) are underserved (RTT $\geq 133.6$ ms and loss $\geq 0.0977$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **27**
- Underserved (top quartile RTT + loss): **2** (7.4%)
- Thresholds: RTT $\geq 133.6$ ms, loss $\geq 0.0977$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 13 | 109.5 | 64.3 | 0.0359 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 9 | 141.3 | 34.7 | 0.0000 | 2 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 125.8 | 69.3 | 0.0765 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1 | 1.6 | 55.7 | 0.0422 | 0 |

### August 2025

Only 0.0% of schools (0 of 14) are underserved (RTT $\geq 123.5$ ms and loss $\geq 0.0733$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 123.5$ ms, loss $\geq 0.0733$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 9 | 110.2 | 75.5 | 0.0000 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 3 | 151.0 | 21.6 | 0.0000 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 2 | 123.5 | 75.2 | 0.0694 | 0 |

### September 2025

Only 6.2% of schools (1 of 16) are underserved (RTT $\geq 115.2$ ms and loss $\geq 0.0987$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **1** (6.2%)
- Thresholds: RTT $\geq 115.2$ ms, loss $\geq 0.0987$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 9 | 110.0 | 152.2 | 0.0000 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 119.8 | 48.6 | 0.1139 | 1 |
| [AS27800](https://asrank.caida.org/asns/27800) | 1 | 115.6 | 38.5 | 0.0000 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1 | 1.0 | 71.9 | 0.0373 | 0 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 0.2 | 53.6 | 0.0456 | 0 |

### October 2025

Only 6.2% of schools (1 of 16) are underserved (RTT $\geq 117.6$ ms and loss $\geq 0.0967$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **1** (6.2%)
- Thresholds: RTT $\geq 117.6$ ms, loss $\geq 0.0967$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 12 | 110.8 | 56.9 | 0.0053 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 120.2 | 43.7 | 0.1023 | 1 |

### November 2025

10.5% of schools (2 of 19) are underserved (RTT $\geq 119.7$ ms and loss $\geq 0.0992$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **19**
- Underserved (top quartile RTT + loss): **2** (10.5%)
- Thresholds: RTT $\geq 119.7$ ms, loss $\geq 0.0992$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 10 | 110.7 | 36.7 | 0.0266 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4 | 119.7 | 40.5 | 0.0992 | 1 |
| [AS27800](https://asrank.caida.org/asns/27800) | 4 | 129.8 | 32.4 | 0.0419 | 1 |
| [AS396356](https://asrank.caida.org/asns/396356) | 1 | 4.0 | 40.3 | 0.1245 | 0 |

### December 2025

Only 5.9% of schools (1 of 17) are underserved (RTT $\geq 136.5$ ms and loss $\geq 0.0821$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **17**
- Underserved (top quartile RTT + loss): **1** (5.9%)
- Thresholds: RTT $\geq 136.5$ ms, loss $\geq 0.0821$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 7 | 110.2 | 36.6 | 0.0001 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 5 | 123.0 | 66.9 | 0.0937 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 5 | 145.4 | 50.1 | 0.0373 | 1 |

### January 2026

Only 9.1% of schools (2 of 22) are underserved (RTT $\geq 115.5$ ms and loss $\geq 0.0796$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **2** (9.1%)
- Thresholds: RTT $\geq 115.5$ ms, loss $\geq 0.0796$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 13 | 111.9 | 42.4 | 0.0039 | 0 |
| [AS5639](https://asrank.caida.org/asns/5639) | 9 | 115.8 | 52.2 | 0.0785 | 2 |

### February 2026

Only 7.4% of schools (2 of 27) are underserved (RTT $\geq 115.4$ ms and loss $\geq 0.0537$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **27**
- Underserved (top quartile RTT + loss): **2** (7.4%)
- Thresholds: RTT $\geq 115.4$ ms, loss $\geq 0.0537$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 10 | 104.9 | 203.6 | 0.0000 | 2 |
| [AS27665](https://asrank.caida.org/asns/27665) | 10 | 111.6 | 45.4 | 0.0037 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 4 | 154.5 | 13.5 | 0.0003 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 128.1 | 76.5 | 0.0237 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 109.1 | 83.7 | 0.0978 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 1 | 1.8 | 57.5 | 0.0154 | 0 |

### March 2026

17.6% of schools (3 of 17) are underserved (RTT $\geq 128.2$ ms and loss $\geq 0.0573$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **17**
- Underserved (top quartile RTT + loss): **3** (17.6%)
- Thresholds: RTT $\geq 128.2$ ms, loss $\geq 0.0573$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 9 | 108.9 | 29.1 | 0.0007 | 1 |
| [AS5639](https://asrank.caida.org/asns/5639) | 5 | 114.2 | 132.4 | 0.0573 | 2 |
| [AS27924](https://asrank.caida.org/asns/27924) | 2 | 125.8 | 120.2 | 0.0005 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 0.6 | 26.5 | 0.0002 | 0 |

### April 2026

16.7% of schools (3 of 18) are underserved (RTT $\geq 122.6$ ms and loss $\geq 0.0558$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **18**
- Underserved (top quartile RTT + loss): **3** (16.7%)
- Thresholds: RTT $\geq 122.6$ ms, loss $\geq 0.0558$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 7 | 119.3 | 73.5 | 0.0000 | 3 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6 | 112.5 | 88.4 | 0.0003 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 3 | 0.5 | 67.9 | 0.0003 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 2 | 130.8 | 174.2 | 0.0081 | 0 |

### May 2026

14.8% of schools (4 of 27) are underserved (RTT $\geq 117.6$ ms and loss $\geq 0.0506$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **27**
- Underserved (top quartile RTT + loss): **4** (14.8%)
- Thresholds: RTT $\geq 117.6$ ms, loss $\geq 0.0506$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 8 | 121.1 | 65.9 | 0.0637 | 4 |
| [AS27665](https://asrank.caida.org/asns/27665) | 8 | 110.9 | 111.1 | 0.0002 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 6 | 0.6 | 62.1 | 0.0002 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 4 | 116.4 | 169.6 | 0.0092 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 108.2 | 123.5 | 0.0167 | 0 |

### June 2026

12.5% of schools (2 of 16) are underserved (RTT $\geq 121.8$ ms and loss $\geq 0.0901$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **2** (12.5%)
- Thresholds: RTT $\geq 121.8$ ms, loss $\geq 0.0901$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 9 | 119.4 | 70.2 | 0.0647 | 2 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6 | 111.6 | 124.1 | 0.0201 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 133.0 | 156.8 | 0.0000 | 0 |

### July 2026

17.6% of schools (3 of 17) are underserved (RTT $\geq 128.0$ ms and loss $\geq 0.0503$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **17**
- Underserved (top quartile RTT + loss): **3** (17.6%)
- Thresholds: RTT $\geq 128.0$ ms, loss $\geq 0.0503$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 7 | 113.0 | 76.8 | 0.0443 | 2 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6 | 112.2 | 122.9 | 0.0001 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 2 | 126.0 | 31.9 | 0.0000 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 2 | 134.2 | 154.6 | 0.0251 | 1 |

### August 2026

27.3% of schools (3 of 11) are underserved (RTT $\geq 121.3$ ms and loss $\geq 0.0617$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **3** (27.3%)
- Thresholds: RTT $\geq 121.3$ ms, loss $\geq 0.0617$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 5 | 123.5 | 77.5 | 0.0703 | 3 |
| [AS27665](https://asrank.caida.org/asns/27665) | 5 | 109.9 | 38.0 | 0.0000 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 106.9 | 57.6 | 0.0530 | 0 |

### September 2026

13.0% of schools (3 of 23) are underserved (RTT $\geq 123.4$ ms and loss $\geq 0.0955$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **23**
- Underserved (top quartile RTT + loss): **3** (13.0%)
- Thresholds: RTT $\geq 123.4$ ms, loss $\geq 0.0955$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 11 | 117.4 | 68.0 | 0.0678 | 2 |
| [AS27665](https://asrank.caida.org/asns/27665) | 8 | 111.0 | 44.7 | 0.0001 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 2 | 157.7 | 152.1 | 0.0919 | 1 |
| [AS27800](https://asrank.caida.org/asns/27800) | 1 | 110.3 | 56.0 | 0.1418 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 107.4 | 100.0 | 0.0433 | 0 |

### October 2026

11.1% of schools (2 of 18) are underserved (RTT $\geq 118.4$ ms and loss $\geq 0.0935$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **18**
- Underserved (top quartile RTT + loss): **2** (11.1%)
- Thresholds: RTT $\geq 118.4$ ms, loss $\geq 0.0935$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 8 | 113.6 | 80.5 | 0.0006 | 2 |
| [AS27665](https://asrank.caida.org/asns/27665) | 5 | 111.1 | 53.8 | 0.0000 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 4 | 118.0 | 174.4 | 0.0000 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 110.0 | 81.0 | 0.0719 | 0 |

### November 2026

12.5% of schools (2 of 16) are underserved (RTT $\geq 117.5$ ms and loss $\geq 0.0711$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **2** (12.5%)
- Thresholds: RTT $\geq 117.5$ ms, loss $\geq 0.0711$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS5639](https://asrank.caida.org/asns/5639) | 8 | 113.9 | 84.8 | 0.0018 | 2 |
| [AS27665](https://asrank.caida.org/asns/27665) | 5 | 111.2 | 40.7 | 0.0000 | 0 |
| [AS27800](https://asrank.caida.org/asns/27800) | 1 | 115.7 | 51.2 | 0.0003 | 0 |
| [AS27924](https://asrank.caida.org/asns/27924) | 1 | 133.7 | 199.6 | 0.0003 | 0 |
| [AS61478](https://asrank.caida.org/asns/61478) | 1 | 107.2 | 93.8 | 0.0700 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 622 of 628 traceroutes (99.0%) were attributed to a school, covering 11 of 13 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 31 client IPs carry 11 schools: counting IPs overstates the school count by $2.82\times$. 0 IPs (0.0%) serve more than one school (up to 1), and 7 schools (63.6%) appear on more than one IP (up to 14). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 10 schools with at least 5 attributed tests, median RTT across schools is 114 ms and 1 (10.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 1.6% of their tests on average, and take a median of 6 distinct AS paths over the period.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.39$ | $0.266$ | 10 | no |
| AS path length vs median RTT | $-0.43$ | $0.219$ | 10 | no |
| Transit countries vs median RTT | $-0.70$ | $0.025$ | 10 | yes |
| Path churn vs median loss | $+0.45$ | $0.194$ | 10 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 3 distinct IXPs; 7 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 5 | 0.8% | 2 | AIR LINK COMMUNICATIONS ([AS61478](https://asrank.caida.org/asns/61478)),  ([AS27800](https://asrank.caida.org/asns/27800)) |
| [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) | 1 | 0.2% | 1 | AIR LINK COMMUNICATIONS ([AS61478](https://asrank.caida.org/asns/61478)) |
| [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) | 1 | 0.2% | 1 | AIR LINK COMMUNICATIONS ([AS61478](https://asrank.caida.org/asns/61478)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `1481785e` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | Port-of-Spain-Port of Spain-TT | 79 | 123 | 72.1 | 0.075 | 0% | — | 3 | yes |
| `a3345eb9` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | Port-of-Spain-Port of Spain-TT | 116 | 121 | 28.0 | 0.000 | 0% | — | 4 |  |
| `1d426c3a` | Massy Communications Ltd ([AS27924](https://asrank.caida.org/asns/27924)) | Port-of-Spain-Port of Spain-TT | 87 | 117 | 174.6 | 0.000 | 0% | — | 2 |  |
| `a10fc90a` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | Port-of-Spain-Port of Spain-TT | 19 | 115 | 59.2 | 0.075 | 0% | — | 3 |  |
| `1c6fc9d2` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | San Fernando-San Fernando-TT | 32 | 114 | 80.0 | 0.001 | 6% | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 3 |  |
| `8b7333a2` | Columbus Communications Trinidad Limited. ([AS27665](https://asrank.caida.org/asns/27665)) | Port-of-Spain-Port of Spain-TT | 41 | 114 | 53.2 | 0.093 | 0% | — | 4 |  |
| `fa142ac6` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | San Fernando-San Fernando-TT | 39 | 111 | 187.1 | 0.002 | 0% | — | 3 |  |
| `8a86ead8` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | San Fernando-San Fernando-TT | 120 | 110 | 178.7 | 0.000 | 0% | — | 4 |  |
| `c5167ec8` | Telecommunication Services of Trinidad and Tobago ([AS5639](https://asrank.caida.org/asns/5639)) | Port-of-Spain-Port of Spain-TT | 38 | 110 | 198.1 | 0.000 | 0% | — | 3 |  |
| `fa39d92a` | AIR LINK COMMUNICATIONS ([AS61478](https://asrank.caida.org/asns/61478)) | San Fernando-San Fernando-TT | 50 | 108 | 80.8 | 0.070 | 10% | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 5 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Telecommunication Services of Trinidad and Tobago | [AS5639](https://asrank.caida.org/asns/5639) | 7 | 114 | 8 | 1% ± 2% | 1 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 259 of 622 attributed tests (41.6%) reported a Wi-Fi link, across 6 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.04 km from the school GIGA has registered, but 49 km at the 90th percentile and 52 km at worst, with 26 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 5 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 3 | 60% |
| Generation | 802.11ac | 1 | 20% |
| Generation | 802.11ax | 1 | 20% |
| Band | 2.4 GHz | 3 | 60% |
| Band | 5 GHz | 2 | 40% |
| Security | WPA2 | 5 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 35.7 Mb/s — a ratio of 0.35. Only 10.0% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 3 | 53.2 | 144 | -50 | 114 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 3 | 53.2 | 144 | 114 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **34.7 ms** between the best hour (00:00, 112.3 ms) and the worst (03:00, 147.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (157 tests); quietest: 03:00 (1)
- Median RTT: best at 00:00 (112.3 ms), worst at 03:00 (147.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 242 | 113.4 | 36.7 | 0.0246 |
| Tuesday | 145 | 112.0 | 49.4 | 0.0606 |
| Wednesday | 228 | 114.0 | 47.3 | 0.0356 |
| Thursday | 150 | 113.4 | 49.3 | 0.0077 |
| Friday | 179 | 115.8 | 47.2 | 0.0296 |
| Saturday | 66 | 114.6 | 66.9 | 0.0504 |
| Sunday | 61 | 114.7 | 58.6 | 0.0500 |

- Tests/day: mean=76, min=22, max=209
- IPs/day: mean=11

### February 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **22.4 ms** between the best hour (20:00, 103.1 ms) and the worst (06:00, 125.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (531 tests); quietest: 02:00 (2)
- Median RTT: best at 20:00 (103.1 ms), worst at 06:00 (125.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 553 | 111.3 | 48.1 | 0.0611 |
| Tuesday | 533 | 110.9 | 49.4 | 0.0570 |
| Wednesday | 614 | 112.3 | 45.8 | 0.0600 |
| Thursday | 449 | 110.8 | 52.0 | 0.0506 |
| Friday | 439 | 111.4 | 42.1 | 0.0497 |
| Saturday | 271 | 109.2 | 74.6 | 0.0013 |
| Sunday | 245 | 109.6 | 71.4 | 0.0045 |

- Tests/day: mean=94, min=24, max=212
- IPs/day: mean=12

### March 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **20.4 ms** between the best hour (20:00, 103.1 ms) and the worst (23:00, 123.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (841 tests); quietest: 20:00 (1)
- Median RTT: best at 20:00 (103.1 ms), worst at 23:00 (123.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 724 | 111.5 | 48.7 | 0.0610 |
| Tuesday | 786 | 112.7 | 47.5 | 0.0670 |
| Wednesday | 703 | 110.5 | 54.0 | 0.0622 |
| Thursday | 719 | 109.8 | 48.0 | 0.0640 |
| Friday | 816 | 111.4 | 51.2 | 0.0739 |
| Saturday | 419 | 111.7 | 65.1 | 0.0523 |
| Sunday | 370 | 108.9 | 73.1 | 0.0506 |

- Tests/day: mean=123, min=15, max=347
- IPs/day: mean=12

### April 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **40.2 ms** between the best hour (06:00, 103.8 ms) and the worst (02:00, 144.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (516 tests); quietest: 02:00 (3)
- Median RTT: best at 06:00 (103.8 ms), worst at 02:00 (144.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 324 | 111.2 | 71.7 | 0.0779 |
| Tuesday | 396 | 110.4 | 62.2 | 0.0692 |
| Wednesday | 494 | 111.3 | 63.6 | 0.0602 |
| Thursday | 342 | 110.4 | 73.7 | 0.0687 |
| Friday | 363 | 111.0 | 73.9 | 0.0514 |
| Saturday | 226 | 111.7 | 77.7 | 0.0488 |
| Sunday | 257 | 111.2 | 80.7 | 0.0456 |

- Tests/day: mean=71, min=1, max=171
- IPs/day: mean=8

### May 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **122.8 ms** between the best hour (06:00, 100.7 ms) and the worst (03:00, 223.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (700 tests); quietest: 06:00 (1)
- Median RTT: best at 06:00 (100.7 ms), worst at 03:00 (223.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 706 | 115.1 | 66.7 | 0.0565 |
| Tuesday | 682 | 116.5 | 67.1 | 0.0607 |
| Wednesday | 654 | 113.0 | 67.8 | 0.0617 |
| Thursday | 641 | 112.8 | 59.9 | 0.0549 |
| Friday | 562 | 112.4 | 68.9 | 0.0512 |
| Saturday | 342 | 112.1 | 76.3 | 0.0511 |
| Sunday | 361 | 112.7 | 76.1 | 0.0527 |

- Tests/day: mean=107, min=19, max=228
- IPs/day: mean=9

### June 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **125.0 ms** between the best hour (05:00, 0.0 ms) and the worst (19:00, 125.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (654 tests); quietest: 05:00 (4)
- Median RTT: best at 05:00 (0.0 ms), worst at 19:00 (125.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 579 | 114.1 | 50.8 | 0.0582 |
| Tuesday | 649 | 114.3 | 50.1 | 0.0628 |
| Wednesday | 541 | 120.9 | 54.2 | 0.0680 |
| Thursday | 446 | 116.4 | 66.8 | 0.0629 |
| Friday | 377 | 113.5 | 72.2 | 0.0602 |
| Saturday | 334 | 114.0 | 73.0 | 0.0570 |
| Sunday | 352 | 116.2 | 71.7 | 0.0525 |

- Tests/day: mean=89, min=2, max=181
- IPs/day: mean=8

### July 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **126.5 ms** between the best hour (04:00, 0.0 ms) and the worst (07:00, 126.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (510 tests); quietest: 23:00 (1)
- Median RTT: best at 04:00 (0.0 ms), worst at 07:00 (126.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 540 | 114.7 | 64.4 | 0.0539 |
| Tuesday | 470 | 118.9 | 53.7 | 0.0614 |
| Wednesday | 383 | 112.7 | 56.9 | 0.0629 |
| Thursday | 382 | 114.8 | 64.1 | 0.0541 |
| Friday | 287 | 118.5 | 65.3 | 0.0482 |
| Saturday | 280 | 119.0 | 63.6 | 0.0325 |
| Sunday | 245 | 117.3 | 72.4 | 0.0525 |

- Tests/day: mean=68, min=3, max=162
- IPs/day: mean=9

### August 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **26.3 ms** between the best hour (02:00, 110.5 ms) and the worst (06:00, 136.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (138 tests); quietest: 06:00 (2)
- Median RTT: best at 02:00 (110.5 ms), worst at 06:00 (136.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 139 | 117.7 | 63.7 | 0.0513 |
| Tuesday | 92 | 113.7 | 73.7 | 0.0617 |
| Wednesday | 120 | 111.9 | 75.1 | 0.0571 |
| Thursday | 124 | 113.8 | 65.3 | 0.0543 |
| Friday | 118 | 113.5 | 74.1 | 0.0562 |
| Saturday | 93 | 115.3 | 75.6 | 0.0460 |
| Sunday | 80 | 121.0 | 75.9 | 0.0533 |

- Tests/day: mean=20, min=8, max=53
- IPs/day: mean=6

### September 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **118.8 ms** between the best hour (22:00, 0.2 ms) and the worst (04:00, 119.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (73 tests); quietest: 01:00 (2)
- Median RTT: best at 22:00 (0.2 ms), worst at 04:00 (119.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 102 | 113.5 | 59.8 | 0.0627 |
| Tuesday | 140 | 112.6 | 63.5 | 0.0732 |
| Wednesday | 105 | 112.6 | 53.7 | 0.0459 |
| Thursday | 122 | 112.3 | 61.8 | 0.0556 |
| Friday | 117 | 112.9 | 49.5 | 0.0477 |
| Saturday | 74 | 106.5 | 67.4 | 0.0565 |
| Sunday | 66 | 111.7 | 73.5 | 0.0500 |

- Tests/day: mean=23, min=1, max=42
- IPs/day: mean=7

### October 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **86.2 ms** between the best hour (15:00, 112.6 ms) and the worst (20:00, 198.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (112 tests); quietest: 01:00 (1)
- Median RTT: best at 15:00 (112.6 ms), worst at 20:00 (198.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 113 | 114.0 | 42.5 | 0.0679 |
| Tuesday | 110 | 114.7 | 41.4 | 0.0739 |
| Wednesday | 132 | 115.8 | 49.7 | 0.0640 |
| Thursday | 152 | 116.1 | 48.8 | 0.0697 |
| Friday | 125 | 114.2 | 45.4 | 0.0390 |
| Saturday | 68 | 115.4 | 70.6 | 0.0617 |
| Sunday | 68 | 118.0 | 47.5 | 0.0376 |

- Tests/day: mean=25, min=5, max=54
- IPs/day: mean=8

### November 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **113.6 ms** between the best hour (21:00, 3.0 ms) and the worst (07:00, 116.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (114 tests); quietest: 03:00 (1)
- Median RTT: best at 21:00 (3.0 ms), worst at 07:00 (116.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 136 | 110.4 | 39.8 | 0.0653 |
| Tuesday | 130 | 114.0 | 36.9 | 0.0585 |
| Wednesday | 114 | 114.0 | 43.6 | 0.0319 |
| Thursday | 110 | 113.5 | 35.8 | 0.0608 |
| Friday | 112 | 114.1 | 48.0 | 0.0456 |
| Saturday | 122 | 106.0 | 51.8 | 0.0421 |
| Sunday | 84 | 111.1 | 52.3 | 0.0203 |

- Tests/day: mean=27, min=13, max=57
- IPs/day: mean=9

### December 2025

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **28.9 ms** between the best hour (19:00, 109.2 ms) and the worst (01:00, 138.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (76 tests); quietest: 01:00 (2)
- Median RTT: best at 19:00 (109.2 ms), worst at 01:00 (138.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 89 | 115.9 | 63.6 | 0.0442 |
| Tuesday | 84 | 115.8 | 58.9 | 0.0548 |
| Wednesday | 65 | 116.0 | 47.5 | 0.0427 |
| Thursday | 63 | 115.5 | 45.5 | 0.0612 |
| Friday | 59 | 115.2 | 62.5 | 0.0184 |
| Saturday | 35 | 116.9 | 70.6 | 0.0148 |
| Sunday | 35 | 114.5 | 73.5 | 0.0368 |

- Tests/day: mean=13, min=1, max=28
- IPs/day: mean=6

### January 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

RTT variation across the day is modest (13.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (129 tests); quietest: 04:00 (1)
- Median RTT: best at 04:00 (106.5 ms), worst at 07:00 (119.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 99 | 115.5 | 48.9 | 0.0078 |
| Tuesday | 86 | 115.4 | 51.2 | 0.0312 |
| Wednesday | 119 | 113.7 | 37.9 | 0.0651 |
| Thursday | 107 | 114.2 | 64.5 | 0.0550 |
| Friday | 139 | 114.5 | 44.2 | 0.0367 |
| Saturday | 76 | 115.8 | 74.3 | 0.0001 |
| Sunday | 97 | 115.9 | 42.8 | 0.0302 |

- Tests/day: mean=23, min=1, max=42
- IPs/day: mean=9

### February 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **139.0 ms** between the best hour (05:00, 1.7 ms) and the worst (02:00, 140.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (141 tests); quietest: 02:00 (1)
- Median RTT: best at 05:00 (1.7 ms), worst at 02:00 (140.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 160 | 113.7 | 37.7 | 0.0464 |
| Tuesday | 163 | 112.6 | 56.2 | 0.0483 |
| Wednesday | 189 | 114.0 | 37.8 | 0.0528 |
| Thursday | 191 | 113.5 | 47.8 | 0.0478 |
| Friday | 145 | 112.6 | 43.0 | 0.0208 |
| Saturday | 84 | 113.5 | 73.6 | 0.0000 |
| Sunday | 98 | 112.2 | 59.9 | 0.0035 |

- Tests/day: mean=29, min=1, max=63
- IPs/day: mean=9

### March 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **113.5 ms** between the best hour (02:00, 0.6 ms) and the worst (10:00, 114.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (55 tests); quietest: 20:00 (2)
- Median RTT: best at 02:00 (0.6 ms), worst at 10:00 (114.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 113 | 111.8 | 78.0 | 0.0001 |
| Tuesday | 77 | 111.4 | 68.2 | 0.0000 |
| Wednesday | 29 | 107.8 | 182.4 | 0.0000 |
| Thursday | 30 | 108.8 | 181.0 | 0.0000 |
| Friday | 29 | 111.1 | 174.5 | 0.0000 |
| Saturday | 26 | 106.4 | 185.3 | 0.0000 |
| Sunday | 38 | 110.6 | 136.1 | 0.0000 |

- Tests/day: mean=10, min=1, max=51
- IPs/day: mean=4

### April 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **117.1 ms** between the best hour (06:00, 0.0 ms) and the worst (07:00, 117.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (45 tests); quietest: 01:00 (1)
- Median RTT: best at 06:00 (0.0 ms), worst at 07:00 (117.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 30 | 110.8 | 79.0 | 0.0000 |
| Tuesday | 51 | 114.5 | 173.6 | 0.0000 |
| Wednesday | 46 | 114.8 | 113.6 | 0.0001 |
| Thursday | 67 | 113.5 | 77.8 | 0.0003 |
| Friday | 21 | 102.5 | 109.2 | 0.0002 |
| Saturday | 30 | 113.5 | 106.3 | 0.0000 |
| Sunday | 35 | 111.1 | 188.7 | 0.0000 |

- Tests/day: mean=12, min=1, max=39
- IPs/day: mean=5

### May 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **118.9 ms** between the best hour (21:00, 0.2 ms) and the worst (07:00, 119.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (101 tests); quietest: 01:00 (1)
- Median RTT: best at 21:00 (0.2 ms), worst at 07:00 (119.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 125 | 113.9 | 63.5 | 0.0067 |
| Tuesday | 159 | 115.5 | 62.5 | 0.0238 |
| Wednesday | 153 | 116.4 | 65.0 | 0.0162 |
| Thursday | 128 | 116.0 | 98.1 | 0.0086 |
| Friday | 131 | 114.0 | 63.6 | 0.0006 |
| Saturday | 73 | 113.9 | 131.3 | 0.0005 |
| Sunday | 65 | 113.0 | 77.0 | 0.0002 |

- Tests/day: mean=25, min=2, max=72
- IPs/day: mean=10

### June 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

RTT variation across the day is modest (18.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (52 tests); quietest: 03:00 (2)
- Median RTT: best at 03:00 (106.8 ms), worst at 07:00 (125.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 89 | 116.7 | 70.9 | 0.0004 |
| Tuesday | 60 | 117.2 | 86.4 | 0.0005 |
| Wednesday | 50 | 115.5 | 129.0 | 0.0000 |
| Thursday | 23 | 113.4 | 144.4 | 0.0000 |
| Friday | 54 | 114.1 | 127.2 | 0.0009 |
| Saturday | 35 | 116.4 | 127.7 | 0.0000 |
| Sunday | 28 | 113.6 | 145.3 | 0.0000 |

- Tests/day: mean=12, min=3, max=23
- IPs/day: mean=6

### July 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

RTT variation across the day is modest (18.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (73 tests); quietest: 06:00 (1)
- Median RTT: best at 19:00 (110.0 ms), worst at 23:00 (128.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 78 | 115.7 | 123.4 | 0.0000 |
| Tuesday | 78 | 115.1 | 77.9 | 0.0004 |
| Wednesday | 88 | 112.9 | 78.5 | 0.0007 |
| Thursday | 87 | 114.2 | 118.7 | 0.0000 |
| Friday | 74 | 113.3 | 149.3 | 0.0000 |
| Saturday | 43 | 116.2 | 148.3 | 0.0000 |
| Sunday | 40 | 115.1 | 142.8 | 0.0000 |

- Tests/day: mean=14, min=2, max=26
- IPs/day: mean=7

### August 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

RTT variation across the day is modest (18.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (48 tests); quietest: 21:00 (1)
- Median RTT: best at 00:00 (108.3 ms), worst at 03:00 (127.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 61 | 110.4 | 77.9 | 0.0012 |
| Tuesday | 47 | 115.2 | 78.4 | 0.0014 |
| Wednesday | 49 | 112.3 | 47.5 | 0.0000 |
| Thursday | 42 | 109.9 | 42.6 | 0.0014 |
| Friday | 48 | 111.1 | 78.7 | 0.0003 |
| Saturday | 30 | 112.5 | 190.9 | 0.0003 |
| Sunday | 32 | 113.0 | 177.0 | 0.0000 |

- Tests/day: mean=9, min=1, max=19
- IPs/day: mean=5

### September 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

There is a pronounced diurnal RTT swing of **23.3 ms** between the best hour (16:00, 106.7 ms) and the worst (23:00, 130.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (95 tests); quietest: 23:00 (1)
- Median RTT: best at 16:00 (106.7 ms), worst at 23:00 (130.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 136 | 114.3 | 49.8 | 0.0035 |
| Tuesday | 112 | 115.0 | 57.4 | 0.0053 |
| Wednesday | 125 | 114.7 | 49.1 | 0.0335 |
| Thursday | 89 | 113.1 | 108.7 | 0.0000 |
| Friday | 116 | 113.7 | 67.2 | 0.0314 |
| Saturday | 57 | 116.5 | 149.0 | 0.0000 |
| Sunday | 58 | 116.0 | 77.8 | 0.0000 |

- Tests/day: mean=23, min=9, max=64
- IPs/day: mean=9

### October 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

RTT variation across the day is modest (17.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (131 tests); quietest: 23:00 (1)
- Median RTT: best at 17:00 (109.4 ms), worst at 05:00 (126.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 145 | 112.5 | 96.4 | 0.0000 |
| Tuesday | 167 | 113.6 | 76.5 | 0.0021 |
| Wednesday | 137 | 113.6 | 76.8 | 0.0000 |
| Thursday | 187 | 114.5 | 66.6 | 0.0092 |
| Friday | 160 | 114.5 | 68.0 | 0.0012 |
| Saturday | 82 | 111.2 | 182.0 | 0.0000 |
| Sunday | 53 | 111.9 | 184.4 | 0.0000 |

- Tests/day: mean=25, min=3, max=59
- IPs/day: mean=9

### November 2026

_Day-of-week and hour-of-day are in local time (America/Port_of_Spain)._

RTT variation across the day is modest (14.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (99 tests); quietest: 06:00 (10)
- Median RTT: best at 10:00 (111.8 ms), worst at 06:00 (126.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 120 | 114.4 | 71.1 | 0.0061 |
| Tuesday | 89 | 113.2 | 75.6 | 0.0026 |
| Wednesday | 88 | 112.5 | 92.0 | 0.0013 |
| Thursday | 91 | 116.4 | 78.2 | 0.0075 |
| Friday | 97 | 114.4 | 77.4 | 0.0008 |
| Saturday | 64 | 115.4 | 54.2 | 0.0000 |
| Sunday | 79 | 113.5 | 72.6 | 0.0000 |

- Tests/day: mean=18, min=1, max=32
- IPs/day: mean=8

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is high at 96.5%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 97.6% | 500 |
| bog05 | 95.4% | 571 |

The median detour ratio $\rho = 4.01$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.26, median=4.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.83 | 5.18 | 500 |
| bog05 | 3.88 | 3.38 | 571 |

Path stability is moderate: 75.0% of flows use a single AS path, with an average of 1.25 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 36
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 75.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 515 / 1,071 measurements have a reverse traceroute (48.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.5, reverse: 3.3

### February 2025

Reachability is high at 95.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 95.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 94.6% | 1,554 |
| bog05 | 95.5% | 1,550 |

The median detour ratio $\rho = 3.97$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.44, median=3.97
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.90 | 4.04 | 1,554 |
| bog05 | 3.99 | 3.90 | 1,550 |

Path stability is moderate: 77.8% of flows use a single AS path, with an average of 1.33 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 45
- Mean distinct AS paths per flow: 1.33
- Flows with a single stable path: 77.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,057 / 3,104 measurements have a reverse traceroute (34.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.4, reverse: 3.3

### March 2025

Reachability stands at 92.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 95.4% | 2,285 |
| bog05 | 89.6% | 2,141 |
| bvb1916 | 93.7% | 111 |

The median detour ratio $\rho = 4.06$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.05, median=4.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 5.42 | 4.17 | 2,285 |
| bog05 | 3.98 | 3.95 | 2,141 |
| bvb1916 | 18.17 | 17.47 | 111 |

Path stability is moderate: 77.6% of flows use a single AS path, with an average of 1.25 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 67
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 77.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,017 / 4,537 measurements have a reverse traceroute (22.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.3, reverse: 3.3

### April 2025

Reachability stands at 81.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 81.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 81.2% | 1,027 |
| bog05 | 83.0% | 1,205 |
| bvb1916 | 71.2% | 170 |

The median detour ratio $\rho = 4.27$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.18, median=4.27
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.55 | 4.87 | 1,027 |
| bog05 | 4.23 | 4.05 | 1,205 |
| bvb1916 | 17.81 | 17.49 | 170 |

Path stability is high: 94.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 52
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 418 / 2,402 measurements have a reverse traceroute (17.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.3, reverse: 3.2

### May 2025

Reachability is high at 98.5%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 98.7% | 1,873 |
| bog05 | 98.2% | 1,953 |
| bvb1916 | 99.2% | 119 |
| mao1916 | 100.0% | 3 |

The median detour ratio $\rho = 5.24$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.46, median=5.24
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.46 | 5.26 | 1,873 |
| bog05 | 4.76 | 4.69 | 1,953 |
| bvb1916 | 18.55 | 18.30 | 119 |
| mao1916 | 11.04 | 9.28 | 3 |

Path stability is high: 87.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 62
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 87.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 777 / 3,948 measurements have a reverse traceroute (19.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.2

### June 2025

Reachability is high at 95.9%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 95.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 133 |
| ams11 | 100.0% | 12 |
| ams54825 | 0.0% | 92 |
| bog02 | 99.5% | 1,374 |
| bog05 | 98.0% | 1,375 |
| bvb1916 | 97.7% | 128 |
| mao1916 | 97.6% | 164 |

The median detour ratio $\rho = 5.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 56.85$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=56.85, median=5.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 3.00 | 3.00 | 133 |
| ams11 | 3.00 | 3.00 | 12 |
| ams54825 | 1788.71 | 1712.11 | 92 |
| bog02 | 6.89 | 5.26 | 1,374 |
| bog05 | 5.93 | 6.22 | 1,375 |
| bvb1916 | 16.64 | 16.02 | 128 |
| mao1916 | 9.74 | 9.82 | 164 |

Path stability is high: 84.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 76
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 84.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 728 / 3,278 measurements have a reverse traceroute (22.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.3

### July 2025

Reachability is high at 95.4%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 95.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 47 |
| ams11 | 100.0% | 26 |
| ams54825 | 100.0% | 114 |
| bog02 | 96.9% | 1,008 |
| bog05 | 91.7% | 1,046 |
| bvb1916 | 100.0% | 183 |
| mao1916 | 99.4% | 163 |

The median detour ratio $\rho = 10.69$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.49, median=10.69
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 6.21 | 1.31 | 47 |
| ams11 | 1.31 | 1.31 | 26 |
| ams54825 | 161.17 | 215.95 | 114 |
| bog02 | 12.17 | 12.22 | 1,008 |
| bog05 | 4.30 | 3.90 | 1,046 |
| bvb1916 | 16.83 | 17.13 | 183 |
| mao1916 | 9.35 | 9.08 | 163 |

Path stability is moderate: 71.4% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 77
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 71.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 540 / 2,587 measurements have a reverse traceroute (20.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.4

### August 2025

Reachability stands at 92.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 97.1% | 314 |
| bog05 | 85.8% | 344 |
| bvb1916 | 98.5% | 65 |
| mao1916 | 95.3% | 43 |

The median detour ratio $\rho = 8.11$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.43, median=8.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 11.31 | 12.03 | 314 |
| bog05 | 4.14 | 3.88 | 344 |
| bvb1916 | 16.63 | 15.95 | 65 |
| mao1916 | 9.32 | 9.25 | 43 |

Path stability is moderate: 58.8% of flows use a single AS path, with an average of 1.65 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 34
- Mean distinct AS paths per flow: 1.65
- Flows with a single stable path: 58.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 156 / 766 measurements have a reverse traceroute (20.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.6

### September 2025

Reachability is high at 97.2%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 97.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 7 |
| ams11 | 100.0% | 7 |
| ams54825 | 100.0% | 40 |
| bog02 | 99.2% | 256 |
| bog05 | 93.4% | 257 |
| bvb1916 | 95.2% | 21 |
| mao1916 | 100.0% | 20 |
| mia02 | 100.0% | 38 |
| mia04 | 100.0% | 48 |
| mia05 | 100.0% | 32 |

The median detour ratio $\rho = 6.02$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 19.40$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=19.40, median=6.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.44 | 1.44 | 7 |
| ams11 | 1.44 | 1.44 | 7 |
| ams54825 | 234.06 | 305.11 | 40 |
| bog02 | 8.75 | 11.51 | 256 |
| bog05 | 6.28 | 6.19 | 257 |
| bvb1916 | 17.65 | 18.60 | 21 |
| mao1916 | 9.46 | 9.23 | 20 |
| mia02 | 2.94 | 2.95 | 38 |
| mia04 | 2.94 | 2.94 | 48 |
| mia05 | 1.01 | 1.01 | 32 |

Path stability is moderate: 76.9% of flows use a single AS path, with an average of 1.26 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 39
- Mean distinct AS paths per flow: 1.26
- Flows with a single stable path: 76.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 138 / 726 measurements have a reverse traceroute (19.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.3

### October 2025

Reachability is high at 96.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 98.5% | 323 |
| bog05 | 94.6% | 331 |
| bvb1916 | 96.7% | 61 |
| mao1916 | 100.0% | 53 |

The median detour ratio $\rho = 5.34$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.55, median=5.34
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 8.73 | 11.52 | 323 |
| bog05 | 4.38 | 3.95 | 331 |
| bvb1916 | 16.83 | 16.59 | 61 |
| mao1916 | 9.53 | 9.86 | 53 |

Path stability is moderate: 65.2% of flows use a single AS path, with an average of 1.39 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 46
- Mean distinct AS paths per flow: 1.39
- Flows with a single stable path: 65.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 152 / 768 measurements have a reverse traceroute (19.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.3, reverse: 3.3

### November 2025

Reachability stands at 91.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 91.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 92.1% | 278 |
| bog05 | 84.8% | 309 |
| bvb1916 | 97.4% | 39 |
| mao1916 | 100.0% | 24 |
| mex01 | 100.0% | 81 |
| mex04 | 100.0% | 77 |

The median detour ratio $\rho = 5.35$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 20.40$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=20.40, median=5.35
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 9.33 | 11.51 | 278 |
| bog05 | 4.54 | 3.95 | 309 |
| bvb1916 | 18.18 | 17.79 | 39 |
| mao1916 | 10.50 | 10.41 | 24 |
| mex01 | 71.93 | 71.89 | 81 |
| mex04 | 74.06 | 71.31 | 77 |

Path stability is moderate: 67.4% of flows use a single AS path, with an average of 1.44 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 43
- Mean distinct AS paths per flow: 1.44
- Flows with a single stable path: 67.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 156 / 808 measurements have a reverse traceroute (19.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 3.2

### December 2025

Reachability stands at 92.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 95.1% | 184 |
| bog05 | 89.9% | 208 |
| bvb1916 | 96.7% | 30 |
| mao1916 | 60.0% | 5 |
| mcp1916 | 100.0% | 3 |

The median detour ratio $\rho = 5.33$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.34$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.34, median=5.33
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 11.20 | 12.13 | 184 |
| bog05 | 4.49 | 3.95 | 208 |
| bvb1916 | 17.26 | 16.58 | 30 |
| mao1916 | 9.32 | 8.88 | 5 |
| mcp1916 | 9.32 | 9.31 | 3 |

Path stability is high: 88.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 35
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 88.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 92 / 430 measurements have a reverse traceroute (21.4%)

### January 2026

Reachability stands at 90.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 90.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 89.9% | 277 |
| bog05 | 86.4% | 308 |
| bvb1916 | 100.0% | 77 |
| mao1916 | 98.0% | 50 |
| mcp1916 | 100.0% | 10 |
| mia04 | 0.0% | 1 |

The median detour ratio $\rho = 5.32$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.95, median=5.32
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.88 | 5.32 | 277 |
| bog05 | 4.14 | 3.80 | 308 |
| bvb1916 | 16.70 | 15.88 | 77 |
| mao1916 | 9.25 | 9.39 | 50 |
| mcp1916 | 9.51 | 9.32 | 10 |
| mia04 | 1.08 | 1.08 | 1 |

Path stability is moderate: 74.2% of flows use a single AS path, with an average of 1.27 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 66
- Mean distinct AS paths per flow: 1.27
- Flows with a single stable path: 74.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 114 / 723 measurements have a reverse traceroute (15.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.4

### February 2026

Reachability stands at 80.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 80.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 29 |
| ams11 | 100.0% | 1 |
| ams15830 | 0.0% | 33 |
| ams396982 | 0.0% | 46 |
| bog02 | 87.5% | 448 |
| bog05 | 83.5% | 388 |
| bvb1916 | 95.5% | 44 |
| mao1916 | 97.6% | 41 |

The median detour ratio $\rho = 4.08$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 51.45$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=51.45, median=4.08
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.01 | 1.00 | 29 |
| ams11 | 121.71 | 121.71 | 1 |
| ams15830 | 1353.13 | 1350.16 | 33 |
| ams396982 | 77.76 | 121.62 | 46 |
| bog02 | 4.20 | 3.97 | 448 |
| bog05 | 4.19 | 3.92 | 388 |
| bvb1916 | 16.53 | 16.04 | 44 |
| mao1916 | 9.17 | 10.13 | 41 |

Path stability is moderate: 65.1% of flows use a single AS path, with an average of 1.41 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 63
- Mean distinct AS paths per flow: 1.41
- Flows with a single stable path: 65.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,030 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability stands at 83.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 83.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 93.1% | 159 |
| bog05 | 78.7% | 136 |
| bvb1916 | 100.0% | 15 |
| mao1916 | 100.0% | 17 |
| mia02 | 0.0% | 8 |
| mia04 | 0.0% | 4 |
| mia05 | 0.0% | 3 |

The median detour ratio $\rho = 3.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.33, median=3.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.67 | 3.41 | 159 |
| bog05 | 3.57 | 3.27 | 136 |
| bvb1916 | 15.86 | 15.43 | 15 |
| mao1916 | 8.94 | 8.43 | 17 |
| mia02 | 1.01 | 1.01 | 8 |
| mia04 | 1.00 | 1.00 | 4 |
| mia05 | 2.98 | 2.99 | 3 |

Path stability is high: 84.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.28. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 25
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 84.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 342 measurements have a reverse traceroute (0.6%)

### April 2026

Reachability stands at 80.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 80.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 99.0% | 101 |
| bog05 | 88.5% | 130 |
| bvb1916 | 100.0% | 8 |
| mao1916 | 100.0% | 3 |
| mia02 | 0.0% | 12 |
| mia04 | 0.0% | 9 |
| mia05 | 0.0% | 17 |

The median detour ratio $\rho = 3.34$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.13, median=3.34
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.06 | 3.38 | 101 |
| bog05 | 3.88 | 3.31 | 130 |
| bvb1916 | 16.07 | 15.15 | 8 |
| mao1916 | 8.84 | 8.19 | 3 |
| mia02 | 1.03 | 1.03 | 12 |
| mia04 | 1.03 | 1.03 | 9 |
| mia05 | 3.91 | 2.99 | 17 |

Path stability is moderate: 75.0% of flows use a single AS path, with an average of 1.28 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 32
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 75.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 62 / 280 measurements have a reverse traceroute (22.1%)

### May 2026

Reachability stands at 76.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 76.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 84.8% | 322 |
| bog05 | 88.0% | 308 |
| bvb1916 | 98.1% | 54 |
| mao1916 | 100.0% | 41 |
| mia02 | 0.0% | 38 |
| mia04 | 0.0% | 36 |
| mia05 | 0.0% | 35 |

The median detour ratio $\rho = 3.87$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.94, median=3.87
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.99 | 3.50 | 322 |
| bog05 | 4.14 | 3.87 | 308 |
| bvb1916 | 17.48 | 18.63 | 54 |
| mao1916 | 9.80 | 10.17 | 41 |
| mia02 | 1.03 | 1.03 | 38 |
| mia04 | 1.03 | 1.03 | 36 |
| mia05 | 3.99 | 4.92 | 35 |

Path stability is high: 84.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.20. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 70
- Mean distinct AS paths per flow: 1.20
- Flows with a single stable path: 84.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 163 / 834 measurements have a reverse traceroute (19.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.6

### June 2026

Reachability stands at 94.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 94.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 88.0% | 75 |
| bog05 | 95.4% | 239 |
| bvb1916 | 100.0% | 19 |
| mao1916 | 100.0% | 6 |

The median detour ratio $\rho = 3.95$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.86, median=3.95
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.28 | 3.89 | 75 |
| bog05 | 4.03 | 3.89 | 239 |
| bvb1916 | 16.26 | 15.90 | 19 |
| mao1916 | 9.16 | 9.09 | 6 |

Path stability is moderate: 63.3% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 30
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 63.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 116 / 339 measurements have a reverse traceroute (34.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.4

### July 2026

Reachability stands at 89.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 80.8% | 99 |
| bog05 | 92.5% | 332 |
| bvb1916 | 83.3% | 24 |
| mao1916 | 84.8% | 33 |

The median detour ratio $\rho = 3.46$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.90, median=3.46
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.79 | 4.00 | 99 |
| bog05 | 3.79 | 3.44 | 332 |
| bvb1916 | 15.32 | 15.96 | 24 |
| mao1916 | 8.81 | 8.71 | 33 |

Path stability is moderate: 64.9% of flows use a single AS path, with an average of 1.41 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 37
- Mean distinct AS paths per flow: 1.41
- Flows with a single stable path: 64.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 150 / 488 measurements have a reverse traceroute (30.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.2

### August 2026

Reachability stands at 93.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 89.2% | 120 |
| bog05 | 97.8% | 135 |
| bvb1916 | 91.7% | 24 |
| mao1916 | 96.7% | 30 |

The median detour ratio $\rho = 4.02$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.48, median=4.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.03 | 4.01 | 120 |
| bog05 | 4.06 | 3.98 | 135 |
| bvb1916 | 7.76 | 7.28 | 24 |
| mao1916 | 5.51 | 4.53 | 30 |

Path stability is high: 81.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.26. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 27
- Mean distinct AS paths per flow: 1.26
- Flows with a single stable path: 81.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 178 / 309 measurements have a reverse traceroute (57.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.2

### September 2026

Reachability is high at 96.2%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 96.5% | 315 |
| bog05 | 94.6% | 276 |
| bvb1916 | 100.0% | 46 |
| mao1916 | 100.0% | 54 |
| mcp1916 | 100.0% | 2 |

The median detour ratio $\rho = 4.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.31, median=4.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.38 | 4.02 | 315 |
| bog05 | 4.15 | 3.50 | 276 |
| bvb1916 | 14.67 | 15.73 | 46 |
| mao1916 | 8.55 | 7.58 | 54 |
| mcp1916 | 8.81 | 8.81 | 2 |

Path stability is high: 84.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.21. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 57
- Mean distinct AS paths per flow: 1.21
- Flows with a single stable path: 84.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 343 / 693 measurements have a reverse traceroute (49.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.3, reverse: 3.4

### October 2026

Reachability stands at 92.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 95.0% | 397 |
| bog05 | 88.6% | 414 |
| bvb1916 | 100.0% | 61 |
| mao1916 | 100.0% | 59 |

The median detour ratio $\rho = 3.92$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.44, median=3.92
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.51 | 3.94 | 397 |
| bog05 | 4.01 | 3.47 | 414 |
| bvb1916 | 16.49 | 16.16 | 61 |
| mao1916 | 10.27 | 10.94 | 59 |

Path stability is high: 80.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.20. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 55
- Mean distinct AS paths per flow: 1.20
- Flows with a single stable path: 80.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 460 / 931 measurements have a reverse traceroute (49.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.3

### November 2026

Reachability stands at 94.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 94.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 93.2% | 249 |
| bog05 | 93.3% | 254 |
| bvb1916 | 100.0% | 59 |
| mao1916 | 98.5% | 66 |

The median detour ratio $\rho = 3.95$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.64, median=3.95
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.12 | 3.58 | 249 |
| bog05 | 4.05 | 3.48 | 254 |
| bvb1916 | 8.33 | 7.37 | 59 |
| mao1916 | 5.53 | 4.57 | 66 |

Path stability is moderate: 54.2% of flows use a single AS path, with an average of 1.48 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 48
- Mean distinct AS paths per flow: 1.48
- Flows with a single stable path: 54.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 285 / 628 measurements have a reverse traceroute (45.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.5

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS27665**, adding a mean of **14.9 ms** per traceroute (13.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 14.9 | 4.9 | 13.0% | 845 |
| [AS23520](https://asrank.caida.org/asns/23520) | 25.8 | 17.6 | 22.4% | 845 |
| [AS6762](https://asrank.caida.org/asns/6762) | 82.3 | 70.6 | 73.6% | 571 |
| [AS12956](https://asrank.caida.org/asns/12956) | 77.0 | 66.3 | 62.7% | 500 |
| [AS1299](https://asrank.caida.org/asns/1299) | 27.0 | 30.8 | 23.6% | 422 |
| [AS174](https://asrank.caida.org/asns/174) | 59.7 | 67.9 | 43.6% | 315 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.1 | 0.0 | 0.1% | 204 |
| [AS6830](https://asrank.caida.org/asns/6830) | 3.3 | 0.0 | 2.8% | 45 |
| [AS3257](https://asrank.caida.org/asns/3257) | 32.3 | 31.4 | 20.8% | 15 |
| [AS27800](https://asrank.caida.org/asns/27800) | 0.0 | 0.0 | 0.0% | 15 |

By country, **US** contributes the most to RTT with a mean of 13.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.5 | 2.7 | 5,372 |
| CO | 35.3 | 53.0 | 1,884 |
| TT | 8.1 | 0.8 | 1,548 |
| ES | 0.5 | 0.0 | 218 |
| PR | 1.5 | 0.0 | 160 |

### February 2025

The single largest RTT contributor is **AS27665**, adding a mean of **12.2 ms** per traceroute (10.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 12.2 | 4.3 | 10.7% | 2,437 |
| [AS23520](https://asrank.caida.org/asns/23520) | 25.5 | 18.6 | 22.9% | 2,437 |
| [AS12956](https://asrank.caida.org/asns/12956) | 65.3 | 59.4 | 56.8% | 1,554 |
| [AS6762](https://asrank.caida.org/asns/6762) | 88.9 | 91.6 | 79.1% | 1,550 |
| [AS1299](https://asrank.caida.org/asns/1299) | 23.2 | 23.9 | 20.9% | 1,292 |
| [AS174](https://asrank.caida.org/asns/174) | 73.0 | 69.1 | 57.0% | 597 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.3 | 0.0 | 0.3% | 553 |
| [AS6830](https://asrank.caida.org/asns/6830) | 4.1 | 0.0 | 3.4% | 103 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 101 |
| [AS3257](https://asrank.caida.org/asns/3257) | 27.3 | 33.0 | 17.1% | 10 |

By country, **US** contributes the most to RTT with a mean of 12.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.1 | 1.9 | 14,847 |
| CO | 30.4 | 16.8 | 6,465 |
| TT | 6.7 | 0.4 | 4,464 |
| PR | 2.1 | 0.2 | 416 |
| ES | 0.3 | 0.0 | 214 |

### March 2025

The single largest RTT contributor is **AS27665**, adding a mean of **8.4 ms** per traceroute (7.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS27665](https://asrank.caida.org/asns/27665) | 8.4 | 4.7 | 7.6% | 2,831 |
| [AS23520](https://asrank.caida.org/asns/23520) | 20.0 | 14.4 | 18.0% | 2,831 |
| [AS12956](https://asrank.caida.org/asns/12956) | 65.5 | 60.6 | 58.5% | 2,285 |
| [AS6762](https://asrank.caida.org/asns/6762) | 87.9 | 87.2 | 77.8% | 2,145 |
| [AS1299](https://asrank.caida.org/asns/1299) | 25.1 | 24.9 | 23.2% | 1,740 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.3 | 0.0 | 0.3% | 1,207 |
| [AS174](https://asrank.caida.org/asns/174) | 67.3 | 66.2 | 53.2% | 1,073 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 319 |
| [AS701](https://asrank.caida.org/asns/701) | 3.8 | 1.8 | 3.4% | 222 |
| [AS1916](https://asrank.caida.org/asns/1916) | 4.2 | 0.4 | 2.0% | 111 |

By country, **US** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.9 | 2.2 | 21,469 |
| CO | 31.2 | 51.3 | 8,542 |
| TT | 3.6 | 0.0 | 6,707 |
| BR | 26.2 | 13.3 | 599 |
| CW | 2.3 | 0.4 | 472 |
| ES | 0.3 | 0.0 | 418 |
| PR | 1.7 | 0.3 | 154 |
| us | 5.9 | 4.6 | 7 |

### April 2025

The single largest RTT contributor is **AS23520**, adding a mean of **18.6 ms** per traceroute (16.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 18.6 | 7.4 | 16.5% | 1,594 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6.2 | 4.3 | 5.3% | 1,594 |
| [AS6762](https://asrank.caida.org/asns/6762) | 84.1 | 74.6 | 73.9% | 1,220 |
| [AS12956](https://asrank.caida.org/asns/12956) | 63.2 | 57.5 | 55.9% | 1,028 |
| [AS1299](https://asrank.caida.org/asns/1299) | 26.3 | 37.1 | 24.4% | 1,007 |
| [AS174](https://asrank.caida.org/asns/174) | 78.6 | 66.5 | 56.5% | 795 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.2 | 0.0 | 0.2% | 682 |
| [AS1916](https://asrank.caida.org/asns/1916) | 6.0 | 0.4 | 2.9% | 170 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 94 |
| [AS2914](https://asrank.caida.org/asns/2914) | 7.0 | 4.9 | 3.2% | 16 |

By country, **US** contributes the most to RTT with a mean of 12.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.1 | 2.1 | 12,382 |
| TT | 2.5 | 0.0 | 4,109 |
| CO | 34.0 | 52.5 | 3,983 |
| BR | 32.3 | 28.9 | 827 |
| CL | 3.8 | 0.6 | 270 |
| ES | 0.5 | 0.2 | 231 |
| CW | 0.9 | 0.4 | 23 |
| us | 7.0 | 4.9 | 16 |

### May 2025

The single largest RTT contributor is **AS174**, adding a mean of **83.6 ms** per traceroute (63.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 83.6 | 66.3 | 63.0% | 2,086 |
| [AS23520](https://asrank.caida.org/asns/23520) | 16.8 | 4.9 | 15.3% | 2,040 |
| [AS27665](https://asrank.caida.org/asns/27665) | 38.3 | 3.5 | 33.3% | 2,040 |
| [AS6762](https://asrank.caida.org/asns/6762) | 90.3 | 89.1 | 78.0% | 1,947 |
| [AS12956](https://asrank.caida.org/asns/12956) | 64.4 | 61.7 | 55.6% | 1,873 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.2 | 0.0 | 0.2% | 1,702 |
| [AS1299](https://asrank.caida.org/asns/1299) | 29.8 | 40.0 | 28.0% | 760 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 140 |
| [AS1916](https://asrank.caida.org/asns/1916) | 8.1 | 0.4 | 3.8% | 122 |
| [AS27800](https://asrank.caida.org/asns/27800) | 2.4 | 0.0 | 1.9% | 78 |

By country, **US** contributes the most to RTT with a mean of 14.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.3 | 3.6 | 20,962 |
| CO | 31.3 | 51.3 | 7,096 |
| TT | 12.4 | 0.0 | 6,341 |
| CL | 5.3 | 1.2 | 817 |
| BR | 30.5 | 19.8 | 592 |
| CW | 2.9 | 3.1 | 129 |
| IT | 35.9 | 41.2 | 107 |
| ES | 0.7 | 0.5 | 85 |

### June 2025

The single largest RTT contributor is **AS174**, adding a mean of **73.0 ms** per traceroute (56.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 73.0 | 63.4 | 56.5% | 1,673 |
| [AS23520](https://asrank.caida.org/asns/23520) | 22.0 | 17.5 | 18.6% | 1,618 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6.0 | 4.0 | 5.0% | 1,618 |
| [AS6762](https://asrank.caida.org/asns/6762) | 84.2 | 74.2 | 72.5% | 1,375 |
| [AS12956](https://asrank.caida.org/asns/12956) | 63.5 | 61.3 | 55.6% | 1,374 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.3 | 0.0 | 0.3% | 1,271 |
| [AS1299](https://asrank.caida.org/asns/1299) | 26.6 | 25.1 | 25.9% | 667 |
| [AS1916](https://asrank.caida.org/asns/1916) | 10.7 | 0.5 | 5.5% | 292 |
| [AS27800](https://asrank.caida.org/asns/27800) | 5.3 | 2.2 | 3.8% | 146 |
| [AS212238](https://asrank.caida.org/asns/212238) | 0.0 | 0.0 | 0.0% | 116 |

By country, **US** contributes the most to RTT with a mean of 17.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 17.2 | 4.9 | 17,768 |
| TT | 2.0 | 0.0 | 5,388 |
| CO | 26.4 | 13.6 | 3,002 |
| BR | 25.7 | 12.0 | 1,696 |
| NL | 0.3 | 0.0 | 648 |
| ES | 0.5 | 0.1 | 401 |
| JM | 9.5 | 9.9 | 153 |
| CW | 9.1 | 2.9 | 142 |

### July 2025

The single largest RTT contributor is **AS23520**, adding a mean of **16.3 ms** per traceroute (12.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 16.3 | 3.9 | 12.4% | 1,333 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6.9 | 5.5 | 5.7% | 1,302 |
| [AS174](https://asrank.caida.org/asns/174) | 64.8 | 61.7 | 47.9% | 1,153 |
| [AS6762](https://asrank.caida.org/asns/6762) | 92.6 | 103.3 | 79.1% | 1,046 |
| [AS12956](https://asrank.caida.org/asns/12956) | 65.4 | 61.2 | 56.2% | 1,008 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.3 | 0.0 | 0.2% | 858 |
| [AS1299](https://asrank.caida.org/asns/1299) | 34.5 | 41.1 | 32.5% | 348 |
| [AS1916](https://asrank.caida.org/asns/1916) | 9.6 | 0.4 | 5.0% | 346 |
| [AS27800](https://asrank.caida.org/asns/27800) | 4.4 | 0.0 | 2.6% | 177 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.2 | 1.2 | 71.4% | 167 |

By country, **US** contributes the most to RTT with a mean of 17.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 17.7 | 6.1 | 11,956 |
| TT | 2.4 | 0.0 | 4,234 |
| BR | 25.8 | 13.2 | 1,908 |
| CO | 47.2 | 53.7 | 1,332 |
| ES | 2.0 | 0.0 | 1,037 |
| NL | 0.5 | 0.3 | 606 |
| PR | 8.1 | 0.4 | 272 |
| CW | 8.0 | 2.8 | 265 |

### August 2025

The single largest RTT contributor is **AS23520**, adding a mean of **18.2 ms** per traceroute (14.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 18.2 | 4.7 | 14.3% | 450 |
| [AS174](https://asrank.caida.org/asns/174) | 58.2 | 56.8 | 45.3% | 370 |
| [AS6762](https://asrank.caida.org/asns/6762) | 87.8 | 94.8 | 76.5% | 354 |
| [AS27665](https://asrank.caida.org/asns/27665) | 5.6 | 4.1 | 4.8% | 343 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.6 | 0.0 | 0.4% | 315 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.8 | 57.8 | 54.1% | 314 |
| [AS1916](https://asrank.caida.org/asns/1916) | 8.3 | 0.7 | 4.3% | 98 |
| [AS6830](https://asrank.caida.org/asns/6830) | 18.1 | 2.5 | 16.4% | 86 |
| [AS27800](https://asrank.caida.org/asns/27800) | 5.0 | 0.0 | 3.9% | 59 |
| [AS33576](https://asrank.caida.org/asns/33576) | 59.0 | 68.8 | 40.0% | 49 |

By country, **US** contributes the most to RTT with a mean of 14.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.1 | 3.6 | 3,108 |
| TT | 1.9 | 0.0 | 1,261 |
| CO | 50.2 | 56.4 | 774 |
| BR | 23.7 | 7.5 | 622 |
| ES | 2.1 | 0.0 | 320 |
| CW | 5.9 | 3.2 | 163 |
| PR | 10.8 | 3.3 | 107 |
| JM | 24.5 | 22.6 | 24 |

### September 2025

The single largest RTT contributor is **AS174**, adding a mean of **62.0 ms** per traceroute (537.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 62.0 | 56.8 | 537.1% | 418 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.5 | 0.0 | 0.3% | 271 |
| [AS6762](https://asrank.caida.org/asns/6762) | 85.9 | 74.0 | 73.9% | 257 |
| [AS12956](https://asrank.caida.org/asns/12956) | 63.2 | 59.1 | 56.2% | 256 |
| [AS23520](https://asrank.caida.org/asns/23520) | 8.5 | 1.5 | 6.4% | 251 |
| [AS27665](https://asrank.caida.org/asns/27665) | 20.8 | 6.2 | 18.7% | 251 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.0 | 0.0 | 0.0% | 103 |
| [AS1299](https://asrank.caida.org/asns/1299) | 21.3 | 0.3 | 44.3% | 57 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.1 | 1.2 | 62.5% | 48 |
| [AS3257](https://asrank.caida.org/asns/3257) | 2.2 | 0.2 | 125.2% | 44 |

By country, **US** contributes the most to RTT with a mean of 15.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.1 | 3.2 | 3,527 |
| TT | 5.5 | 0.0 | 999 |
| CO | 31.2 | 52.3 | 468 |
| BR | 26.3 | 14.5 | 224 |
| NL | 0.5 | 0.3 | 157 |
| ES | 1.3 | 0.0 | 152 |
| CW | 3.7 | 0.7 | 119 |
| CZ | 0.1 | 0.0 | 73 |

### October 2025

The single largest RTT contributor is **AS174**, adding a mean of **66.6 ms** per traceroute (53.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 66.6 | 60.7 | 53.5% | 480 |
| [AS23520](https://asrank.caida.org/asns/23520) | 12.8 | 2.6 | 8.7% | 396 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6.4 | 5.5 | 5.4% | 392 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.8 | 0.0 | 0.5% | 341 |
| [AS6762](https://asrank.caida.org/asns/6762) | 87.9 | 75.2 | 75.8% | 331 |
| [AS12956](https://asrank.caida.org/asns/12956) | 63.1 | 58.5 | 56.4% | 322 |
| [AS1299](https://asrank.caida.org/asns/1299) | 44.0 | 44.3 | 40.4% | 87 |
| [AS1916](https://asrank.caida.org/asns/1916) | 19.6 | 3.4 | 9.7% | 73 |
| [AS33576](https://asrank.caida.org/asns/33576) | 50.5 | 54.7 | 33.0% | 12 |
| [AS6461](https://asrank.caida.org/asns/6461) | 10.8 | 2.2 | 6.4% | 12 |

By country, **US** contributes the most to RTT with a mean of 12.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.4 | 2.9 | 4,063 |
| TT | 2.1 | 0.0 | 1,304 |
| CO | 44.6 | 54.0 | 847 |
| BR | 23.8 | 12.9 | 730 |
| CW | 8.4 | 0.8 | 288 |
| ES | 1.2 | 0.0 | 191 |
| JM | 17.2 | 15.2 | 11 |
| us | 0.1 | 0.1 | 1 |

### November 2025

The single largest RTT contributor is **AS174**, adding a mean of **53.3 ms** per traceroute (69.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 53.3 | 62.1 | 69.8% | 361 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.5 | 3.1 | 11.9% | 316 |
| [AS6762](https://asrank.caida.org/asns/6762) | 102.6 | 77.4 | 87.3% | 310 |
| [AS27665](https://asrank.caida.org/asns/27665) | 7.7 | 6.3 | 6.4% | 308 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.1 | 57.5 | 53.7% | 278 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.8 | 0.0 | 0.5% | 253 |
| [AS396356](https://asrank.caida.org/asns/396356) | 0.0 | 0.0 | 0.0% | 139 |
| [AS1299](https://asrank.caida.org/asns/1299) | 39.2 | 42.2 | 36.9% | 112 |
| [AS32098](https://asrank.caida.org/asns/32098) | 17.1 | 5.6 | 488.5% | 73 |
| [AS1916](https://asrank.caida.org/asns/1916) | 44.9 | 32.1 | 20.8% | 45 |

By country, **US** contributes the most to RTT with a mean of 13.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.0 | 3.4 | 3,221 |
| MX | 2.2 | 0.2 | 1,077 |
| TT | 2.5 | 0.0 | 1,075 |
| CO | 43.9 | 54.4 | 801 |
| BR | 31.8 | 18.7 | 331 |
| ES | 1.0 | 0.0 | 180 |
| CW | 8.2 | 2.6 | 115 |
| PR | 5.4 | 0.3 | 74 |

### December 2025

The single largest RTT contributor is **AS23520**, adding a mean of **9.7 ms** per traceroute (7.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 9.7 | 2.5 | 7.5% | 224 |
| [AS6762](https://asrank.caida.org/asns/6762) | 102.0 | 101.6 | 85.1% | 208 |
| [AS27665](https://asrank.caida.org/asns/27665) | 38.1 | 8.2 | 33.3% | 189 |
| [AS12956](https://asrank.caida.org/asns/12956) | 65.8 | 59.6 | 56.4% | 184 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.8 | 0.0 | 0.5% | 166 |
| [AS174](https://asrank.caida.org/asns/174) | 61.1 | 64.1 | 48.1% | 152 |
| [AS1299](https://asrank.caida.org/asns/1299) | 40.9 | 42.3 | 37.1% | 98 |
| [AS33576](https://asrank.caida.org/asns/33576) | 48.3 | 54.4 | 33.9% | 48 |
| [AS27800](https://asrank.caida.org/asns/27800) | 6.6 | 0.0 | 3.6% | 47 |
| [AS3257](https://asrank.caida.org/asns/3257) | 382.8 | 22.1 | 306.9% | 31 |

By country, **US** contributes the most to RTT with a mean of 17.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 17.7 | 2.8 | 2,211 |
| TT | 9.7 | 0.0 | 792 |
| CO | 51.1 | 56.2 | 445 |
| BR | 21.6 | 9.6 | 250 |
| ES | 4.2 | 0.1 | 158 |
| CW | 4.6 | 0.6 | 107 |
| PR | 2.0 | 0.7 | 28 |
| MX | 17.0 | 17.5 | 19 |

### January 2026

The single largest RTT contributor is **AS23520**, adding a mean of **17.4 ms** per traceroute (12.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 17.4 | 4.6 | 12.8% | 404 |
| [AS5639](https://asrank.caida.org/asns/5639) | 1.0 | 0.0 | 0.6% | 356 |
| [AS174](https://asrank.caida.org/asns/174) | 58.7 | 62.4 | 42.8% | 341 |
| [AS6762](https://asrank.caida.org/asns/6762) | 88.8 | 74.9 | 72.4% | 310 |
| [AS27665](https://asrank.caida.org/asns/27665) | 13.3 | 8.3 | 11.1% | 298 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.2 | 57.4 | 54.2% | 276 |
| [AS1299](https://asrank.caida.org/asns/1299) | 38.1 | 43.3 | 35.5% | 156 |
| [AS1916](https://asrank.caida.org/asns/1916) | 6.7 | 0.9 | 3.6% | 93 |
| [AS2914](https://asrank.caida.org/asns/2914) | 62.6 | 0.6 | 59.3% | 9 |
| [AS264811](https://asrank.caida.org/asns/264811) | 0.0 | 0.0 | 0.0% | 4 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 2.5 | 3,591 |
| TT | 3.2 | 0.0 | 1,364 |
| CO | 42.0 | 53.7 | 848 |
| BR | 24.3 | 11.7 | 777 |
| CW | 8.8 | 1.7 | 202 |
| ES | 0.9 | 0.0 | 90 |
| KN | 16.9 | 17.1 | 12 |
| DO | 3.1 | 3.3 | 9 |

### February 2026

The single largest RTT contributor is **AS174**, adding a mean of **59.4 ms** per traceroute (48.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 59.4 | 60.6 | 48.9% | 536 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.9 | 0.0 | 0.6% | 460 |
| [AS12956](https://asrank.caida.org/asns/12956) | 61.8 | 55.9 | 56.1% | 447 |
| [AS23520](https://asrank.caida.org/asns/23520) | 13.4 | 2.5 | 10.7% | 439 |
| [AS6762](https://asrank.caida.org/asns/6762) | 80.6 | 72.4 | 66.8% | 387 |
| [AS27665](https://asrank.caida.org/asns/27665) | 7.9 | 5.7 | 6.8% | 289 |
| [AS1299](https://asrank.caida.org/asns/1299) | 36.9 | 44.8 | 34.4% | 86 |
| [AS1916](https://asrank.caida.org/asns/1916) | 12.8 | 1.0 | 6.7% | 65 |
| [AS27800](https://asrank.caida.org/asns/27800) | 6.9 | 0.0 | 6.1% | 45 |
| [AS33576](https://asrank.caida.org/asns/33576) | 42.6 | 47.5 | 29.7% | 43 |

By country, **US** contributes the most to RTT with a mean of 11.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.2 | 2.0 | 4,866 |
| TT | 2.1 | 0.0 | 1,418 |
| CO | 35.2 | 53.0 | 1,371 |
| BR | 24.1 | 9.5 | 475 |
| CW | 6.7 | 0.2 | 207 |
| NL | 1.2 | 0.2 | 203 |
| GB | 0.4 | 0.0 | 132 |
| CZ | 0.8 | 0.0 | 30 |

### March 2026

The single largest RTT contributor is **AS23520**, adding a mean of **12.9 ms** per traceroute (10.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 12.9 | 2.7 | 10.3% | 232 |
| [AS174](https://asrank.caida.org/asns/174) | 41.1 | 46.3 | 90.4% | 204 |
| [AS12956](https://asrank.caida.org/asns/12956) | 68.6 | 57.2 | 66.0% | 159 |
| [AS6762](https://asrank.caida.org/asns/6762) | 91.0 | 72.1 | 74.9% | 136 |
| [AS27665](https://asrank.caida.org/asns/27665) | 5.1 | 2.6 | 3.9% | 127 |
| [AS5639](https://asrank.caida.org/asns/5639) | 0.8 | 0.0 | 0.6% | 112 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 57 |
| [AS1916](https://asrank.caida.org/asns/1916) | 12.6 | 4.4 | 6.5% | 29 |
| [AS1299](https://asrank.caida.org/asns/1299) | 29.5 | 40.3 | 26.9% | 9 |
| [AS6461](https://asrank.caida.org/asns/6461) | 3.9 | 3.3 | 369.9% | 5 |

By country, **US** contributes the most to RTT with a mean of 12.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.6 | 1.4 | 1,312 |
| CO | 33.7 | 53.1 | 531 |
| TT | 2.0 | 0.0 | 361 |
| BR | 23.0 | 4.1 | 201 |
| CW | 9.6 | 4.2 | 89 |

### April 2026

The single largest RTT contributor is **AS23520**, adding a mean of **6.6 ms** per traceroute (5.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 6.6 | 1.0 | 5.2% | 181 |
| [AS5639](https://asrank.caida.org/asns/5639) | 1.1 | 0.0 | 0.8% | 159 |
| [AS174](https://asrank.caida.org/asns/174) | 51.2 | 51.7 | 156.0% | 145 |
| [AS6762](https://asrank.caida.org/asns/6762) | 84.0 | 72.2 | 70.5% | 138 |
| [AS12956](https://asrank.caida.org/asns/12956) | 65.2 | 57.8 | 61.4% | 101 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6.6 | 4.7 | 6.0% | 56 |
| [AS1299](https://asrank.caida.org/asns/1299) | 47.6 | 48.7 | 44.1% | 22 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 18 |
| [AS6461](https://asrank.caida.org/asns/6461) | 5.5 | 3.3 | 1495.7% | 16 |
| [AS3257](https://asrank.caida.org/asns/3257) | 6.5 | 4.9 | 1305.4% | 8 |

By country, **US** contributes the most to RTT with a mean of 12.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.1 | 1.8 | 1,091 |
| CO | 37.8 | 53.3 | 386 |
| TT | 1.6 | 0.0 | 349 |
| BR | 28.8 | 17.0 | 54 |
| CW | 4.1 | 2.3 | 34 |
| PR | 18.9 | 18.9 | 3 |

### May 2026

The single largest RTT contributor is **AS23520**, adding a mean of **16.4 ms** per traceroute (12.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 16.4 | 5.4 | 12.1% | 514 |
| [AS5639](https://asrank.caida.org/asns/5639) | 1.3 | 0.0 | 1.0% | 445 |
| [AS174](https://asrank.caida.org/asns/174) | 45.8 | 46.5 | 194.6% | 361 |
| [AS12956](https://asrank.caida.org/asns/12956) | 72.4 | 61.5 | 65.7% | 325 |
| [AS6762](https://asrank.caida.org/asns/6762) | 95.9 | 103.6 | 77.4% | 311 |
| [AS27665](https://asrank.caida.org/asns/27665) | 13.5 | 4.4 | 9.4% | 153 |
| [AS6830](https://asrank.caida.org/asns/6830) | 2.1 | 0.3 | 1.7% | 84 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 63 |
| [AS1916](https://asrank.caida.org/asns/1916) | 49.3 | 45.9 | 22.6% | 60 |
| [AS3257](https://asrank.caida.org/asns/3257) | 6.2 | 1.5 | 1814.8% | 35 |

By country, **US** contributes the most to RTT with a mean of 11.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.4 | 1.4 | 3,244 |
| CO | 39.3 | 53.1 | 1,063 |
| TT | 2.5 | 0.0 | 1,059 |
| BR | 25.5 | 9.5 | 574 |
| CW | 7.0 | 2.2 | 98 |
| PR | 16.9 | 18.2 | 20 |

### June 2026

The single largest RTT contributor is **AS23520**, adding a mean of **14.2 ms** per traceroute (10.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 14.2 | 3.0 | 10.5% | 255 |
| [AS6762](https://asrank.caida.org/asns/6762) | 88.8 | 90.0 | 75.1% | 251 |
| [AS5639](https://asrank.caida.org/asns/5639) | 18.3 | 0.0 | 15.4% | 207 |
| [AS174](https://asrank.caida.org/asns/174) | 43.1 | 49.2 | 37.2% | 133 |
| [AS27665](https://asrank.caida.org/asns/27665) | 8.0 | 7.1 | 7.0% | 100 |
| [AS12956](https://asrank.caida.org/asns/12956) | 68.9 | 59.0 | 61.8% | 85 |
| [AS6830](https://asrank.caida.org/asns/6830) | 1.4 | 0.1 | 1.2% | 32 |
| [AS1299](https://asrank.caida.org/asns/1299) | 51.6 | 52.1 | 44.6% | 17 |
| [AS1916](https://asrank.caida.org/asns/1916) | 31.7 | 28.5 | 15.6% | 16 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 12 |

By country, **US** contributes the most to RTT with a mean of 14.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.5 | 2.3 | 1,227 |
| TT | 7.6 | 0.0 | 667 |
| CO | 48.3 | 56.7 | 414 |
| BR | 23.3 | 9.7 | 147 |
| CW | 7.6 | 1.0 | 36 |
| PR | 0.0 | 0.0 | 4 |
| VE | 156.8 | 156.8 | 1 |

### July 2026

The single largest RTT contributor is **AS6762**, adding a mean of **101.7 ms** per traceroute (87.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 101.7 | 109.5 | 87.0% | 332 |
| [AS23520](https://asrank.caida.org/asns/23520) | 12.5 | 2.4 | 9.5% | 328 |
| [AS5639](https://asrank.caida.org/asns/5639) | 2.3 | 0.0 | 1.8% | 222 |
| [AS27665](https://asrank.caida.org/asns/27665) | 6.6 | 5.8 | 5.8% | 162 |
| [AS174](https://asrank.caida.org/asns/174) | 37.4 | 41.9 | 31.2% | 137 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.9 | 56.7 | 59.5% | 102 |
| [AS1916](https://asrank.caida.org/asns/1916) | 15.8 | 2.6 | 8.4% | 40 |
| [AS27924](https://asrank.caida.org/asns/27924) | 0.0 | 0.0 | 0.0% | 35 |
| [AS27800](https://asrank.caida.org/asns/27800) | 13.0 | 6.0 | 8.2% | 33 |
| [AS33576](https://asrank.caida.org/asns/33576) | 40.5 | 44.6 | 32.6% | 27 |

By country, **US** contributes the most to RTT with a mean of 14.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.7 | 2.4 | 1,603 |
| TT | 3.9 | 0.0 | 943 |
| CO | 47.4 | 57.7 | 543 |
| BR | 22.1 | 9.6 | 337 |
| CW | 7.0 | 0.0 | 43 |
| PR | 4.4 | 2.6 | 16 |
| ES | 33.5 | 33.3 | 14 |
| VE | 5.3 | 4.1 | 4 |

### August 2026

The single largest RTT contributor is **AS23520**, adding a mean of **44.9 ms** per traceroute (37.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 44.9 | 44.3 | 37.8% | 222 |
| [AS174](https://asrank.caida.org/asns/174) | 41.0 | 11.2 | 33.8% | 180 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4.4 | 2.5 | 3.5% | 150 |
| [AS6762](https://asrank.caida.org/asns/6762) | 63.6 | 62.6 | 54.8% | 133 |
| [AS27665](https://asrank.caida.org/asns/27665) | 10.4 | 9.0 | 8.7% | 132 |
| [AS12956](https://asrank.caida.org/asns/12956) | 52.9 | 52.7 | 51.0% | 120 |
| [AS1916](https://asrank.caida.org/asns/1916) | 28.2 | 1.9 | 13.6% | 54 |
| [AS27924](https://asrank.caida.org/asns/27924) | 49.3 | 44.6 | 41.1% | 9 |
| [AS1299](https://asrank.caida.org/asns/1299) | 5.4 | 5.4 | 5.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 17.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 17.1 | 3.3 | 1,308 |
| TT | 9.1 | 1.3 | 744 |
| CO | 40.7 | 51.0 | 113 |
| BR | 11.8 | 1.3 | 39 |
| PR | 39.7 | 46.1 | 20 |
| CW | 47.1 | 44.8 | 13 |
| KN | 24.4 | 26.3 | 3 |
| VE | 44.5 | 44.3 | 3 |

### September 2026

The single largest RTT contributor is **AS23520**, adding a mean of **25.3 ms** per traceroute (21.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 25.3 | 33.7 | 21.0% | 440 |
| [AS174](https://asrank.caida.org/asns/174) | 52.0 | 49.3 | 42.5% | 433 |
| [AS5639](https://asrank.caida.org/asns/5639) | 2.1 | 0.6 | 1.7% | 406 |
| [AS12956](https://asrank.caida.org/asns/12956) | 63.2 | 58.2 | 58.6% | 319 |
| [AS6762](https://asrank.caida.org/asns/6762) | 89.7 | 75.0 | 74.5% | 276 |
| [AS27665](https://asrank.caida.org/asns/27665) | 8.6 | 7.8 | 7.3% | 185 |
| [AS1916](https://asrank.caida.org/asns/1916) | 24.0 | 27.6 | 12.7% | 71 |
| [AS27924](https://asrank.caida.org/asns/27924) | 19.3 | 0.0 | 14.4% | 52 |
| [AS33576](https://asrank.caida.org/asns/33576) | 21.9 | 21.3 | 19.2% | 32 |
| [AS27800](https://asrank.caida.org/asns/27800) | 13.1 | 4.6 | 10.3% | 30 |

By country, **US** contributes the most to RTT with a mean of 13.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.4 | 2.9 | 3,429 |
| TT | 5.3 | 0.0 | 1,632 |
| CO | 38.1 | 52.6 | 725 |
| BR | 21.6 | 9.1 | 371 |
| CW | 38.5 | 45.2 | 44 |
| VI | 15.5 | 15.0 | 18 |
| KN | 9.4 | 1.8 | 18 |
| JM | 43.0 | 43.0 | 3 |

### October 2026

The single largest RTT contributor is **AS23520**, adding a mean of **13.2 ms** per traceroute (10.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 13.2 | 1.2 | 10.2% | 600 |
| [AS5639](https://asrank.caida.org/asns/5639) | 2.0 | 0.5 | 1.6% | 581 |
| [AS174](https://asrank.caida.org/asns/174) | 50.1 | 49.7 | 41.6% | 549 |
| [AS6762](https://asrank.caida.org/asns/6762) | 100.2 | 111.0 | 84.5% | 414 |
| [AS12956](https://asrank.caida.org/asns/12956) | 68.8 | 60.6 | 64.5% | 398 |
| [AS27665](https://asrank.caida.org/asns/27665) | 13.2 | 10.9 | 11.4% | 216 |
| [AS27924](https://asrank.caida.org/asns/27924) | 7.4 | 0.0 | 4.8% | 75 |
| [AS1916](https://asrank.caida.org/asns/1916) | 27.7 | 29.1 | 14.7% | 70 |
| [AS61478](https://asrank.caida.org/asns/61478) | 3.5 | 2.6 | 3.2% | 23 |
| [AS3257](https://asrank.caida.org/asns/3257) | 1.3 | 0.3 | 1.1% | 10 |

By country, **US** contributes the most to RTT with a mean of 13.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.5 | 2.8 | 3,851 |
| TT | 3.2 | 0.0 | 2,461 |
| CO | 37.0 | 51.8 | 1,317 |
| BR | 24.2 | 11.9 | 580 |
| VE | 9.4 | 2.8 | 38 |
| AG | 19.0 | 14.7 | 16 |
| ES | 0.1 | 0.0 | 16 |
| KN | 1.8 | 1.8 | 13 |

### November 2026

The single largest RTT contributor is **AS23520**, adding a mean of **44.4 ms** per traceroute (36.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 44.4 | 44.2 | 36.6% | 455 |
| [AS174](https://asrank.caida.org/asns/174) | 27.2 | 10.3 | 22.2% | 368 |
| [AS5639](https://asrank.caida.org/asns/5639) | 4.6 | 2.0 | 3.9% | 351 |
| [AS12956](https://asrank.caida.org/asns/12956) | 53.1 | 53.0 | 51.1% | 249 |
| [AS6762](https://asrank.caida.org/asns/6762) | 69.6 | 63.3 | 58.1% | 240 |
| [AS27665](https://asrank.caida.org/asns/27665) | 12.1 | 11.2 | 10.6% | 183 |
| [AS1916](https://asrank.caida.org/asns/1916) | 14.1 | 1.0 | 7.2% | 125 |
| [AS27924](https://asrank.caida.org/asns/27924) | 67.4 | 65.8 | 48.2% | 57 |
| [AS61478](https://asrank.caida.org/asns/61478) | 17.4 | 4.9 | 11.0% | 41 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.6 | 0.0 | 0.5% | 8 |

By country, **US** contributes the most to RTT with a mean of 14.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.2 | 1.9 | 2,529 |
| TT | 9.7 | 0.9 | 1,788 |
| PA | 48.6 | 52.5 | 133 |
| CO | 50.9 | 53.1 | 104 |
| BR | 5.9 | 0.0 | 93 |
| VE | 35.3 | 39.7 | 55 |
| CW | 37.4 | 40.6 | 32 |
| JM | 42.7 | 49.8 | 16 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| bog02 | 46.7% | 50.1% | +3.4pp |
| bog05 | 53.3% | 49.9% | -3.4pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 10.7 | 10.6 | -0.1 |
| **AS Path Length** (mean) | 3.5 | 3.4 | -0.1 |
| **Geo Distance** (mean) | 8153.6 km | 6882.4 km | -1271.2 km |
| **Countries Traversed** (mean) | 3.5 | 3.4 | -0.0 |

### IXP Crossing

- **January 2025:** 0.0% (0 / 1,071)
- **February 2025:** 0.0% (0 / 3,104)


### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 1,071 | 3,104 |
| Unique transit ASNs | 7 | 7 |
| HHI | 0.349 | 0.378 |
| Top-1 share | 78.9% | 78.5% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $>5{,}000$ km | 0.0415 | 0.0508 | 1,071 | 3,104 |
