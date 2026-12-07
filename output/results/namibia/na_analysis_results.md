# Namibia School Traceroute Analysis Results

**Country:** Namibia (NA)  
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
| School measurements | 1,836 | 6,734 | 8,310 | 4,645 | 6,612 | 7,047 | 4,991 | 3,262 | 2,332 | 3,168 | 1,948 | 749 | 2,060 | 2,613 | 2,744 | 2,925 | 599 | 2,288 | 3,563 | 2,231 | 3,053 | 4,485 | 4,447 |
| …with a usable traceroute | 1,836 (100.0%) | 6,734 (100.0%) | 8,310 (100.0%) | 4,645 (100.0%) | 6,612 (100.0%) | 7,047 (100.0%) | 4,991 (100.0%) | 3,262 (100.0%) | 2,332 (100.0%) | 3,168 (100.0%) | 1,948 (100.0%) | 749 (100.0%) | 2,060 (100.0%) | 2,613 (100.0%) | 2,744 (100.0%) | 2,925 (100.0%) | 599 (100.0%) | 2,288 (100.0%) | 3,563 (100.0%) | 2,231 (100.0%) | 3,053 (100.0%) | 4,485 (100.0%) | 4,447 (100.0%) |
| Total rows | 1,836 | 6,734 | 8,310 | 4,645 | 6,612 | 7,047 | 4,991 | 3,262 | 2,332 | 3,168 | 1,948 | 749 | 2,060 | 2,613 | 2,744 | 2,925 | 599 | 2,288 | 3,563 | 2,231 | 3,053 | 4,485 | 4,447 |
| Unique school IPs | 189 | 510 | 551 | 397 | 343 | 346 | 350 | 459 | 390 | 620 | 433 | 185 | 402 | 494 | 399 | 395 | 88 | 326 | 340 | 243 | 411 | 576 | 785 |
| …from schools geolocated abroad | 43 | 85 | 127 | 155 | 383 | 69 | 119 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 1,836 | 6,734 | 8,310 | 4,645 | 6,612 | 7,047 | 4,991 | 3,262 | 2,332 | 3,168 | 1,630 | 497 | 1,075 | 1,042 | 871 | 920 | 223 | 847 | 1,001 | 553 | 569 | 579 | 474 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | 6 | 13 | 8 | 49 | 106 | -- | 70 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.3% | 0.2% | 0.1% | 1.1% | 1.6% | 0.0% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | -- | 12 | 9 | -- | 8 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.3% | 0.1% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams54825 | -- | -- | -- | 53 | 87 | -- | 41 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 1.1% | 1.3% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cpt01 | 547 | 1,722 | 1,697 | 672 | 921 | 918 | 652 | 373 | 166 | 253 | 152 | 52 | 195 | 139 | 101 | 168 | 49 | 138 | 330 | 130 | 307 | 400 | 256 | 29.8% | 25.6% | 20.4% | 14.5% | 13.9% | 13.0% | 13.1% | 11.4% | 7.1% | 8.0% | 7.8% | 6.9% | 9.5% | 5.3% | 3.7% | 5.7% | 8.2% | 6.0% | 9.3% | 5.8% | 10.1% | 8.9% | 5.8% |
| jnb01 | 1,281 | 4,992 | 6,601 | 3,767 | 4,867 | 5,392 | 3,702 | 2,557 | 1,944 | 2,563 | 1,546 | 607 | 1,624 | 2,142 | 2,395 | 2,469 | 472 | 1,865 | 2,670 | 1,834 | 2,410 | 3,509 | 3,623 | 69.8% | 74.1% | 79.4% | 81.1% | 73.6% | 76.5% | 74.2% | 78.4% | 83.4% | 80.9% | 79.4% | 81.0% | 78.8% | 82.0% | 87.3% | 84.4% | 78.8% | 81.5% | 74.9% | 82.2% | 78.9% | 78.2% | 81.5% |
| jnb02 | 2 | 2 | -- | 88 | 622 | 708 | 509 | 318 | 218 | 352 | 235 | 85 | 226 | 323 | 245 | 286 | 78 | 285 | 33 | -- | -- | -- | -- | 0.1% | 0.0% | 0.0% | 1.9% | 9.4% | 10.0% | 10.2% | 9.7% | 9.3% | 11.1% | 12.1% | 11.3% | 11.0% | 12.4% | 8.9% | 9.8% | 13.0% | 12.5% | 0.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 513 | 262 | 325 | 568 | 559 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 14.4% | 11.7% | 10.6% | 12.7% | 12.6% |
| lhe152605 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mpm02 | -- | 5 | 4 | 4 | -- | -- | 9 | 14 | 4 | -- | 4 | 5 | 15 | 9 | 3 | 2 | -- | -- | 17 | 5 | 11 | 7 | 7 | 0.0% | 0.1% | 0.0% | 0.1% | 0.0% | 0.0% | 0.2% | 0.4% | 0.2% | 0.0% | 0.2% | 0.7% | 0.7% | 0.3% | 0.1% | 0.1% | 0.0% | 0.0% | 0.5% | 0.2% | 0.4% | 0.2% | 0.2% |
| nbo01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tnr01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yul03 | -- | -- | -- | -- | -- | 20 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yul06 | -- | -- | -- | -- | -- | 9 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | 1,739 | 160 | 6,330 | 454 | 7,650 | 486 | 3,931 | 322 | 5,546 | 267 | 6,206 | 276 | 4,453 | 289 | 2,967 | 385 | 2,130 | 320 | 2,907 | 529 | 1,754 | 365 | 675 | 157 | 1,791 | 337 | 2,243 | 391 | 2,431 | 330 | 2,635 | 328 | 587 | 83 | 2,238 | 300 | 3,334 | 282 | 1,922 | 169 | 2,689 | 320 | 4,126 | 476 | 4,016 | 671 |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, Ltd. | 73 | 19 | 340 | 51 | 523 | 59 | 528 | 71 | 730 | 64 | 698 | 59 | 392 | 57 | 255 | 71 | 165 | 62 | 235 | 84 | 171 | 63 | 74 | 28 | 220 | 63 | 263 | 96 | 205 | 59 | 169 | 58 | 11 | 4 | 45 | 24 | 118 | 34 | 133 | 50 | 230 | 65 | 224 | 66 | 284 | 77 |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 5 | 1 | 13 | 1 | 5 | 1 | 114 | 1 | 202 | 1 | -- | -- | 119 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | -- | -- | 39 | 2 | 122 | 2 | 72 | 3 | 124 | 7 | 142 | 10 | 24 | 1 | 35 | 1 | 35 | 6 | 23 | 4 | 11 | 3 | -- | -- | 49 | 2 | 103 | 3 | 108 | 10 | 121 | 9 | 1 | 1 | 5 | 2 | 111 | 24 | 170 | 21 | 134 | 26 | 133 | 33 | 136 | 32 |
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | 18 | 8 | 12 | 2 | 7 | 2 | -- | -- | 10 | 4 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 1 | 1 | -- | -- | -- | -- | 4 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 3 | -- | -- | 2 | 1 | 11 | 5 |
| [AS8193](https://asrank.caida.org/asns/8193) | Uzbektelekom Joint Stock Company | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS60781](https://asrank.caida.org/asns/60781) | LeaseWeb Netherlands B.V. | 1 | 1 | -- | -- | 3 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS22735](https://asrank.caida.org/asns/22735) | Government of the Republic of Namibia | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 12 autonomous systems connected by 11 observed edges, built from 1,834 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 58 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 11 | 1,834 |
| AS-city | 58 | 77 | 1,834 |
- IXP nodes in AS-city graph: **2**

### February 2025

The AS-level graph for this period contains 15 autonomous systems connected by 15 observed edges, built from 6,734 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 84 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 15 | 6,734 |
| AS-city | 84 | 132 | 6,734 |
- IXP nodes in AS-city graph: **2**

### March 2025

The AS-level graph for this period contains 15 autonomous systems connected by 15 observed edges, built from 8,310 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 87 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 15 | 8,310 |
| AS-city | 87 | 131 | 8,310 |
- IXP nodes in AS-city graph: **2**

### April 2025

The AS-level graph for this period contains 17 autonomous systems connected by 21 observed edges, built from 4,645 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 92 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 21 | 4,645 |
| AS-city | 92 | 141 | 4,645 |
- IXP nodes in AS-city graph: **2**

### May 2025

The AS-level graph for this period contains 16 autonomous systems connected by 19 observed edges, built from 6,554 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 106 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 19 | 6,554 |
| AS-city | 106 | 172 | 6,554 |
- IXP nodes in AS-city graph: **2**

### June 2025

The AS-level graph for this period contains 13 autonomous systems connected by 15 observed edges, built from 6,946 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 86 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 15 | 6,946 |
| AS-city | 86 | 146 | 6,959 |
- IXP nodes in AS-city graph: **2**

### July 2025

The AS-level graph for this period contains 18 autonomous systems connected by 24 observed edges, built from 4,895 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 87 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 24 | 4,895 |
| AS-city | 87 | 153 | 4,942 |
- IXP nodes in AS-city graph: **3**

### August 2025

The AS-level graph for this period contains 12 autonomous systems connected by 16 observed edges, built from 3,237 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 92 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 16 | 3,237 |
| AS-city | 92 | 178 | 3,240 |
- IXP nodes in AS-city graph: **2**

### September 2025

The AS-level graph for this period contains 13 autonomous systems connected by 18 observed edges, built from 2,287 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 66 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 18 | 2,287 |
| AS-city | 66 | 118 | 2,318 |
- IXP nodes in AS-city graph: **2**

### October 2025

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 3,144 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 76 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 3,144 |
| AS-city | 76 | 147 | 3,144 |
- IXP nodes in AS-city graph: **2**

### November 2025

The AS-level graph for this period contains 18 autonomous systems connected by 19 observed edges, built from 1,926 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 97 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 19 | 1,926 |
| AS-city | 97 | 149 | 1,926 |
- IXP nodes in AS-city graph: **2**

### December 2025

The AS-level graph for this period contains 10 autonomous systems connected by 12 observed edges, built from 742 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 53 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 12 | 742 |
| AS-city | 53 | 93 | 744 |
- IXP nodes in AS-city graph: **2**

### January 2026

The AS-level graph for this period contains 11 autonomous systems connected by 14 observed edges, built from 2,035 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 108 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 14 | 2,035 |
| AS-city | 108 | 186 | 2,036 |
- IXP nodes in AS-city graph: **2**

### February 2026

The AS-level graph for this period contains 12 autonomous systems connected by 15 observed edges, built from 2,587 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 110 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 15 | 2,587 |
| AS-city | 110 | 190 | 2,588 |
- IXP nodes in AS-city graph: **2**

### March 2026

The AS-level graph for this period contains 11 autonomous systems connected by 12 observed edges, built from 2,743 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 117 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 12 | 2,743 |
| AS-city | 117 | 184 | 2,743 |
- IXP nodes in AS-city graph: **2**

### April 2026

The AS-level graph for this period contains 11 autonomous systems connected by 15 observed edges, built from 2,925 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 53 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 15 | 2,925 |
| AS-city | 53 | 86 | 2,925 |
- IXP nodes in AS-city graph: **2**

### May 2026

The AS-level graph for this period contains 8 autonomous systems connected by 9 observed edges, built from 599 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 47 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 9 | 599 |
| AS-city | 47 | 69 | 599 |
- IXP nodes in AS-city graph: **2**

### June 2026

The AS-level graph for this period contains 8 autonomous systems connected by 8 observed edges, built from 2,287 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 49 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 8 | 2,287 |
| AS-city | 49 | 80 | 2,288 |
- IXP nodes in AS-city graph: **2**

### July 2026

The AS-level graph for this period contains 11 autonomous systems connected by 16 observed edges, built from 3,550 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 111 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 16 | 3,550 |
| AS-city | 111 | 201 | 3,550 |
- IXP nodes in AS-city graph: **2**

### August 2026

The AS-level graph for this period contains 14 autonomous systems connected by 18 observed edges, built from 2,231 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 77 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 18 | 2,231 |
| AS-city | 77 | 116 | 2,231 |
- IXP nodes in AS-city graph: **2**

### September 2026

The AS-level graph for this period contains 13 autonomous systems connected by 18 observed edges, built from 3,042 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 82 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 18 | 3,042 |
| AS-city | 82 | 131 | 3,042 |
- IXP nodes in AS-city graph: **2**

### October 2026

The AS-level graph for this period contains 16 autonomous systems connected by 20 observed edges, built from 4,475 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 81 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 20 | 4,475 |
| AS-city | 81 | 132 | 4,475 |
- IXP nodes in AS-city graph: **2**

### November 2026

The AS-level graph for this period contains 15 autonomous systems connected by 18 observed edges, built from 4,447 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 73 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 18 | 4,447 |
| AS-city | 73 | 107 | 4,447 |
- IXP nodes in AS-city graph: **3**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **10.5 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 6,957 km (median 2,571 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.5 / 9.0 | 10.5 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 6956.9 / 2570.5 | 6956.9 / 2570.5 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **10.5 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 6,747 km (median 2,571 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.5 / 9.0 | 10.5 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 6746.7 / 2570.5 | 6746.7 / 2570.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **10.1 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 6,383 km (median 2,573 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.1 / 9.0 | 10.1 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 6382.8 / 2572.5 | 6382.8 / 2572.5 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 5,350 km (median 2,467 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 9.0 | 9.4 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 5349.7 / 2467.1 | 5349.7 / 2467.1 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **9.3 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 6,332 km (median 2,561 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.3 / 9.0 | 9.3 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 6332.3 / 2561.4 | 6332.3 / 2561.4 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 4,523 km (median 2,566 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 9.0 | 9.1 / 9.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 4522.9 / 2566.1 | 4522.9 / 2566.1 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 5,862 km (median 2,563 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 9.0 | 9.5 / 9.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 5862.1 / 2563.0 | 5862.1 / 2563.0 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 10,007 km (median 3,657 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 10.0 | 10.9 / 10.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.5 / 3.0 |
| **Geographic Distance (km)** | 10007.2 / 3657.2 | 10007.2 / 3657.2 |
| **Countries Traversed** | 3.8 / 2.0 | 3.8 / 2.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,422 km (median 2,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 9.0 | 9.5 / 9.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5421.9 / 2587.5 | 5421.9 / 2587.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 4,817 km (median 2,566 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 9.0 | 9.7 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 4817.3 / 2565.5 | 4817.3 / 2565.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **9.8 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 5,150 km (median 2,562 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.8 / 9.0 | 9.8 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 5149.7 / 2561.8 | 5149.7 / 2561.8 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **10.3 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 7,020 km (median 2,562 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.3 / 9.0 | 10.3 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 7020.3 / 2561.8 | 7020.3 / 2561.8 |
| **Countries Traversed** | 3.4 / 2.0 | 3.4 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 4,855 km (median 2,562 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 9.0 | 9.7 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 4855.4 / 2561.8 | 4855.4 / 2561.8 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,189 km (median 2,562 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 9.0 | 9.7 / 9.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5189.1 / 2561.8 | 5189.1 / 2561.8 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 4,427 km (median 2,573 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 9.0 | 9.7 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 4427.1 / 2572.9 | 4427.1 / 2572.9 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 4,329 km (median 2,593 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 9.0 | 9.5 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 4329.0 / 2593.0 | 4329.0 / 2593.0 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 6,055 km (median 2,593 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 9.0 | 10.0 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 6055.4 / 2593.0 | 6055.4 / 2593.0 |
| **Countries Traversed** | 2.8 / 2.0 | 2.8 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **10.1 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 5,630 km (median 2,829 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.1 / 9.0 | 10.1 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 5630.0 / 2828.6 | 5630.0 / 2828.6 |
| **Countries Traversed** | 2.8 / 2.0 | 2.8 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 4,963 km (median 2,562 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 9.0 | 10.0 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 4962.6 / 2561.8 | 4962.6 / 2561.8 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **9.8 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 3,912 km (median 2,561 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.8 / 9.0 | 9.8 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 3911.6 / 2561.0 | 3911.6 / 2561.0 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **10.2 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 5,577 km (median 2,561 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.2 / 9.0 | 10.2 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 5577.0 / 2561.0 | 5577.0 / 2561.0 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **9.3 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 3,592 km (median 2,561 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.3 / 9.0 | 9.3 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 3591.5 / 2561.0 | 3591.5 / 2561.0 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 2,883 km (median 2,930 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 10.0 | 9.1 / 10.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 2882.9 / 2929.7 | 2882.9 / 2929.7 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

A crossing rate this high ($f_{\text{IXP}} = 1,518 / 1,836 = 82.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 82.7% of tests cross at least one IXP (1,518 / 1,836)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 6 |
| cpt01 | 68.0% | 0.68 | 547 |
| jnb01 | 89.5% | 0.89 | 1,281 |
| jnb02 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **100.0%** | 73 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **88.9%** | 18 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (88.9%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **82.2%** | 1,739 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (47.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (35.1%) |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 5 | -- |
| [AS60781](https://asrank.caida.org/asns/60781) | LeaseWeb Netherlands B.V. | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 818 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 700 | ZA | cpt01, jnb01 |

### February 2025

A crossing rate this high ($f_{\text{IXP}} = 5,636 / 6,734 = 83.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 83.7% of tests cross at least one IXP (5,636 / 6,734)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 13 |
| cpt01 | 70.2% | 0.70 | 1,722 |
| jnb01 | 88.7% | 0.89 | 4,992 |
| jnb02 | 0.0% | 0.00 | 2 |
| mpm02 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 12 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **100.0%** | 340 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (69.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (30.9%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **97.4%** | 39 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (97.4%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **82.9%** | 6,330 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (49.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (33.9%) |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 13 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3,206 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2,430 | ZA | cpt01, jnb01 |

### March 2025

A crossing rate this high ($f_{\text{IXP}} = 7,060 / 8,310 = 85.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 85.0% of tests cross at least one IXP (7,060 / 8,310)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 8 |
| cpt01 | 68.5% | 0.68 | 1,697 |
| jnb01 | 89.3% | 0.89 | 6,601 |
| mpm02 | 100.0% | 1.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 7 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **100.0%** | 523 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (97.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.7%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **89.3%** | 122 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (89.3%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **83.9%** | 7,650 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (45.4%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (38.5%) |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 5 | -- |
| [AS60781](https://asrank.caida.org/asns/60781) | LeaseWeb Netherlands B.V. | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 3,573 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3,487 | ZA | cpt01, jnb01, mpm02 |

### April 2025

A crossing rate this high ($f_{\text{IXP}} = 3,967 / 4,645 = 85.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 85.4% of tests cross at least one IXP (3,967 / 4,645)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 49 |
| ams11 | 0.0% | 0.00 | 12 |
| ams54825 | 0.0% | 0.00 | 53 |
| cpt01 | 78.7% | 0.79 | 672 |
| jnb01 | 91.1% | 0.91 | 3,767 |
| jnb02 | 1.1% | 0.01 | 88 |
| mpm02 | 100.0% | 1.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **100.0%** | 528 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **94.4%** | 72 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (94.4%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **85.8%** | 3,931 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (45.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (40.8%) |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 114 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2,363 | ZA | cpt01, jnb01, jnb02, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,604 | ZA | cpt01, jnb01, mpm02 |

### May 2025

A crossing rate this high ($f_{\text{IXP}} = 4,910 / 6,612 = 74.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 74.3% of tests cross at least one IXP (4,910 / 6,612)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 106 |
| ams11 | 0.0% | 0.00 | 9 |
| ams54825 | 0.0% | 0.00 | 87 |
| cpt01 | 73.9% | 0.74 | 921 |
| jnb01 | 86.9% | 0.87 | 4,867 |
| jnb02 | 0.0% | 0.00 | 622 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 10 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **93.3%** | 730 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (92.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.5%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **74.5%** | 5,546 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (42.6%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (31.9%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **69.4%** | 124 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (69.4%) |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 202 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2,541 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2,369 | ZA | cpt01, jnb01 |

### June 2025

A crossing rate this high ($f_{\text{IXP}} = 5,608 / 7,047 = 79.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 79.6% of tests cross at least one IXP (5,608 / 7,047)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 84.0% | 0.84 | 918 |
| jnb01 | 89.7% | 0.90 | 5,392 |
| jnb02 | 0.0% | 0.00 | 708 |
| yul03 | 0.0% | 0.00 | 20 |
| yul06 | 0.0% | 0.00 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 1 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **89.7%** | 698 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (87.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.9%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **78.6%** | 6,206 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (56.3%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (22.3%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **73.2%** | 142 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (73.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3,504 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2,104 | ZA | cpt01, jnb01 |

### July 2025

With a crossing rate of $f_{\text{IXP}} = 3,337 / 4,991 = 66.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 66.9% of tests cross at least one IXP (3,337 / 4,991)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 70 |
| ams11 | 0.0% | 0.00 | 8 |
| ams54825 | 0.0% | 0.00 | 41 |
| cpt01 | 73.8% | 0.74 | 652 |
| jnb01 | 77.0% | 0.77 | 3,702 |
| jnb02 | 0.0% | 0.00 | 509 |
| mpm02 | 77.8% | 0.78 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **100.0%** | 24 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **87.0%** | 392 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (59.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.9%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **66.7%** | 4,453 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (45.4%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (10.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.5%) |
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | 33.3% | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (33.3%) |
| [AS60068](https://asrank.caida.org/asns/60068) | Datacamp Limited | 0.0% | 119 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2,058 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 739 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 540 | ZA | cpt01, jnb01 |

### August 2025

With a crossing rate of $f_{\text{IXP}} = 1,661 / 3,262 = 50.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 50.9% of tests cross at least one IXP (1,661 / 3,262)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 44.8% | 0.45 | 373 |
| jnb01 | 58.1% | 0.58 | 2,557 |
| jnb02 | 0.0% | 0.00 | 318 |
| mpm02 | 64.3% | 0.64 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22735](https://asrank.caida.org/asns/22735) | Government of the Republic of Nami. | **100.0%** | 3 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (100.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **88.6%** | 35 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.6%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **87.5%** | 255 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.5%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | 47.3% | 2,967 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (44.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.4%) |
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,321 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 340 | ZA | cpt01, jnb01 |

### September 2025

A crossing rate this high ($f_{\text{IXP}} = 1,732 / 2,332 = 74.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 74.3% of tests cross at least one IXP (1,732 / 2,332)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 70.5% | 0.70 | 166 |
| jnb01 | 82.9% | 0.83 | 1,944 |
| jnb02 | 0.0% | 0.00 | 218 |
| mpm02 | 75.0% | 0.75 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **91.4%** | 35 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (91.4%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **89.7%** | 165 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.0%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **72.8%** | 2,130 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (47.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.3%) |
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | 50.0% | 2 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (50.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,017 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 715 | ZA | cpt01, jnb01 |

### October 2025

A crossing rate this high ($f_{\text{IXP}} = 2,455 / 3,168 = 77.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 77.5% of tests cross at least one IXP (2,455 / 3,168)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 62.5% | 0.62 | 253 |
| jnb01 | 89.6% | 0.90 | 2,563 |
| jnb02 | 0.0% | 0.00 | 352 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **88.5%** | 235 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.9%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **87.0%** | 23 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.0%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **76.5%** | 2,907 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (49.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (26.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,454 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,001 | ZA | cpt01, jnb01 |

### November 2025

A crossing rate this high ($f_{\text{IXP}} = 1,437 / 1,948 = 73.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 73.8% of tests cross at least one IXP (1,437 / 1,948)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 52.6% | 0.53 | 152 |
| jnb01 | 87.5% | 0.88 | 1,546 |
| jnb02 | 0.0% | 0.00 | 235 |
| lhe152605 | 0.0% | 0.00 | 11 |
| mpm02 | 100.0% | 1.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **90.9%** | 11 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.9%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **87.1%** | 171 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (81.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.3%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **72.8%** | 1,754 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (48.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (24.3%) |
| [AS8193](https://asrank.caida.org/asns/8193) | Uzbektelekom Joint Stock Company | 0.0% | 11 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 859 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 578 | ZA | cpt01, jnb01 |

### December 2025

With a crossing rate of $f_{\text{IXP}} = 501 / 749 = 66.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 66.9% of tests cross at least one IXP (501 / 749)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 55.8% | 0.56 | 52 |
| jnb01 | 77.4% | 0.77 | 607 |
| jnb02 | 0.0% | 0.00 | 85 |
| mpm02 | 40.0% | 0.40 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **91.9%** | 74 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.4%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **64.1%** | 675 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (45.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (19.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 305 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 196 | ZA | cpt01, jnb01 |

### January 2026

A crossing rate this high ($f_{\text{IXP}} = 1,570 / 2,060 = 76.2\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 76.2% of tests cross at least one IXP (1,570 / 2,060)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 83.6% | 0.84 | 195 |
| jnb01 | 86.3% | 0.86 | 1,624 |
| jnb02 | 0.0% | 0.00 | 226 |
| mpm02 | 40.0% | 0.40 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **89.8%** | 49 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **88.2%** | 220 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (74.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (14.1%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **74.4%** | 1,791 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (43.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 804 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 766 | ZA | cpt01, jnb01 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 1,962 / 2,613 = 75.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 75.1% of tests cross at least one IXP (1,962 / 2,613)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 72.7% | 0.73 | 139 |
| jnb01 | 86.7% | 0.87 | 2,142 |
| jnb02 | 0.0% | 0.00 | 323 |
| mpm02 | 33.3% | 0.33 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 4 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **91.3%** | 103 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.9%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **88.6%** | 263 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.7%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **72.7%** | 2,243 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (49.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (23.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,118 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 844 | ZA | cpt01, jnb01 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 2,196 / 2,744 = 80.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 80.0% of tests cross at least one IXP (2,196 / 2,744)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 97.0% | 0.97 | 101 |
| jnb01 | 87.6% | 0.88 | 2,395 |
| jnb02 | 0.0% | 0.00 | 245 |
| mpm02 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **99.5%** | 205 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (99.5%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **99.1%** | 108 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (98.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.9%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **77.5%** | 2,431 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (52.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,275 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 921 | ZA | cpt01, jnb01 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 2,403 / 2,925 = 82.2\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 82.2% of tests cross at least one IXP (2,403 / 2,925)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 92.9% | 0.93 | 168 |
| jnb01 | 90.9% | 0.91 | 2,469 |
| jnb02 | 0.3% | 0.00 | 286 |
| mpm02 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **100.0%** | 169 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **95.0%** | 121 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (94.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.8%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **80.4%** | 2,635 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (53.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (26.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,418 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 985 | ZA | cpt01, jnb01, jnb02 |

### May 2026

A crossing rate this high ($f_{\text{IXP}} = 442 / 599 = 73.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 73.8% of tests cross at least one IXP (442 / 599)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 93.9% | 0.94 | 49 |
| jnb01 | 83.7% | 0.84 | 472 |
| jnb02 | 1.3% | 0.01 | 78 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **100.0%** | 11 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **73.3%** | 587 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (60.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (13.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 353 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 89 | ZA | cpt01, jnb01, jnb02 |

### June 2026

A crossing rate this high ($f_{\text{IXP}} = 1,619 / 2,288 = 70.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 70.8% of tests cross at least one IXP (1,619 / 2,288)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 84.1% | 0.84 | 138 |
| jnb01 | 80.6% | 0.81 | 1,865 |
| jnb02 | 0.0% | 0.00 | 285 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **100.0%** | 5 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (60.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (40.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **97.8%** | 45 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (15.6%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **70.2%** | 2,238 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (46.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (23.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,049 | ZA | cpt01, jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 570 | ZA | cpt01, jnb01 |

### July 2026

With a crossing rate of $f_{\text{IXP}} = 2,455 / 3,563 = 68.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 68.9% of tests cross at least one IXP (2,455 / 3,563)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 85.5% | 0.85 | 330 |
| jnb01 | 80.9% | 0.81 | 2,670 |
| jnb02 | 0.0% | 0.00 | 33 |
| jnb03 | 1.6% | 0.02 | 513 |
| mpm02 | 35.3% | 0.35 | 17 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **89.0%** | 118 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.8%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **85.6%** | 111 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.8%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **67.6%** | 3,334 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (44.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (23.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,474 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 981 | ZA | cpt01, jnb01, jnb03 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 1,751 / 2,231 = 78.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 78.5% of tests cross at least one IXP (1,751 / 2,231)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 93.8% | 0.94 | 130 |
| jnb01 | 88.1% | 0.88 | 1,834 |
| jnb03 | 4.2% | 0.04 | 262 |
| mpm02 | 60.0% | 0.60 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **94.7%** | 133 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (6.8%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **90.6%** | 170 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.1%) |
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **83.3%** | 6 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.3%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **76.3%** | 1,922 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (49.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (27.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 959 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 792 | ZA | cpt01, jnb01, jnb03, mpm02 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 2,350 / 3,053 = 77.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 77.0% of tests cross at least one IXP (2,350 / 3,053)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 80.8% | 0.81 | 307 |
| jnb01 | 86.9% | 0.87 | 2,410 |
| jnb03 | 0.0% | 0.00 | 325 |
| mpm02 | 63.6% | 0.64 | 11 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **93.9%** | 230 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (63.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (30.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **91.0%** | 134 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.5%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **74.8%** | 2,689 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (47.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (27.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1,359 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 991 | ZA | cpt01, jnb01 |

### October 2026

A crossing rate this high ($f_{\text{IXP}} = 3,729 / 4,485 = 83.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 83.1% of tests cross at least one IXP (3,729 / 4,485)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 96.8% | 0.97 | 400 |
| jnb01 | 95.1% | 0.95 | 3,509 |
| jnb03 | 0.2% | 0.00 | 568 |
| mpm02 | 42.9% | 0.43 | 7 |
| nbo01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **100.0%** | 2 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **93.8%** | 224 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (83.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.7%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **90.2%** | 133 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.8%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **82.3%** | 4,126 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (48.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (34.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2,187 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,542 | ZA | cpt01, jnb01, jnb03, mpm02, nbo01 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 3,897 / 4,447 = 87.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 87.6% of tests cross at least one IXP (3,897 / 4,447)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 256 |
| jnb01 | 100.0% | 1.00 | 3,623 |
| jnb03 | 2.0% | 0.02 | 559 |
| mpm02 | 100.0% | 1.00 | 7 |
| nbo01 | 0.0% | 0.00 | 1 |
| tnr01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36999](https://asrank.caida.org/asns/36999) | Telecom Namibia | **90.9%** | 11 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (90.9%) |
| [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | **87.7%** | 4,016 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (81.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.5%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **87.5%** | 136 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.2%), [CINX](https://www.peeringdb.com/search?q=CINX) (1.5%) |
| [AS37009](https://asrank.caida.org/asns/37009) | MTC - Mobile Telecommunications, L. | **86.6%** | 284 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (82.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3,509 | ZA | cpt01, jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 386 | ZA | cpt01, jnb01, jnb03, tnr01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 2 | ZA | cpt01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **US** is the most common transit country (16.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 16.9% | 310 |
| ES | 16.9% | 310 |
| PT | 16.9% | 310 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 16.9% | 311 |
| IT | 16.9% | 310 |
| EU | 0.3% | 6 |
| GB | 0.3% | 5 |

### February 2025

By IP geolocation, **PT** is the most common transit country (16.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PT | 16.0% | 1,078 |
| US | 16.0% | 1,077 |
| ES | 15.9% | 1,073 |
| FR | 0.2% | 11 |
| ZA | 0.1% | 5 |
| GB | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 16.1% | 1,084 |
| IT | 16.0% | 1,077 |
| MU | 0.6% | 39 |
| GB | 0.2% | 13 |
| EU | 0.2% | 13 |
| ZA | 0.1% | 5 |

### March 2025

By IP geolocation, **US** is the most common transit country (14.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 14.8% | 1,229 |
| PT | 14.8% | 1,227 |
| ES | 12.2% | 1,015 |
| GB | 0.0% | 4 |
| FR | 0.0% | 4 |
| ZA | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 14.8% | 1,232 |
| IT | 14.8% | 1,229 |
| MU | 1.5% | 122 |
| EU | 0.1% | 8 |
| GB | 0.1% | 5 |
| ZA | 0.0% | 4 |

### April 2025

By IP geolocation, **US** is the most common transit country (10.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 10.6% | 491 |
| PT | 10.2% | 474 |
| FI | 1.6% | 74 |
| GB | 0.8% | 36 |
| SE | 0.6% | 28 |
| JP | 0.5% | 25 |
| DE | 0.1% | 4 |
| ZA | 0.1% | 4 |
| ES | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 13.3% | 619 |
| IT | 10.2% | 474 |
| GB | 2.5% | 114 |
| MU | 1.6% | 72 |
| SE | 1.2% | 57 |
| EU | 1.1% | 49 |
| ZA | 0.1% | 4 |

### May 2025

By IP geolocation, **US** is the most common transit country (13.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 13.7% | 905 |
| PT | 12.9% | 850 |
| FI | 2.9% | 190 |
| ES | 1.5% | 102 |
| JP | 0.9% | 62 |
| GB | 0.8% | 54 |
| SG | 0.4% | 28 |
| DE | 0.4% | 26 |
| SE | 0.4% | 25 |
| FR | 0.3% | 18 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 23.7% | 1,568 |
| IT | 12.7% | 842 |
| GB | 3.1% | 202 |
| MU | 1.7% | 115 |
| EU | 1.6% | 106 |
| SE | 1.3% | 87 |

### June 2025

By IP geolocation, **ES** is the most common transit country (9.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 9.9% | 699 |
| PT | 9.9% | 699 |
| DE | 9.9% | 695 |
| GB | 7.6% | 538 |
| FR | 7.6% | 538 |
| NL | 4.7% | 331 |
| US | 2.3% | 161 |
| MU | 0.3% | 19 |
| ZA | 0.1% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 20.0% | 1,407 |
| IT | 2.3% | 161 |
| MU | 1.8% | 126 |

### July 2025

By IP geolocation, **GB** is the most common transit country (19.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 19.9% | 995 |
| FR | 19.2% | 958 |
| PT | 19.2% | 956 |
| ES | 19.1% | 954 |
| NL | 10.7% | 536 |
| SE | 0.4% | 22 |
| US | 0.2% | 11 |
| JP | 0.2% | 11 |
| ZA | 0.2% | 9 |
| DE | 0.1% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 29.9% | 1,494 |
| GB | 2.4% | 119 |
| EU | 1.4% | 70 |
| SE | 0.7% | 33 |
| MU | 0.5% | 24 |
| ZA | 0.2% | 9 |

### August 2025

By IP geolocation, **GB** is the most common transit country (38.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 38.9% | 1,270 |
| FR | 38.8% | 1,265 |
| ES | 38.7% | 1,263 |
| PT | 38.7% | 1,263 |
| DE | 27.0% | 881 |
| NL | 23.4% | 763 |
| ZA | 0.4% | 14 |
| MU | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 48.9% | 1,594 |
| MU | 1.1% | 35 |
| ZA | 0.4% | 14 |

### September 2025

By IP geolocation, **PT** is the most common transit country (15.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PT | 15.0% | 349 |
| GB | 14.9% | 348 |
| ES | 14.9% | 348 |
| DE | 14.9% | 348 |
| FR | 14.9% | 347 |
| NL | 8.9% | 207 |
| ZA | 0.2% | 4 |
| US | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 24.4% | 568 |
| MU | 1.5% | 35 |
| ZA | 0.2% | 4 |

### October 2025

By IP geolocation, **GB** is the most common transit country (11.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 11.3% | 359 |
| ES | 11.3% | 359 |
| FR | 11.3% | 359 |
| PT | 11.3% | 359 |
| DE | 11.2% | 355 |
| NL | 4.1% | 131 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 22.4% | 711 |
| MU | 0.7% | 23 |

### November 2025

By IP geolocation, **FR** is the most common transit country (13.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 13.6% | 265 |
| GB | 13.6% | 264 |
| ES | 13.6% | 264 |
| PT | 13.6% | 264 |
| DE | 13.5% | 263 |
| NL | 1.4% | 28 |
| RU | 0.6% | 11 |
| UZ | 0.6% | 11 |
| ZA | 0.2% | 4 |
| US | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 25.7% | 500 |
| MU | 0.6% | 11 |
| RU | 0.6% | 11 |
| UZ | 0.6% | 11 |
| ZA | 0.2% | 4 |
| IT | 0.1% | 1 |

### December 2025

By IP geolocation, **ES** is the most common transit country (21.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 21.2% | 159 |
| FR | 21.2% | 159 |
| GB | 21.1% | 158 |
| PT | 21.1% | 158 |
| DE | 21.0% | 157 |
| NL | 17.6% | 132 |
| ZA | 0.7% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 32.8% | 246 |
| ZA | 0.7% | 5 |

### January 2026

By IP geolocation, **ES** is the most common transit country (12.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 12.7% | 262 |
| DE | 12.7% | 262 |
| PT | 12.7% | 262 |
| GB | 12.2% | 251 |
| FR | 11.6% | 239 |
| NL | 10.3% | 213 |
| US | 1.3% | 26 |
| ZA | 0.7% | 15 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 23.7% | 488 |
| MU | 2.4% | 49 |
| ZA | 0.7% | 15 |

### February 2026

By IP geolocation, **ES** is the most common transit country (12.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 12.5% | 327 |
| PT | 12.5% | 327 |
| GB | 12.3% | 321 |
| NL | 10.8% | 283 |
| FR | 6.5% | 171 |
| DE | 6.4% | 168 |
| US | 6.2% | 163 |
| ZA | 0.3% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 24.9% | 650 |
| MU | 3.9% | 103 |
| ZA | 0.3% | 9 |

### March 2026

By IP geolocation, **ES** is the most common transit country (11.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 11.0% | 303 |
| FR | 11.0% | 303 |
| PT | 11.0% | 303 |
| GB | 10.9% | 300 |
| NL | 10.8% | 297 |
| US | 2.5% | 68 |
| ZA | 0.1% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 20.0% | 548 |
| MU | 3.9% | 108 |
| ZA | 0.1% | 3 |

### April 2026

By IP geolocation, **GB** is the most common transit country (8.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 8.2% | 241 |
| ES | 8.2% | 241 |
| FR | 8.2% | 241 |
| PT | 8.2% | 241 |
| NL | 7.5% | 218 |
| US | 7.3% | 214 |
| ZA | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 17.9% | 523 |
| MU | 4.1% | 121 |
| ZA | 0.1% | 2 |

### May 2026

By IP geolocation, **GB** is the most common transit country (13.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 13.4% | 80 |
| ES | 13.4% | 80 |
| FR | 13.4% | 80 |
| PT | 13.4% | 80 |
| US | 13.0% | 78 |
| NL | 12.9% | 77 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 26.4% | 158 |
| MU | 0.2% | 1 |

### June 2026

By IP geolocation, **GB** is the most common transit country (16.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 16.7% | 383 |
| ES | 16.7% | 383 |
| PT | 16.7% | 383 |
| FR | 16.7% | 381 |
| NL | 15.1% | 345 |
| US | 3.9% | 89 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 29.2% | 668 |
| MU | 0.2% | 5 |

### July 2026

By IP geolocation, **ES** is the most common transit country (15.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 15.7% | 561 |
| PT | 15.7% | 561 |
| FR | 15.7% | 560 |
| GB | 15.2% | 541 |
| NL | 11.3% | 403 |
| ZA | 0.5% | 17 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 31.1% | 1,108 |
| MU | 3.1% | 111 |
| ZA | 0.5% | 17 |

### August 2026

By IP geolocation, **ES** is the most common transit country (10.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ES | 10.3% | 229 |
| PT | 10.3% | 229 |
| FR | 10.0% | 224 |
| GB | 10.0% | 222 |
| NL | 6.9% | 154 |
| US | 0.2% | 5 |
| ZA | 0.2% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 22.0% | 491 |
| MU | 7.6% | 170 |
| ZA | 0.2% | 5 |

### September 2026

By IP geolocation, **PT** is the most common transit country (12.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PT | 12.3% | 376 |
| ES | 12.2% | 372 |
| US | 12.2% | 372 |
| ZA | 0.4% | 11 |
| FR | 0.2% | 6 |
| GB | 0.1% | 2 |
| NL | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 23.0% | 703 |
| MU | 4.4% | 134 |
| ZA | 0.4% | 11 |

### October 2026

By IP geolocation, **PT** is the most common transit country (4.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PT | 4.2% | 187 |
| ES | 4.2% | 187 |
| US | 4.1% | 185 |
| ZA | 0.2% | 8 |
| FR | 0.1% | 4 |
| GB | 0.0% | 1 |
| NL | 0.0% | 1 |
| MW | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 16.9% | 757 |
| MU | 3.0% | 133 |
| ZA | 0.2% | 7 |
| MW | 0.0% | 1 |

### November 2026

By IP geolocation, **ZA** is the most common transit country (0.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 0.2% | 9 |
| US | 0.0% | 2 |
| GB | 0.0% | 1 |
| NL | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 12.6% | 559 |
| MU | 3.1% | 136 |
| ZA | 0.2% | 7 |
| MW | 0.0% | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from NA is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

1,836 of 1,836 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 82.8% | 1,520 |
| `NA -> PT -> ES -> US -> ZA` | 16.9% | 310 |
| `NA -> NL` | 0.3% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 82.8% | 1,520 |
| NA → PT | 16.9% | 310 |
| PT → ES | 16.9% | 310 |
| ES → US | 16.9% | 310 |
| US → ZA | 16.9% | 310 |
| NA → NL | 0.3% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,830 | 2 | NA (83%) *(first hop)* | -- |
| PT | 310 | 1 | NA (100%) *(first hop)* | -- |
| ES | 310 | 1 | PT (100%) **gated** | PT |
| US | 310 | 1 | ES (100%) **gated** | ES, PT |
| NL | 6 | 1 | NA (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **PT** (100%), **US** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

6,734 of 6,734 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 83.7% | 5,639 |
| `NA -> PT -> ES -> US -> ZA` | 15.8% | 1,062 |
| `NA -> NL` | 0.2% | 13 |
| `NA -> PT -> ES -> FR -> US -> ZA` | 0.1% | 9 |
| `NA -> PT -> ZA -> MZ` | 0.1% | 5 |
| `NA -> US -> ZA` | 0.1% | 4 |
| `NA -> PT -> ES -> FR -> GB -> US -> ZA` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 83.7% | 5,639 |
| NA → PT | 16.0% | 1,078 |
| US → ZA | 16.0% | 1,077 |
| PT → ES | 15.9% | 1,073 |
| ES → US | 15.8% | 1,062 |
| NA → NL | 0.2% | 13 |
| ES → FR | 0.2% | 11 |
| FR → US | 0.1% | 9 |
| PT → ZA | 0.1% | 5 |
| ZA → MZ | 0.1% | 5 |
| NA → US | 0.1% | 4 |
| FR → GB | 0.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 6,721 | 3 | NA (84%) *(first hop)* | -- |
| PT | 1,078 | 1 | NA (100%) *(first hop)* | -- |
| US | 1,077 | 4 | ES (99%) **gated** | -- |
| ES | 1,073 | 1 | PT (100%) **gated** | PT |
| NL | 13 | 1 | NA (100%) *(first hop)* | -- |
| FR | 11 | 1 | ES (100%) **gated** | ES, PT |
| MZ | 5 | 1 | ZA (100%) **gated** | PT, ZA |
| GB | 2 | 1 | FR (100%) **gated** | ES, FR, PT |

Gated relationships found: **US** behind **ES** (99%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

8,310 of 8,310 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 85.1% | 7,069 |
| `NA -> PT -> ES -> US -> ZA` | 12.2% | 1,011 |
| `NA -> PT -> US -> ZA` | 2.6% | 212 |
| `NA -> NL` | 0.1% | 8 |
| `NA -> PT -> ES -> FR -> GB -> US -> ZA` | 0.0% | 4 |
| `NA -> ZA -> MZ` | 0.0% | 4 |
| `NA -> US -> ZA` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 85.1% | 7,073 |
| US → ZA | 14.8% | 1,229 |
| NA → PT | 14.8% | 1,227 |
| PT → ES | 12.2% | 1,015 |
| ES → US | 12.2% | 1,011 |
| PT → US | 2.6% | 212 |
| NA → NL | 0.1% | 8 |
| ES → FR | 0.0% | 4 |
| FR → GB | 0.0% | 4 |
| GB → US | 0.0% | 4 |
| ZA → MZ | 0.0% | 4 |
| NA → US | 0.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 8,302 | 2 | NA (85%) *(first hop)* | -- |
| US | 1,229 | 4 | ES (82%) **gated** | -- |
| PT | 1,227 | 1 | NA (100%) *(first hop)* | -- |
| ES | 1,015 | 1 | PT (100%) **gated** | PT |
| NL | 8 | 1 | NA (100%) *(first hop)* | -- |
| FR | 4 | 1 | ES (100%) **gated** | ES, PT |
| GB | 4 | 1 | FR (100%) **gated** | ES, FR, PT |
| MZ | 4 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **US** behind **ES** (82%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

4,645 of 4,645 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 85.7% | 3,979 |
| `NA -> PT -> US -> ZA` | 10.2% | 472 |
| `NA -> FI -> ZA` | 1.6% | 74 |
| `NA -> NL` | 1.2% | 57 |
| `NA -> JP -> GB -> NL` | 0.4% | 19 |
| `NA -> SE -> GB -> NL` | 0.4% | 17 |
| `NA -> SE -> US -> NL` | 0.2% | 11 |
| `NA -> JP -> US -> NL` | 0.1% | 6 |
| `NA -> DE -> NL` | 0.1% | 4 |
| `NA -> ZA -> MZ` | 0.1% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 85.7% | 3,983 |
| NA → PT | 10.2% | 474 |
| US → ZA | 10.2% | 474 |
| PT → US | 10.2% | 472 |
| NA → FI | 1.6% | 74 |
| FI → ZA | 1.6% | 74 |
| NA → NL | 1.2% | 57 |
| GB → NL | 0.8% | 36 |
| NA → SE | 0.6% | 28 |
| NA → JP | 0.5% | 25 |
| JP → GB | 0.4% | 19 |
| US → NL | 0.4% | 17 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,531 | 3 | NA (88%) *(first hop)* | -- |
| US | 491 | 4 | PT (96%) **gated** | -- |
| PT | 474 | 1 | NA (100%) *(first hop)* | -- |
| NL | 114 | 4 | NA (50%) *(first hop)* | -- |
| FI | 74 | 1 | NA (100%) *(first hop)* | -- |
| GB | 36 | 2 | JP (53%) | -- |
| SE | 28 | 1 | NA (100%) *(first hop)* | -- |
| JP | 25 | 1 | NA (100%) *(first hop)* | -- |
| DE | 4 | 1 | NA (100%) *(first hop)* | -- |
| MZ | 4 | 1 | ZA (100%) **gated** | ZA |
| ES | 2 | 1 | PT (100%) **gated** | PT |

Gated relationships found: **US** behind **PT** (96%), **MZ** behind **ZA** (100%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

6,612 of 6,612 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 81.2% | 5,370 |
| `NA -> PT -> US -> ZA` | 10.7% | 710 |
| `NA -> FI -> ZA` | 2.9% | 190 |
| `NA -> NL` | 1.7% | 115 |
| `NA -> JP -> US -> NL` | 0.8% | 53 |
| `NA -> PT -> ES -> US -> ZA` | 0.6% | 39 |
| `NA -> PT -> US -> SG -> ZA` | 0.4% | 28 |
| `NA -> DE -> PT -> ES -> US -> ZA` | 0.4% | 25 |
| `NA -> PT -> ES -> GB -> US -> ZA` | 0.3% | 20 |
| `NA -> SE -> GB -> NL` | 0.2% | 15 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 81.2% | 5,370 |
| NA → PT | 12.5% | 824 |
| US → ZA | 12.2% | 804 |
| PT → US | 11.3% | 748 |
| NA → FI | 2.9% | 190 |
| FI → ZA | 2.9% | 190 |
| NA → NL | 1.7% | 115 |
| PT → ES | 1.5% | 102 |
| ES → US | 1.0% | 64 |
| US → NL | 1.0% | 63 |
| NA → JP | 0.9% | 62 |
| JP → US | 0.8% | 53 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 6,410 | 6 | NA (84%) *(first hop)* | -- |
| US | 905 | 6 | PT (83%) **gated** | -- |
| PT | 850 | 2 | NA (97%) *(first hop)* | -- |
| NL | 202 | 3 | NA (57%) *(first hop)* | -- |
| FI | 190 | 1 | NA (100%) *(first hop)* | -- |
| ES | 102 | 1 | PT (100%) **gated** | PT |
| JP | 62 | 1 | NA (100%) *(first hop)* | -- |
| GB | 54 | 4 | ES (37%) | -- |
| SG | 28 | 1 | US (100%) **gated** | PT, US |
| DE | 26 | 1 | NA (100%) *(first hop)* | -- |
| SE | 25 | 1 | NA (100%) *(first hop)* | -- |
| FR | 18 | 1 | ES (100%) **gated** | ES, PT |

Gated relationships found: **US** behind **PT** (83%), **ES** behind **PT** (100%), **SG** behind **US** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

7,047 of 7,047 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 89.8% | 6,329 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 4.7% | 331 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 2.5% | 178 |
| `NA -> DE -> PT -> ES -> US -> ZA` | 2.2% | 157 |
| `NA -> DE -> PT -> ES -> FR -> GB -> CA` | 0.3% | 20 |
| `NA -> MU -> ZA` | 0.3% | 19 |
| `NA -> ZA -> DE -> PT -> ES -> FR -> GB -> CA` | 0.1% | 9 |
| `NA -> PT -> ES -> US -> ZA` | 0.1% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 89.9% | 6,338 |
| PT → ES | 9.9% | 699 |
| DE → PT | 9.9% | 695 |
| NA → DE | 9.7% | 686 |
| ES → FR | 7.6% | 538 |
| FR → GB | 7.6% | 538 |
| GB → NL | 4.7% | 331 |
| NL → ZA | 4.7% | 331 |
| GB → ZA | 2.5% | 178 |
| ES → US | 2.3% | 161 |
| US → ZA | 2.3% | 161 |
| GB → CA | 0.4% | 29 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 7,027 | 5 | NA (90%) *(first hop)* | -- |
| PT | 699 | 2 | DE (99%) **gated** | -- |
| ES | 699 | 1 | PT (100%) **gated** | PT |
| DE | 695 | 2 | NA (99%) *(first hop)* | -- |
| FR | 538 | 1 | ES (100%) **gated** | DE, ES, PT |
| GB | 538 | 1 | FR (100%) **gated** | DE, ES, FR, PT |
| NL | 331 | 1 | GB (100%) **gated** | DE, ES, FR, GB, PT |
| US | 161 | 1 | ES (100%) **gated** | ES, PT |
| CA | 29 | 1 | GB (100%) **gated** | DE, ES, FR, GB, PT |
| MU | 19 | 1 | NA (100%) *(first hop)* | -- |

Gated relationships found: **PT** behind **DE** (99%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

4,991 of 4,991 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 78.1% | 3,896 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 10.6% | 528 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 8.5% | 425 |
| `NA -> NL` | 1.6% | 78 |
| `NA -> SE -> GB -> NL` | 0.3% | 16 |
| `NA -> JP -> GB -> NL` | 0.2% | 8 |
| `NA -> ZA -> MZ` | 0.1% | 7 |
| `NA -> GB -> ZA` | 0.1% | 6 |
| `NA -> SE -> US -> NL` | 0.1% | 6 |
| `NA -> GB -> NL` | 0.1% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 78.2% | 3,903 |
| FR → GB | 19.2% | 958 |
| NA → PT | 19.2% | 956 |
| ES → FR | 19.1% | 954 |
| PT → ES | 19.1% | 953 |
| GB → NL | 11.3% | 564 |
| NL → ZA | 10.7% | 536 |
| GB → ZA | 8.6% | 431 |
| NA → NL | 1.6% | 78 |
| NA → SE | 0.4% | 22 |
| SE → GB | 0.3% | 16 |
| NA → GB | 0.2% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,872 | 4 | NA (80%) *(first hop)* | -- |
| GB | 995 | 5 | FR (96%) **gated** | -- |
| FR | 958 | 3 | ES (100%) **gated** | -- |
| PT | 956 | 1 | NA (100%) *(first hop)* | -- |
| ES | 954 | 2 | PT (100%) **gated** | -- |
| NL | 655 | 4 | GB (86%) **gated** | -- |
| SE | 22 | 1 | NA (100%) *(first hop)* | -- |
| US | 11 | 3 | SE (55%) | -- |
| JP | 11 | 1 | NA (100%) *(first hop)* | -- |
| MZ | 9 | 1 | ZA (100%) **gated** | ZA |
| DE | 6 | 1 | NA (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **FR** (96%), **FR** behind **ES** (100%), **ES** behind **PT** (100%), **NL** behind **GB** (86%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

3,262 of 3,262 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 60.5% | 1,975 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 16.3% | 532 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 10.5% | 342 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 6.7% | 220 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 5.0% | 164 |
| `NA -> ZA -> MZ` | 0.3% | 9 |
| `NA -> GB -> NL -> ZA` | 0.2% | 5 |
| `NA -> DE -> PT -> ZA -> MZ` | 0.2% | 5 |
| `NA -> ES -> FR -> GB -> NL -> ZA` | 0.1% | 3 |
| `NA -> DE -> NL -> ZA` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 60.8% | 1,984 |
| FR → GB | 38.8% | 1,265 |
| ES → FR | 38.7% | 1,263 |
| PT → ES | 38.6% | 1,258 |
| NA → DE | 27.0% | 881 |
| DE → PT | 26.9% | 879 |
| NL → ZA | 23.4% | 763 |
| GB → NL | 23.3% | 761 |
| GB → ZA | 15.6% | 509 |
| NA → PT | 11.8% | 384 |
| ZA → MZ | 0.4% | 14 |
| NA → GB | 0.2% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,262 | 5 | NA (61%) *(first hop)* | -- |
| GB | 1,270 | 2 | FR (100%) **gated** | -- |
| FR | 1,265 | 2 | ES (100%) **gated** | -- |
| PT | 1,263 | 2 | DE (70%) | -- |
| ES | 1,263 | 2 | PT (100%) **gated** | -- |
| DE | 881 | 1 | NA (100%) *(first hop)* | -- |
| NL | 763 | 2 | GB (100%) **gated** | -- |
| MZ | 14 | 1 | ZA (100%) **gated** | ZA |
| MU | 1 | 1 | NA (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **FR** (100%), **FR** behind **ES** (100%), **ES** behind **PT** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

2,332 of 2,332 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 84.9% | 1,979 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 8.8% | 206 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 6.0% | 140 |
| `NA -> ZA -> MZ` | 0.1% | 3 |
| `NA -> DE -> PT -> ZA -> MZ` | 0.0% | 1 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 0.0% | 1 |
| `NA -> DE -> PT -> ES -> US -> ZA` | 0.0% | 1 |
| `NA -> GB -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 85.0% | 1,982 |
| NA → DE | 14.9% | 348 |
| DE → PT | 14.9% | 348 |
| PT → ES | 14.9% | 348 |
| ES → FR | 14.9% | 347 |
| FR → GB | 14.9% | 347 |
| GB → NL | 8.9% | 207 |
| NL → ZA | 8.9% | 207 |
| GB → ZA | 6.0% | 141 |
| ZA → MZ | 0.2% | 4 |
| PT → ZA | 0.0% | 1 |
| NA → PT | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,332 | 5 | NA (85%) *(first hop)* | -- |
| PT | 349 | 2 | DE (100%) **gated** | -- |
| DE | 348 | 1 | NA (100%) *(first hop)* | -- |
| ES | 348 | 1 | PT (100%) **gated** | PT |
| GB | 348 | 2 | FR (100%) **gated** | -- |
| FR | 347 | 1 | ES (100%) **gated** | ES, PT |
| NL | 207 | 1 | GB (100%) **gated** | ES, FR, GB, PT |
| MZ | 4 | 1 | ZA (100%) **gated** | ZA |
| US | 1 | 1 | ES (100%) **gated** | DE, ES, PT |

Gated relationships found: **PT** behind **DE** (100%), **ES** behind **PT** (100%), **GB** behind **FR** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

3,168 of 3,168 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 88.7% | 2,809 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 7.1% | 224 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 4.1% | 131 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 0.1% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 88.7% | 2,809 |
| PT → ES | 11.3% | 359 |
| ES → FR | 11.3% | 359 |
| FR → GB | 11.3% | 359 |
| NA → DE | 11.2% | 355 |
| DE → PT | 11.2% | 355 |
| GB → ZA | 7.2% | 228 |
| GB → NL | 4.1% | 131 |
| NL → ZA | 4.1% | 131 |
| NA → PT | 0.1% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,168 | 3 | NA (89%) *(first hop)* | -- |
| PT | 359 | 2 | DE (99%) **gated** | -- |
| ES | 359 | 1 | PT (100%) **gated** | PT |
| FR | 359 | 1 | ES (100%) **gated** | ES, PT |
| GB | 359 | 1 | FR (100%) **gated** | ES, FR, PT |
| DE | 355 | 1 | NA (100%) *(first hop)* | -- |
| NL | 131 | 1 | GB (100%) **gated** | DE, ES, FR, GB, PT |

Gated relationships found: **PT** behind **DE** (99%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

1,948 of 1,948 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 85.6% | 1,668 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 12.1% | 235 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 1.4% | 28 |
| `NA -> UZ -> RU -> PK` | 0.6% | 11 |
| `NA -> ZA -> MZ` | 0.2% | 4 |
| `NA -> FR -> US -> ZA` | 0.1% | 1 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 85.8% | 1,672 |
| PT → ES | 13.6% | 264 |
| ES → FR | 13.6% | 264 |
| FR → GB | 13.6% | 264 |
| NA → DE | 13.5% | 263 |
| DE → PT | 13.5% | 263 |
| GB → ZA | 12.1% | 236 |
| GB → NL | 1.4% | 28 |
| NL → ZA | 1.4% | 28 |
| NA → UZ | 0.6% | 11 |
| UZ → RU | 0.6% | 11 |
| RU → PK | 0.6% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,937 | 4 | NA (86%) *(first hop)* | -- |
| FR | 265 | 2 | ES (100%) **gated** | -- |
| PT | 264 | 2 | DE (100%) **gated** | -- |
| ES | 264 | 1 | PT (100%) **gated** | PT |
| GB | 264 | 1 | FR (100%) **gated** | ES, FR, PT |
| DE | 263 | 1 | NA (100%) *(first hop)* | -- |
| NL | 28 | 1 | GB (100%) **gated** | DE, ES, FR, GB, PT |
| UZ | 11 | 1 | NA (100%) *(first hop)* | -- |
| RU | 11 | 1 | UZ (100%) **gated** | UZ |
| PK | 11 | 1 | RU (100%) **gated** | RU, UZ |
| MZ | 4 | 1 | ZA (100%) **gated** | ZA |
| US | 1 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **FR** behind **ES** (100%), **PT** behind **DE** (100%), **ES** behind **PT** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

749 of 749 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 78.1% | 585 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 17.0% | 127 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 3.6% | 27 |
| `NA -> ZA -> DE -> PT -> ES -> FR -> MZ` | 0.4% | 3 |
| `NA -> ZA -> MZ` | 0.3% | 2 |
| `NA -> GB -> NL -> ZA` | 0.3% | 2 |
| `NA -> ES -> FR -> GB -> NL -> ZA` | 0.1% | 1 |
| `NA -> NL -> ZA` | 0.1% | 1 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 78.8% | 590 |
| ES → FR | 21.2% | 159 |
| PT → ES | 21.1% | 158 |
| DE → PT | 21.0% | 157 |
| FR → GB | 20.8% | 156 |
| NA → DE | 20.6% | 154 |
| NL → ZA | 17.6% | 132 |
| GB → NL | 17.5% | 131 |
| GB → ZA | 3.6% | 27 |
| ZA → DE | 0.4% | 3 |
| FR → MZ | 0.4% | 3 |
| ZA → MZ | 0.3% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 749 | 3 | NA (79%) *(first hop)* | -- |
| ES | 159 | 2 | PT (99%) **gated** | -- |
| FR | 159 | 1 | ES (100%) **gated** | ES |
| PT | 158 | 2 | DE (99%) **gated** | -- |
| GB | 158 | 2 | FR (99%) **gated** | -- |
| DE | 157 | 2 | NA (98%) *(first hop)* | -- |
| NL | 132 | 2 | GB (99%) **gated** | -- |
| MZ | 5 | 2 | FR (60%) | ZA |

Gated relationships found: **ES** behind **PT** (99%), **FR** behind **ES** (100%), **PT** behind **DE** (99%), **GB** behind **FR** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

2,060 of 2,060 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 87.0% | 1,792 |
| `NA -> DE -> PT -> ES -> FR -> GB -> NL -> ZA` | 9.1% | 187 |
| `NA -> DE -> PT -> ES -> FR -> GB -> ZA` | 1.8% | 38 |
| `NA -> DE -> PT -> ES -> US -> GB -> NL -> ZA` | 1.0% | 20 |
| `NA -> DE -> PT -> ES -> FR -> ZA -> MZ` | 0.4% | 9 |
| `NA -> ZA -> MZ` | 0.3% | 6 |
| `NA -> DE -> PT -> ES -> FR -> US -> GB -> NL -> ZA` | 0.1% | 3 |
| `NA -> DE -> PT -> ES -> FR -> NL -> ZA` | 0.1% | 2 |
| `NA -> DE -> PT -> ES -> US -> GB -> ZA` | 0.1% | 2 |
| `NA -> DE -> PT -> ES -> US -> NL -> GB -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 87.3% | 1,798 |
| NA → DE | 12.7% | 262 |
| DE → PT | 12.7% | 262 |
| PT → ES | 12.7% | 262 |
| ES → FR | 11.6% | 239 |
| FR → GB | 10.9% | 225 |
| NL → ZA | 10.3% | 212 |
| GB → NL | 10.2% | 210 |
| GB → ZA | 2.0% | 41 |
| US → GB | 1.2% | 25 |
| ES → US | 1.1% | 23 |
| ZA → MZ | 0.7% | 15 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,060 | 4 | NA (87%) *(first hop)* | -- |
| DE | 262 | 1 | NA (100%) *(first hop)* | -- |
| PT | 262 | 1 | DE (100%) **gated** | DE |
| ES | 262 | 1 | PT (100%) **gated** | DE, PT |
| GB | 251 | 3 | FR (90%) **gated** | DE, ES, PT |
| FR | 239 | 1 | ES (100%) **gated** | DE, ES, PT |
| NL | 213 | 3 | GB (99%) **gated** | DE, ES, PT |
| US | 26 | 2 | ES (88%) **gated** | DE, ES, PT |
| MZ | 15 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **PT** behind **DE** (100%), **ES** behind **PT** (100%), **GB** behind **FR** (90%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

2,613 of 2,613 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 87.4% | 2,283 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 5.4% | 142 |
| `NA -> DE -> PT -> ES -> US -> GB -> NL -> ZA` | 5.1% | 132 |
| `NA -> DE -> PT -> ES -> US -> GB -> ZA` | 0.9% | 23 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 0.6% | 15 |
| `NA -> DE -> PT -> ES -> FR -> US -> GB -> NL -> ZA` | 0.2% | 6 |
| `NA -> DE -> PT -> ES -> FR -> ZA -> MZ` | 0.2% | 4 |
| `NA -> ZA -> MZ` | 0.1% | 3 |
| `NA -> PT -> ES -> FR -> ZA -> MZ` | 0.1% | 2 |
| `NA -> DE -> PT -> ES -> FR -> US -> NL -> GB -> ZA` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 87.5% | 2,286 |
| PT → ES | 12.5% | 327 |
| GB → NL | 10.8% | 281 |
| NL → ZA | 10.8% | 281 |
| ES → FR | 6.5% | 171 |
| NA → DE | 6.4% | 168 |
| DE → PT | 6.4% | 168 |
| US → GB | 6.2% | 161 |
| NA → PT | 6.1% | 159 |
| FR → GB | 6.0% | 157 |
| ES → US | 5.9% | 155 |
| GB → ZA | 1.5% | 40 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,613 | 4 | NA (87%) *(first hop)* | -- |
| PT | 327 | 2 | DE (51%) | -- |
| ES | 327 | 1 | PT (100%) **gated** | PT |
| GB | 321 | 4 | US (50%) | ES, PT |
| NL | 283 | 2 | GB (99%) **gated** | ES, PT |
| FR | 171 | 1 | ES (100%) **gated** | ES, PT |
| DE | 168 | 1 | NA (100%) *(first hop)* | -- |
| US | 163 | 2 | ES (95%) **gated** | DE, ES, PT |
| MZ | 9 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **ES** behind **PT** (100%), **NL** behind **GB** (99%), **FR** behind **ES** (100%), **US** behind **ES** (95%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

2,744 of 2,744 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 89.0% | 2,441 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 8.3% | 229 |
| `NA -> US -> PT -> ES -> FR -> GB -> NL -> ZA` | 2.5% | 68 |
| `NA -> PT -> ES -> FR -> ZA -> MZ` | 0.1% | 3 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 0.1% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 89.0% | 2,441 |
| PT → ES | 11.0% | 303 |
| ES → FR | 11.0% | 303 |
| FR → GB | 10.9% | 300 |
| GB → NL | 10.8% | 297 |
| NL → ZA | 10.8% | 297 |
| NA → PT | 8.6% | 235 |
| NA → US | 2.5% | 68 |
| US → PT | 2.5% | 68 |
| FR → ZA | 0.1% | 3 |
| ZA → MZ | 0.1% | 3 |
| GB → ZA | 0.1% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,744 | 4 | NA (89%) *(first hop)* | -- |
| PT | 303 | 2 | NA (78%) *(first hop)* | -- |
| ES | 303 | 1 | PT (100%) **gated** | PT |
| FR | 303 | 1 | ES (100%) **gated** | ES, PT |
| GB | 300 | 1 | FR (100%) **gated** | ES, FR, PT |
| NL | 297 | 1 | GB (100%) **gated** | ES, FR, GB, PT |
| US | 68 | 1 | NA (100%) *(first hop)* | -- |
| MZ | 3 | 1 | ZA (100%) **gated** | ES, FR, PT, ZA |

Gated relationships found: **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

2,925 of 2,925 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 91.7% | 2,682 |
| `NA -> US -> PT -> ES -> FR -> GB -> NL -> ZA` | 6.6% | 194 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 0.8% | 24 |
| `NA -> US -> PT -> ES -> FR -> GB -> ZA` | 0.7% | 20 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 0.1% | 3 |
| `NA -> ZA -> MZ` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 91.8% | 2,684 |
| PT → ES | 8.2% | 241 |
| ES → FR | 8.2% | 241 |
| FR → GB | 8.2% | 241 |
| GB → NL | 7.5% | 218 |
| NL → ZA | 7.5% | 218 |
| NA → US | 7.3% | 214 |
| US → PT | 7.3% | 214 |
| NA → PT | 0.9% | 27 |
| GB → ZA | 0.8% | 23 |
| ZA → MZ | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,925 | 3 | NA (92%) *(first hop)* | -- |
| PT | 241 | 2 | US (89%) **gated** | -- |
| ES | 241 | 1 | PT (100%) **gated** | PT |
| FR | 241 | 1 | ES (100%) **gated** | ES, PT |
| GB | 241 | 1 | FR (100%) **gated** | ES, FR, PT |
| NL | 218 | 1 | GB (100%) **gated** | ES, FR, GB, PT |
| US | 214 | 1 | NA (100%) *(first hop)* | -- |
| MZ | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **PT** behind **US** (89%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

599 of 599 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 86.6% | 519 |
| `NA -> US -> PT -> ES -> FR -> GB -> NL -> ZA` | 12.5% | 75 |
| `NA -> US -> PT -> ES -> FR -> GB -> ZA` | 0.5% | 3 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 0.3% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 86.6% | 519 |
| PT → ES | 13.4% | 80 |
| ES → FR | 13.4% | 80 |
| FR → GB | 13.4% | 80 |
| NA → US | 13.0% | 78 |
| US → PT | 13.0% | 78 |
| GB → NL | 12.9% | 77 |
| NL → ZA | 12.9% | 77 |
| GB → ZA | 0.5% | 3 |
| NA → PT | 0.3% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 599 | 3 | NA (87%) *(first hop)* | -- |
| PT | 80 | 2 | US (98%) **gated** | -- |
| ES | 80 | 1 | PT (100%) **gated** | PT |
| FR | 80 | 1 | ES (100%) **gated** | ES, PT |
| GB | 80 | 1 | FR (100%) **gated** | ES, FR, PT |
| US | 78 | 1 | NA (100%) *(first hop)* | -- |
| NL | 77 | 1 | GB (100%) **gated** | ES, FR, GB, PT |

Gated relationships found: **PT** behind **US** (98%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

2,288 of 2,288 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 83.3% | 1,905 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 11.9% | 272 |
| `NA -> US -> PT -> ES -> FR -> GB -> NL -> ZA` | 3.1% | 71 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 0.9% | 20 |
| `NA -> US -> PT -> ES -> FR -> GB -> ZA` | 0.8% | 18 |
| `NA -> PT -> ES -> GB -> NL -> ZA` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 83.3% | 1,905 |
| PT → ES | 16.7% | 383 |
| ES → FR | 16.7% | 381 |
| FR → GB | 16.7% | 381 |
| GB → NL | 15.1% | 345 |
| NL → ZA | 15.1% | 345 |
| NA → PT | 12.8% | 294 |
| NA → US | 3.9% | 89 |
| US → PT | 3.9% | 89 |
| GB → ZA | 1.7% | 38 |
| ES → GB | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,288 | 3 | NA (83%) *(first hop)* | -- |
| PT | 383 | 2 | NA (77%) *(first hop)* | -- |
| ES | 383 | 1 | PT (100%) **gated** | PT |
| GB | 383 | 2 | FR (99%) **gated** | ES, PT |
| FR | 381 | 1 | ES (100%) **gated** | ES, PT |
| NL | 345 | 1 | GB (100%) **gated** | ES, GB, PT |
| US | 89 | 1 | NA (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **PT** (100%), **GB** behind **FR** (99%), **FR** behind **ES** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

3,563 of 3,563 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 83.9% | 2,988 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 10.7% | 383 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 4.4% | 155 |
| `NA -> PT -> ES -> FR -> NL -> ZA` | 0.5% | 17 |
| `NA -> ZA -> MZ` | 0.4% | 13 |
| `NA -> PT -> ES -> FR -> ZA -> MZ` | 0.1% | 4 |
| `NA -> PT -> ES -> GB -> NL -> ZA` | 0.1% | 2 |
| `NA -> FR -> GB -> NL -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 84.2% | 3,001 |
| NA → PT | 15.7% | 561 |
| PT → ES | 15.7% | 561 |
| ES → FR | 15.7% | 559 |
| FR → GB | 15.1% | 539 |
| NL → ZA | 11.3% | 403 |
| GB → NL | 10.8% | 386 |
| GB → ZA | 4.4% | 155 |
| FR → NL | 0.5% | 17 |
| ZA → MZ | 0.5% | 17 |
| FR → ZA | 0.1% | 4 |
| ES → GB | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,563 | 4 | NA (84%) *(first hop)* | -- |
| PT | 561 | 1 | NA (100%) *(first hop)* | -- |
| ES | 561 | 1 | PT (100%) **gated** | PT |
| FR | 560 | 2 | ES (100%) **gated** | -- |
| GB | 541 | 2 | FR (100%) **gated** | -- |
| NL | 403 | 2 | GB (96%) **gated** | -- |
| MZ | 17 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%), **NL** behind **GB** (96%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

2,231 of 2,231 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 89.6% | 1,999 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 6.9% | 154 |
| `NA -> PT -> ES -> FR -> GB -> ZA` | 3.0% | 68 |
| `NA -> PT -> ES -> US -> ZA` | 0.2% | 5 |
| `NA -> ZA -> MZ` | 0.1% | 3 |
| `NA -> PT -> ES -> FR -> ZA -> MZ` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 89.7% | 2,002 |
| NA → PT | 10.3% | 229 |
| PT → ES | 10.3% | 229 |
| ES → FR | 10.0% | 224 |
| FR → GB | 10.0% | 222 |
| GB → NL | 6.9% | 154 |
| NL → ZA | 6.9% | 154 |
| GB → ZA | 3.0% | 68 |
| ES → US | 0.2% | 5 |
| US → ZA | 0.2% | 5 |
| ZA → MZ | 0.2% | 5 |
| FR → ZA | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,231 | 5 | NA (90%) *(first hop)* | -- |
| PT | 229 | 1 | NA (100%) *(first hop)* | -- |
| ES | 229 | 1 | PT (100%) **gated** | PT |
| FR | 224 | 1 | ES (100%) **gated** | ES, PT |
| GB | 222 | 1 | FR (100%) **gated** | ES, FR, PT |
| NL | 154 | 1 | GB (100%) **gated** | ES, FR, GB, PT |
| US | 5 | 1 | ES (100%) **gated** | ES, PT |
| MZ | 5 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

3,053 of 3,053 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 87.4% | 2,668 |
| `NA -> PT -> ES -> US -> ZA` | 12.0% | 366 |
| `NA -> ZA -> MZ` | 0.2% | 7 |
| `NA -> PT -> ES -> FR -> ZA -> MZ` | 0.1% | 4 |
| `NA -> PT -> US -> ZA` | 0.1% | 4 |
| `NA -> PT -> ES -> FR -> GB -> NL -> ZA` | 0.1% | 2 |
| `NA -> US -> ZA` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 87.6% | 2,675 |
| NA → PT | 12.3% | 376 |
| PT → ES | 12.2% | 372 |
| US → ZA | 12.2% | 372 |
| ES → US | 12.0% | 366 |
| ZA → MZ | 0.4% | 11 |
| ES → FR | 0.2% | 6 |
| FR → ZA | 0.1% | 4 |
| PT → US | 0.1% | 4 |
| FR → GB | 0.1% | 2 |
| GB → NL | 0.1% | 2 |
| NL → ZA | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,053 | 4 | NA (88%) *(first hop)* | -- |
| PT | 376 | 1 | NA (100%) *(first hop)* | -- |
| ES | 372 | 1 | PT (100%) **gated** | PT |
| US | 372 | 3 | ES (98%) **gated** | -- |
| MZ | 11 | 1 | ZA (100%) **gated** | ZA |
| FR | 6 | 1 | ES (100%) **gated** | ES, PT |
| GB | 2 | 1 | FR (100%) **gated** | ES, FR, PT |
| NL | 2 | 1 | GB (100%) **gated** | ES, FR, GB, PT |

Gated relationships found: **ES** behind **PT** (100%), **US** behind **ES** (98%), **MZ** behind **ZA** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

4,485 of 4,485 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 95.7% | 4,292 |
| `NA -> PT -> ES -> US -> ZA` | 4.1% | 183 |
| `NA -> PT -> ES -> FR -> ZA -> MZ` | 0.1% | 4 |
| `NA -> ZA -> MZ` | 0.1% | 3 |
| `NA -> US -> ZA` | 0.0% | 2 |
| `NA -> ZA -> MW -> GB -> NL -> KE` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 95.8% | 4,296 |
| NA → PT | 4.2% | 187 |
| PT → ES | 4.2% | 187 |
| US → ZA | 4.1% | 185 |
| ES → US | 4.1% | 183 |
| ZA → MZ | 0.2% | 7 |
| ES → FR | 0.1% | 4 |
| FR → ZA | 0.1% | 4 |
| NA → US | 0.0% | 2 |
| ZA → MW | 0.0% | 1 |
| MW → GB | 0.0% | 1 |
| GB → NL | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,485 | 3 | NA (96%) *(first hop)* | -- |
| PT | 187 | 1 | NA (100%) *(first hop)* | -- |
| ES | 187 | 1 | PT (100%) **gated** | PT |
| US | 185 | 2 | ES (99%) **gated** | -- |
| MZ | 7 | 1 | ZA (100%) **gated** | ZA |
| FR | 4 | 1 | ES (100%) **gated** | ES, PT |
| MW | 1 | 1 | ZA (100%) **gated** | ZA |
| GB | 1 | 1 | MW (100%) **gated** | MW, ZA |
| NL | 1 | 1 | GB (100%) **gated** | GB, MW, ZA |
| KE | 1 | 1 | NL (100%) **gated** | GB, MW, NL, ZA |

Gated relationships found: **ES** behind **PT** (100%), **US** behind **ES** (99%), **MZ** behind **ZA** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

4,447 of 4,447 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `NA -> ZA` | 99.8% | 4,437 |
| `NA -> ZA -> MZ` | 0.2% | 7 |
| `NA -> ZA -> US -> MG` | 0.0% | 1 |
| `NA -> US -> ZA` | 0.0% | 1 |
| `NA -> ZA -> GB -> NL -> KE` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| NA → ZA | 100.0% | 4,446 |
| ZA → MZ | 0.2% | 7 |
| ZA → US | 0.0% | 1 |
| US → MG | 0.0% | 1 |
| NA → US | 0.0% | 1 |
| US → ZA | 0.0% | 1 |
| ZA → GB | 0.0% | 1 |
| GB → NL | 0.0% | 1 |
| NL → KE | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,447 | 2 | NA (100%) *(first hop)* | -- |
| MZ | 7 | 1 | ZA (100%) **gated** | ZA |
| US | 2 | 2 | ZA (50%) | -- |
| MG | 1 | 1 | US (100%) **gated** | US, ZA |
| GB | 1 | 1 | ZA (100%) **gated** | ZA |
| NL | 1 | 1 | GB (100%) **gated** | GB, ZA |
| KE | 1 | 1 | NL (100%) **gated** | GB, NL, ZA |

Gated relationships found: **MZ** behind **ZA** (100%), **MG** behind **US** (100%), **GB** behind **ZA** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **78.7%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.707$, top operator AS20459 carries 82.2% of tests (78 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.708$, top operator AS20459 carries 82.3% of tests (80 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.994$, top operator AS20080 carries 99.7% of tests (1,525 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,445 | 78.7% |
| 2 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 310 | 16.9% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 310 | 16.9% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 310 | 16.9% |
| 5 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 2 | 0.1% |
| 6 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 1,739 | 0.71 | [AS20459](https://asrank.caida.org/asns/20459) (82%) |
| [AS36999](https://asrank.caida.org/asns/36999) (Telecom Namibia) | 18 | 0.80 | [AS20459](https://asrank.caida.org/asns/20459) (89%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 73 | 0.00 | direct |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 5 | 0.00 | direct |


### February 2025

Chokepoint coverage: **78.1%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.717$, top operator AS20459 carries 82.9% of tests (394 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.717$, top operator AS20459 carries 82.9% of tests (394 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.991$, top operator AS20080 carries 99.5% of tests (5,652 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 5,258 | 78.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,078 | 16.0% |
| 3 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 1,077 | 16.0% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 1,077 | 16.0% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 5 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 39 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 6,330 | 0.72 | [AS20459](https://asrank.caida.org/asns/20459) (83%) |
| [AS36999](https://asrank.caida.org/asns/36999) (Telecom Namibia) | 12 | 1.00 | [AS20459](https://asrank.caida.org/asns/20459) (100%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 340 | 0.00 | direct |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 13 | 0.00 | direct |


### March 2025

Chokepoint coverage: **77.4%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.729$, top operator AS20459 carries 83.9% of tests (650 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.729$, top operator AS20459 carries 83.9% of tests (650 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.989$, top operator AS20080 carries 99.4% of tests (7,074 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 6,428 | 77.4% |
| 2 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 1,229 | 14.8% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 1,229 | 14.8% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,227 | 14.8% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 4 | 0.0% |
| 6 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 122 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 7,650 | 0.73 | [AS20459](https://asrank.caida.org/asns/20459) (84%) |
| [AS36999](https://asrank.caida.org/asns/36999) (Telecom Namibia) | 7 | 1.00 | [AS20459](https://asrank.caida.org/asns/20459) (100%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 523 | 0.00 | direct |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 5 | 0.00 | direct |


### April 2025

Chokepoint coverage: **72.6%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.756$, top operator AS20459 carries 86.1% of tests (735 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.756$, top operator AS20459 carries 86.1% of tests (735 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.773$, top operator AS20080 carries 87.3% of tests (4,102 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 3,371 | 72.6% |
| 2 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 474 | 10.2% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 474 | 10.2% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 474 | 10.2% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 57 | 1.2% |
| 6 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 8 | 0.2% |
| 7 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 4 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 72 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 3,931 | 0.78 | [AS20459](https://asrank.caida.org/asns/20459) (86%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 528 | 0.00 | direct |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 114 | 0.78 | [AS1299](https://asrank.caida.org/asns/1299) (50%) |


### May 2025

Chokepoint coverage: **62.7%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.692$, top operator AS20459 carries 81.5% of tests (1,529 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.692$, top operator AS20459 carries 81.5% of tests (1,529 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.811$, top operator AS20080 carries 89.6% of tests (5,672 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 4,143 | 62.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 850 | 12.9% |
| 3 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 842 | 12.7% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 842 | 12.7% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 87 | 1.3% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 124 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 5,546 | 0.72 | [AS20459](https://asrank.caida.org/asns/20459) (75%) |
| [AS36999](https://asrank.caida.org/asns/36999) (Telecom Namibia) | 10 | 1.00 | [AS20459](https://asrank.caida.org/asns/20459) (100%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 730 | 0.00 | direct |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 202 | 0.94 | [AS1299](https://asrank.caida.org/asns/1299) (43%) |


### June 2025

Chokepoint coverage: **69.2%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.777$, top operator AS20459 carries 87.6% of tests (1,479 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.777$, top operator AS20459 carries 87.6% of tests (1,479 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.599$, top operator AS174 carries 73.8% of tests (6,357 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 4,878 | 69.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 690 | 9.8% |
| 3 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 161 | 2.3% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 161 | 2.3% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 20 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 142 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 6,206 | 0.78 | [AS20459](https://asrank.caida.org/asns/20459) (79%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 698 | 0.00 | direct |


### July 2025

Chokepoint coverage: **59.5%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.614$, top operator AS20459 carries 74.5% of tests (1,009 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.614$, top operator AS20459 carries 74.5% of tests (1,009 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.906$, top operator AS174 carries 95.1% of tests (3,974 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 2,972 | 59.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 969 | 19.4% |
| 3 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 41 | 0.8% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 33 | 0.7% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 9 | 0.2% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 4 | 0.1% |
| 7 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 4 | 0.1% |
| 8 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 24 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 4,453 | 0.63 | [AS20459](https://asrank.caida.org/asns/20459) (67%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 392 | 0.00 | direct |
| [AS60068](https://asrank.caida.org/asns/60068) (Datacamp Limited) | 119 | 1.00 | [AS15830](https://asrank.caida.org/asns/15830) (34%) |


### August 2025

Chokepoint coverage: **43.1%** of international tests traverse the single most-used transit AS (AS20459), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.496$, top operator AS20459 carries 52.1% of tests (579 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.496$, top operator AS20459 carries 52.1% of tests (579 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.978$, top operator AS174 carries 98.9% of tests (1,977 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,407 | 43.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,276 | 39.1% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 14 | 0.4% |
| 4 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 35 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,967 | 0.50 | [AS20459](https://asrank.caida.org/asns/20459) (47%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 255 | 0.00 | direct |


### September 2025

Chokepoint coverage: **66.6%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.697$, top operator AS20459 carries 81.4% of tests (430 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.697$, top operator AS20459 carries 81.4% of tests (430 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.972$, top operator AS174 carries 98.6% of tests (1,979 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,552 | 66.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 350 | 15.0% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 4 | 0.2% |
| 4 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 1 | 0.0% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 0.0% |
| 6 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 35 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,130 | 0.70 | [AS20459](https://asrank.caida.org/asns/20459) (73%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 165 | 0.00 | direct |


### October 2025

Chokepoint coverage: **70.3%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.761$, top operator AS20459 carries 86.1% of tests (582 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.761$, top operator AS20459 carries 86.1% of tests (582 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS174 carries 100.0% of tests (2,809 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 2,227 | 70.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 359 | 11.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 23 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,907 | 0.76 | [AS20459](https://asrank.caida.org/asns/20459) (77%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 235 | 0.00 | direct |


### November 2025

Chokepoint coverage: **65.6%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.701$, top operator AS20459 carries 82.0% of tests (394 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.701$, top operator AS20459 carries 82.0% of tests (394 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.891$, top operator AS174 carries 94.3% of tests (1,668 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,278 | 65.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 264 | 13.6% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 11 | 0.6% |
| 4 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 11 | 0.6% |
| 5 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 11 | 0.6% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 4 | 0.2% |
| 7 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 1 | 0.1% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8193](https://asrank.caida.org/asns/8193) (Uzbektelekom Joint Stock.) | 11 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 11 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 1,754 | 0.71 | [AS20459](https://asrank.caida.org/asns/20459) (73%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 171 | 0.00 | direct |


### December 2025

Chokepoint coverage: **57.8%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.597$, top operator AS20459 carries 72.6% of tests (155 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.597$, top operator AS20459 carries 72.6% of tests (155 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.941$, top operator AS174 carries 96.9% of tests (586 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 433 | 57.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 161 | 21.5% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 5 | 0.7% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 675 | 0.60 | [AS20459](https://asrank.caida.org/asns/20459) (64%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 74 | 0.00 | direct |


### January 2026

Chokepoint coverage: **64.7%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.717$, top operator AS20459 carries 83.2% of tests (466 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.717$, top operator AS20459 carries 83.2% of tests (466 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.894$, top operator AS174 carries 94.4% of tests (1,792 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,332 | 64.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 262 | 12.7% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 15 | 0.7% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 9 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 49 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 1,791 | 0.72 | [AS20459](https://asrank.caida.org/asns/20459) (74%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 220 | 0.00 | direct |


### February 2026

Chokepoint coverage: **62.6%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.719$, top operator AS20459 carries 83.2% of tests (651 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.719$, top operator AS20459 carries 83.2% of tests (651 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.947$, top operator AS174 carries 97.3% of tests (2,283 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,635 | 62.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 327 | 12.5% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 9 | 0.3% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 6 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 103 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,243 | 0.72 | [AS20459](https://asrank.caida.org/asns/20459) (73%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 263 | 0.00 | direct |


### March 2026

Chokepoint coverage: **68.7%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.761$, top operator AS20459 carries 86.2% of tests (556 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.761$, top operator AS20459 carries 86.2% of tests (556 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.980$, top operator AS174 carries 99.0% of tests (2,441 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,885 | 68.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 303 | 11.0% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3 | 0.1% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 108 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,431 | 0.76 | [AS20459](https://asrank.caida.org/asns/20459) (78%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 205 | 0.00 | direct |


### April 2026

Chokepoint coverage: **72.4%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.815$, top operator AS20459 carries 89.7% of tests (565 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.815$, top operator AS20459 carries 89.7% of tests (565 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.976$, top operator AS174 carries 98.8% of tests (2,682 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 2,119 | 72.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 241 | 8.2% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 2 | 0.1% |
| 4 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 121 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,635 | 0.82 | [AS20459](https://asrank.caida.org/asns/20459) (80%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 169 | 0.00 | direct |


### May 2026

Chokepoint coverage: **71.8%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.735$, top operator AS20459 carries 84.3% of tests (89 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.735$, top operator AS20459 carries 84.3% of tests (89 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS174 carries 100.0% of tests (519 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 430 | 71.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 80 | 13.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 587 | 0.74 | [AS20459](https://asrank.caida.org/asns/20459) (73%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 11 | 0.00 | direct |


### June 2026

Chokepoint coverage: **68.6%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.685$, top operator AS20459 carries 80.4% of tests (335 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.685$, top operator AS20459 carries 80.4% of tests (335 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS174 carries 100.0% of tests (1,905 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,570 | 68.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 383 | 16.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 5 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,238 | 0.68 | [AS20459](https://asrank.caida.org/asns/20459) (70%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 45 | 0.00 | direct |


### July 2026

Chokepoint coverage: **63.3%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.673$, top operator AS20459 carries 79.6% of tests (739 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.673$, top operator AS20459 carries 79.6% of tests (739 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.943$, top operator AS174 carries 97.0% of tests (2,988 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 2,255 | 63.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 562 | 15.8% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 17 | 0.5% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 4 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 111 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 3,334 | 0.67 | [AS20459](https://asrank.caida.org/asns/20459) (67%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 118 | 0.00 | direct |


### August 2026

Chokepoint coverage: **65.9%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.762$, top operator AS20459 carries 86.3% of tests (530 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.762$, top operator AS20459 carries 86.3% of tests (530 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.917$, top operator AS174 carries 95.7% of tests (1,999 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 1,471 | 65.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 229 | 10.3% |
| 3 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 6 | 0.3% |
| 4 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 5 | 0.2% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 5 | 0.2% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 5 | 0.2% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 170 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 1,922 | 0.76 | [AS20459](https://asrank.caida.org/asns/20459) (76%) |
| [AS36999](https://asrank.caida.org/asns/36999) (Telecom Namibia) | 6 | 0.72 | [AS20459](https://asrank.caida.org/asns/20459) (83%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 133 | 0.00 | direct |


### September 2026

Chokepoint coverage: **65.9%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.728$, top operator AS20459 carries 83.9% of tests (663 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.728$, top operator AS20459 carries 83.9% of tests (663 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.934$, top operator AS20080 carries 96.6% of tests (2,668 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 2,012 | 65.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 376 | 12.3% |
| 3 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 372 | 12.2% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 372 | 12.2% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 11 | 0.4% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 4 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 134 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 2,689 | 0.73 | [AS20459](https://asrank.caida.org/asns/20459) (75%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 230 | 0.00 | direct |


### October 2026

Chokepoint coverage: **75.8%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.898$, top operator AS20459 carries 94.6% of tests (897 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.898$, top operator AS20459 carries 94.6% of tests (897 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.920$, top operator AS20080 carries 95.9% of tests (4,292 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 3,399 | 75.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 188 | 4.2% |
| 3 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 185 | 4.1% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 185 | 4.1% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 7 | 0.2% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 4 | 0.1% |
| 7 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 133 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 4,126 | 0.90 | [AS20459](https://asrank.caida.org/asns/20459) (82%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 224 | 0.00 | direct |


### November 2026

Chokepoint coverage: **79.4%** of international tests traverse the single most-used transit AS (AS20459), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.994$, top operator AS20459 carries 99.7% of tests (912 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.998$, top operator AS20459 carries 99.9% of tests (912 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.630$, top operator AS36994 carries 77.8% of tests (4,438 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS20459](https://asrank.caida.org/asns/20459) | Telecom Namibia | NA | 3,532 | 79.4% |
| 2 | [AS36996](https://asrank.caida.org/asns/36996) | Telecom Namibia | NA | 11 | 0.2% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 7 | 0.2% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 0.0% |
| 5 | [AS237](https://asrank.caida.org/asns/237) | Merit Network | US | 1 | 0.0% |
| 6 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 136 | 0.00 | direct |
| [AS36996](https://asrank.caida.org/asns/36996) (Telecom Namibia) | 4,016 | 1.00 | [AS20459](https://asrank.caida.org/asns/20459) (88%) |
| [AS36999](https://asrank.caida.org/asns/36999) (Telecom Namibia) | 11 | 0.83 | [AS20459](https://asrank.caida.org/asns/20459) (91%) |
| [AS37009](https://asrank.caida.org/asns/37009) (MTC - Mobile Telecommuni.) | 284 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (0%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1011), and lowest for **2 AS hops** (mean loss 0.0209). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 78 | 0.0013 | 0.0209 | [0.0000, 0.0134] |
| 3 | 1,430 | 0.0645 | 0.0855 | [0.0028, 0.1313] |
| 5 | 180 | 0.0696 | 0.1011 | [0.0000, 0.1766] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1705), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 6 | 118 | 0.0729 | 0.0611 |
| 1,000–5,000 km | 1,518 | 1,852 | 0.0542 | 0.0815 |
| $>5{,}000$ km | 128 | 29,268 | 0.1783 | 0.1705 |

### February 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1841), and lowest for **2 AS hops** (mean loss 0.0341). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 394 | 0.0012 | 0.0341 | [0.0000, 0.0350] |
| 3 | 5,246 | 0.0737 | 0.0904 | [0.0055, 0.1404] |
| 4 | 2 | 0.1841 | 0.1841 | [0.1841, 0.1841] |
| 5 | 532 | 0.1148 | 0.1351 | [0.0370, 0.2073] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1386), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 13 | 118 | 0.0000 | 0.0270 |
| 1,000–5,000 km | 5,630 | 2,561 | 0.0670 | 0.0867 |
| $>5{,}000$ km | 520 | 29,268 | 0.1402 | 0.1386 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1202), and lowest for **2 AS hops** (mean loss 0.0307). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 650 | 0.0013 | 0.0307 | [0.0000, 0.0392] |
| 3 | 6,420 | 0.0805 | 0.0955 | [0.0074, 0.1511] |
| 4 | 6 | 0.0614 | 0.1202 | [0.0244, 0.1859] |
| 5 | 539 | 0.0188 | 0.0788 | [0.0000, 0.1587] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1677), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 4 | 34 | 0.0000 | 0.0000 |
| 50–200 km | 4 | 199 | 0.0481 | 0.0523 |
| 1,000–5,000 km | 7,073 | 2,542 | 0.0721 | 0.0897 |
| $>5{,}000$ km | 686 | 29,269 | 0.1753 | 0.1677 |

### April 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1208), and lowest for **2 AS hops** (mean loss 0.0329). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 743 | 0.0006 | 0.0329 | [0.0000, 0.0392] |
| 3 | 3,424 | 0.0841 | 0.0971 | [0.0020, 0.1536] |
| 4 | 4 | 0.0809 | 0.0721 | [0.0521, 0.1009] |
| 5 | 152 | 0.0985 | 0.1208 | [0.0000, 0.2365] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1536), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 40 | 34 | 0.0000 | 0.0247 |
| 50–200 km | 17 | 127 | 0.1624 | 0.0932 |
| 200–1,000 km | 4 | 388 | 0.0000 | 0.0000 |
| 1,000–5,000 km | 4,000 | 1,712 | 0.0606 | 0.0862 |
| $>5{,}000$ km | 423 | 29,269 | 0.1460 | 0.1536 |

### May 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1015), and lowest for **2 AS hops** (mean loss 0.0616). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,471 | 0.0037 | 0.0616 | [0.0000, 0.1032] |
| 3 | 4,219 | 0.0707 | 0.0862 | [0.0010, 0.1429] |
| 5 | 53 | 0.0629 | 0.1015 | [0.0149, 0.1502] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1237), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 8 | 28 | 0.0038 | 0.0066 |
| 50–200 km | 102 | 127 | 0.0000 | 0.0465 |
| 1,000–5,000 km | 5,385 | 1,712 | 0.0440 | 0.0783 |
| $>5{,}000$ km | 925 | 29,269 | 0.1043 | 0.1237 |

### June 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1063), and lowest for **5 AS hops** (mean loss 0.0574). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,378 | 0.0753 | 0.1063 | [0.0008, 0.1832] |
| 3 | 4,914 | 0.0777 | 0.0979 | [0.0040, 0.1654] |
| 5 | 14 | 0.0542 | 0.0574 | [0.0458, 0.0681] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1055), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 6,329 | 2,557 | 0.0766 | 0.0990 |
| $>5{,}000$ km | 561 | 21,670 | 0.0860 | 0.1055 |

### July 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0875), and lowest for **2 AS hops** (mean loss 0.0678). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 913 | 0.0062 | 0.0678 | [0.0000, 0.1136] |
| 3 | 3,145 | 0.0596 | 0.0875 | [0.0026, 0.1426] |
| 4 | 7 | 0.0000 | 0.0727 | [0.0000, 0.1380] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1121), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 78 | 34 | 0.0000 | 0.0477 |
| 200–1,000 km | 4 | 726 | 0.0000 | 0.0000 |
| 1,000–5,000 km | 3,921 | 2,562 | 0.0470 | 0.0827 |
| $>5{,}000$ km | 988 | 19,853 | 0.0803 | 0.1121 |

### August 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1795), and lowest for **2 AS hops** (mean loss 0.0802). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 554 | 0.0197 | 0.0802 | [0.0000, 0.1313] |
| 3 | 1,766 | 0.0621 | 0.0977 | [0.0016, 0.1694] |
| 4 | 9 | 0.0961 | 0.1795 | [0.0509, 0.2673] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1199), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,981 | 2,937 | 0.0306 | 0.0809 |
| $>5{,}000$ km | 1,281 | 21,670 | 0.1054 | 0.1199 |

### September 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1601), and lowest for **2 AS hops** (mean loss 0.0589). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 385 | 0.0116 | 0.0589 | [0.0000, 0.0892] |
| 3 | 1,598 | 0.0504 | 0.0901 | [0.0023, 0.1551] |
| 4 | 3 | 0.1164 | 0.1601 | [0.0582, 0.2402] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1094), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,982 | 2,588 | 0.0377 | 0.0824 |
| $>5{,}000$ km | 349 | 21,765 | 0.0882 | 0.1094 |

### October 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0937), and lowest for **2 AS hops** (mean loss 0.0603). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 558 | 0.0098 | 0.0603 | [0.0000, 0.1030] |
| 3 | 2,541 | 0.0646 | 0.0937 | [0.0073, 0.1561] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1322), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,809 | 2,566 | 0.0414 | 0.0818 |
| $>5{,}000$ km | 359 | 23,225 | 0.1120 | 0.1322 |

### November 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1057), and lowest for **5 AS hops** (mean loss 0.0321). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 372 | 0.0132 | 0.0614 | [0.0000, 0.1106] |
| 3 | 1,499 | 0.0885 | 0.1057 | [0.0113, 0.1712] |
| 4 | 5 | 0.0537 | 0.0446 | [0.0000, 0.0606] |
| 5 | 11 | 0.0264 | 0.0321 | [0.0105, 0.0508] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1357), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,672 | 2,194 | 0.0604 | 0.0891 |
| $>5{,}000$ km | 276 | 23,907 | 0.1412 | 0.1357 |

### December 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.3440), and lowest for **5 AS hops** (mean loss 0.0358). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 148 | 0.0116 | 0.0625 | [0.0000, 0.0989] |
| 3 | 583 | 0.0795 | 0.1107 | [0.0109, 0.1787] |
| 4 | 2 | 0.3440 | 0.3440 | [0.3415, 0.3464] |
| 5 | 3 | 0.0471 | 0.0358 | [0.0235, 0.0537] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1322), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 587 | 2,562 | 0.0504 | 0.0917 |
| $>5{,}000$ km | 162 | 24,675 | 0.1139 | 0.1322 |

### January 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1456), and lowest for **2 AS hops** (mean loss 0.0513). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 441 | 0.0028 | 0.0513 | [0.0000, 0.0746] |
| 3 | 1,579 | 0.0688 | 0.0934 | [0.0050, 0.1566] |
| 4 | 6 | 0.0596 | 0.0897 | [0.0000, 0.1249] |
| 5 | 9 | 0.0851 | 0.1456 | [0.0711, 0.2288] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1207), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,798 | 1,780 | 0.0369 | 0.0780 |
| $>5{,}000$ km | 236 | 22,760 | 0.0982 | 0.1207 |

### February 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0916), and lowest for **4 AS hops** (mean loss 0.0505). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 625 | 0.0067 | 0.0540 | [0.0000, 0.0829] |
| 3 | 1,949 | 0.0421 | 0.0916 | [0.0026, 0.1593] |
| 4 | 3 | 0.0715 | 0.0505 | [0.0358, 0.0758] |
| 5 | 6 | 0.0160 | 0.0815 | [0.0000, 0.1377] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1283), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,286 | 2,069 | 0.0244 | 0.0753 |
| $>5{,}000$ km | 164 | 20,680 | 0.1044 | 0.1283 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0950), and lowest for **5 AS hops** (mean loss 0.0422). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 555 | 0.0055 | 0.0503 | [0.0000, 0.0629] |
| 3 | 2,185 | 0.0637 | 0.0950 | [0.0044, 0.1629] |
| 5 | 3 | 0.0000 | 0.0422 | [0.0000, 0.0633] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1224), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,441 | 2,573 | 0.0340 | 0.0821 |
| $>5{,}000$ km | 235 | 20,373 | 0.1175 | 0.1224 |

### April 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1400), and lowest for **2 AS hops** (mean loss 0.0494). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 565 | 0.0021 | 0.0494 | [0.0000, 0.0587] |
| 3 | 2,351 | 0.0420 | 0.0843 | [0.0013, 0.1473] |
| 4 | 2 | 0.1400 | 0.1400 | [0.0782, 0.2018] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1414), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,684 | 2,468 | 0.0223 | 0.0729 |
| $>5{,}000$ km | 41 | 20,370 | 0.1230 | 0.1414 |

### May 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1074), and lowest for **2 AS hops** (mean loss 0.0867). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 89 | 0.0616 | 0.0867 | [0.0085, 0.1605] |
| 3 | 510 | 0.0917 | 0.1074 | [0.0131, 0.1661] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1645), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 519 | 2,593 | 0.0747 | 0.0935 |
| $>5{,}000$ km | 12 | 29,785 | 0.1784 | 0.1645 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0890), and lowest for **2 AS hops** (mean loss 0.0840). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 334 | 0.0360 | 0.0840 | [0.0009, 0.1421] |
| 3 | 1,952 | 0.0481 | 0.0890 | [0.0031, 0.1494] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1248), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,905 | 2,562 | 0.0344 | 0.0799 |
| $>5{,}000$ km | 296 | 19,910 | 0.1069 | 0.1248 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1416), and lowest for **2 AS hops** (mean loss 0.0765). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 726 | 0.0333 | 0.0765 | [0.0014, 0.1320] |
| 3 | 2,806 | 0.0414 | 0.0836 | [0.0028, 0.1430] |
| 4 | 6 | 0.1590 | 0.1416 | [0.1288, 0.1739] |
| 5 | 4 | 0.0800 | 0.1280 | [0.0000, 0.2080] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1185), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3,001 | 2,151 | 0.0342 | 0.0758 |
| $>5{,}000$ km | 562 | 19,951 | 0.0988 | 0.1185 |

### August 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0956), and lowest for **5 AS hops** (mean loss 0.0250). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 530 | 0.0254 | 0.0708 | [0.0005, 0.1272] |
| 3 | 1,685 | 0.0660 | 0.0956 | [0.0071, 0.1589] |
| 4 | 3 | 0.0185 | 0.0427 | [0.0092, 0.0640] |
| 5 | 7 | 0.0245 | 0.0250 | [0.0071, 0.0295] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1162), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,002 | 1,752 | 0.0504 | 0.0864 |
| $>5{,}000$ km | 224 | 19,912 | 0.0817 | 0.1162 |

### September 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1187), and lowest for **4 AS hops** (mean loss 0.0584). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 652 | 0.0258 | 0.0679 | [0.0006, 0.1223] |
| 3 | 2,007 | 0.0558 | 0.0894 | [0.0080, 0.1479] |
| 4 | 7 | 0.0110 | 0.0584 | [0.0041, 0.0945] |
| 5 | 374 | 0.1017 | 0.1187 | [0.0008, 0.1989] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1180), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2,661 | 2,202 | 0.0475 | 0.0838 |
| $>5{,}000$ km | 192 | 29,369 | 0.0958 | 0.1180 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1405), and lowest for **2 AS hops** (mean loss 0.0793). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 887 | 0.0419 | 0.0793 | [0.0060, 0.1381] |
| 3 | 3,393 | 0.0591 | 0.0911 | [0.0082, 0.1537] |
| 4 | 4 | 0.1344 | 0.1405 | [0.0661, 0.2088] |
| 5 | 187 | 0.0906 | 0.1155 | [0.0047, 0.1899] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1123), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4,222 | 2,561 | 0.0527 | 0.0883 |
| $>5{,}000$ km | 225 | 29,319 | 0.0986 | 0.1123 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1084), and lowest for **2 AS hops** (mean loss 0.0808). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 912 | 0.0371 | 0.0808 | [0.0004, 0.1366] |
| 3 | 3,516 | 0.0684 | 0.0970 | [0.0088, 0.1585] |
| 4 | 7 | 0.1210 | 0.1084 | [0.0298, 0.1754] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0995), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4,410 | 2,924 | 0.0618 | 0.0935 |
| $>5{,}000$ km | 37 | 5,561 | 0.0900 | 0.0995 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 6.4% of schools (6 of 94) are underserved (RTT $\geq 243.9$ ms and loss $\geq 0.1418$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **94**
- Underserved (top quartile RTT + loss): **6** (6.4%)
- Thresholds: RTT $\geq 243.9$ ms, loss $\geq 0.1418$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 89 | 85.2 | 3.0 | 0.0909 | 6 |
| [AS37009](https://asrank.caida.org/asns/37009) | 4 | 66.3 | 4.6 | 0.0069 | 0 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 10.1 | 26.8 | 0.1104 | 0 |

### February 2025

Only 6.3% of schools (19 of 303) are underserved (RTT $\geq 275.7$ ms and loss $\geq 0.1528$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **303**
- Underserved (top quartile RTT + loss): **19** (6.3%)
- Thresholds: RTT $\geq 275.7$ ms, loss $\geq 0.1528$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 273 | 128.4 | 1.7 | 0.1005 | 18 |
| [AS37009](https://asrank.caida.org/asns/37009) | 25 | 66.0 | 7.1 | 0.0011 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 2 | 34.2 | 19.5 | 0.0317 | 0 |
| [AS36999](https://asrank.caida.org/asns/36999) | 2 | 189.4 | 0.4 | 0.1915 | 1 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 121.1 | 26.8 | 0.0000 | 0 |

### March 2025

Only 6.4% of schools (23 of 360) are underserved (RTT $\geq 254.4$ ms and loss $\geq 0.1526$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **360**
- Underserved (top quartile RTT + loss): **23** (6.4%)
- Thresholds: RTT $\geq 254.4$ ms, loss $\geq 0.1526$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 320 | 102.3 | 1.9 | 0.1070 | 23 |
| [AS37009](https://asrank.caida.org/asns/37009) | 37 | 64.6 | 10.2 | 0.0024 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 2 | 35.5 | 15.6 | 0.0014 | 0 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 131.9 | 0.1 | 0.0000 | 0 |

### April 2025

Only 6.0% of schools (14 of 233) are underserved (RTT $\geq 239.1$ ms and loss $\geq 0.1389$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **233**
- Underserved (top quartile RTT + loss): **14** (6.0%)
- Thresholds: RTT $\geq 239.1$ ms, loss $\geq 0.1389$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 189 | 86.2 | 2.2 | 0.1159 | 14 |
| [AS37009](https://asrank.caida.org/asns/37009) | 41 | 71.1 | 7.4 | 0.0002 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 2 | 39.0 | 2.9 | 0.0910 | 0 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 113.1 | 26.5 | 0.0004 | 0 |

### May 2025

Only 6.2% of schools (16 of 259) are underserved (RTT $\geq 238.6$ ms and loss $\geq 0.1390$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **259**
- Underserved (top quartile RTT + loss): **16** (6.2%)
- Thresholds: RTT $\geq 238.6$ ms, loss $\geq 0.1390$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 200 | 87.2 | 2.3 | 0.1082 | 16 |
| [AS37009](https://asrank.caida.org/asns/37009) | 54 | 72.2 | 5.5 | 0.0002 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 4 | 40.6 | 5.7 | 0.0562 | 0 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 15.8 | 26.0 | 0.0000 | 0 |

### June 2025

Only 5.6% of schools (14 of 249) are underserved (RTT $\geq 244.1$ ms and loss $\geq 0.1729$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **249**
- Underserved (top quartile RTT + loss): **14** (5.6%)
- Thresholds: RTT $\geq 244.1$ ms, loss $\geq 0.1729$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 200 | 130.6 | 1.1 | 0.1148 | 14 |
| [AS37009](https://asrank.caida.org/asns/37009) | 40 | 58.4 | 14.2 | 0.0588 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 9 | 52.2 | 6.2 | 0.0684 | 0 |

### July 2025

Only 4.9% of schools (10 of 205) are underserved (RTT $\geq 256.9$ ms and loss $\geq 0.1587$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **205**
- Underserved (top quartile RTT + loss): **10** (4.9%)
- Thresholds: RTT $\geq 256.9$ ms, loss $\geq 0.1587$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 173 | 140.9 | 1.3 | 0.1003 | 10 |
| [AS37009](https://asrank.caida.org/asns/37009) | 30 | 58.4 | 18.6 | 0.0013 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 29.4 | 15.4 | 0.0026 | 0 |
| [AS60068](https://asrank.caida.org/asns/60068) | 1 | 18.3 | 23.6 | 0.0000 | 0 |

### August 2025

Only 4.4% of schools (6 of 137) are underserved (RTT $\geq 399.5$ ms and loss $\geq 0.1612$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **137**
- Underserved (top quartile RTT + loss): **6** (4.4%)
- Thresholds: RTT $\geq 399.5$ ms, loss $\geq 0.1612$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 120 | 217.7 | 1.2 | 0.0908 | 6 |
| [AS37009](https://asrank.caida.org/asns/37009) | 16 | 43.2 | 11.6 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 29.7 | 13.8 | 0.0210 | 0 |

### September 2025

Only 1.1% of schools (1 of 94) are underserved (RTT $\geq 163.5$ ms and loss $\geq 0.1554$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **94**
- Underserved (top quartile RTT + loss): **1** (1.1%)
- Thresholds: RTT $\geq 163.5$ ms, loss $\geq 0.1554$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 83 | 89.4 | 1.8 | 0.1157 | 1 |
| [AS37009](https://asrank.caida.org/asns/37009) | 10 | 67.6 | 9.1 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 29.0 | 10.3 | 0.0149 | 0 |

### October 2025

Only 2.6% of schools (4 of 154) are underserved (RTT $\geq 440.2$ ms and loss $\geq 0.1445$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **154**
- Underserved (top quartile RTT + loss): **4** (2.6%)
- Thresholds: RTT $\geq 440.2$ ms, loss $\geq 0.1445$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 138 | 108.3 | 1.0 | 0.0906 | 4 |
| [AS37009](https://asrank.caida.org/asns/37009) | 13 | 56.6 | 8.4 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 3 | 42.0 | 10.1 | 0.0262 | 0 |

### November 2025

Only 4.0% of schools (4 of 99) are underserved (RTT $\geq 472.6$ ms and loss $\geq 0.1542$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **99**
- Underserved (top quartile RTT + loss): **4** (4.0%)
- Thresholds: RTT $\geq 472.6$ ms, loss $\geq 0.1542$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 87 | 147.0 | 0.7 | 0.1009 | 4 |
| [AS37009](https://asrank.caida.org/asns/37009) | 10 | 53.7 | 19.5 | 0.0007 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 29.1 | 23.7 | 0.0068 | 0 |
| [AS8193](https://asrank.caida.org/asns/8193) | 1 | 296.0 | 36.6 | 0.0264 | 0 |

### December 2025

Only 3.0% of schools (1 of 33) are underserved (RTT $\geq 241.4$ ms and loss $\geq 0.1702$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **33**
- Underserved (top quartile RTT + loss): **1** (3.0%)
- Thresholds: RTT $\geq 241.4$ ms, loss $\geq 0.1702$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 28 | 107.6 | 2.1 | 0.1396 | 1 |
| [AS37009](https://asrank.caida.org/asns/37009) | 5 | 44.9 | 16.0 | 0.0000 | 0 |

### January 2026

Only 1.1% of schools (1 of 91) are underserved (RTT $\geq 327.1$ ms and loss $\geq 0.1307$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **91**
- Underserved (top quartile RTT + loss): **1** (1.1%)
- Thresholds: RTT $\geq 327.1$ ms, loss $\geq 0.1307$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 75 | 138.6 | 1.7 | 0.1015 | 1 |
| [AS37009](https://asrank.caida.org/asns/37009) | 15 | 48.9 | 10.6 | 0.0003 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 27.6 | 27.3 | 0.0014 | 0 |

### February 2026

Only 4.0% of schools (4 of 101) are underserved (RTT $\geq 315.2$ ms and loss $\geq 0.1441$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **101**
- Underserved (top quartile RTT + loss): **4** (4.0%)
- Thresholds: RTT $\geq 315.2$ ms, loss $\geq 0.1441$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 88 | 116.0 | 0.9 | 0.0748 | 4 |
| [AS37009](https://asrank.caida.org/asns/37009) | 12 | 52.2 | 9.6 | 0.0026 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 27.6 | 27.3 | 0.0000 | 0 |

### March 2026

Only 1.7% of schools (2 of 120) are underserved (RTT $\geq 364.5$ ms and loss $\geq 0.1545$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **120**
- Underserved (top quartile RTT + loss): **2** (1.7%)
- Thresholds: RTT $\geq 364.5$ ms, loss $\geq 0.1545$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 104 | 138.7 | 0.6 | 0.1190 | 2 |
| [AS37009](https://asrank.caida.org/asns/37009) | 15 | 49.1 | 10.8 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 27.7 | 26.4 | 0.0000 | 0 |

### April 2026

Only 0.9% of schools (1 of 107) are underserved (RTT $\geq 261.7$ ms and loss $\geq 0.1582$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **107**
- Underserved (top quartile RTT + loss): **1** (0.9%)
- Thresholds: RTT $\geq 261.7$ ms, loss $\geq 0.1582$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 95 | 96.0 | 1.4 | 0.1013 | 1 |
| [AS37009](https://asrank.caida.org/asns/37009) | 11 | 53.2 | 8.4 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 27.5 | 27.5 | 0.0000 | 0 |

### May 2026

13.6% of schools (3 of 22) are underserved (RTT $\geq 231.8$ ms and loss $\geq 0.1586$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **3** (13.6%)
- Thresholds: RTT $\geq 231.8$ ms, loss $\geq 0.1586$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 21 | 94.1 | 1.2 | 0.0894 | 3 |
| [AS37009](https://asrank.caida.org/asns/37009) | 1 | 99.3 | 1.2 | 0.0000 | 0 |

### June 2026

Only 0.0% of schools (0 of 112) are underserved (RTT $\geq 377.9$ ms and loss $\geq 0.1618$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **112**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 377.9$ ms, loss $\geq 0.1618$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 110 | 204.9 | 1.0 | 0.1073 | 0 |
| [AS37009](https://asrank.caida.org/asns/37009) | 2 | 64.4 | 18.7 | 0.0002 | 0 |

### July 2026

Only 1.9% of schools (2 of 105) are underserved (RTT $\geq 222.8$ ms and loss $\geq 0.1537$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **105**
- Underserved (top quartile RTT + loss): **2** (1.9%)
- Thresholds: RTT $\geq 222.8$ ms, loss $\geq 0.1537$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 96 | 114.1 | 2.1 | 0.0919 | 2 |
| [AS37009](https://asrank.caida.org/asns/37009) | 8 | 51.5 | 8.0 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 28.2 | 23.7 | 0.0001 | 0 |

### August 2026

Only 0.0% of schools (0 of 90) are underserved (RTT $\geq 398.5$ ms and loss $\geq 0.1494$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **90**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 398.5$ ms, loss $\geq 0.1494$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 80 | 163.4 | 0.9 | 0.0921 | 0 |
| [AS37009](https://asrank.caida.org/asns/37009) | 6 | 67.0 | 19.7 | 0.0035 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 4 | 36.7 | 10.4 | 0.0020 | 0 |

### September 2026

Only 2.1% of schools (3 of 145) are underserved (RTT $\geq 434.5$ ms and loss $\geq 0.1469$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **145**
- Underserved (top quartile RTT + loss): **3** (2.1%)
- Thresholds: RTT $\geq 434.5$ ms, loss $\geq 0.1469$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 130 | 183.1 | 0.7 | 0.0949 | 3 |
| [AS37009](https://asrank.caida.org/asns/37009) | 13 | 64.5 | 13.0 | 0.0096 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 2 | 32.9 | 26.7 | 0.0744 | 0 |

### October 2026

Only 3.5% of schools (7 of 198) are underserved (RTT $\geq 338.6$ ms and loss $\geq 0.1509$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **198**
- Underserved (top quartile RTT + loss): **7** (3.5%)
- Thresholds: RTT $\geq 338.6$ ms, loss $\geq 0.1509$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 178 | 101.6 | 1.2 | 0.1068 | 7 |
| [AS37009](https://asrank.caida.org/asns/37009) | 17 | 51.7 | 16.4 | 0.0085 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 3 | 29.5 | 20.4 | 0.0226 | 0 |

### November 2026

Only 1.4% of schools (3 of 220) are underserved (RTT $\geq 191.2$ ms and loss $\geq 0.1555$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **220**
- Underserved (top quartile RTT + loss): **3** (1.4%)
- Thresholds: RTT $\geq 191.2$ ms, loss $\geq 0.1555$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 194 | 93.9 | 1.4 | 0.1100 | 3 |
| [AS37009](https://asrank.caida.org/asns/37009) | 22 | 47.4 | 8.8 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 4 | 33.7 | 7.9 | 0.0173 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 3,783 of 4,447 traceroutes (85.1%) were attributed to a school, covering 94 of 115 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 746 client IPs carry 94 schools: counting IPs overstates the school count by $7.94\times$. 18 IPs (2.4%) serve more than one school (up to 20), and 71 schools (75.5%) appear on more than one IP (up to 52). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 91 schools with at least 5 attributed tests, median RTT across schools is 91 ms and 2 (2.2%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 88.2% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 10% of the variance in school median RTT (log scale; 3 ISPs, 90 schools), leaving 90% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.06$ | $0.576$ | 91 | no |
| Transit countries vs median RTT | $+0.09$ | $0.396$ | 91 | no |
| Path churn vs median loss | $-0.25$ | $0.015$ | 91 | yes |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 3 distinct IXPs; 3,315 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2,975 | 78.6% | 93 | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)), MTC - Mobile Telecommunications, Ltd. ([AS37009](https://asrank.caida.org/asns/37009)) |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 338 | 8.9% | 44 | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)), Internet Technologies Namibia ([AS33763](https://asrank.caida.org/asns/33763)) |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 2 | 0.1% | 1 | Internet Technologies Namibia ([AS33763](https://asrank.caida.org/asns/33763)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `04ffa1f4` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Ongwediva-Oshana-NA | 48 | 939 | 0.1 | 0.027 | 83% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `461015cf` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Tsumeb-Oshikoto-NA | 53 | 770 | 0.1 | 0.142 | 77% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 | yes |
| `7ac1aced` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Otjiwarongo-Otjozondjupa-NA | 34 | 641 | 0.1 | 0.060 | 91% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `f4800a89` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Tsumeb-Oshikoto-NA | 6 | 620 | 0.2 | 0.027 | 100% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `4dc8df29` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Otjiwarongo-Otjozondjupa-NA | 33 | 546 | 0.2 | 0.058 | 94% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `656e88c6` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Oshikango-Ohangwena-NA | 16 | 545 | 0.2 | 0.030 | 94% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `7393651e` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Tsumeb-Oshikoto-NA | 46 | 529 | 0.2 | 0.023 | 83% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `8b89ffac` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Windhoek-Khomas-NA | 78 | 497 | 0.4 | 0.006 | 87% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `b2f39c31` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Windhoek-Khomas-NA | 5 | 494 | 0.1 | 0.119 | 100% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |
| `a4851cec` | Telecom Namibia ([AS36996](https://asrank.caida.org/asns/36996)) | Ongwediva-Oshana-NA | 14 | 475 | 0.2 | 0.018 | 79% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Telecom Namibia | [AS36996](https://asrank.caida.org/asns/36996) | 80 | 98 | 193 | 88% ± 6% | 2 |
| MTC - Mobile Telecommunications, Ltd. | [AS37009](https://asrank.caida.org/asns/37009) | 7 | 77 | 26 | 88% ± 10% | 0 |
| Internet Technologies Namibia | [AS33763](https://asrank.caida.org/asns/33763) | 3 | 38 | 7 | 88% ± 2% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,851 of 3,783 attributed tests (48.9%) reported a Wi-Fi link, across 50 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **2% of Wi-Fi tests (37, across 8 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.04 km from the school GIGA has registered, but 0 km at the 90th percentile and 1402 km at worst, with 82 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 44 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 30 | 68% |
| Generation | 802.11ac | 11 | 25% |
| Generation | 802.11ax | 2 | 5% |
| Generation | 802.11g | 1 | 2% |
| Band | 2.4 GHz | 34 | 77% |
| Band | 5 GHz | 10 | 23% |
| Security | WPA2 | 42 | 95% |
| Security | WPA3 | 2 | 5% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 72 Mb/s against a median measured 1.7 Mb/s — a ratio of 0.02. Only 6.2% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

11 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.01$ | $0.935$ | 44 | no |
| Signal strength vs RTT | $+0.12$ | $0.439$ | 44 | no |
| Signal strength vs loss | $-0.03$ | $0.833$ | 44 | no |
| Radio rate vs throughput | $-0.34$ | $0.022$ | 44 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 5% (2 groups, 44 schools); Wi-Fi generation explains 10% (2 groups, 41 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 34 | 1.3 | 72 | -54 | 93 |
| 5 GHz | 10 | 0.8 | 650 | -56 | 100 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 30 | 1.3 | 72 | 93 |
| 802.11ac | 11 | 0.6 | 605 | 104 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **154.0 ms** between the best hour (03:00, 43.9 ms) and the worst (23:00, 197.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (276 tests); quietest: 02:00 (1)
- Median RTT: best at 03:00 (43.9 ms), worst at 23:00 (197.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 368 | 117.4 | 1.8 | 0.0676 |
| Tuesday | 372 | 90.5 | 2.5 | 0.0790 |
| Wednesday | 363 | 79.6 | 2.4 | 0.0503 |
| Thursday | 343 | 74.8 | 2.5 | 0.0534 |
| Friday | 301 | 79.7 | 2.4 | 0.0875 |
| Saturday | 47 | 81.3 | 3.4 | 0.0314 |
| Sunday | 42 | 76.8 | 2.0 | 0.0552 |

- Tests/day: mean=122, min=4, max=318
- IPs/day: mean=25

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **101.9 ms** between the best hour (03:00, 43.9 ms) and the worst (19:00, 145.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (937 tests); quietest: 05:00 (1)
- Median RTT: best at 03:00 (43.9 ms), worst at 19:00 (145.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,510 | 86.7 | 2.0 | 0.0726 |
| Tuesday | 1,249 | 84.3 | 1.7 | 0.0764 |
| Wednesday | 1,371 | 86.1 | 1.7 | 0.0784 |
| Thursday | 1,154 | 78.7 | 2.1 | 0.0726 |
| Friday | 816 | 87.5 | 2.2 | 0.0898 |
| Saturday | 315 | 70.8 | 3.9 | 0.0732 |
| Sunday | 319 | 75.7 | 3.9 | 0.0895 |

- Tests/day: mean=192, min=1, max=415
- IPs/day: mean=30

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **431.3 ms** between the best hour (22:00, 51.9 ms) and the worst (02:00, 483.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,005 tests); quietest: 23:00 (13)
- Median RTT: best at 22:00 (51.9 ms), worst at 02:00 (483.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,782 | 89.0 | 1.5 | 0.0670 |
| Tuesday | 1,717 | 79.0 | 1.7 | 0.0740 |
| Wednesday | 1,670 | 81.2 | 1.8 | 0.0821 |
| Thursday | 1,172 | 82.7 | 2.0 | 0.0775 |
| Friday | 1,024 | 92.9 | 2.0 | 0.0791 |
| Saturday | 437 | 84.4 | 4.0 | 0.0925 |
| Sunday | 508 | 94.5 | 2.6 | 0.0692 |

- Tests/day: mean=213, min=1, max=556
- IPs/day: mean=28

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **193.7 ms** between the best hour (23:00, 8.3 ms) and the worst (03:00, 202.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (725 tests); quietest: 05:00 (4)
- Median RTT: best at 23:00 (8.3 ms), worst at 03:00 (202.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 679 | 76.6 | 2.0 | 0.0408 |
| Tuesday | 937 | 87.8 | 1.7 | 0.0759 |
| Wednesday | 1,129 | 87.4 | 1.7 | 0.0860 |
| Thursday | 904 | 80.3 | 2.4 | 0.0592 |
| Friday | 674 | 85.3 | 2.0 | 0.0616 |
| Saturday | 160 | 83.6 | 2.2 | 0.0386 |
| Sunday | 162 | 77.8 | 3.9 | 0.0806 |

- Tests/day: mean=122, min=1, max=455
- IPs/day: mean=20

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **198.4 ms** between the best hour (20:00, 47.8 ms) and the worst (03:00, 246.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (943 tests); quietest: 03:00 (1)
- Median RTT: best at 20:00 (47.8 ms), worst at 03:00 (246.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,150 | 85.1 | 2.3 | 0.0582 |
| Tuesday | 1,327 | 79.9 | 1.7 | 0.0645 |
| Wednesday | 1,216 | 78.7 | 2.5 | 0.0505 |
| Thursday | 1,084 | 84.6 | 2.0 | 0.0733 |
| Friday | 937 | 79.0 | 2.5 | 0.0773 |
| Saturday | 352 | 74.8 | 4.2 | 0.0346 |
| Sunday | 546 | 81.0 | 2.9 | 0.0367 |

- Tests/day: mean=170, min=1, max=568
- IPs/day: mean=21

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **145.8 ms** between the best hour (23:00, 0.0 ms) and the worst (09:00, 145.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,070 tests); quietest: 01:00 (4)
- Median RTT: best at 23:00 (0.0 ms), worst at 09:00 (145.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,367 | 97.2 | 0.9 | 0.0872 |
| Tuesday | 1,330 | 102.8 | 1.1 | 0.0865 |
| Wednesday | 1,378 | 101.2 | 1.1 | 0.0395 |
| Thursday | 1,234 | 92.1 | 1.4 | 0.0958 |
| Friday | 957 | 110.6 | 1.1 | 0.0715 |
| Saturday | 472 | 74.0 | 1.4 | 0.0757 |
| Sunday | 309 | 80.3 | 1.8 | 0.0607 |

- Tests/day: mean=190, min=2, max=525
- IPs/day: mean=20

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **139.4 ms** between the best hour (01:00, 20.9 ms) and the worst (16:00, 160.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (649 tests); quietest: 01:00 (2)
- Median RTT: best at 01:00 (20.9 ms), worst at 16:00 (160.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,075 | 98.2 | 1.2 | 0.0560 |
| Tuesday | 1,108 | 117.0 | 0.9 | 0.0596 |
| Wednesday | 764 | 86.0 | 2.1 | 0.0605 |
| Thursday | 992 | 86.0 | 1.5 | 0.0530 |
| Friday | 583 | 81.2 | 2.3 | 0.0532 |
| Saturday | 259 | 139.6 | 0.9 | 0.0267 |
| Sunday | 210 | 89.3 | 3.3 | 0.0189 |

- Tests/day: mean=135, min=2, max=450
- IPs/day: mean=22

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **247.8 ms** between the best hour (22:00, 42.1 ms) and the worst (19:00, 289.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (485 tests); quietest: 02:00 (2)
- Median RTT: best at 22:00 (42.1 ms), worst at 19:00 (289.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 550 | 196.7 | 0.5 | 0.0638 |
| Tuesday | 511 | 199.8 | 0.6 | 0.0561 |
| Wednesday | 583 | 200.5 | 0.8 | 0.0708 |
| Thursday | 662 | 196.3 | 1.0 | 0.0424 |
| Friday | 607 | 185.5 | 1.1 | 0.0477 |
| Saturday | 196 | 189.1 | 1.8 | 0.0235 |
| Sunday | 153 | 188.1 | 1.6 | 0.0540 |

- Tests/day: mean=84, min=2, max=168
- IPs/day: mean=28

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **66.2 ms** between the best hour (21:00, 48.1 ms) and the worst (11:00, 114.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (330 tests); quietest: 03:00 (1)
- Median RTT: best at 21:00 (48.1 ms), worst at 11:00 (114.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 411 | 96.9 | 1.0 | 0.0487 |
| Tuesday | 586 | 98.9 | 0.7 | 0.0318 |
| Wednesday | 423 | 94.7 | 1.0 | 0.0575 |
| Thursday | 411 | 95.4 | 1.2 | 0.0365 |
| Friday | 331 | 94.2 | 1.0 | 0.0388 |
| Saturday | 83 | 77.9 | 2.1 | 0.0132 |
| Sunday | 87 | 85.2 | 2.7 | 0.0728 |

- Tests/day: mean=75, min=2, max=148
- IPs/day: mean=28

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **81.7 ms** between the best hour (04:00, 52.6 ms) and the worst (12:00, 134.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (448 tests); quietest: 04:00 (2)
- Median RTT: best at 04:00 (52.6 ms), worst at 12:00 (134.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 512 | 110.5 | 0.8 | 0.0478 |
| Tuesday | 547 | 98.1 | 1.0 | 0.0438 |
| Wednesday | 677 | 103.0 | 1.0 | 0.0646 |
| Thursday | 673 | 95.5 | 1.0 | 0.0502 |
| Friday | 518 | 93.0 | 1.1 | 0.0488 |
| Saturday | 125 | 91.2 | 1.4 | 0.0449 |
| Sunday | 116 | 88.0 | 1.3 | 0.0344 |

- Tests/day: mean=99, min=3, max=163
- IPs/day: mean=36

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **215.6 ms** between the best hour (23:00, 41.3 ms) and the worst (05:00, 256.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (307 tests); quietest: 02:00 (1)
- Median RTT: best at 23:00 (41.3 ms), worst at 05:00 (256.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 373 | 131.6 | 0.8 | 0.0826 |
| Tuesday | 316 | 101.0 | 1.4 | 0.0717 |
| Wednesday | 379 | 108.4 | 0.8 | 0.0479 |
| Thursday | 304 | 97.4 | 1.6 | 0.0799 |
| Friday | 380 | 113.0 | 1.3 | 0.0809 |
| Saturday | 92 | 87.8 | 3.3 | 0.0345 |
| Sunday | 104 | 94.3 | 2.3 | 0.0725 |

- Tests/day: mean=65, min=11, max=125
- IPs/day: mean=25

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **355.0 ms** between the best hour (05:00, 51.9 ms) and the worst (23:00, 407.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (152 tests); quietest: 03:00 (1)
- Median RTT: best at 05:00 (51.9 ms), worst at 23:00 (407.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 193 | 160.1 | 0.6 | 0.0588 |
| Tuesday | 171 | 126.9 | 0.9 | 0.0655 |
| Wednesday | 127 | 89.8 | 1.2 | 0.0587 |
| Thursday | 113 | 94.7 | 2.0 | 0.0630 |
| Friday | 98 | 121.5 | 1.4 | 0.0575 |
| Saturday | 23 | 74.4 | 2.9 | 0.0440 |
| Sunday | 24 | 94.7 | 4.7 | 0.0494 |

- Tests/day: mean=23, min=1, max=109
- IPs/day: mean=10

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **178.1 ms** between the best hour (01:00, 50.4 ms) and the worst (03:00, 228.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (314 tests); quietest: 03:00 (1)
- Median RTT: best at 01:00 (50.4 ms), worst at 03:00 (228.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 358 | 89.9 | 1.0 | 0.0481 |
| Tuesday | 350 | 82.2 | 1.0 | 0.0378 |
| Wednesday | 345 | 89.7 | 1.2 | 0.0554 |
| Thursday | 377 | 85.6 | 1.3 | 0.0437 |
| Friday | 401 | 93.8 | 1.2 | 0.0382 |
| Saturday | 135 | 66.7 | 4.6 | 0.0151 |
| Sunday | 94 | 77.6 | 4.0 | 0.0856 |

- Tests/day: mean=61, min=2, max=132
- IPs/day: mean=22

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **129.3 ms** between the best hour (03:00, 40.7 ms) and the worst (02:00, 170.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (390 tests); quietest: 02:00 (2)
- Median RTT: best at 03:00 (40.7 ms), worst at 02:00 (170.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 507 | 91.4 | 0.9 | 0.0316 |
| Tuesday | 491 | 94.7 | 0.9 | 0.0278 |
| Wednesday | 492 | 91.3 | 1.2 | 0.0291 |
| Thursday | 481 | 99.5 | 0.9 | 0.0296 |
| Friday | 388 | 93.1 | 1.2 | 0.0239 |
| Saturday | 120 | 77.0 | 3.3 | 0.0159 |
| Sunday | 134 | 76.9 | 3.2 | 0.0396 |

- Tests/day: mean=77, min=1, max=151
- IPs/day: mean=26

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **236.3 ms** between the best hour (00:00, 60.2 ms) and the worst (22:00, 296.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (399 tests); quietest: 03:00 (1)
- Median RTT: best at 00:00 (60.2 ms), worst at 22:00 (296.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 707 | 104.6 | 0.7 | 0.0442 |
| Tuesday | 581 | 114.4 | 1.0 | 0.0562 |
| Wednesday | 440 | 105.2 | 1.0 | 0.0372 |
| Thursday | 408 | 99.4 | 0.9 | 0.0316 |
| Friday | 341 | 103.7 | 1.4 | 0.0411 |
| Saturday | 130 | 78.7 | 3.6 | 0.0284 |
| Sunday | 137 | 66.4 | 4.3 | 0.0310 |

- Tests/day: mean=74, min=1, max=225
- IPs/day: mean=23

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **65.6 ms** between the best hour (00:00, 46.2 ms) and the worst (12:00, 111.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (467 tests); quietest: 03:00 (3)
- Median RTT: best at 00:00 (46.2 ms), worst at 12:00 (111.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 455 | 95.7 | 0.6 | 0.0176 |
| Tuesday | 558 | 107.8 | 0.7 | 0.0284 |
| Wednesday | 668 | 92.3 | 1.0 | 0.0351 |
| Thursday | 594 | 92.1 | 1.2 | 0.0219 |
| Friday | 367 | 86.2 | 1.2 | 0.0147 |
| Saturday | 132 | 61.0 | 4.6 | 0.0769 |
| Sunday | 151 | 67.8 | 4.1 | 0.0489 |

- Tests/day: mean=94, min=3, max=168
- IPs/day: mean=26

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **806.9 ms** between the best hour (00:00, 45.9 ms) and the worst (02:00, 852.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (67 tests); quietest: 01:00 (1)
- Median RTT: best at 00:00 (45.9 ms), worst at 02:00 (852.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 92 | 79.2 | 2.3 | 0.0954 |
| Tuesday | 79 | 80.3 | 3.0 | 0.0704 |
| Wednesday | 74 | 79.9 | 3.0 | 0.0781 |
| Thursday | 81 | 81.1 | 1.8 | 0.0437 |
| Friday | 139 | 123.7 | 1.2 | 0.0905 |
| Saturday | 71 | 84.0 | 3.4 | 0.0934 |
| Sunday | 63 | 87.5 | 3.8 | 0.1110 |

- Tests/day: mean=19, min=2, max=69
- IPs/day: mean=6

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **154.9 ms** between the best hour (02:00, 60.2 ms) and the worst (01:00, 215.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (381 tests); quietest: 02:00 (1)
- Median RTT: best at 02:00 (60.2 ms), worst at 01:00 (215.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 549 | 145.8 | 0.5 | 0.0535 |
| Tuesday | 464 | 136.7 | 0.9 | 0.0447 |
| Wednesday | 392 | 113.6 | 0.8 | 0.0503 |
| Thursday | 295 | 118.9 | 1.0 | 0.0692 |
| Friday | 412 | 108.2 | 0.7 | 0.0233 |
| Saturday | 82 | 101.8 | 1.0 | 0.0566 |
| Sunday | 94 | 96.1 | 1.2 | 0.0531 |

- Tests/day: mean=69, min=1, max=144
- IPs/day: mean=22

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **97.9 ms** between the best hour (02:00, 43.1 ms) and the worst (04:00, 140.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (523 tests); quietest: 04:00 (2)
- Median RTT: best at 02:00 (43.1 ms), worst at 04:00 (140.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 658 | 95.1 | 0.9 | 0.0308 |
| Tuesday | 651 | 99.9 | 0.7 | 0.0497 |
| Wednesday | 714 | 95.5 | 0.9 | 0.0505 |
| Thursday | 666 | 102.9 | 0.9 | 0.0508 |
| Friday | 554 | 92.1 | 0.8 | 0.0385 |
| Saturday | 149 | 83.4 | 1.7 | 0.0080 |
| Sunday | 171 | 88.1 | 1.5 | 0.0108 |

- Tests/day: mean=96, min=1, max=242
- IPs/day: mean=25

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **92.5 ms** between the best hour (22:00, 59.9 ms) and the worst (10:00, 152.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (333 tests); quietest: 04:00 (1)
- Median RTT: best at 22:00 (59.9 ms), worst at 10:00 (152.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 402 | 101.8 | 0.7 | 0.0596 |
| Tuesday | 450 | 105.2 | 0.6 | 0.0598 |
| Wednesday | 403 | 98.9 | 0.9 | 0.0530 |
| Thursday | 365 | 114.4 | 0.7 | 0.0565 |
| Friday | 324 | 107.6 | 0.6 | 0.0538 |
| Saturday | 129 | 73.4 | 2.9 | 0.0300 |
| Sunday | 158 | 76.7 | 1.8 | 0.0243 |

- Tests/day: mean=60, min=1, max=157
- IPs/day: mean=18

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **182.3 ms** between the best hour (03:00, 53.1 ms) and the worst (04:00, 235.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (425 tests); quietest: 04:00 (1)
- Median RTT: best at 03:00 (53.1 ms), worst at 04:00 (235.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 611 | 140.4 | 0.6 | 0.0546 |
| Tuesday | 652 | 113.1 | 0.8 | 0.0521 |
| Wednesday | 539 | 105.0 | 1.1 | 0.0467 |
| Thursday | 551 | 133.3 | 0.5 | 0.0580 |
| Friday | 473 | 124.5 | 0.6 | 0.0491 |
| Saturday | 110 | 78.1 | 1.9 | 0.0194 |
| Sunday | 117 | 89.7 | 1.9 | 0.0437 |

- Tests/day: mean=95, min=1, max=169
- IPs/day: mean=27

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **217.2 ms** between the best hour (03:00, 58.8 ms) and the worst (01:00, 276.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (561 tests); quietest: 04:00 (3)
- Median RTT: best at 03:00 (58.8 ms), worst at 01:00 (276.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 593 | 113.3 | 0.7 | 0.0648 |
| Tuesday | 811 | 110.5 | 0.8 | 0.0549 |
| Wednesday | 864 | 101.0 | 1.1 | 0.0526 |
| Thursday | 975 | 99.9 | 1.0 | 0.0577 |
| Friday | 871 | 99.8 | 1.0 | 0.0481 |
| Saturday | 223 | 77.4 | 1.5 | 0.0668 |
| Sunday | 148 | 82.1 | 2.1 | 0.0597 |

- Tests/day: mean=118, min=1, max=239
- IPs/day: mean=32

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Windhoek)._

There is a pronounced diurnal RTT swing of **47.5 ms** between the best hour (00:00, 53.9 ms) and the worst (08:00, 101.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (637 tests); quietest: 03:00 (3)
- Median RTT: best at 00:00 (53.9 ms), worst at 08:00 (101.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 976 | 85.1 | 1.3 | 0.0668 |
| Tuesday | 768 | 86.2 | 1.5 | 0.0811 |
| Wednesday | 828 | 87.6 | 1.2 | 0.0641 |
| Thursday | 847 | 86.8 | 1.0 | 0.0489 |
| Friday | 717 | 84.1 | 1.2 | 0.0527 |
| Saturday | 152 | 71.7 | 2.3 | 0.0779 |
| Sunday | 159 | 69.6 | 3.4 | 0.0555 |

- Tests/day: mean=139, min=3, max=232
- IPs/day: mean=44

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability stands at 91.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 91.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 6 |
| cpt01 | 100.0% | 547 |
| jnb01 | 88.6% | 1,281 |
| jnb02 | 0.0% | 2 |

The median detour ratio $\rho = 2.15$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.77$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.77, median=2.15
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 9.79 | 10.51 | 6 |
| cpt01 | 10.53 | 2.18 | 547 |
| jnb01 | 8.03 | 2.15 | 1,281 |
| jnb02 | 1.00 | 1.00 | 2 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 143
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 748 / 1,836 measurements have a reverse traceroute (40.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.0

### February 2025

Reachability stands at 91.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 91.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 13 |
| cpt01 | 100.0% | 1,722 |
| jnb01 | 88.9% | 4,992 |
| jnb02 | 100.0% | 2 |
| mpm02 | 0.0% | 5 |

The median detour ratio $\rho = 2.15$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.33$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.33, median=2.15
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 10.51 | 10.51 | 13 |
| cpt01 | 10.42 | 2.18 | 1,722 |
| jnb01 | 6.26 | 2.15 | 4,992 |
| jnb02 | 1.01 | 1.01 | 2 |
| mpm02 | 10.80 | 10.80 | 5 |

Path stability is high: 99.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 451
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,295 / 6,734 measurements have a reverse traceroute (34.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.0

### March 2025

Reachability stands at 91.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 91.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 8 |
| cpt01 | 100.0% | 1,697 |
| jnb01 | 89.5% | 6,601 |
| mpm02 | 100.0% | 4 |

The median detour ratio $\rho = 2.15$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.64$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.64, median=2.15
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 5.14 | 4.61 | 8 |
| cpt01 | 12.09 | 3.07 | 1,697 |
| jnb01 | 6.50 | 2.15 | 6,601 |
| mpm02 | 2.15 | 2.15 | 4 |

Path stability is high: 98.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 512
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 98.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,042 / 8,310 measurements have a reverse traceroute (24.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 2.9

### April 2025

Reachability stands at 93.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 49 |
| ams11 | 100.0% | 12 |
| ams54825 | 100.0% | 53 |
| cpt01 | 99.4% | 672 |
| jnb01 | 91.6% | 3,767 |
| jnb02 | 100.0% | 88 |
| mpm02 | 100.0% | 4 |

The median detour ratio $\rho = 1.99$ indicates moderate routing inefficiency. Typical paths are about 99\% longer than the geographic optimum.

The mean is $\rho = 19.93$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=19.93, median=1.99
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 5.89 | 3.00 | 49 |
| ams11 | 24.74 | 3.10 | 12 |
| ams54825 | 1254.58 | 1476.41 | 53 |
| cpt01 | 9.79 | 3.42 | 672 |
| jnb01 | 4.98 | 1.08 | 3,767 |
| jnb02 | 1.34 | 1.01 | 88 |
| mpm02 | 1.30 | 1.18 | 4 |

Path stability is high: 99.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 359
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 955 / 4,645 measurements have a reverse traceroute (20.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 2.9

### May 2025

Reachability stands at 86.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 86.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 106 |
| ams11 | 100.0% | 9 |
| ams54825 | 100.0% | 87 |
| cpt01 | 82.1% | 921 |
| jnb01 | 86.8% | 4,867 |
| jnb02 | 90.7% | 622 |

The median detour ratio $\rho = 2.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 31.92$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=31.92, median=2.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 11.01 | 11.32 | 106 |
| ams11 | 1.89 | 1.00 | 9 |
| ams54825 | 1739.88 | 2212.56 | 87 |
| cpt01 | 12.23 | 3.44 | 921 |
| jnb01 | 9.24 | 2.14 | 4,867 |
| jnb02 | 3.65 | 1.01 | 622 |

Path stability is high: 99.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 418
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 957 / 6,612 measurements have a reverse traceroute (14.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 2.8

### June 2025

Reachability stands at 89.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 91.9% | 918 |
| jnb01 | 89.6% | 5,392 |
| jnb02 | 87.6% | 708 |
| yul03 | 0.0% | 20 |
| yul06 | 100.0% | 9 |

The median detour ratio $\rho = 2.15$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.80$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.80, median=2.15
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 5.32 | 2.58 | 918 |
| jnb01 | 5.22 | 2.15 | 5,392 |
| jnb02 | 1.05 | 1.00 | 708 |
| yul03 | 1.43 | 1.43 | 20 |
| yul06 | 1.64 | 1.64 | 9 |

Path stability is high: 97.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 428
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 97.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,551 / 7,047 measurements have a reverse traceroute (22.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### July 2025

Reachability stands at 81.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 81.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 70 |
| ams11 | 100.0% | 8 |
| ams54825 | 100.0% | 41 |
| cpt01 | 84.4% | 652 |
| jnb01 | 79.1% | 3,702 |
| jnb02 | 90.8% | 509 |
| mpm02 | 77.8% | 9 |

The median detour ratio $\rho = 2.22$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 12.15$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.15, median=2.22
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 3.00 | 3.00 | 70 |
| ams11 | 3.00 | 3.00 | 8 |
| ams54825 | 900.13 | 260.59 | 41 |
| cpt01 | 6.77 | 2.41 | 652 |
| jnb01 | 4.99 | 2.22 | 3,702 |
| jnb02 | 1.07 | 1.00 | 509 |
| mpm02 | 3.88 | 1.98 | 9 |

Path stability is high: 89.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 332
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 89.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,036 / 4,991 measurements have a reverse traceroute (20.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.9

### August 2025

Reachability is low at 71.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 71.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 72.9% | 373 |
| jnb01 | 68.4% | 2,557 |
| jnb02 | 93.7% | 318 |
| mpm02 | 64.3% | 14 |

The median detour ratio $\rho = 3.05$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.63$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.63, median=3.05
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 10.26 | 14.81 | 373 |
| jnb01 | 8.03 | 3.05 | 2,557 |
| jnb02 | 1.37 | 1.19 | 318 |
| mpm02 | 5.09 | 1.97 | 14 |

Path stability is high: 81.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.25. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 238
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 81.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 721 / 3,262 measurements have a reverse traceroute (22.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.6, reverse: 2.9

### September 2025

Reachability stands at 85.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 85.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 94.6% | 166 |
| jnb01 | 83.4% | 1,944 |
| jnb02 | 93.6% | 218 |
| mpm02 | 75.0% | 4 |

The median detour ratio $\rho = 2.16$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.16$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.16, median=2.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 6.22 | 2.37 | 166 |
| jnb01 | 4.31 | 2.23 | 1,944 |
| jnb02 | 1.20 | 1.00 | 218 |
| mpm02 | 4.24 | 2.13 | 4 |

Path stability is high: 88.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 194
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 88.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 502 / 2,332 measurements have a reverse traceroute (21.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.9

### October 2025

Reachability is high at 97.8%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 97.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 253 |
| jnb01 | 98.2% | 2,563 |
| jnb02 | 93.2% | 352 |

The median detour ratio $\rho = 2.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.90$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.90, median=2.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 8.95 | 2.39 | 253 |
| jnb01 | 3.78 | 2.21 | 2,563 |
| jnb02 | 1.17 | 1.01 | 352 |

Path stability is high: 96.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 274
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 96.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 634 / 3,168 measurements have a reverse traceroute (20.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### November 2025

Reachability is high at 96.9%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 98.7% | 152 |
| jnb01 | 97.6% | 1,546 |
| jnb02 | 90.6% | 235 |
| lhe152605 | 100.0% | 11 |
| mpm02 | 100.0% | 4 |

The median detour ratio $\rho = 2.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.19$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.19, median=2.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 10.46 | 3.04 | 152 |
| jnb01 | 4.02 | 2.14 | 1,546 |
| jnb02 | 1.20 | 1.00 | 235 |
| lhe152605 | 5.47 | 5.47 | 11 |
| mpm02 | 2.20 | 2.17 | 4 |

Path stability is high: 93.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 191
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 407 / 1,948 measurements have a reverse traceroute (20.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### December 2025

Reachability is high at 98.3%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 52 |
| jnb01 | 98.7% | 607 |
| jnb02 | 94.1% | 85 |
| mpm02 | 100.0% | 5 |

The median detour ratio $\rho = 2.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.62$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.62, median=2.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 9.02 | 2.16 | 52 |
| jnb01 | 5.87 | 2.14 | 607 |
| jnb02 | 1.52 | 1.01 | 85 |
| mpm02 | 9.13 | 13.50 | 5 |

Path stability is high: 85.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 69
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 85.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 154 / 749 measurements have a reverse traceroute (20.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### January 2026

Reachability is high at 98.8%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 195 |
| jnb01 | 99.9% | 1,624 |
| jnb02 | 89.4% | 226 |
| mpm02 | 100.0% | 15 |

The median detour ratio $\rho = 1.98$ indicates moderate routing inefficiency. Typical paths are about 98\% longer than the geographic optimum.

The mean is $\rho = 3.81$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.81, median=1.98
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 4.16 | 1.93 | 195 |
| jnb01 | 4.09 | 2.14 | 1,624 |
| jnb02 | 1.21 | 1.08 | 226 |
| mpm02 | 8.52 | 12.55 | 15 |

Path stability is high: 99.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 172
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 345 / 2,060 measurements have a reverse traceroute (16.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### February 2026

Reachability is high at 98.9%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 139 |
| jnb01 | 99.8% | 2,142 |
| jnb02 | 92.3% | 323 |
| mpm02 | 100.0% | 9 |

The median detour ratio $\rho = 2.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.13$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.13, median=2.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 6.90 | 1.93 | 139 |
| jnb01 | 4.36 | 2.15 | 2,142 |
| jnb02 | 1.26 | 1.08 | 323 |
| mpm02 | 9.00 | 11.31 | 9 |

Path stability is high: 99.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 203
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,613 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 101 |
| jnb01 | 100.0% | 2,395 |
| jnb02 | 99.6% | 245 |
| mpm02 | 100.0% | 3 |

The median detour ratio $\rho = 2.15$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.46$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.46, median=2.15
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 2.46 | 1.59 | 101 |
| jnb01 | 3.72 | 2.15 | 2,395 |
| jnb02 | 1.21 | 1.00 | 245 |
| mpm02 | 11.09 | 11.09 | 3 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 212
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 74 / 2,744 measurements have a reverse traceroute (2.7%)

### April 2026

Reachability is high at 99.8%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 168 |
| jnb01 | 99.9% | 2,469 |
| jnb02 | 98.6% | 286 |
| mpm02 | 100.0% | 2 |

The median detour ratio $\rho = 2.16$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.37$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.37, median=2.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.08 | 1.06 | 168 |
| jnb01 | 3.61 | 2.16 | 2,469 |
| jnb02 | 1.46 | 1.02 | 286 |
| mpm02 | 2.32 | 2.32 | 2 |

Path stability is high: 97.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 205
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 643 / 2,925 measurements have a reverse traceroute (22.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### May 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 49 |
| jnb01 | 100.0% | 472 |
| jnb02 | 100.0% | 78 |

The median detour ratio $\rho = 2.16$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.67, median=2.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.08 | 1.64 | 49 |
| jnb01 | 5.41 | 2.16 | 472 |
| jnb02 | 1.14 | 1.02 | 78 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 45
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 135 / 599 measurements have a reverse traceroute (22.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.0

### June 2026

Reachability is high at 99.9%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 138 |
| jnb01 | 99.9% | 1,865 |
| jnb02 | 100.0% | 285 |

The median detour ratio $\rho = 1.97$ indicates moderate routing inefficiency. Typical paths are about 97\% longer than the geographic optimum.

The mean is $\rho = 4.31$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.31, median=1.97
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.69 | 1.26 | 138 |
| jnb01 | 4.82 | 1.97 | 1,865 |
| jnb02 | 1.22 | 1.03 | 285 |

Path stability is high: 99.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 182
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 680 / 2,288 measurements have a reverse traceroute (29.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.0

### July 2026

Reachability is high at 99.4%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 330 |
| jnb01 | 100.0% | 2,670 |
| jnb02 | 90.9% | 33 |
| jnb03 | 98.1% | 513 |
| mpm02 | 58.8% | 17 |

The median detour ratio $\rho = 1.97$ indicates moderate routing inefficiency. Typical paths are about 97\% longer than the geographic optimum.

The mean is $\rho = 3.73$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.73, median=1.97
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.59 | 1.23 | 330 |
| jnb01 | 4.27 | 1.97 | 2,670 |
| jnb02 | 1.06 | 1.03 | 33 |
| jnb03 | 1.16 | 1.03 | 513 |
| mpm02 | 3.39 | 2.01 | 17 |

Path stability is high: 98.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 210
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 98.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,135 / 3,563 measurements have a reverse traceroute (31.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### August 2026

Reachability is high at 99.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 130 |
| jnb01 | 99.7% | 1,834 |
| jnb03 | 99.6% | 262 |
| mpm02 | 100.0% | 5 |

The median detour ratio $\rho = 2.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.00, median=2.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 2.24 | 1.20 | 130 |
| jnb01 | 3.32 | 2.14 | 1,834 |
| jnb03 | 1.10 | 1.01 | 262 |
| mpm02 | 5.17 | 2.29 | 5 |

Path stability is high: 98.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 160
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,104 / 2,231 measurements have a reverse traceroute (49.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

### September 2026

Reachability is high at 99.6%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 307 |
| jnb01 | 99.9% | 2,410 |
| jnb03 | 96.6% | 325 |
| mpm02 | 100.0% | 11 |

The median detour ratio $\rho = 2.13$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.61$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.61, median=2.13
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 9.39 | 2.91 | 307 |
| jnb01 | 4.47 | 2.14 | 2,410 |
| jnb03 | 1.11 | 1.02 | 325 |
| mpm02 | 4.99 | 1.97 | 11 |

Path stability is high: 98.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 259
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,500 / 3,053 measurements have a reverse traceroute (49.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 2.9

### October 2026

Reachability is high at 99.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 400 |
| jnb01 | 99.9% | 3,509 |
| jnb03 | 98.2% | 568 |
| mpm02 | 100.0% | 7 |
| nbo01 | 100.0% | 1 |

The median detour ratio $\rho = 2.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.86, median=2.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 5.29 | 3.08 | 400 |
| jnb01 | 2.85 | 2.14 | 3,509 |
| jnb03 | 1.16 | 1.10 | 568 |
| mpm02 | 7.06 | 9.76 | 7 |
| nbo01 | 5.87 | 5.87 | 1 |

Path stability is high: 96.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 345
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,167 / 4,485 measurements have a reverse traceroute (48.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 2.9

### November 2026

Reachability is high at 99.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 256 |
| jnb01 | 99.7% | 3,623 |
| jnb03 | 99.6% | 559 |
| mpm02 | 100.0% | 7 |
| nbo01 | 100.0% | 1 |
| tnr01 | 100.0% | 1 |

The median detour ratio $\rho = 2.16$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.14, median=2.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.85 | 3.07 | 256 |
| jnb01 | 2.16 | 2.16 | 3,623 |
| jnb03 | 1.22 | 1.03 | 559 |
| mpm02 | 1.99 | 1.95 | 7 |
| nbo01 | 6.00 | 6.00 | 1 |
| tnr01 | 1.12 | 1.12 | 1 |

Path stability is high: 99.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 390
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,039 / 4,447 measurements have a reverse traceroute (45.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 2.9

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS2018**, adding a mean of **39.6 ms** per traceroute (22.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 39.6 | 17.1 | 22.5% | 1,828 |
| [AS36996](https://asrank.caida.org/asns/36996) | 219.2 | 68.1 | 132.5% | 1,611 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.9 | 0.6 | 6.1% | 1,445 |
| [AS20080](https://asrank.caida.org/asns/20080) | 0.8 | 0.1 | 0.3% | 310 |
| [AS174](https://asrank.caida.org/asns/174) | 62.6 | 59.7 | 21.9% | 310 |
| [AS6762](https://asrank.caida.org/asns/6762) | 15.1 | 12.8 | 5.0% | 310 |
| [AS37009](https://asrank.caida.org/asns/37009) | 34.2 | 37.6 | 54.2% | 73 |
| [AS1273](https://asrank.caida.org/asns/1273) | 0.3 | 0.3 | 1.7% | 6 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.0 | 0.0 | 0.0% | 5 |
| [AS6453](https://asrank.caida.org/asns/6453) | 0.9 | 0.9 | 0.4% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 13.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.6 | 0.9 | 9,172 |
| NA | 70.6 | 0.0 | 4,416 |
| US | 10.3 | 9.9 | 1,786 |
| PT | 2.1 | 0.0 | 930 |
| ES | 12.8 | 12.8 | 310 |
| NL | 0.1 | 0.0 | 33 |

### February 2025

The single largest RTT contributor is **AS2018**, adding a mean of **40.2 ms** per traceroute (24.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 40.2 | 17.2 | 24.7% | 6,593 |
| [AS36996](https://asrank.caida.org/asns/36996) | 221.6 | 67.8 | 139.4% | 5,672 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.8 | 0.7 | 5.6% | 5,156 |
| [AS174](https://asrank.caida.org/asns/174) | 64.5 | 64.5 | 22.5% | 1,059 |
| [AS6762](https://asrank.caida.org/asns/6762) | 15.0 | 12.8 | 5.3% | 1,058 |
| [AS20080](https://asrank.caida.org/asns/20080) | 0.9 | 0.1 | 0.3% | 1,058 |
| [AS37009](https://asrank.caida.org/asns/37009) | 32.7 | 37.0 | 52.7% | 340 |
| [AS33763](https://asrank.caida.org/asns/33763) | 16.5 | 17.0 | 45.8% | 39 |
| [AS1273](https://asrank.caida.org/asns/1273) | 7.3 | 9.4 | 69.5% | 13 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.0 | 0.0 | 0.0% | 13 |

By country, **ZA** contributes the most to RTT with a mean of 13.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.4 | 0.9 | 34,318 |
| NA | 72.4 | 0.0 | 15,270 |
| US | 10.5 | 10.1 | 6,140 |
| PT | 2.2 | 0.0 | 3,127 |
| ES | 11.8 | 12.8 | 1,179 |
| NL | 1.5 | 0.0 | 65 |
| FR | 0.0 | 0.0 | 11 |
| MZ | 70.1 | 69.4 | 10 |

### March 2025

The single largest RTT contributor is **AS2018**, adding a mean of **37.1 ms** per traceroute (22.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 37.1 | 17.1 | 22.9% | 7,997 |
| [AS36996](https://asrank.caida.org/asns/36996) | 280.0 | 77.4 | 131.0% | 6,715 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.9 | 0.9 | 6.8% | 6,231 |
| [AS6762](https://asrank.caida.org/asns/6762) | 15.4 | 12.7 | 5.1% | 1,140 |
| [AS20080](https://asrank.caida.org/asns/20080) | 1.0 | 0.1 | 0.3% | 1,140 |
| [AS174](https://asrank.caida.org/asns/174) | 71.5 | 68.1 | 23.1% | 1,138 |
| [AS37009](https://asrank.caida.org/asns/37009) | 37.8 | 39.3 | 56.3% | 511 |
| [AS33763](https://asrank.caida.org/asns/33763) | 16.3 | 16.7 | 46.2% | 118 |
| [AS1273](https://asrank.caida.org/asns/1273) | 0.3 | 0.3 | 0.2% | 8 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.0 | 0.0 | 0.0% | 5 |

By country, **ZA** contributes the most to RTT with a mean of 14.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.0 | 1.0 | 40,496 |
| NA | 92.7 | 0.0 | 18,060 |
| US | 11.4 | 10.0 | 7,074 |
| PT | 2.1 | 0.0 | 3,392 |
| ES | 12.1 | 12.8 | 996 |
| NL | 1.3 | 0.0 | 45 |
| MZ | 14.9 | 14.6 | 6 |
| FR | 0.2 | 0.2 | 4 |

### April 2025

The single largest RTT contributor is **AS2018**, adding a mean of **29.4 ms** per traceroute (18.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 29.4 | 16.2 | 18.8% | 4,308 |
| [AS36996](https://asrank.caida.org/asns/36996) | 234.4 | 81.8 | 137.6% | 3,510 |
| [AS20459](https://asrank.caida.org/asns/20459) | 8.0 | 1.2 | 8.1% | 3,277 |
| [AS37009](https://asrank.caida.org/asns/37009) | 36.4 | 38.0 | 49.6% | 528 |
| [AS20080](https://asrank.caida.org/asns/20080) | 1.8 | 0.1 | 0.7% | 442 |
| [AS6762](https://asrank.caida.org/asns/6762) | 12.9 | 12.6 | 4.4% | 442 |
| [AS174](https://asrank.caida.org/asns/174) | 82.1 | 66.1 | 27.1% | 442 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.1 | 0.0 | 2.8% | 114 |
| [AS15169](https://asrank.caida.org/asns/15169) | 237.4 | 78.9 | 168.4% | 89 |
| [AS33763](https://asrank.caida.org/asns/33763) | 16.5 | 16.5 | 39.5% | 67 |

By country, **ZA** contributes the most to RTT with a mean of 13.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.3 | 1.0 | 21,719 |
| NA | 75.0 | 0.0 | 9,699 |
| US | 11.2 | 5.4 | 3,592 |
| PT | 1.9 | 0.0 | 1,324 |
| NL | 0.1 | 0.0 | 444 |
| FI | 4.3 | 0.0 | 74 |
| GB | 0.8 | 0.1 | 36 |
| SE | 0.1 | 0.0 | 28 |

### May 2025

The single largest RTT contributor is **AS2018**, adding a mean of **33.9 ms** per traceroute (19.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 33.9 | 17.0 | 19.3% | 5,649 |
| [AS36996](https://asrank.caida.org/asns/36996) | 206.1 | 74.9 | 134.5% | 4,656 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.9 | 0.9 | 7.6% | 4,070 |
| [AS174](https://asrank.caida.org/asns/174) | 124.6 | 76.4 | 38.9% | 784 |
| [AS20080](https://asrank.caida.org/asns/20080) | 1.2 | 0.2 | 0.4% | 776 |
| [AS6762](https://asrank.caida.org/asns/6762) | 17.8 | 12.5 | 6.0% | 776 |
| [AS37009](https://asrank.caida.org/asns/37009) | 37.8 | 38.6 | 53.0% | 681 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.2 | 2.7 | 10.1% | 611 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.4 | 0.0 | 7.9% | 198 |
| [AS33763](https://asrank.caida.org/asns/33763) | 14.0 | 16.5 | 34.3% | 115 |

By country, **ZA** contributes the most to RTT with a mean of 13.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.2 | 1.0 | 29,523 |
| NA | 66.3 | 0.0 | 12,388 |
| US | 16.4 | 2.5 | 6,397 |
| PT | 2.3 | 0.0 | 2,339 |
| NL | 0.4 | 0.0 | 782 |
| FI | 3.5 | 0.0 | 190 |
| ES | 9.8 | 12.8 | 147 |
| GB | 5.0 | 0.3 | 98 |

### June 2025

The single largest RTT contributor is **AS2018**, adding a mean of **29.9 ms** per traceroute (16.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 29.9 | 17.2 | 16.6% | 6,129 |
| [AS36996](https://asrank.caida.org/asns/36996) | 257.4 | 81.1 | 128.8% | 5,403 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.3 | 0.8 | 5.5% | 4,762 |
| [AS15169](https://asrank.caida.org/asns/15169) | 6.8 | 2.9 | 9.4% | 676 |
| [AS174](https://asrank.caida.org/asns/174) | 67.2 | 36.9 | 15.8% | 648 |
| [AS37009](https://asrank.caida.org/asns/37009) | 34.9 | 31.5 | 58.3% | 609 |
| [AS6762](https://asrank.caida.org/asns/6762) | 9.6 | 12.5 | 2.0% | 150 |
| [AS20080](https://asrank.caida.org/asns/20080) | 0.9 | 0.2 | 0.1% | 150 |
| [AS33763](https://asrank.caida.org/asns/33763) | 16.2 | 16.6 | 33.1% | 126 |
| [AS3257](https://asrank.caida.org/asns/3257) | 0.8 | 0.8 | 0.1% | 20 |

By country, **ZA** contributes the most to RTT with a mean of 12.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 12.5 | 0.9 | 35,632 |
| NA | 95.5 | 0.0 | 12,359 |
| GB | 2.4 | 0.3 | 1,940 |
| PT | 5.8 | 3.8 | 1,300 |
| US | 15.3 | 2.1 | 1,036 |
| ES | 12.9 | 12.9 | 648 |
| DE | 1.4 | 0.0 | 644 |
| FR | 12.0 | 12.3 | 498 |

### July 2025

The single largest RTT contributor is **AS2018**, adding a mean of **48.4 ms** per traceroute (22.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 48.4 | 17.3 | 22.6% | 4,144 |
| [AS36996](https://asrank.caida.org/asns/36996) | 255.5 | 74.6 | 136.9% | 3,428 |
| [AS20459](https://asrank.caida.org/asns/20459) | 4.4 | 0.7 | 5.8% | 2,858 |
| [AS174](https://asrank.caida.org/asns/174) | 41.6 | 37.6 | 12.6% | 871 |
| [AS15169](https://asrank.caida.org/asns/15169) | 6.4 | 2.6 | 9.6% | 495 |
| [AS37009](https://asrank.caida.org/asns/37009) | 33.6 | 37.9 | 59.1% | 347 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.3 | 0.0 | 2.6% | 119 |
| [AS1273](https://asrank.caida.org/asns/1273) | 0.2 | 0.2 | 4.1% | 70 |
| [AS1299](https://asrank.caida.org/asns/1299) | 0.1 | 0.1 | 1.5% | 33 |
| [AS33763](https://asrank.caida.org/asns/33763) | 28.6 | 28.5 | 91.9% | 24 |

By country, **ZA** contributes the most to RTT with a mean of 14.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.5 | 1.0 | 23,000 |
| NA | 97.1 | 0.0 | 7,911 |
| GB | 2.3 | 0.3 | 3,488 |
| PT | 2.6 | 0.0 | 2,572 |
| NL | 3.8 | 1.0 | 948 |
| FR | 12.7 | 12.3 | 861 |
| ES | 12.8 | 12.9 | 856 |
| SE | 0.1 | 0.0 | 22 |

### August 2025

The single largest RTT contributor is **AS2018**, adding a mean of **85.3 ms** per traceroute (35.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 85.3 | 27.7 | 35.4% | 2,772 |
| [AS36996](https://asrank.caida.org/asns/36996) | 312.6 | 75.0 | 121.7% | 1,949 |
| [AS20459](https://asrank.caida.org/asns/20459) | 1.7 | 0.7 | 1.8% | 1,318 |
| [AS174](https://asrank.caida.org/asns/174) | 41.7 | 37.4 | 15.2% | 1,218 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.4 | 2.5 | 11.7% | 297 |
| [AS37009](https://asrank.caida.org/asns/37009) | 39.8 | 41.2 | 70.3% | 225 |
| [AS33763](https://asrank.caida.org/asns/33763) | 32.2 | 28.0 | 100.2% | 35 |
| [AS36994](https://asrank.caida.org/asns/36994) | 67.0 | 27.4 | 22.9% | 13 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 1.0% | 13 |

By country, **ZA** contributes the most to RTT with a mean of 22.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 22.7 | 1.5 | 13,352 |
| NA | 103.8 | 0.0 | 5,331 |
| GB | 2.3 | 0.3 | 4,841 |
| PT | 2.6 | 1.2 | 2,755 |
| ES | 12.6 | 12.9 | 1,239 |
| FR | 12.4 | 12.3 | 1,208 |
| DE | 3.0 | 0.0 | 847 |
| NL | 6.2 | 5.0 | 727 |

### September 2025

The single largest RTT contributor is **AS2018**, adding a mean of **39.4 ms** per traceroute (19.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 39.4 | 17.2 | 19.0% | 2,021 |
| [AS36996](https://asrank.caida.org/asns/36996) | 263.8 | 79.6 | 159.3% | 1,737 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.4 | 0.8 | 6.4% | 1,497 |
| [AS174](https://asrank.caida.org/asns/174) | 39.5 | 36.8 | 10.5% | 319 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.5 | 2.4 | 7.1% | 211 |
| [AS37009](https://asrank.caida.org/asns/37009) | 37.1 | 39.7 | 59.8% | 151 |
| [AS33763](https://asrank.caida.org/asns/33763) | 89.0 | 27.6 | 288.5% | 35 |
| [AS36994](https://asrank.caida.org/asns/36994) | 58.8 | 27.5 | 8.2% | 4 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 0.4% | 4 |

By country, **ZA** contributes the most to RTT with a mean of 12.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 12.8 | 1.0 | 11,817 |
| NA | 102.7 | 0.0 | 3,929 |
| GB | 2.2 | 0.4 | 1,271 |
| PT | 2.1 | 0.0 | 636 |
| DE | 1.9 | 0.0 | 317 |
| ES | 13.1 | 12.9 | 317 |
| FR | 12.2 | 12.2 | 317 |
| NL | 5.9 | 5.0 | 189 |

### October 2025

The single largest RTT contributor is **AS36996**, adding a mean of **315.8 ms** per traceroute (154.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 315.8 | 80.7 | 154.5% | 2,779 |
| [AS2018](https://asrank.caida.org/asns/2018) | 33.3 | 17.2 | 18.8% | 2,733 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.0 | 0.9 | 5.9% | 2,171 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.4 | 2.3 | 7.7% | 341 |
| [AS174](https://asrank.caida.org/asns/174) | 41.8 | 36.9 | 13.5% | 336 |
| [AS37009](https://asrank.caida.org/asns/37009) | 37.8 | 39.1 | 62.5% | 207 |
| [AS33763](https://asrank.caida.org/asns/33763) | 21.8 | 17.4 | 56.4% | 23 |

By country, **ZA** contributes the most to RTT with a mean of 11.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 11.5 | 1.0 | 16,782 |
| NA | 120.4 | 0.0 | 6,622 |
| GB | 2.1 | 0.3 | 1,343 |
| PT | 3.2 | 0.0 | 665 |
| ES | 11.8 | 12.9 | 372 |
| FR | 12.8 | 12.3 | 336 |
| DE | 2.1 | 0.2 | 332 |
| NL | 6.2 | 5.0 | 117 |

### November 2025

The single largest RTT contributor is **AS36996**, adding a mean of **337.9 ms** per traceroute (159.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 337.9 | 93.4 | 159.6% | 1,640 |
| [AS2018](https://asrank.caida.org/asns/2018) | 36.7 | 17.3 | 20.5% | 1,626 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.6 | 1.0 | 5.4% | 1,232 |
| [AS174](https://asrank.caida.org/asns/174) | 40.5 | 37.3 | 14.8% | 240 |
| [AS15169](https://asrank.caida.org/asns/15169) | 6.8 | 2.3 | 9.6% | 221 |
| [AS37009](https://asrank.caida.org/asns/37009) | 34.0 | 38.6 | 58.0% | 148 |
| [AS3216](https://asrank.caida.org/asns/3216) | 151.1 | 152.0 | 51.0% | 11 |
| [AS8193](https://asrank.caida.org/asns/8193) | 0.0 | 0.0 | 0.0% | 11 |
| [AS28910](https://asrank.caida.org/asns/28910) | 1.2 | 0.8 | 0.4% | 11 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.6 | 0.6 | 0.2% | 11 |

By country, **ZA** contributes the most to RTT with a mean of 14.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.8 | 1.1 | 9,253 |
| NA | 107.3 | 0.0 | 4,579 |
| GB | 2.1 | 0.3 | 949 |
| PT | 2.4 | 0.0 | 479 |
| ES | 12.4 | 12.9 | 243 |
| DE | 2.7 | 0.7 | 240 |
| FR | 12.8 | 12.3 | 240 |
| PK | 26.5 | 0.7 | 55 |

### December 2025

The single largest RTT contributor is **AS36996**, adding a mean of **313.7 ms** per traceroute (136.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 313.7 | 78.6 | 136.8% | 638 |
| [AS2018](https://asrank.caida.org/asns/2018) | 53.1 | 18.1 | 26.8% | 634 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.5 | 0.8 | 4.6% | 415 |
| [AS174](https://asrank.caida.org/asns/174) | 42.2 | 37.4 | 16.4% | 154 |
| [AS15169](https://asrank.caida.org/asns/15169) | 7.5 | 2.5 | 10.5% | 81 |
| [AS37009](https://asrank.caida.org/asns/37009) | 36.4 | 38.4 | 66.5% | 69 |
| [AS36994](https://asrank.caida.org/asns/36994) | 107.2 | 150.3 | 23.1% | 5 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 0.6% | 5 |
| [AS3356](https://asrank.caida.org/asns/3356) | 3.5 | 5.2 | 0.9% | 3 |

By country, **ZA** contributes the most to RTT with a mean of 16.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 16.9 | 1.5 | 3,411 |
| NA | 106.0 | 0.0 | 1,710 |
| GB | 2.1 | 0.3 | 603 |
| PT | 1.9 | 0.0 | 277 |
| ES | 12.1 | 12.8 | 177 |
| FR | 11.6 | 12.3 | 177 |
| DE | 4.0 | 0.6 | 150 |
| NL | 6.0 | 4.9 | 125 |

### January 2026

The single largest RTT contributor is **AS2018**, adding a mean of **36.1 ms** per traceroute (20.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 36.1 | 17.7 | 20.4% | 1,736 |
| [AS36996](https://asrank.caida.org/asns/36996) | 326.3 | 76.9 | 171.0% | 1,695 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.7 | 1.1 | 7.7% | 1,270 |
| [AS174](https://asrank.caida.org/asns/174) | 39.3 | 37.2 | 11.4% | 244 |
| [AS15169](https://asrank.caida.org/asns/15169) | 9.4 | 2.7 | 12.3% | 210 |
| [AS37009](https://asrank.caida.org/asns/37009) | 47.3 | 37.2 | 60.0% | 191 |
| [AS33763](https://asrank.caida.org/asns/33763) | 28.1 | 26.8 | 89.3% | 49 |
| [AS36994](https://asrank.caida.org/asns/36994) | 108.9 | 152.2 | 28.6% | 14 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.1 | 0.6% | 14 |
| [AS3356](https://asrank.caida.org/asns/3356) | 6.8 | 6.1 | 2.0% | 9 |

By country, **ZA** contributes the most to RTT with a mean of 13.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.6 | 1.4 | 9,475 |
| NA | 102.6 | 0.0 | 4,945 |
| GB | 2.0 | 0.4 | 899 |
| PT | 2.1 | 0.0 | 475 |
| ES | 12.1 | 12.9 | 283 |
| DE | 2.0 | 0.6 | 244 |
| FR | 11.8 | 12.2 | 224 |
| NL | 6.3 | 4.9 | 200 |

### February 2026

The single largest RTT contributor is **AS2018**, adding a mean of **35.8 ms** per traceroute (18.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 35.8 | 17.9 | 18.9% | 2,168 |
| [AS36996](https://asrank.caida.org/asns/36996) | 285.1 | 75.5 | 131.7% | 2,110 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.3 | 0.9 | 6.8% | 1,553 |
| [AS15169](https://asrank.caida.org/asns/15169) | 6.9 | 2.7 | 9.1% | 302 |
| [AS174](https://asrank.caida.org/asns/174) | 44.1 | 37.1 | 13.5% | 296 |
| [AS37009](https://asrank.caida.org/asns/37009) | 40.0 | 37.6 | 58.5% | 236 |
| [AS33763](https://asrank.caida.org/asns/33763) | 27.7 | 26.7 | 98.1% | 103 |
| [AS36994](https://asrank.caida.org/asns/36994) | 106.8 | 149.8 | 32.2% | 8 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.1 | 1.1% | 8 |
| [AS3356](https://asrank.caida.org/asns/3356) | 18.5 | 23.9 | 3.3% | 5 |

By country, **ZA** contributes the most to RTT with a mean of 13.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.6 | 1.4 | 12,040 |
| NA | 85.6 | 0.0 | 6,291 |
| GB | 2.9 | 0.7 | 1,023 |
| PT | 2.2 | 0.0 | 581 |
| ES | 11.4 | 12.8 | 340 |
| NL | 6.4 | 5.1 | 255 |
| US | 10.1 | 12.1 | 246 |
| FR | 13.5 | 12.3 | 155 |

### March 2026

The single largest RTT contributor is **AS2018**, adding a mean of **33.0 ms** per traceroute (17.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 33.0 | 18.0 | 17.1% | 2,420 |
| [AS36996](https://asrank.caida.org/asns/36996) | 273.7 | 74.6 | 114.5% | 2,351 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.1 | 0.8 | 7.6% | 1,832 |
| [AS174](https://asrank.caida.org/asns/174) | 42.6 | 37.4 | 12.0% | 280 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.0 | 2.6 | 2.2% | 241 |
| [AS37009](https://asrank.caida.org/asns/37009) | 40.0 | 40.9 | 70.3% | 204 |
| [AS33763](https://asrank.caida.org/asns/33763) | 33.8 | 26.7 | 117.2% | 108 |
| [AS3356](https://asrank.caida.org/asns/3356) | 7.3 | 8.1 | 1.8% | 3 |
| [AS36994](https://asrank.caida.org/asns/36994) | 153.5 | 152.7 | 40.7% | 3 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.4 | 2.4 | 0.6% | 3 |

By country, **ZA** contributes the most to RTT with a mean of 13.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.7 | 1.4 | 13,383 |
| NA | 80.2 | 0.0 | 7,026 |
| GB | 2.8 | 0.7 | 1,071 |
| PT | 2.1 | 0.0 | 536 |
| ES | 11.2 | 12.9 | 352 |
| FR | 12.5 | 12.3 | 280 |
| NL | 5.8 | 4.9 | 274 |
| US | 1.9 | 1.1 | 60 |

### April 2026

The single largest RTT contributor is **AS2018**, adding a mean of **27.9 ms** per traceroute (16.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 27.9 | 17.9 | 16.9% | 2,525 |
| [AS36996](https://asrank.caida.org/asns/36996) | 232.5 | 49.8 | 124.0% | 2,508 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.8 | 0.5 | 8.1% | 2,029 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.8 | 2.7 | 5.4% | 275 |
| [AS174](https://asrank.caida.org/asns/174) | 54.0 | 37.6 | 16.4% | 218 |
| [AS37009](https://asrank.caida.org/asns/37009) | 42.7 | 40.8 | 63.4% | 168 |
| [AS33763](https://asrank.caida.org/asns/33763) | 26.2 | 26.7 | 89.8% | 121 |
| [AS36994](https://asrank.caida.org/asns/36994) | 26.0 | 26.0 | 15.1% | 2 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 1.3% | 2 |
| [AS6453](https://asrank.caida.org/asns/6453) | 0.0 | 0.0 | 0.0% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 11.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 11.6 | 1.0 | 14,251 |
| NA | 72.3 | 0.0 | 7,055 |
| GB | 4.7 | 0.7 | 752 |
| PT | 4.4 | 3.9 | 436 |
| FR | 12.0 | 12.3 | 220 |
| ES | 14.4 | 13.0 | 218 |
| NL | 6.3 | 4.9 | 199 |
| US | 5.0 | 1.0 | 194 |

### May 2026

The single largest RTT contributor is **AS36996**, adding a mean of **148.2 ms** per traceroute (124.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 148.2 | 45.3 | 124.9% | 577 |
| [AS2018](https://asrank.caida.org/asns/2018) | 41.2 | 17.7 | 27.8% | 513 |
| [AS20459](https://asrank.caida.org/asns/20459) | 2.7 | 0.5 | 3.3% | 424 |
| [AS174](https://asrank.caida.org/asns/174) | 56.7 | 39.1 | 20.3% | 78 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.1 | 2.4 | 4.0% | 76 |
| [AS37009](https://asrank.caida.org/asns/37009) | 41.3 | 41.1 | 45.5% | 11 |
| [AS33763](https://asrank.caida.org/asns/33763) | 50.0 | 50.0 | 96.6% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 13.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 13.2 | 1.2 | 2,924 |
| NA | 43.8 | 0.0 | 1,587 |
| GB | 5.9 | 0.8 | 281 |
| PT | 2.1 | 0.0 | 158 |
| FR | 12.0 | 12.1 | 90 |
| ES | 12.8 | 12.9 | 78 |
| US | 5.4 | 1.3 | 76 |
| NL | 5.5 | 4.9 | 75 |

### June 2026

The single largest RTT contributor is **AS36996**, adding a mean of **313.4 ms** per traceroute (130.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 313.4 | 77.4 | 130.9% | 2,135 |
| [AS2018](https://asrank.caida.org/asns/2018) | 44.7 | 17.6 | 19.8% | 1,909 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.0 | 0.8 | 6.0% | 1,509 |
| [AS174](https://asrank.caida.org/asns/174) | 43.6 | 36.0 | 13.0% | 351 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.3 | 2.5 | 3.0% | 276 |
| [AS37009](https://asrank.caida.org/asns/37009) | 51.5 | 40.9 | 51.6% | 43 |
| [AS33763](https://asrank.caida.org/asns/33763) | 27.7 | 26.7 | 89.1% | 5 |

By country, **ZA** contributes the most to RTT with a mean of 15.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 15.3 | 1.3 | 10,255 |
| NA | 104.8 | 0.0 | 5,794 |
| GB | 3.6 | 0.7 | 1,312 |
| PT | 1.7 | 0.0 | 956 |
| FR | 11.7 | 11.2 | 376 |
| ES | 12.5 | 13.0 | 372 |
| NL | 6.9 | 6.3 | 314 |
| US | 1.4 | 0.9 | 86 |

### July 2026

The single largest RTT contributor is **AS36996**, adding a mean of **297.8 ms** per traceroute (134.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 297.8 | 60.6 | 134.2% | 3,139 |
| [AS2018](https://asrank.caida.org/asns/2018) | 42.0 | 17.3 | 20.4% | 2,833 |
| [AS20459](https://asrank.caida.org/asns/20459) | 5.9 | 0.6 | 6.7% | 2,163 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.3 | 2.6 | 5.8% | 516 |
| [AS174](https://asrank.caida.org/asns/174) | 40.9 | 35.1 | 11.9% | 495 |
| [AS33763](https://asrank.caida.org/asns/33763) | 32.0 | 26.6 | 103.1% | 111 |
| [AS37009](https://asrank.caida.org/asns/37009) | 41.2 | 40.5 | 64.4% | 94 |
| [AS36994](https://asrank.caida.org/asns/36994) | 33.4 | 25.4 | 8.0% | 14 |
| [AS37223](https://asrank.caida.org/asns/37223) | 1.9 | 1.6 | 0.5% | 14 |
| [AS3356](https://asrank.caida.org/asns/3356) | 6.9 | 6.9 | 0.5% | 2 |

By country, **ZA** contributes the most to RTT with a mean of 14.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 14.5 | 1.1 | 16,175 |
| NA | 97.7 | 0.0 | 8,530 |
| PT | 4.5 | 0.2 | 1,796 |
| GB | 3.5 | 0.7 | 1,768 |
| ES | 12.4 | 12.9 | 518 |
| FR | 11.4 | 11.2 | 495 |
| NL | 6.8 | 6.2 | 388 |
| MZ | 1.9 | 1.6 | 14 |

### August 2026

The single largest RTT contributor is **AS2018**, adding a mean of **31.8 ms** per traceroute (15.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 31.8 | 16.5 | 15.9% | 1,963 |
| [AS36996](https://asrank.caida.org/asns/36996) | 371.5 | 100.8 | 155.3% | 1,928 |
| [AS20459](https://asrank.caida.org/asns/20459) | 0.7 | 0.6 | 0.6% | 1,471 |
| [AS174](https://asrank.caida.org/asns/174) | 41.2 | 35.8 | 9.7% | 229 |
| [AS33763](https://asrank.caida.org/asns/33763) | 25.2 | 27.5 | 76.5% | 170 |
| [AS37009](https://asrank.caida.org/asns/37009) | 40.0 | 41.0 | 59.1% | 132 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1.4 | 1.4 | 4.1% | 19 |
| [AS2914](https://asrank.caida.org/asns/2914) | 113.7 | 115.9 | 38.4% | 5 |
| [AS20080](https://asrank.caida.org/asns/20080) | 164.2 | 158.6 | 55.9% | 5 |
| [AS36994](https://asrank.caida.org/asns/36994) | 0.7 | 0.7 | 0.5% | 5 |

By country, **ZA** contributes the most to RTT with a mean of 4.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.5 | 0.8 | 8,842 |
| NA | 120.4 | 21.5 | 5,721 |
| PT | 4.6 | 3.6 | 916 |
| GB | 15.4 | 0.7 | 828 |
| ES | 11.6 | 11.2 | 229 |
| FR | 6.8 | 5.8 | 224 |
| NL | 164.7 | 164.5 | 154 |
| US | 45.0 | 10.4 | 35 |

### September 2026

The single largest RTT contributor is **AS2018**, adding a mean of **25.4 ms** per traceroute (14.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 25.4 | 16.6 | 14.1% | 2,660 |
| [AS36996](https://asrank.caida.org/asns/36996) | 380.0 | 100.1 | 148.7% | 2,629 |
| [AS20459](https://asrank.caida.org/asns/20459) | 3.5 | 0.3 | 4.0% | 1,974 |
| [AS174](https://asrank.caida.org/asns/174) | 97.4 | 77.0 | 20.8% | 359 |
| [AS20080](https://asrank.caida.org/asns/20080) | 79.2 | 26.4 | 16.3% | 354 |
| [AS2914](https://asrank.caida.org/asns/2914) | 117.9 | 116.1 | 27.6% | 354 |
| [AS37009](https://asrank.caida.org/asns/37009) | 34.5 | 38.2 | 52.9% | 218 |
| [AS15169](https://asrank.caida.org/asns/15169) | 7.5 | 2.2 | 8.4% | 170 |
| [AS33763](https://asrank.caida.org/asns/33763) | 24.6 | 27.4 | 73.0% | 134 |
| [AS36994](https://asrank.caida.org/asns/36994) | 39.6 | 25.2 | 4.9% | 11 |

By country, **ZA** contributes the most to RTT with a mean of 10.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 10.1 | 1.0 | 13,239 |
| NA | 126.4 | 1.2 | 7,511 |
| US | 30.2 | 10.1 | 2,402 |
| PT | 4.8 | 1.4 | 1,433 |
| ES | 20.0 | 12.9 | 370 |
| us | 58.6 | 97.0 | 357 |
| GB | 1.9 | 0.7 | 8 |
| MZ | 1.2 | 1.2 | 7 |

### October 2026

The single largest RTT contributor is **AS36996**, adding a mean of **329.0 ms** per traceroute (140.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 329.0 | 84.1 | 140.3% | 4,073 |
| [AS2018](https://asrank.caida.org/asns/2018) | 21.3 | 16.8 | 14.8% | 3,869 |
| [AS20459](https://asrank.caida.org/asns/20459) | 6.3 | 0.3 | 6.1% | 3,368 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.0 | 2.0 | 5.4% | 536 |
| [AS37009](https://asrank.caida.org/asns/37009) | 27.8 | 22.4 | 45.0% | 213 |
| [AS174](https://asrank.caida.org/asns/174) | 80.6 | 66.0 | 21.2% | 180 |
| [AS2914](https://asrank.caida.org/asns/2914) | 121.0 | 118.6 | 29.6% | 177 |
| [AS20080](https://asrank.caida.org/asns/20080) | 3.8 | 0.2 | 0.8% | 177 |
| [AS33763](https://asrank.caida.org/asns/33763) | 21.9 | 17.3 | 64.2% | 133 |
| [AS36994](https://asrank.caida.org/asns/36994) | 95.3 | 149.6 | 20.7% | 7 |

By country, **ZA** contributes the most to RTT with a mean of 10.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 10.9 | 1.0 | 22,387 |
| NA | 107.0 | 0.0 | 11,292 |
| US | 11.6 | 2.0 | 1,206 |
| PT | 4.9 | 1.4 | 714 |
| ES | 12.6 | 12.8 | 183 |
| us | 109.2 | 110.6 | 179 |
| MZ | 1.3 | 1.3 | 7 |
| FR | 6.2 | 6.8 | 4 |

### November 2026

The single largest RTT contributor is **AS36996**, adding a mean of **306.1 ms** per traceroute (161.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36996](https://asrank.caida.org/asns/36996) | 306.1 | 78.9 | 161.3% | 4,027 |
| [AS2018](https://asrank.caida.org/asns/2018) | 17.3 | 16.6 | 18.7% | 3,879 |
| [AS20459](https://asrank.caida.org/asns/20459) | 0.5 | 0.2 | 0.5% | 3,532 |
| [AS37009](https://asrank.caida.org/asns/37009) | 31.6 | 26.9 | 50.6% | 283 |
| [AS33763](https://asrank.caida.org/asns/33763) | 25.3 | 17.6 | 70.3% | 136 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.4 | 1.3 | 10.1% | 17 |
| [AS36994](https://asrank.caida.org/asns/36994) | 0.7 | 0.7 | 0.7% | 7 |
| [AS237](https://asrank.caida.org/asns/237) | 197.9 | 197.9 | 382.7% | 1 |
| [AS3356](https://asrank.caida.org/asns/3356) | 1.8 | 1.8 | 3.5% | 1 |
| [AS36914](https://asrank.caida.org/asns/36914) | 137.8 | 137.8 | 38.6% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 4.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.0 | 0.8 | 19,836 |
| NA | 106.1 | 24.1 | 11,633 |
| MG | 3.5 | 0.5 | 3 |
| US | 99.0 | 99.0 | 2 |
| GB | 5.5 | 5.5 | 1 |
| KE | 0.4 | 0.4 | 1 |
| NL | 137.4 | 137.4 | 1 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| ams05 | 0.3% | 0.2% | -0.1pp |
| cpt01 | 29.8% | 25.6% | -4.2pp |
| jnb01 | 69.8% | 74.1% | +4.4pp |
| jnb02 | 0.1% | 0.0% | -0.1pp |
| mpm02 | 0.0% | 0.1% | +0.1pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 10.5 | 10.5 | -0.0 |
| **AS Path Length** (mean) | 3.2 | 3.2 | -0.0 |
| **Geo Distance** (mean) | 6956.9 km | 6746.7 km | -210.2 km |
| **Countries Traversed** (mean) | 2.5 | 2.4 | -0.1 |

### IXP Crossing

- **January 2025:** 82.7% (1,518 / 1,836)
- **February 2025:** 83.7% (5,636 / 6,734)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| NAPAfrica_IX_Cape_Town | 818 | 3,206 | ZA |
| NAPAfrica_IX_Johannesburg:_Peering | 700 | 2,430 | ZA |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 1,836 | 6,734 |
| Unique transit ASNs | 6 | 5 |
| HHI | 0.420 | 0.431 |
| Top-1 share | 78.7% | 78.1% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| 50–200 km | 0.0729 | 0.0000 | 6 | 13 |
| 1,000–5,000 km | 0.0542 | 0.0670 | 1,518 | 5,630 |
| $>5{,}000$ km | 0.1783 | 0.1402 | 128 | 520 |
