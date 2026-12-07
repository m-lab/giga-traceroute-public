# Moldova School Traceroute Analysis Results

**Country:** Moldova (MD)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,171 | 3,706 | 3,286 | 6,502 | 5,407 | 4,253 | 5,729 | 3,150 | 3,139 | 3,274 | 5,481 | 4,592 | 4,683 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,171 (100.0%) | 3,706 (100.0%) | 3,286 (100.0%) | 6,502 (100.0%) | 5,407 (100.0%) | 4,253 (100.0%) | 5,729 (100.0%) | 3,150 (100.0%) | 3,139 (100.0%) | 3,274 (100.0%) | 5,481 (100.0%) | 4,592 (100.0%) | 4,683 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,171 | 3,706 | 3,286 | 6,502 | 5,407 | 4,253 | 5,729 | 3,150 | 3,139 | 3,274 | 5,481 | 4,592 | 4,683 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 | 126 | 156 | 190 | 167 | 146 | 199 | 102 | 77 | 111 | 176 | 174 | 163 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 37 | 92 | 110 | 79 | 75 | 115 | 30 | 6 | 21 | 51 | 72 | 58 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 23 | 49 | 45 | 44 | 0 | 0 | 0 | 0 | 0 | 0 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 81 | 100 | 77 | 144 | 123 | 73 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57 | 4 | 7 | 13 | 0 | 1 | 1 | 1 | 0 | 1 | 8 | 2 | 5 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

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
| beg01 (Belgrade) | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 75 | 163 | 202 | 170 | 87 | 197 | 88 | 100 | 78 | 184 | 167 | 168 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.7% | 2.0% | 5.0% | 3.1% | 3.1% | 2.0% | 3.4% | 2.8% | 3.2% | 2.4% | 3.4% | 3.6% | 3.6% |
| sof01 (Sofia) | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 908 | 1,564 | 1,398 | 2,798 | 2,356 | 1,894 | 2,407 | 1,357 | 1,324 | 1,465 | 2,344 | 1,926 | 1,973 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 41.8% | 42.2% | 42.5% | 43.0% | 43.6% | 44.5% | 42.0% | 43.1% | 42.2% | 44.7% | 42.8% | 41.9% | 42.1% |
| sof02 (Sofia) | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 985 | 1,640 | 1,373 | 2,785 | 2,295 | 1,941 | 2,523 | 1,434 | 1,364 | 1,363 | 2,332 | 1,939 | 2,061 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 45.4% | 44.3% | 41.8% | 42.8% | 42.4% | 45.6% | 44.0% | 45.5% | 43.5% | 41.6% | 42.5% | 42.2% | 44.0% |
| waw02 (Warsaw) | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 263 | 427 | 352 | 717 | 586 | 331 | 602 | 271 | 16 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12.1% | 11.5% | 10.7% | 11.0% | 10.8% | 7.8% | 10.5% | 8.6% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| waw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 335 | 368 | 621 | 560 | 481 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.7% | 11.2% | 11.3% | 12.2% | 10.3% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1,023 | 20 | 1,304 | 43 | 1,201 | 61 | 2,961 | 78 | 2,728 | 58 | 2,217 | 52 | 2,811 | 70 | 1,524 | 37 | 1,449 | 35 | 1,528 | 45 | 2,925 | 79 | 2,356 | 63 | 2,394 | 61 |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 883 | 27 | 1,802 | 37 | 1,589 | 38 | 2,471 | 43 | 2,295 | 43 | 1,671 | 41 | 2,060 | 57 | 1,222 | 39 | 1,211 | 29 | 1,225 | 35 | 1,902 | 48 | 1,606 | 64 | 1,641 | 44 |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 23 | 13 | 80 | 33 | 88 | 25 | 250 | 44 | 166 | 35 | 95 | 25 | 129 | 39 | 23 | 13 | 2 | 1 | 25 | 13 | 87 | 30 | 84 | 30 | 104 | 41 |
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 55 | 2 | 146 | 2 | 138 | 3 | 204 | 3 | 35 | 3 | 67 | 3 | 190 | 3 | 105 | 3 | 130 | 3 | 145 | 3 | 187 | 3 | 161 | 3 | 160 | 3 |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 73 | 1 | 86 | 1 | 55 | 1 | 145 | 3 | 16 | 2 | 42 | 2 | 97 | 2 | 85 | 2 | 183 | 2 | 173 | 3 | 150 | 2 | 153 | 3 | 131 | 3 |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 86 | 2 | 54 | 4 | 99 | 3 | 12 | 3 | 38 | 3 | 107 | 3 | 43 | 3 | 30 | 2 | 48 | 2 | 66 | 3 | 62 | 4 | 73 | 6 |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 92 | 1 | 11 | 1 | 31 | 1 | 76 | 1 | 76 | 1 | 99 | 1 | 74 | 1 | 95 | 1 | 101 | 1 | 86 | 1 |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 92 | 2 | 97 | 2 | 36 | 2 | 98 | 2 | 4 | 1 | 13 | 1 | 76 | 1 | 35 | 1 | 8 | 1 | -- | -- | 4 | 2 | 16 | 2 | 35 | 1 |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11 | 1 | 38 | 1 | 29 | 1 | 75 | 1 | 68 | 1 | 15 | 1 | 40 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | 63 | 2 | 37 | 2 | 49 | 2 | 7 | 1 | 19 | 1 | 42 | 1 | 23 | 1 | 16 | 2 | 21 | 2 | 38 | 1 | 33 | 2 | 30 | 1 |
| [AS8708](https://asrank.caida.org/asns/8708) | RCS & RDS SA | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 43 | 13 | 23 | 7 | 49 | 16 | 45 | 16 | 44 | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 33 | 1 | 6 | 1 | -- | -- | 23 | 1 | 12 | 1 | 11 | 1 | 22 | 1 | 9 | 1 | 18 | 1 | 28 | 1 |
| [AS64453](https://asrank.caida.org/asns/64453) | SC LARITEX-TV SRL | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9 | 1 | -- | -- | 23 | 1 | -- | -- | -- | -- | 6 | 1 | 10 | 1 | -- | -- | -- | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 2 | 4 | 3 | 8 | 4 | 2 | 2 | 1 | 1 | -- | -- | 11 | 7 | 2 | 1 | -- | -- | 7 | 5 | 8 | 5 | 2 | 1 | 1 | 1 |
| [AS21228](https://asrank.caida.org/asns/21228) | PP Vinasterisk | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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

The AS-level graph for this period contains 22 autonomous systems connected by 36 observed edges, built from 2,034 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 144 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 36 | 2,034 |
| AS-city | 144 | 204 | 2,171 |
- IXP nodes in AS-city graph: **4**

### December 2025

The AS-level graph for this period contains 24 autonomous systems connected by 41 observed edges, built from 3,434 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 96 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 41 | 3,434 |
| AS-city | 96 | 160 | 3,706 |
- IXP nodes in AS-city graph: **5**

### January 2026

The AS-level graph for this period contains 31 autonomous systems connected by 53 observed edges, built from 3,085 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 179 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 53 | 3,085 |
| AS-city | 179 | 261 | 3,282 |
- IXP nodes in AS-city graph: **5**

### February 2026

The AS-level graph for this period contains 33 autonomous systems connected by 63 observed edges, built from 5,863 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 245 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 63 | 5,863 |
| AS-city | 245 | 431 | 6,502 |
- IXP nodes in AS-city graph: **5**

### March 2026

The AS-level graph for this period contains 30 autonomous systems connected by 49 observed edges, built from 4,982 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 250 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 49 | 4,982 |
| AS-city | 250 | 375 | 5,407 |
- IXP nodes in AS-city graph: **4**

### April 2026

The AS-level graph for this period contains 27 autonomous systems connected by 50 observed edges, built from 3,993 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 98 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 50 | 3,993 |
| AS-city | 98 | 169 | 4,253 |
- IXP nodes in AS-city graph: **5**

### May 2026

The AS-level graph for this period contains 35 autonomous systems connected by 70 observed edges, built from 5,358 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 134 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 35 | 70 | 5,358 |
| AS-city | 134 | 255 | 5,729 |
- IXP nodes in AS-city graph: **7**

### June 2026

The AS-level graph for this period contains 26 autonomous systems connected by 47 observed edges, built from 3,009 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 102 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 47 | 3,009 |
| AS-city | 102 | 183 | 3,150 |
- IXP nodes in AS-city graph: **4**

### July 2026

The AS-level graph for this period contains 22 autonomous systems connected by 38 observed edges, built from 2,983 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 180 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 38 | 2,983 |
| AS-city | 180 | 294 | 3,139 |
- IXP nodes in AS-city graph: **5**

### August 2026

The AS-level graph for this period contains 31 autonomous systems connected by 53 observed edges, built from 3,253 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 109 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 53 | 3,253 |
| AS-city | 109 | 177 | 3,274 |
- IXP nodes in AS-city graph: **5**

### September 2026

The AS-level graph for this period contains 34 autonomous systems connected by 60 observed edges, built from 5,397 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 130 location-specific nodes, of which **10** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 34 | 60 | 5,397 |
| AS-city | 130 | 220 | 5,481 |
- IXP nodes in AS-city graph: **10**

### October 2026

The AS-level graph for this period contains 30 autonomous systems connected by 53 observed edges, built from 4,485 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 113 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 53 | 4,485 |
| AS-city | 113 | 192 | 4,591 |
- IXP nodes in AS-city graph: **7**

### November 2026

The AS-level graph for this period contains 27 autonomous systems connected by 40 observed edges, built from 4,576 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 99 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 40 | 4,576 |
| AS-city | 99 | 149 | 4,683 |
- IXP nodes in AS-city graph: **4**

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

Across all destinations this period, traceroutes traverse a mean of **9.9 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 1,639 km (median 1,615 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.9 / 10.0 | 9.9 / 10.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 1638.9 / 1615.4 | 1638.9 / 1615.4 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **9.3 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 1,532 km (median 1,403 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.3 / 10.0 | 9.3 / 10.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 1531.5 / 1403.1 | 1531.5 / 1403.1 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 1,488 km (median 924 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 10.0 | 9.4 / 10.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 1487.9 / 923.6 | 1487.9 / 923.6 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 1,661 km (median 1,684 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 10.0 | 9.4 / 10.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 1661.4 / 1684.3 | 1661.4 / 1684.3 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 1,653 km (median 1,922 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 10.0 | 9.5 / 10.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.5 / 3.0 |
| **Geographic Distance (km)** | 1652.8 / 1921.7 | 1652.8 / 1921.7 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **9.8 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 1,608 km (median 1,615 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.8 / 10.0 | 9.8 / 10.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 1608.2 / 1615.4 | 1608.2 / 1615.4 |
| **Countries Traversed** | 3.5 / 3.0 | 3.5 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 3,397 km (median 820 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 10.0 | 9.7 / 10.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 3396.9 / 820.0 | 3396.9 / 820.0 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **11.2 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 3,569 km (median 2,039 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.2 / 11.0 | 11.2 / 11.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 3569.4 / 2038.6 | 3569.4 / 2038.6 |
| **Countries Traversed** | 4.0 / 3.0 | 4.0 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **11.3 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 3,915 km (median 2,902 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.3 / 11.0 | 11.3 / 11.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 3914.8 / 2902.3 | 3914.8 / 2902.3 |
| **Countries Traversed** | 4.2 / 5.0 | 4.2 / 5.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **11.5 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 2,620 km (median 2,874 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.5 / 11.0 | 11.5 / 11.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 2620.3 / 2873.7 | 2620.3 / 2873.7 |
| **Countries Traversed** | 4.3 / 5.0 | 4.3 / 5.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 3,000 km (median 3,266 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 11.0 | 11.1 / 11.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 2999.7 / 3266.1 | 2999.7 / 3266.1 |
| **Countries Traversed** | 4.2 / 4.0 | 4.2 / 4.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **10.8 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 3,941 km (median 3,222 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.8 / 11.0 | 10.8 / 11.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 3940.8 / 3222.3 | 3940.8 / 3222.3 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 2,695 km (median 2,922 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 11.0 | 10.9 / 11.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 2695.2 / 2922.2 | 2695.2 / 2922.2 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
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

The low crossing rate ($f_{\text{IXP}} = 233 / 2,171 = 10.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 10.7% of tests cross at least one IXP (233 / 2,171)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 100.0% | 1.00 | 15 |
| sof01 (Sofia) | 0.0% | 0.00 | 908 |
| sof02 (Sofia) | 0.0% | 0.00 | 985 |
| waw02 (Warsaw) | 82.9% | 0.83 | 263 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | **76.4%** | 55 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (76.4%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 20.8% | 883 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (19.1%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.7%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 0.7% | 1,023 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%) |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 11 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 23 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 92 | -- |
| [AS39279](https://asrank.caida.org/asns/39279) | State Enterprise Special Telecommu. | 0.0% | 2 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 4 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 5 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 73 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 169 | RO | waw02 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 42 | BG | waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 15 | RS | beg01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 7 | DE | waw02 |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 368 / 3,706 = 9.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 9.9% of tests cross at least one IXP (368 / 3,706)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 100.0% | 1.27 | 75 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,564 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,640 |
| waw02 (Warsaw) | 68.6% | 0.69 | 427 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 40.4% | 146 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (32.9%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (7.5%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.7%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 16.1% | 1,802 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (14.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.2%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 1.5% | 1,304 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (1.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.2%) |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 38 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 80 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 97 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 4 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 86 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 63 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 86 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 300 | RO | beg01, waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 58 | RS | beg01 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 17 | NL | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 11 | BG | beg01, waw02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | waw02 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 365 / 3,286 = 11.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 11.1% of tests cross at least one IXP (365 / 3,286)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 83.4% | 1.29 | 163 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,398 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,373 |
| waw02 (Warsaw) | 65.1% | 0.65 | 352 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 44.9% | 138 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (41.3%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (3.6%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.9%) |
| [AS8708](https://asrank.caida.org/asns/8708) | RCS & RDS SA | 34.9% | 43 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (34.9%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 15.2% | 1,589 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (15.2%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.4%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 3.9% | 1,201 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (3.9%) |
| [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A. | 0.0% | 3 | -- |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 29 | -- |
| [AS21228](https://asrank.caida.org/asns/21228) | PP Vinasterisk | 0.0% | 5 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 88 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 36 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 8 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 54 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 37 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 55 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 298 | RO | beg01, waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 74 | RS | beg01 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 47 | NL | beg01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 15 | DE | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 5 | BG | beg01, waw02 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 634 / 6,502 = 9.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 9.8% of tests cross at least one IXP (634 / 6,502)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 91.1% | 1.49 | 202 |
| sof01 (Sofia) | 0.0% | 0.00 | 2,798 |
| sof02 (Sofia) | 0.0% | 0.00 | 2,785 |
| waw02 (Warsaw) | 62.8% | 0.63 | 717 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | **76.5%** | 204 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (44.6%), [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (31.9%) |
| [AS8708](https://asrank.caida.org/asns/8708) | RCS & RDS SA | 26.1% | 23 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (26.1%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 16.6% | 2,471 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (16.6%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.7%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 2.1% | 2,961 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (2.1%) |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 75 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 250 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 98 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 33 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 2 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 99 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 49 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 145 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 92 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 475 | RO | beg01, waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 116 | RS | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 91 | BG | waw02 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 62 | NL | beg01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 6 | DE | beg01 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 472 / 5,407 = 8.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.7% of tests cross at least one IXP (472 / 5,407)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 71.2% | 1.06 | 170 |
| sof01 (Sofia) | 0.0% | 0.00 | 2,356 |
| sof02 (Sofia) | 0.0% | 0.00 | 2,295 |
| waw02 (Warsaw) | 59.9% | 0.60 | 586 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | **100.0%** | 35 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (100.0%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 18.8% | 2,295 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (16.4%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.1%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 0.2% | 2,728 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (0.2%) |
| [AS8708](https://asrank.caida.org/asns/8708) | RCS & RDS SA | 0.0% | 49 | -- |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 68 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 166 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 4 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 6 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 1 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 12 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 7 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 16 | -- |
| [AS64453](https://asrank.caida.org/asns/64453) | SC LARITEX-TV SRL | 0.0% | 9 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 11 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 376 | RO | beg01, waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 116 | RS | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 35 | BG | waw02 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 5 | NL | beg01 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 222 / 4,253 = 5.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 5.2% of tests cross at least one IXP (222 / 4,253)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 48.3% | 0.60 | 87 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,894 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,941 |
| waw02 (Warsaw) | 54.4% | 0.54 | 331 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 12.6% | 1,671 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (11.4%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.7%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (0.2%) |
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 3.0% | 67 | [B-IX](https://www.peeringdb.com/search?q=B-IX) (3.0%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 0.4% | 2,217 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (0.4%) |
| [AS8708](https://asrank.caida.org/asns/8708) | RCS & RDS SA | 0.0% | 45 | -- |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 15 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 95 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 13 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 38 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 19 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 42 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 31 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 190 | RO | beg01, waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 28 | RS | beg01 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 9 | NL | beg01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 3 | BG | beg01 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 2 | BG | beg01 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 440 / 5,729 = 7.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 7.7% of tests cross at least one IXP (440 / 5,729)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 94.4% | 1.14 | 197 |
| sof01 (Sofia) | 0.0% | 0.00 | 2,407 |
| sof02 (Sofia) | 0.0% | 0.00 | 2,523 |
| waw02 (Warsaw) | 42.0% | 0.42 | 602 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8708](https://asrank.caida.org/asns/8708) | RCS & RDS SA | **72.7%** | 44 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (72.7%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 16.4% | 2,060 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (13.2%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (3.2%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.0%) |
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 2.6% | 190 | [B-IX](https://www.peeringdb.com/search?q=B-IX) (2.6%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 2.3% | 2,811 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (1.6%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.7%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.6%), [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (0.0%) |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.8% | 129 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%) |
| [AS15836](https://asrank.caida.org/asns/15836) | Arax-Impex s.r.l. | 0.0% | 40 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 76 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 23 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 11 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 107 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 42 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 97 | -- |
| [AS64453](https://asrank.caida.org/asns/64453) | SC LARITEX-TV SRL | 0.0% | 23 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 76 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 273 | RO | beg01, waw02 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 65 | BG | beg01 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 45 | NL | beg01 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 39 | RS | beg01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 33 | DE, RU | beg01, sof01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 18 | BG | beg01 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 5 | BG | beg01 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 197 / 3,150 = 6.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 6.3% of tests cross at least one IXP (197 / 3,150)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 100.0% | 1.64 | 88 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,357 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,434 |
| waw02 (Warsaw) | 40.2% | 0.40 | 271 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 11.6% | 1,222 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (11.6%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.7%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 3.6% | 1,524 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (2.1%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (1.5%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.5%) |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 23 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 35 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 12 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 2 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 43 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 23 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 85 | -- |
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 0.0% | 105 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 76 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 142 | RO | beg01, waw02 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 56 | RS | beg01 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 32 | UA | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 23 | BG | beg01 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 295 / 3,139 = 9.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 9.4% of tests cross at least one IXP (295 / 3,139)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 99.0% | 1.40 | 100 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,324 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,364 |
| waw02 (Warsaw) | 37.5% | 0.38 | 16 |
| waw03 | 56.7% | 0.57 | 335 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | **52.3%** | 130 | [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) (46.9%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (5.4%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 14.0% | 1,211 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (14.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.4%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 4.0% | 1,449 | [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (4.0%) |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 2 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 8 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 11 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 30 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 16 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 183 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 99 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 169 | RO | beg01, waw02, waw03 |
| [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) | 61 | PL | waw03 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 58 | UA | beg01 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 41 | RS | beg01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 7 | BG | waw03 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 292 / 3,274 = 8.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.9% of tests cross at least one IXP (292 / 3,274)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 55.1% | 1.06 | 78 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,465 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,363 |
| waw03 | 67.7% | 0.68 | 368 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | **100.0%** | 145 | [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) (93.1%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (4.8%), [B-IX](https://www.peeringdb.com/search?q=B-IX) (2.1%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 12.0% | 1,225 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (12.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.3%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 0.0% | 1,528 | -- |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 25 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 22 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 7 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 48 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 21 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 173 | -- |
| [AS64453](https://asrank.caida.org/asns/64453) | SC LARITEX-TV SRL | 0.0% | 6 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 74 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 147 | RO | beg01, waw03 |
| [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) | 135 | PL | waw03 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 40 | RS | beg01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 7 | BG | waw03 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 3 | BG | beg01 |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 560 / 5,481 = 10.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 10.2% of tests cross at least one IXP (560 / 5,481)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 79.3% | 1.28 | 184 |
| sof01 (Sofia) | 0.0% | 0.00 | 2,344 |
| sof02 (Sofia) | 0.0% | 0.00 | 2,332 |
| waw03 | 66.7% | 0.67 | 621 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | **100.0%** | 187 | [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) (52.9%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (27.8%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (17.1%), [B-IX](https://www.peeringdb.com/search?q=B-IX) (2.1%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (1.1%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 16.8% | 1,902 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (16.8%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.7%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 1.8% | 2,925 | [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (1.7%), [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) (0.1%) |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 1.5% | 66 | [Balcan-IX](https://www.peeringdb.com/search?q=Balcan-IX) (1.5%) |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 87 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 4 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 9 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 8 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 38 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 150 | -- |
| [AS64453](https://asrank.caida.org/asns/64453) | SC LARITEX-TV SRL | 0.0% | 10 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 95 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 320 | RO | beg01, waw03 |
| [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) | 99 | PL | waw03 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 89 | RS | beg01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 52 | BG | waw03 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 49 | DE, NL, UA | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 32 | RO | waw03 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 4 | BG | beg01 |
| [GNM-IX UA](https://www.peeringdb.com/search?q=GNM-IX%20UA) | 3 | UA | beg01 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 2 | NL | waw03 |
| [Balcan-IX](https://www.peeringdb.com/search?q=Balcan-IX) | 1 | RO | beg01 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 378 / 4,592 = 8.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.2% of tests cross at least one IXP (378 / 4,592)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 100.0% | 1.59 | 167 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,926 |
| sof02 (Sofia) | 0.0% | 0.00 | 1,939 |
| waw03 | 37.7% | 0.38 | 560 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 30.4% | 161 | [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) (14.9%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (9.3%), [B-IX](https://www.peeringdb.com/search?q=B-IX) (5.6%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.6%) |
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 16.7% | 1,606 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (16.7%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (6.1%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 2.5% | 2,356 | [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (2.5%) |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 84 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 16 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 18 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 2 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 62 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 33 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 153 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 101 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 269 | RO | beg01, waw03 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 98 | RS | beg01 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 60 | DE, NL, UA | beg01 |
| [Equinix Warsaw](https://www.peeringdb.com/search?q=Equinix%20Warsaw) | 24 | PL | waw03 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 15 | BG | waw03 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 9 | BG | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 1 | RO | waw03 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 353 / 4,683 = 7.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 7.5% of tests cross at least one IXP (353 / 4,683)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 (Belgrade) | 99.4% | 1.57 | 168 |
| sof01 (Sofia) | 0.0% | 0.00 | 1,973 |
| sof02 (Sofia) | 0.0% | 0.00 | 2,061 |
| waw03 | 38.7% | 0.39 | 481 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | StarNet Solutii SRL | 17.2% | 1,641 | [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) (17.2%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.9%) |
| [AS62013](https://asrank.caida.org/asns/62013) | Societatea Comerciala Click-COM SRL | 5.0% | 160 | [B-IX](https://www.peeringdb.com/search?q=B-IX) (5.0%) |
| [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | 2.6% | 2,394 | [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (2.6%) |
| [AS25454](https://asrank.caida.org/asns/25454) | ORANGE MOLDOVA S.A. | 0.0% | 104 | -- |
| [AS31204](https://asrank.caida.org/asns/31204) | Sun Communications S.R.L. | 0.0% | 35 | -- |
| [AS35346](https://asrank.caida.org/asns/35346) | SC ITNS.NET SRL | 0.0% | 28 | -- |
| [AS43925](https://asrank.caida.org/asns/43925) | MOLDCELL S.A. | 0.0% | 1 | -- |
| [AS48480](https://asrank.caida.org/asns/48480) | S.C. AltNet C.C. S.R.L. | 0.0% | 73 | -- |
| [AS48506](https://asrank.caida.org/asns/48506) | Metical SRL | 0.0% | 30 | -- |
| [AS51056](https://asrank.caida.org/asns/51056) | Inet Tehno SRL | 0.0% | 131 | -- |
| [AS200640](https://asrank.caida.org/asns/200640) | SC Raznet SRL | 0.0% | 86 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 282 | RO | beg01, waw03 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 96 | RS | beg01 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 63 | DE, UA | beg01 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 8 | BG | beg01 |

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

By IP geolocation, **RO** is the dominant transit country, appearing in 80.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 80.9% **DOMINANT** | 1,756 |
| AT | 28.6% | 621 |
| DE | 23.7% | 514 |
| TR | 7.4% | 161 |
| SE | 4.7% | 103 |
| UA | 4.0% | 87 |
| PL | 3.7% | 81 |
| BG | 1.9% | 42 |
| RS | 1.5% | 33 |
| HU | 1.5% | 33 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 70.7% **DOMINANT** | 1,535 |
| SE | 45.5% | 987 |
| LT | 4.0% | 87 |
| DE | 3.5% | 77 |
| GB | 0.9% | 20 |
| UA | 0.7% | 15 |
| RO | 0.5% | 11 |

### December 2025

By IP geolocation, **RO** is the dominant transit country, appearing in 85.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 85.3% **DOMINANT** | 3,160 |
| AT | 29.9% | 1,107 |
| DE | 16.5% | 610 |
| TR | 3.1% | 115 |
| SE | 2.8% | 103 |
| UA | 1.6% | 60 |
| LT | 1.2% | 43 |
| LV | 1.0% | 37 |
| NL | 0.5% | 17 |
| RS | 0.4% | 15 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 68.6% **DOMINANT** | 2,541 |
| SE | 44.6% | 1,654 |
| GB | 2.8% | 104 |
| RO | 1.6% | 59 |
| LT | 1.4% | 52 |
| UA | 1.2% | 46 |
| IT | 0.5% | 18 |
| TR | 0.5% | 17 |
| BG | 0.3% | 11 |
| GR | 0.0% | 1 |

### January 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 82.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 82.7% **DOMINANT** | 2,719 |
| AT | 23.7% | 779 |
| DE | 12.8% | 422 |
| UA | 6.6% | 217 |
| SE | 5.5% | 180 |
| LT | 5.4% | 179 |
| NL | 1.4% | 47 |
| SK | 1.4% | 46 |
| RS | 1.0% | 32 |
| HU | 1.0% | 32 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 73.4% **DOMINANT** | 2,411 |
| SE | 42.1% | 1,385 |
| LT | 5.5% | 180 |
| GB | 3.0% | 98 |
| RO | 2.5% | 82 |
| TR | 1.4% | 47 |
| BG | 1.3% | 44 |
| IT | 0.8% | 27 |
| CY | 0.8% | 26 |
| UA | 0.2% | 5 |

### February 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 74.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 74.7% **DOMINANT** | 4,855 |
| AT | 28.0% | 1,820 |
| DE | 18.1% | 1,177 |
| UA | 8.1% | 525 |
| SE | 7.5% | 487 |
| LT | 7.5% | 487 |
| HU | 2.9% | 188 |
| RS | 2.9% | 186 |
| IT | 2.3% | 152 |
| NL | 1.0% | 62 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.0% **DOMINANT** | 4,683 |
| SE | 43.1% | 2,800 |
| LT | 7.5% | 487 |
| GB | 4.4% | 287 |
| RO | 1.9% | 122 |
| TR | 1.0% | 62 |
| IT | 0.8% | 51 |
| BG | 0.6% | 38 |
| NL | 0.3% | 19 |
| LU | 0.2% | 10 |

### March 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 74.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 74.0% **DOMINANT** | 4,003 |
| AT | 30.2% | 1,632 |
| DE | 16.6% | 899 |
| UA | 11.1% | 599 |
| SE | 9.4% | 509 |
| LT | 8.6% | 465 |
| HU | 2.1% | 112 |
| RS | 2.0% | 109 |
| SK | 1.7% | 91 |
| LV | 1.2% | 67 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 69.9% **DOMINANT** | 3,780 |
| SE | 42.6% | 2,303 |
| LT | 9.4% | 509 |
| GB | 4.0% | 218 |
| LU | 1.7% | 93 |
| RO | 1.0% | 56 |
| CA | 0.4% | 23 |
| TR | 0.1% | 5 |
| DE | 0.0% | 1 |

### April 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 76.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 76.7% **DOMINANT** | 3,261 |
| AT | 29.6% | 1,259 |
| DE | 13.1% | 556 |
| UA | 12.8% | 545 |
| SE | 10.5% | 448 |
| PL | 10.5% | 448 |
| LV | 6.3% | 267 |
| HU | 2.3% | 97 |
| LT | 2.3% | 96 |
| RS | 2.2% | 95 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.0% **DOMINANT** | 3,064 |
| SE | 46.0% | 1,955 |
| LT | 10.5% | 448 |
| GB | 4.5% | 190 |
| DE | 4.4% | 189 |
| BG | 1.6% | 67 |
| RO | 1.1% | 45 |
| CA | 0.7% | 28 |
| TR | 0.2% | 9 |

### May 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 75.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 75.5% **DOMINANT** | 4,325 |
| DE | 28.4% | 1,625 |
| AT | 21.5% | 1,231 |
| US | 13.3% | 763 |
| UA | 12.1% | 694 |
| GB | 4.6% | 265 |
| BG | 1.6% | 91 |
| SK | 0.8% | 46 |
| NL | 0.8% | 45 |
| SE | 0.5% | 28 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 82.6% **DOMINANT** | 4,735 |
| SE | 44.5% | 2,547 |
| LT | 8.5% | 489 |
| DE | 6.2% | 356 |
| BG | 3.7% | 210 |
| GB | 3.1% | 178 |
| RO | 2.3% | 134 |
| TR | 0.8% | 45 |
| SG | 0.3% | 19 |
| IT | 0.0% | 2 |

### June 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 66.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 66.4% **DOMINANT** | 2,092 |
| DE | 46.7% | 1,470 |
| AT | 32.9% | 1,036 |
| UA | 17.4% | 549 |
| US | 11.6% | 365 |
| HU | 8.6% | 270 |
| PL | 4.3% | 134 |
| SE | 3.8% | 121 |
| RS | 2.1% | 65 |
| GB | 1.6% | 49 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 71.4% **DOMINANT** | 2,248 |
| SE | 46.0% | 1,448 |
| DE | 32.8% | 1,032 |
| LT | 11.8% | 373 |
| GB | 5.1% | 161 |
| BG | 4.4% | 138 |
| TR | 1.0% | 32 |
| RO | 0.8% | 24 |
| SG | 0.7% | 23 |
| IT | 0.1% | 3 |

### July 2026

By IP geolocation, **DE** is the dominant transit country, appearing in 71.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DE | 71.6% **DOMINANT** | 2,248 |
| RO | 57.9% **DOMINANT** | 1,819 |
| AT | 52.3% **DOMINANT** | 1,643 |
| UA | 21.3% | 668 |
| US | 10.2% | 319 |
| SE | 7.0% | 219 |
| PL | 1.6% | 49 |
| HU | 0.8% | 25 |
| BG | 0.6% | 18 |
| CZ | 0.4% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 68.9% **DOMINANT** | 2,164 |
| SE | 43.5% | 1,364 |
| DE | 33.2% | 1,041 |
| LT | 15.1% | 473 |
| GB | 5.7% | 178 |
| BG | 5.4% | 171 |
| TR | 1.9% | 59 |

### August 2026

By IP geolocation, **DE** is the dominant transit country, appearing in 66.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DE | 66.2% **DOMINANT** | 2,166 |
| RO | 61.1% **DOMINANT** | 2,001 |
| AT | 47.1% | 1,542 |
| UA | 23.4% | 767 |
| SE | 11.9% | 391 |
| PL | 7.7% | 252 |
| HU | 2.3% | 75 |
| RS | 1.8% | 59 |
| SK | 1.8% | 58 |
| US | 1.5% | 50 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.0% **DOMINANT** | 2,358 |
| SE | 41.9% | 1,372 |
| DE | 32.6% | 1,068 |
| LT | 17.2% | 564 |
| BG | 5.7% | 185 |
| GB | 4.6% | 149 |
| RO | 0.5% | 18 |
| FR | 0.1% | 2 |

### September 2026

By IP geolocation, **RO** is the dominant transit country, appearing in 64.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 64.9% **DOMINANT** | 3,559 |
| DE | 62.7% **DOMINANT** | 3,435 |
| AT | 37.3% | 2,043 |
| UA | 21.0% | 1,153 |
| SE | 18.0% | 989 |
| PL | 10.7% | 588 |
| RU | 7.0% | 383 |
| TR | 5.1% | 277 |
| HU | 1.4% | 76 |
| BG | 1.0% | 56 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 73.7% **DOMINANT** | 4,042 |
| SE | 42.7% | 2,341 |
| DE | 28.7% | 1,574 |
| LT | 17.6% | 964 |
| GB | 5.4% | 296 |
| BG | 4.4% | 239 |
| RO | 0.9% | 51 |
| UA | 0.1% | 5 |
| TR | 0.1% | 4 |
| IT | 0.0% | 1 |

### October 2026

By IP geolocation, **DE** is the dominant transit country, appearing in 63.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DE | 63.3% **DOMINANT** | 2,907 |
| RO | 60.2% **DOMINANT** | 2,765 |
| AT | 37.3% | 1,715 |
| UA | 20.0% | 919 |
| TR | 17.9% | 824 |
| RU | 11.7% | 539 |
| US | 8.1% | 370 |
| SE | 7.7% | 354 |
| HU | 0.9% | 42 |
| NL | 0.8% | 39 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 73.0% **DOMINANT** | 3,350 |
| SE | 42.4% | 1,946 |
| DE | 28.9% | 1,325 |
| LT | 16.2% | 745 |
| GB | 5.7% | 261 |
| BG | 3.5% | 160 |
| BR | 1.2% | 53 |
| UA | 1.0% | 45 |
| RO | 0.5% | 22 |
| TR | 0.4% | 19 |

### November 2026

By IP geolocation, **DE** is the dominant transit country, appearing in 62.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DE | 62.9% **DOMINANT** | 2,944 |
| RO | 62.3% **DOMINANT** | 2,918 |
| AT | 35.8% | 1,677 |
| SE | 21.6% | 1,012 |
| UA | 21.3% | 998 |
| HU | 6.9% | 322 |
| LT | 4.0% | 188 |
| RS | 2.2% | 105 |
| SK | 2.2% | 105 |
| BG | 0.2% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 71.3% **DOMINANT** | 3,337 |
| SE | 44.5% | 2,085 |
| DE | 29.0% | 1,359 |
| LT | 14.7% | 687 |
| GB | 4.5% | 212 |
| BG | 3.4% | 160 |
| BR | 2.0% | 96 |
| IL | 1.4% | 64 |
| RO | 1.0% | 49 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from MD is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### November 2025

2,171 of 2,171 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 42.8% | 929 |
| `MD -> RO -> AT -> BG` | 19.2% | 417 |
| `MD -> RO -> DE -> PL` | 7.8% | 169 |
| `MD -> TR -> RO -> BG` | 7.3% | 159 |
| `MD -> SE -> DE -> AT -> BG` | 4.4% | 96 |
| `MD -> UA -> PL -> BG` | 3.7% | 81 |
| `MD -> DE -> BG` | 2.9% | 62 |
| `MD -> DE -> AT -> BG` | 2.8% | 61 |
| `MD -> RO -> AT -> DE -> BG` | 2.1% | 45 |
| `MD -> BG -> DE -> PL` | 1.9% | 42 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 73.5% | 1,595 |
| RO → BG | 50.1% | 1,088 |
| AT → BG | 26.5% | 575 |
| RO → AT | 21.3% | 463 |
| DE → PL | 11.4% | 248 |
| RO → DE | 7.8% | 170 |
| MD → TR | 7.4% | 161 |
| TR → RO | 7.4% | 161 |
| MD → DE | 7.4% | 160 |
| DE → AT | 7.3% | 158 |
| DE → BG | 5.0% | 108 |
| MD → SE | 4.5% | 97 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 1,935 | 9 | RO (56%) | -- |
| RO | 1,756 | 2 | MD (91%) *(first hop)* | -- |
| AT | 621 | 2 | RO (75%) | -- |
| DE | 514 | 5 | RO (33%) | -- |
| PL | 344 | 4 | DE (72%) | -- |
| TR | 161 | 1 | MD (100%) *(first hop)* | -- |
| SE | 103 | 2 | MD (94%) *(first hop)* | -- |
| UA | 87 | 1 | MD (100%) *(first hop)* | -- |
| RS | 48 | 2 | HU (69%) | -- |
| HU | 33 | 1 | RO (100%) **gated** | RO |
| LT | 6 | 1 | UA (100%) **gated** | UA |
| CZ | 1 | 1 | AT (100%) **gated** | AT, RO |

Gated relationships found: **HU** behind **RO** (100%), **LT** behind **UA** (100%), **CZ** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

3,706 of 3,706 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 48.3% | 1,791 |
| `MD -> RO -> AT -> BG` | 25.4% | 942 |
| `MD -> RO -> DE -> PL` | 7.6% | 281 |
| `MD -> TR -> RO -> BG` | 3.1% | 115 |
| `MD -> DE -> BG` | 2.9% | 108 |
| `MD -> DE -> AT -> BG` | 2.7% | 101 |
| `MD -> PL` | 2.3% | 87 |
| `MD -> SE -> DE -> AT -> BG` | 1.6% | 60 |
| `MD -> DE -> PL` | 1.3% | 49 |
| `MD -> RS` | 1.0% | 38 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 82.1% | 3,043 |
| RO → BG | 51.5% | 1,908 |
| AT → BG | 29.8% | 1,106 |
| RO → AT | 25.4% | 943 |
| DE → PL | 9.2% | 340 |
| RO → DE | 7.6% | 281 |
| MD → DE | 7.0% | 258 |
| DE → AT | 4.3% | 161 |
| MD → TR | 3.1% | 115 |
| TR → RO | 3.1% | 115 |
| DE → BG | 2.9% | 108 |
| MD → PL | 2.3% | 87 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 3,215 | 8 | RO (59%) | -- |
| RO | 3,160 | 3 | MD (96%) *(first hop)* | -- |
| AT | 1,107 | 3 | RO (85%) **gated** | -- |
| DE | 610 | 5 | RO (46%) | -- |
| PL | 436 | 3 | DE (78%) | -- |
| TR | 115 | 1 | MD (100%) *(first hop)* | -- |
| SE | 103 | 3 | MD (58%) *(first hop)* | -- |
| RS | 90 | 5 | MD (42%) *(first hop)* | -- |
| UA | 60 | 1 | MD (100%) *(first hop)* | -- |
| LT | 43 | 1 | UA (100%) **gated** | UA |
| LV | 37 | 1 | LT (100%) **gated** | LT, UA |
| NL | 17 | 1 | MD (100%) *(first hop)* | -- |

Gated relationships found: **AT** behind **RO** (85%), **LT** behind **UA** (100%), **LV** behind **LT** (100%), **SK** behind **UA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

3,286 of 3,286 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 52.3% | 1,717 |
| `MD -> RO -> AT -> BG` | 20.9% | 688 |
| `MD -> RO -> DE -> PL` | 6.9% | 228 |
| `MD -> UA -> LT -> SE -> BG` | 4.7% | 154 |
| `MD -> PL` | 2.3% | 76 |
| `MD -> DE -> AT -> BG` | 2.2% | 71 |
| `MD -> RO -> RS` | 2.1% | 70 |
| `MD -> DE -> BG` | 1.9% | 64 |
| `MD -> NL -> RS` | 1.4% | 47 |
| `MD -> DE -> PL` | 1.3% | 42 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 82.7% | 2,719 |
| RO → BG | 52.3% | 1,717 |
| AT → BG | 23.6% | 777 |
| RO → AT | 21.0% | 689 |
| DE → PL | 8.2% | 271 |
| RO → DE | 7.4% | 243 |
| MD → UA | 6.6% | 217 |
| SE → BG | 5.5% | 180 |
| UA → LT | 5.4% | 179 |
| MD → DE | 5.4% | 177 |
| LT → SE | 4.7% | 154 |
| MD → PL | 2.3% | 76 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 2,773 | 7 | RO (62%) | -- |
| RO | 2,719 | 1 | MD (100%) *(first hop)* | -- |
| AT | 779 | 3 | RO (88%) **gated** | -- |
| DE | 422 | 4 | RO (58%) | -- |
| PL | 353 | 3 | DE (77%) | -- |
| UA | 217 | 1 | MD (100%) *(first hop)* | -- |
| RS | 195 | 7 | RO (36%) | -- |
| SE | 180 | 3 | LT (86%) **gated** | UA |
| LT | 179 | 1 | UA (100%) **gated** | UA |
| NL | 47 | 1 | MD (100%) *(first hop)* | -- |
| SK | 46 | 3 | UA (70%) | -- |
| HU | 32 | 1 | SK (100%) **gated** | SK, UA |

Gated relationships found: **AT** behind **RO** (88%), **SE** behind **LT** (86%), **LT** behind **UA** (100%), **HU** behind **SK** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

6,502 of 6,502 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 44.4% | 2,889 |
| `MD -> RO -> AT -> BG` | 21.5% | 1,396 |
| `MD -> UA -> LT -> SE -> BG` | 7.5% | 486 |
| `MD -> DE -> PL` | 4.8% | 315 |
| `MD -> RO -> DE -> PL` | 4.5% | 294 |
| `MD -> DE -> AT -> BG` | 3.6% | 234 |
| `MD -> DE -> BG` | 3.1% | 204 |
| `MD -> RO -> HU -> RS -> BG` | 2.3% | 147 |
| `MD -> RO -> RS` | 1.8% | 116 |
| `MD -> IT -> DE -> AT -> BG` | 1.1% | 73 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 74.7% | 4,855 |
| RO → BG | 44.4% | 2,889 |
| AT → BG | 27.9% | 1,813 |
| RO → AT | 21.5% | 1,398 |
| MD → DE | 11.6% | 757 |
| DE → PL | 10.1% | 656 |
| MD → UA | 8.1% | 525 |
| LT → SE | 7.5% | 487 |
| SE → BG | 7.5% | 487 |
| UA → LT | 7.5% | 486 |
| DE → AT | 4.8% | 312 |
| RO → DE | 4.6% | 300 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 5,632 | 8 | RO (51%) | -- |
| RO | 4,855 | 1 | MD (100%) *(first hop)* | -- |
| AT | 1,820 | 5 | RO (77%) | -- |
| DE | 1,177 | 4 | MD (64%) *(first hop)* | -- |
| PL | 717 | 5 | DE (91%) **gated** | -- |
| UA | 525 | 1 | MD (100%) *(first hop)* | -- |
| LT | 487 | 2 | UA (100%) **gated** | -- |
| SE | 487 | 1 | LT (100%) **gated** | LT |
| RS | 388 | 6 | HU (48%) | -- |
| HU | 188 | 3 | RO (78%) | -- |
| IT | 152 | 1 | MD (100%) *(first hop)* | -- |
| NL | 62 | 1 | MD (100%) *(first hop)* | -- |

Gated relationships found: **PL** behind **DE** (91%), **LT** behind **UA** (100%), **SE** behind **LT** (100%), **SK** behind **UA** (81%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

5,407 of 5,407 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 42.5% | 2,298 |
| `MD -> RO -> AT -> BG` | 24.2% | 1,309 |
| `MD -> UA -> LT -> SE -> BG` | 8.1% | 440 |
| `MD -> RO -> DE -> PL` | 5.8% | 316 |
| `MD -> DE -> PL` | 4.3% | 235 |
| `MD -> DE -> AT -> BG` | 3.8% | 203 |
| `MD -> AT -> BG` | 2.0% | 107 |
| `MD -> DE -> BG` | 1.9% | 105 |
| `MD -> RS` | 1.9% | 104 |
| `MD -> UA -> SK -> HU -> RS -> BG` | 1.7% | 90 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 74.0% | 4,003 |
| RO → BG | 42.5% | 2,298 |
| AT → BG | 30.2% | 1,631 |
| RO → AT | 24.2% | 1,310 |
| MD → UA | 11.1% | 599 |
| DE → PL | 10.8% | 586 |
| MD → DE | 10.0% | 543 |
| SE → BG | 9.4% | 507 |
| UA → LT | 8.2% | 442 |
| LT → SE | 8.2% | 442 |
| RO → DE | 5.8% | 316 |
| DE → AT | 3.8% | 207 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 4,686 | 6 | RO (49%) | -- |
| RO | 4,003 | 1 | MD (100%) *(first hop)* | -- |
| AT | 1,632 | 6 | RO (80%) **gated** | -- |
| DE | 899 | 6 | MD (60%) *(first hop)* | -- |
| PL | 653 | 2 | DE (90%) **gated** | -- |
| UA | 599 | 1 | MD (100%) *(first hop)* | -- |
| SE | 509 | 2 | LT (87%) **gated** | UA |
| LT | 465 | 2 | UA (95%) **gated** | UA |
| RS | 279 | 5 | HU (39%) | -- |
| HU | 112 | 3 | SK (80%) **gated** | -- |
| SK | 91 | 2 | UA (99%) **gated** | -- |
| LV | 67 | 2 | PL (66%) | PL, UA |

Gated relationships found: **AT** behind **RO** (80%), **PL** behind **DE** (90%), **SE** behind **LT** (87%), **LT** behind **UA** (95%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

4,253 of 4,253 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 46.6% | 1,981 |
| `MD -> RO -> AT -> BG` | 21.6% | 919 |
| `MD -> RO -> DE -> PL` | 4.2% | 180 |
| `MD -> UA -> PL -> SE -> BG` | 4.2% | 179 |
| `MD -> UA -> PL -> LV -> SE -> BG` | 4.0% | 172 |
| `MD -> DE -> AT -> BG` | 3.4% | 144 |
| `MD -> RO -> AT -> DE -> BG` | 2.3% | 99 |
| `MD -> UA -> PL -> LT -> LV -> SE -> BG` | 2.2% | 95 |
| `MD -> AT -> BG` | 2.2% | 94 |
| `MD -> DE -> PL` | 1.9% | 81 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 76.7% | 3,261 |
| RO → BG | 46.6% | 1,984 |
| AT → BG | 27.2% | 1,158 |
| RO → AT | 24.0% | 1,020 |
| MD → UA | 12.8% | 545 |
| UA → PL | 12.1% | 513 |
| SE → BG | 10.5% | 447 |
| MD → DE | 6.5% | 275 |
| LV → SE | 6.3% | 267 |
| DE → PL | 6.1% | 261 |
| RO → DE | 4.3% | 182 |
| PL → SE | 4.2% | 180 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 3,840 | 8 | RO (52%) | -- |
| RO | 3,261 | 1 | MD (100%) *(first hop)* | -- |
| AT | 1,259 | 4 | RO (81%) **gated** | -- |
| PL | 779 | 3 | UA (66%) | -- |
| DE | 556 | 3 | MD (49%) *(first hop)* | -- |
| UA | 545 | 1 | MD (100%) *(first hop)* | -- |
| SE | 448 | 3 | LV (60%) | PL, UA |
| LV | 267 | 2 | PL (64%) | PL, UA |
| RS | 182 | 6 | HU (52%) | -- |
| HU | 97 | 3 | RO (67%) | -- |
| LT | 96 | 1 | PL (100%) **gated** | PL, UA |
| SK | 75 | 2 | MD (60%) *(first hop)* | -- |

Gated relationships found: **AT** behind **RO** (81%), **LT** behind **PL** (100%), **RU** behind **LT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

5,729 of 5,729 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 52.1% | 2,984 |
| `MD -> RO -> AT -> BG` | 11.3% | 646 |
| `MD -> UA -> DE -> US -> BG` | 8.0% | 457 |
| `MD -> RO -> AT -> DE -> GB -> US -> BG` | 4.4% | 254 |
| `MD -> RO -> DE -> PL` | 4.4% | 253 |
| `MD -> DE -> BG` | 3.5% | 199 |
| `MD -> DE -> AT -> BG` | 3.3% | 190 |
| `MD -> UA -> PL` | 3.2% | 184 |
| `MD -> DE -> PL` | 2.8% | 159 |
| `MD -> AT -> BG` | 1.5% | 88 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 75.5% | 4,323 |
| RO → BG | 53.3% | 3,051 |
| AT → BG | 16.3% | 936 |
| RO → AT | 16.1% | 922 |
| US → BG | 12.9% | 738 |
| MD → UA | 11.9% | 683 |
| MD → DE | 9.7% | 554 |
| DE → US | 8.6% | 493 |
| UA → DE | 8.4% | 482 |
| DE → PL | 7.2% | 415 |
| RO → DE | 5.1% | 290 |
| AT → DE | 4.9% | 281 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 5,021 | 8 | RO (61%) | -- |
| RO | 4,325 | 3 | MD (100%) *(first hop)* | -- |
| DE | 1,625 | 7 | MD (34%) *(first hop)* | -- |
| AT | 1,231 | 6 | RO (75%) | -- |
| US | 763 | 3 | DE (65%) | -- |
| UA | 694 | 2 | MD (98%) *(first hop)* | -- |
| PL | 612 | 3 | DE (68%) | -- |
| GB | 265 | 1 | DE (100%) **gated** | DE, RO |
| RS | 197 | 6 | BG (45%) | -- |
| SK | 46 | 4 | US (54%) | -- |
| NL | 45 | 1 | MD (100%) *(first hop)* | -- |
| SE | 28 | 3 | RO (46%) | -- |

Gated relationships found: **GB** behind **DE** (100%), **ES** behind **RO** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

3,150 of 3,150 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 39.1% | 1,231 |
| `MD -> RO -> AT -> DE -> BG` | 10.1% | 317 |
| `MD -> UA -> DE -> US -> BG` | 7.1% | 224 |
| `MD -> RO -> HU -> AT -> DE -> BG` | 5.9% | 186 |
| `MD -> SE -> DE -> AT -> BG` | 3.8% | 121 |
| `MD -> DE -> BG` | 3.6% | 113 |
| `MD -> DE -> AT -> BG` | 3.5% | 110 |
| `MD -> RO -> DE -> PL` | 3.5% | 109 |
| `MD -> UA -> PL` | 3.3% | 104 |
| `MD -> RO -> AT -> BG` | 3.0% | 96 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 66.4% | 2,092 |
| RO → BG | 39.1% | 1,231 |
| DE → BG | 19.7% | 621 |
| AT → DE | 17.5% | 552 |
| MD → UA | 17.4% | 549 |
| RO → AT | 15.8% | 497 |
| AT → BG | 14.3% | 449 |
| US → BG | 11.6% | 364 |
| DE → US | 10.0% | 314 |
| DE → AT | 9.1% | 287 |
| MD → DE | 9.0% | 282 |
| UA → DE | 8.3% | 263 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 2,815 | 10 | RO (44%) | -- |
| RO | 2,092 | 1 | MD (100%) *(first hop)* | -- |
| DE | 1,470 | 8 | AT (38%) | -- |
| AT | 1,036 | 5 | RO (48%) | -- |
| UA | 549 | 1 | MD (100%) *(first hop)* | -- |
| PL | 405 | 3 | UA (59%) | -- |
| US | 365 | 3 | DE (86%) **gated** | -- |
| HU | 270 | 5 | RO (79%) | -- |
| RS | 153 | 5 | HU (42%) | -- |
| SE | 121 | 1 | MD (100%) *(first hop)* | -- |
| GB | 49 | 1 | DE (100%) **gated** | AT, DE, RO |
| SK | 39 | 1 | UA (100%) **gated** | UA |

Gated relationships found: **US** behind **DE** (86%), **GB** behind **DE** (100%), **SK** behind **UA** (100%), **CZ** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

3,139 of 3,139 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> AT -> DE -> BG` | 31.9% | 1,001 |
| `MD -> RO -> BG` | 19.2% | 603 |
| `MD -> UA -> DE -> US -> BG` | 8.0% | 251 |
| `MD -> SE -> DE -> AT -> BG` | 6.8% | 213 |
| `MD -> DE -> BG` | 4.7% | 147 |
| `MD -> RO -> DE -> PL` | 4.1% | 128 |
| `MD -> UA -> DE -> AT -> BG` | 3.9% | 122 |
| `MD -> DE -> AT -> BG` | 3.6% | 112 |
| `MD -> UA -> PL` | 3.6% | 112 |
| `MD -> DE -> PL` | 3.0% | 93 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 57.9% | 1,819 |
| DE → BG | 37.8% | 1,185 |
| RO → AT | 32.7% | 1,027 |
| AT → DE | 32.5% | 1,021 |
| MD → UA | 21.3% | 668 |
| AT → BG | 19.4% | 608 |
| RO → BG | 19.2% | 603 |
| UA → DE | 15.4% | 482 |
| DE → AT | 14.8% | 465 |
| MD → DE | 11.2% | 352 |
| DE → US | 10.2% | 319 |
| US → BG | 8.5% | 268 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 2,706 | 8 | DE (44%) | -- |
| DE | 2,248 | 7 | AT (45%) | -- |
| RO | 1,819 | 1 | MD (100%) *(first hop)* | -- |
| AT | 1,643 | 9 | RO (63%) | -- |
| UA | 668 | 1 | MD (100%) *(first hop)* | -- |
| PL | 400 | 3 | DE (55%) | -- |
| US | 319 | 1 | DE (100%) **gated** | DE, UA |
| SE | 219 | 1 | MD (100%) *(first hop)* | -- |
| RS | 105 | 4 | DE (55%) | -- |
| HU | 25 | 2 | RO (80%) **gated** | -- |
| CZ | 14 | 1 | AT (100%) **gated** | AT, RO |
| GB | 8 | 1 | MD (100%) *(first hop)* | -- |

Gated relationships found: **US** behind **DE** (100%), **HU** behind **RO** (80%), **CZ** behind **AT** (100%), **SK** behind **UA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

3,274 of 3,274 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> AT -> DE -> BG` | 27.7% | 907 |
| `MD -> RO -> BG` | 21.7% | 709 |
| `MD -> UA -> DE -> BG` | 5.5% | 180 |
| `MD -> PL -> UA -> DE -> BG` | 5.4% | 177 |
| `MD -> SE -> DE -> AT -> BG` | 4.8% | 158 |
| `MD -> UA -> PL` | 4.1% | 135 |
| `MD -> RO -> AT -> DE -> SE -> BG` | 3.9% | 127 |
| `MD -> DE -> PL` | 3.6% | 119 |
| `MD -> RO -> DE -> PL` | 3.3% | 107 |
| `MD -> UA -> DE -> AT -> BG` | 2.6% | 84 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 60.0% | 1,963 |
| DE → BG | 41.1% | 1,345 |
| RO → AT | 32.9% | 1,077 |
| AT → DE | 32.1% | 1,052 |
| RO → BG | 22.8% | 747 |
| UA → DE | 17.2% | 564 |
| MD → UA | 15.7% | 515 |
| AT → BG | 13.8% | 451 |
| DE → AT | 11.3% | 371 |
| MD → PL | 7.7% | 252 |
| PL → UA | 7.7% | 252 |
| MD → SE | 6.9% | 227 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 2,838 | 9 | DE (47%) | -- |
| DE | 2,166 | 6 | AT (49%) | -- |
| RO | 2,001 | 2 | MD (98%) *(first hop)* | -- |
| AT | 1,542 | 7 | RO (70%) | -- |
| UA | 767 | 2 | MD (67%) *(first hop)* | -- |
| PL | 620 | 4 | MD (41%) *(first hop)* | -- |
| SE | 391 | 4 | MD (58%) *(first hop)* | -- |
| RS | 137 | 6 | HU (43%) | -- |
| HU | 75 | 2 | SK (75%) | -- |
| SK | 58 | 1 | UA (100%) **gated** | UA |
| US | 50 | 1 | DE (100%) **gated** | DE, UA |
| CZ | 10 | 1 | AT (100%) **gated** | AT, RO |

Gated relationships found: **SK** behind **UA** (100%), **US** behind **DE** (100%), **CZ** behind **AT** (100%), **FR** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

5,481 of 5,481 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 26.3% | 1,444 |
| `MD -> RO -> AT -> DE -> BG` | 13.8% | 754 |
| `MD -> RO -> AT -> DE -> SE -> BG` | 10.3% | 565 |
| `MD -> PL -> UA -> DE -> BG` | 7.2% | 394 |
| `MD -> RO -> DE -> PL` | 4.8% | 263 |
| `MD -> RU -> UA -> DE -> BG` | 4.0% | 219 |
| `MD -> DE -> PL` | 3.7% | 204 |
| `MD -> RO -> AT -> DE -> TR -> BG` | 3.2% | 176 |
| `MD -> AT -> BG` | 2.5% | 139 |
| `MD -> SE -> DE -> BG` | 2.5% | 136 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 62.3% | 3,414 |
| DE → BG | 29.3% | 1,604 |
| RO → BG | 29.0% | 1,588 |
| AT → DE | 28.0% | 1,535 |
| RO → AT | 28.0% | 1,533 |
| UA → DE | 17.4% | 954 |
| SE → BG | 13.7% | 751 |
| DE → SE | 11.5% | 628 |
| MD → PL | 10.6% | 581 |
| PL → UA | 10.6% | 581 |
| DE → PL | 8.5% | 467 |
| MD → DE | 7.8% | 427 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 4,732 | 11 | DE (34%) | -- |
| RO | 3,559 | 3 | MD (96%) *(first hop)* | -- |
| DE | 3,435 | 6 | AT (45%) | -- |
| AT | 2,043 | 5 | RO (75%) | -- |
| PL | 1,209 | 5 | MD (48%) *(first hop)* | -- |
| UA | 1,153 | 3 | PL (50%) | -- |
| SE | 989 | 4 | DE (63%) | -- |
| RU | 383 | 1 | MD (100%) *(first hop)* | -- |
| TR | 277 | 4 | DE (83%) **gated** | -- |
| RS | 221 | 7 | RO (41%) | -- |
| HU | 76 | 2 | RO (68%) | -- |
| NL | 50 | 3 | MD (90%) *(first hop)* | -- |

Gated relationships found: **TR** behind **DE** (83%), **US** behind **DE** (100%), **SK** behind **UA** (100%), **CZ** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

4,592 of 4,592 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 25.0% | 1,150 |
| `MD -> RO -> AT -> DE -> BG` | 14.4% | 662 |
| `MD -> RO -> AT -> DE -> TR -> BG` | 10.9% | 500 |
| `MD -> DE -> PL` | 5.2% | 237 |
| `MD -> RU -> UA -> DE -> BG` | 4.1% | 188 |
| `MD -> RU -> UA -> DE -> US -> BG` | 4.1% | 186 |
| `MD -> RO -> DE -> PL` | 3.7% | 172 |
| `MD -> SE -> DE -> BG` | 3.2% | 149 |
| `MD -> AT -> BG` | 3.1% | 144 |
| `MD -> UA -> PL` | 2.9% | 135 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 60.2% | 2,764 |
| RO → AT | 28.0% | 1,287 |
| AT → DE | 27.8% | 1,276 |
| DE → BG | 26.1% | 1,197 |
| RO → BG | 25.1% | 1,151 |
| TR → BG | 17.9% | 823 |
| UA → DE | 16.5% | 756 |
| DE → TR | 15.3% | 704 |
| MD → RU | 11.7% | 539 |
| RU → UA | 11.7% | 535 |
| MD → DE | 9.3% | 429 |
| DE → PL | 8.9% | 409 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 3,890 | 11 | DE (31%) | -- |
| DE | 2,907 | 6 | AT (44%) | -- |
| RO | 2,765 | 2 | MD (100%) *(first hop)* | -- |
| AT | 1,715 | 5 | RO (75%) | -- |
| UA | 919 | 2 | RU (58%) | -- |
| TR | 824 | 4 | DE (85%) **gated** | -- |
| PL | 564 | 4 | DE (73%) | -- |
| RU | 539 | 1 | MD (100%) *(first hop)* | -- |
| US | 370 | 1 | DE (100%) **gated** | DE |
| SE | 354 | 4 | MD (75%) *(first hop)* | -- |
| RS | 169 | 6 | RO (58%) | -- |
| HU | 42 | 2 | RO (98%) **gated** | -- |

Gated relationships found: **TR** behind **DE** (85%), **US** behind **DE** (100%), **HU** behind **RO** (98%), **CZ** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

4,683 of 4,683 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MD -> RO -> BG` | 26.5% | 1,239 |
| `MD -> RO -> AT -> DE -> BG` | 13.9% | 652 |
| `MD -> RO -> AT -> DE -> SE -> BG` | 11.9% | 558 |
| `MD -> UA -> DE -> BG` | 7.4% | 347 |
| `MD -> SE -> DE -> BG` | 5.2% | 244 |
| `MD -> RO -> DE -> PL` | 4.0% | 186 |
| `MD -> UA -> PL` | 3.2% | 152 |
| `MD -> DE -> PL` | 3.1% | 143 |
| `MD -> LT -> UA -> DE -> BG` | 3.0% | 141 |
| `MD -> RO -> AT -> DE -> HU -> BG` | 2.9% | 135 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MD → RO | 62.3% | 2,918 |
| DE → BG | 32.4% | 1,519 |
| RO → AT | 29.3% | 1,374 |
| AT → DE | 28.7% | 1,346 |
| RO → BG | 26.5% | 1,239 |
| MD → UA | 17.3% | 810 |
| UA → DE | 15.7% | 733 |
| SE → BG | 15.4% | 723 |
| DE → SE | 13.4% | 628 |
| MD → DE | 8.1% | 380 |
| DE → PL | 7.0% | 329 |
| MD → SE | 6.2% | 289 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 4,042 | 10 | DE (38%) | -- |
| DE | 2,944 | 5 | AT (46%) | -- |
| RO | 2,918 | 1 | MD (100%) *(first hop)* | -- |
| AT | 1,677 | 4 | RO (82%) **gated** | -- |
| SE | 1,012 | 4 | DE (62%) | -- |
| UA | 998 | 2 | MD (81%) *(first hop)* | -- |
| PL | 481 | 2 | DE (68%) | -- |
| HU | 322 | 4 | DE (61%) | -- |
| RS | 273 | 4 | HU (38%) | -- |
| LT | 188 | 1 | MD (100%) *(first hop)* | -- |
| SK | 105 | 1 | UA (100%) **gated** | UA |
| IT | 4 | 1 | MD (100%) *(first hop)* | -- |

Gated relationships found: **AT** behind **RO** (82%), **SK** behind **UA** (100%), **CZ** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### November 2025

Chokepoint coverage: **42.7%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.473$, top operator AS174 carries 67.1% of tests (787 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.503$, top operator AS174 carries 69.3% of tests (831 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.535$, top operator AS174 carries 71.4% of tests (872 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 928 | 42.7% |
| 2 | [AS41221](https://asrank.caida.org/asns/41221) | Moldtelecom SA | MD | 164 | 7.6% |
| 3 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 164 | 7.6% |
| 4 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 87 | 4.0% |
| 5 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 77 | 3.5% |
| 6 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 75 | 3.5% |
| 7 | [AS43289](https://asrank.caida.org/asns/43289) | Trabia | MD | 42 | 1.9% |
| 8 | [AS60159](https://asrank.caida.org/asns/60159) | Euroline Ukraine | UA | 15 | 0.7% |
| 9 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 14 | 0.6% |
| 10 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 11 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 1,023 | 0.60 | [AS174](https://asrank.caida.org/asns/174) (62%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 11 | 0.00 | direct |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 23 | 0.70 | [AS8953](https://asrank.caida.org/asns/8953) (39%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 92 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (1%) |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 883 | 0.60 | [AS174](https://asrank.caida.org/asns/174) (34%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 5 | 0.00 | direct |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 73 | 0.52 | [AS8926](https://asrank.caida.org/asns/8926) (59%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 55 | 0.64 | [AS43289](https://asrank.caida.org/asns/43289) (76%) |


### December 2025

Chokepoint coverage: **35.7%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.394$, top operator AS174 carries 57.1% of tests (1,387 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.421$, top operator AS174 carries 59.1% of tests (1,466 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.437$, top operator AS174 carries 60.2% of tests (1,506 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,324 | 35.7% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 586 | 15.8% |
| 3 | [AS41221](https://asrank.caida.org/asns/41221) | Moldtelecom SA | MD | 105 | 2.8% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 104 | 2.8% |
| 5 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 103 | 2.8% |
| 6 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 59 | 1.6% |
| 7 | [AS43289](https://asrank.caida.org/asns/43289) | Trabia | MD | 59 | 1.6% |
| 8 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 52 | 1.4% |
| 9 | [AS60159](https://asrank.caida.org/asns/60159) | Euroline Ukraine | UA | 46 | 1.2% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 18 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 1,304 | 0.59 | [AS174](https://asrank.caida.org/asns/174) (62%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 38 | 0.00 | direct |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 80 | 0.36 | [AS8953](https://asrank.caida.org/asns/8953) (34%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 97 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,802 | 0.43 | [AS174](https://asrank.caida.org/asns/174) (24%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 86 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 63 | 1.00 | [AS8926](https://asrank.caida.org/asns/8926) (27%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 86 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (51%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 146 | 0.51 | [AS9002](https://asrank.caida.org/asns/9002) (60%) |


### January 2026

Chokepoint coverage: **37.3%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.336$, top operator AS174 carries 53.0% of tests (970 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.370$, top operator AS174 carries 55.7% of tests (1,085 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.361$, top operator AS174 carries 55.0% of tests (1,055 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,227 | 37.3% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 493 | 15.0% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 180 | 5.5% |
| 4 | [AS41221](https://asrank.caida.org/asns/41221) | Moldtelecom SA | MD | 141 | 4.3% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 98 | 3.0% |
| 6 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 63 | 1.9% |
| 7 | [AS43289](https://asrank.caida.org/asns/43289) | Trabia | MD | 62 | 1.9% |
| 8 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 56 | 1.7% |
| 9 | [AS204457](https://asrank.caida.org/asns/204457) | Atlantis Telekomünikasyon bil. | TR | 47 | 1.4% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 38 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8708](https://asrank.caida.org/asns/8708) (RCS & RDS SA) | 43 | 0.83 | [AS6939](https://asrank.caida.org/asns/6939) (88%) |
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 1,201 | 0.44 | [AS174](https://asrank.caida.org/asns/174) (57%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 29 | 0.00 | direct |
| [AS21228](https://asrank.caida.org/asns/21228) (PP Vinasterisk) | 5 | 1.00 | [AS35297](https://asrank.caida.org/asns/35297) (100%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 88 | 0.41 | [AS8953](https://asrank.caida.org/asns/8953) (34%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 36 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,589 | 0.44 | [AS174](https://asrank.caida.org/asns/174) (30%) |
| [AS43925](https://asrank.caida.org/asns/43925) (MOLDCELL S.A.) | 8 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (12%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 54 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 37 | 1.00 | [AS8926](https://asrank.caida.org/asns/8926) (3%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 55 | 0.50 | [AS28917](https://asrank.caida.org/asns/28917) (55%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 138 | 0.48 | [AS9002](https://asrank.caida.org/asns/9002) (55%) |


### February 2026

Chokepoint coverage: **39.0%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.363$, top operator AS174 carries 57.5% of tests (2,094 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.424$, top operator AS174 carries 62.6% of tests (2,452 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.413$, top operator AS174 carries 61.6% of tests (2,382 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,536 | 39.0% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 494 | 7.6% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 487 | 7.5% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 287 | 4.4% |
| 5 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 198 | 3.0% |
| 6 | [AS43289](https://asrank.caida.org/asns/43289) | Trabia | MD | 161 | 2.5% |
| 7 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 116 | 1.8% |
| 8 | [AS41221](https://asrank.caida.org/asns/41221) | Moldtelecom SA | MD | 69 | 1.1% |
| 9 | [AS204457](https://asrank.caida.org/asns/204457) | Atlantis Telekomünikasyon bil. | TR | 62 | 1.0% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 51 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8708](https://asrank.caida.org/asns/8708) (RCS & RDS SA) | 23 | 0.84 | [AS6939](https://asrank.caida.org/asns/6939) (91%) |
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,961 | 0.44 | [AS174](https://asrank.caida.org/asns/174) (54%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 75 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (3%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 250 | 0.40 | [AS6762](https://asrank.caida.org/asns/6762) (20%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 98 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 2,471 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (33%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 33 | 0.89 | [AS174](https://asrank.caida.org/asns/174) (94%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 99 | 0.94 | [AS174](https://asrank.caida.org/asns/174) (97%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 49 | 0.38 | [AS6939](https://asrank.caida.org/asns/6939) (4%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 145 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (54%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 204 | 0.64 | [AS43289](https://asrank.caida.org/asns/43289) (76%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 92 | 0.93 | [AS8926](https://asrank.caida.org/asns/8926) (54%) |


### March 2026

Chokepoint coverage: **39.5%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.426$, top operator AS174 carries 62.6% of tests (1,996 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.484$, top operator AS174 carries 67.1% of tests (2,224 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.439$, top operator AS174 carries 63.6% of tests (2,048 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,135 | 39.5% |
| 2 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 509 | 9.4% |
| 3 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 272 | 5.0% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 218 | 4.0% |
| 5 | [AS12684](https://asrank.caida.org/asns/12684) | SES ASTRA | LU | 93 | 1.7% |
| 6 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 50 | 0.9% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 49 | 0.9% |
| 8 | [AS43289](https://asrank.caida.org/asns/43289) | Trabia | MD | 36 | 0.7% |
| 9 | [AS54994](https://asrank.caida.org/asns/54994) | meteversecloud | CA | 23 | 0.4% |
| 10 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 22 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8708](https://asrank.caida.org/asns/8708) (RCS & RDS SA) | 49 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,728 | 0.39 | [AS174](https://asrank.caida.org/asns/174) (45%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 68 | 0.50 | [AS8953](https://asrank.caida.org/asns/8953) (1%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 166 | 0.71 | [AS8953](https://asrank.caida.org/asns/8953) (22%) |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 2,295 | 0.74 | [AS174](https://asrank.caida.org/asns/174) (39%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 6 | 0.39 | [AS9199](https://asrank.caida.org/asns/9199) (50%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 12 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 7 | 0.00 | direct |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 16 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (50%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 35 | 1.00 | [AS43289](https://asrank.caida.org/asns/43289) (100%) |
| [AS64453](https://asrank.caida.org/asns/64453) (SC LARITEX-TV SRL) | 9 | 0.51 | [AS5606](https://asrank.caida.org/asns/5606) (56%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 11 | 1.00 | [AS8926](https://asrank.caida.org/asns/8926) (55%) |


### April 2026

Chokepoint coverage: **42.3%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.385$, top operator AS174 carries 59.2% of tests (1,213 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.443$, top operator AS174 carries 63.9% of tests (1,435 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.394$, top operator AS174 carries 59.9% of tests (1,248 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,800 | 42.3% |
| 2 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 448 | 10.5% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 190 | 4.5% |
| 4 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 189 | 4.4% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 182 | 4.3% |
| 6 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 67 | 1.6% |
| 7 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 64 | 1.5% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 47 | 1.1% |
| 9 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 45 | 1.1% |
| 10 | [AS29632](https://asrank.caida.org/asns/29632) | NetAssist | BG | 32 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8708](https://asrank.caida.org/asns/8708) (RCS & RDS SA) | 45 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,217 | 0.42 | [AS174](https://asrank.caida.org/asns/174) (52%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 15 | 0.00 | direct |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 95 | 0.56 | [AS8953](https://asrank.caida.org/asns/8953) (29%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 13 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,671 | 0.57 | [AS174](https://asrank.caida.org/asns/174) (37%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 38 | 0.81 | [AS174](https://asrank.caida.org/asns/174) (89%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 19 | 0.52 | [AS174](https://asrank.caida.org/asns/174) (16%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 42 | 0.51 | [AS28917](https://asrank.caida.org/asns/28917) (57%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 67 | 1.00 | [AS8772](https://asrank.caida.org/asns/8772) (100%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 31 | 0.63 | [AS8926](https://asrank.caida.org/asns/8926) (55%) |


### May 2026

Chokepoint coverage: **49.0%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.412$, top operator AS174 carries 62.4% of tests (1,235 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.460$, top operator AS174 carries 66.1% of tests (1,485 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.428$, top operator AS174 carries 63.6% of tests (1,319 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,808 | 49.0% |
| 2 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 489 | 8.5% |
| 3 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 356 | 6.2% |
| 4 | [AS29632](https://asrank.caida.org/asns/29632) | NetAssist | BG | 181 | 3.2% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 178 | 3.1% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 174 | 3.0% |
| 7 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 160 | 2.8% |
| 8 | [AS8953](https://asrank.caida.org/asns/8953) | Orange Romania S.A | RO | 88 | 1.5% |
| 9 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 84 | 1.5% |
| 10 | [AS204457](https://asrank.caida.org/asns/204457) | Atlantis Telekomünikasyon bil. | TR | 45 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8708](https://asrank.caida.org/asns/8708) (RCS & RDS SA) | 44 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (95%) |
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,811 | 0.44 | [AS174](https://asrank.caida.org/asns/174) (54%) |
| [AS15836](https://asrank.caida.org/asns/15836) (Arax-Impex) | 40 | 0.00 | direct |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 129 | 0.39 | [AS8953](https://asrank.caida.org/asns/8953) (32%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 76 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 2,060 | 0.63 | [AS174](https://asrank.caida.org/asns/174) (57%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 23 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS43925](https://asrank.caida.org/asns/43925) (MOLDCELL S.A.) | 11 | 0.00 | direct |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 107 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 42 | 0.00 | direct |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 97 | 0.96 | [AS8926](https://asrank.caida.org/asns/8926) (45%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 190 | 0.50 | [AS8772](https://asrank.caida.org/asns/8772) (55%) |
| [AS64453](https://asrank.caida.org/asns/64453) (SC LARITEX-TV SRL) | 23 | 0.50 | [AS5606](https://asrank.caida.org/asns/5606) (52%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 76 | 1.00 | [AS8926](https://asrank.caida.org/asns/8926) (51%) |


### June 2026

Chokepoint coverage: **32.8%** of international tests traverse the single most-used transit AS (AS5405), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.257$, top operator AS5405 carries 38.1% of tests (440 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.304$, top operator AS5405 carries 41.8% of tests (681 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.272$, top operator AS5405 carries 39.2% of tests (520 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 1,032 | 32.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 823 | 26.1% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 373 | 11.8% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 161 | 5.1% |
| 5 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 80 | 2.5% |
| 6 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 77 | 2.4% |
| 7 | [AS29632](https://asrank.caida.org/asns/29632) | NetAssist | BG | 66 | 2.1% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 64 | 2.0% |
| 9 | [AS4849](https://asrank.caida.org/asns/4849) | S3 Company | BG | 33 | 1.0% |
| 10 | [AS204457](https://asrank.caida.org/asns/204457) | Atlantis Telekomünikasyon bil. | TR | 32 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 1,524 | 0.37 | [AS174](https://asrank.caida.org/asns/174) (47%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 23 | 0.46 | [AS1299](https://asrank.caida.org/asns/1299) (61%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 35 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,222 | 0.86 | [AS5405](https://asrank.caida.org/asns/5405) (84%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 12 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 43 | 0.87 | [AS174](https://asrank.caida.org/asns/174) (93%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 23 | 0.00 | direct |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 85 | 1.00 | [AS8926](https://asrank.caida.org/asns/8926) (48%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 105 | 0.54 | [AS8772](https://asrank.caida.org/asns/8772) (65%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 76 | 1.00 | [AS8926](https://asrank.caida.org/asns/8926) (51%) |


### July 2026

Chokepoint coverage: **33.2%** of international tests traverse the single most-used transit AS (AS5405), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.225$, top operator AS5405 carries 39.0% of tests (470 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.278$, top operator AS5405 carries 44.1% of tests (777 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.247$, top operator AS5405 carries 41.1% of tests (607 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 1,041 | 33.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 578 | 18.4% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 473 | 15.1% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 194 | 6.2% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 178 | 5.7% |
| 6 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 153 | 4.9% |
| 7 | [AS29632](https://asrank.caida.org/asns/29632) | NetAssist | BG | 124 | 4.0% |
| 8 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 124 | 4.0% |
| 9 | [AS204457](https://asrank.caida.org/asns/204457) | Atlantis Telekomünikasyon bil. | TR | 59 | 1.9% |
| 10 | [AS4849](https://asrank.caida.org/asns/4849) | S3 Company | BG | 41 | 1.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 1,449 | 0.27 | [AS174](https://asrank.caida.org/asns/174) (37%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 8 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,211 | 0.93 | [AS5405](https://asrank.caida.org/asns/5405) (86%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 11 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 30 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 16 | 0.00 | direct |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 183 | 0.83 | [AS8926](https://asrank.caida.org/asns/8926) (47%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 130 | 0.64 | [AS29632](https://asrank.caida.org/asns/29632) (78%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 99 | 0.79 | [AS8926](https://asrank.caida.org/asns/8926) (52%) |


### August 2026

Chokepoint coverage: **32.6%** of international tests traverse the single most-used transit AS (AS5405), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.228$, top operator AS5405 carries 36.9% of tests (381 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.274$, top operator AS5405 carries 40.9% of tests (662 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.249$, top operator AS5405 carries 38.8% of tests (520 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 1,068 | 32.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 718 | 21.9% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 564 | 17.2% |
| 4 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 259 | 7.9% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 160 | 4.9% |
| 6 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 148 | 4.5% |
| 7 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 145 | 4.4% |
| 8 | [AS29632](https://asrank.caida.org/asns/29632) | NetAssist | BG | 142 | 4.3% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 49 | 1.5% |
| 10 | [AS4849](https://asrank.caida.org/asns/4849) | S3 Company | BG | 40 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 1,528 | 0.33 | [AS174](https://asrank.caida.org/asns/174) (42%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 25 | 0.44 | [AS1299](https://asrank.caida.org/asns/1299) (36%) |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,225 | 0.91 | [AS5405](https://asrank.caida.org/asns/5405) (87%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 22 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS43925](https://asrank.caida.org/asns/43925) (MOLDCELL S.A.) | 7 | 0.50 | [AS9002](https://asrank.caida.org/asns/9002) (14%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 48 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 21 | 0.44 | [AS8926](https://asrank.caida.org/asns/8926) (43%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 173 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (51%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 145 | 0.96 | [AS29632](https://asrank.caida.org/asns/29632) (98%) |
| [AS64453](https://asrank.caida.org/asns/64453) (SC LARITEX-TV SRL) | 6 | 0.72 | [AS8953](https://asrank.caida.org/asns/8953) (83%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 74 | 0.51 | [AS8926](https://asrank.caida.org/asns/8926) (55%) |


### September 2026

Chokepoint coverage: **28.7%** of international tests traverse the single most-used transit AS (AS5405), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.219$, top operator AS5405 carries 33.2% of tests (740 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.257$, top operator AS5405 carries 36.3% of tests (1,144 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.232$, top operator AS5405 carries 34.2% of tests (883 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 1,574 | 28.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,334 | 24.3% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 964 | 17.6% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 313 | 5.7% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 295 | 5.4% |
| 6 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 245 | 4.5% |
| 7 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 155 | 2.8% |
| 8 | [AS29632](https://asrank.caida.org/asns/29632) | NetAssist | BG | 151 | 2.8% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 120 | 2.2% |
| 10 | [AS57344](https://asrank.caida.org/asns/57344) | Telehouse | BG | 50 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,925 | 0.33 | [AS174](https://asrank.caida.org/asns/174) (43%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 87 | 0.40 | [AS8953](https://asrank.caida.org/asns/8953) (28%) |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,902 | 0.90 | [AS5405](https://asrank.caida.org/asns/5405) (83%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 9 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS43925](https://asrank.caida.org/asns/43925) (MOLDCELL S.A.) | 8 | 0.56 | [AS8953](https://asrank.caida.org/asns/8953) (50%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 66 | 0.97 | [AS174](https://asrank.caida.org/asns/174) (98%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 38 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (39%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 150 | 0.52 | [AS28917](https://asrank.caida.org/asns/28917) (60%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 187 | 0.68 | [AS29632](https://asrank.caida.org/asns/29632) (81%) |
| [AS64453](https://asrank.caida.org/asns/64453) (SC LARITEX-TV SRL) | 10 | 0.52 | [AS8953](https://asrank.caida.org/asns/8953) (60%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 95 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (54%) |


### October 2026

Chokepoint coverage: **28.9%** of international tests traverse the single most-used transit AS (AS5405), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.217$, top operator AS5405 carries 33.8% of tests (673 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.261$, top operator AS5405 carries 37.6% of tests (1,067 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.232$, top operator AS5405 carries 35.0% of tests (811 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 1,325 | 28.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,073 | 23.4% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 745 | 16.2% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 261 | 5.7% |
| 5 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 255 | 5.6% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 254 | 5.5% |
| 7 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 160 | 3.5% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 60 | 1.3% |
| 9 | [AS14840](https://asrank.caida.org/asns/14840) | BR.Digital | BR | 53 | 1.2% |
| 10 | [AS60159](https://asrank.caida.org/asns/60159) | Euroline Ukraine | UA | 45 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,356 | 0.33 | [AS174](https://asrank.caida.org/asns/174) (42%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 84 | 0.36 | [AS9002](https://asrank.caida.org/asns/9002) (21%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 16 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,606 | 0.87 | [AS5405](https://asrank.caida.org/asns/5405) (83%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 18 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 62 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 33 | 0.90 | [AS6939](https://asrank.caida.org/asns/6939) (58%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 153 | 0.51 | [AS8926](https://asrank.caida.org/asns/8926) (58%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 161 | 0.61 | [AS8772](https://asrank.caida.org/asns/8772) (75%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 101 | 0.50 | [AS28917](https://asrank.caida.org/asns/28917) (52%) |


### November 2026

Chokepoint coverage: **29.0%** of international tests traverse the single most-used transit AS (AS5405), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.229$, top operator AS5405 carries 33.4% of tests (612 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.266$, top operator AS5405 carries 36.3% of tests (935 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.242$, top operator AS5405 carries 34.3% of tests (725 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 1,359 | 29.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,253 | 26.8% |
| 3 | [AS28917](https://asrank.caida.org/asns/28917) | FIORD | LT | 687 | 14.7% |
| 4 | [AS8926](https://asrank.caida.org/asns/8926) | Moldtelecom SA | MD | 217 | 4.6% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 212 | 4.5% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 205 | 4.4% |
| 7 | [AS8772](https://asrank.caida.org/asns/8772) | .NetAssist LLC S.L. EOOD | BG | 160 | 3.4% |
| 8 | [AS14840](https://asrank.caida.org/asns/14840) | BR.Digital | BR | 96 | 2.0% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 64 | 1.4% |
| 10 | [AS8551](https://asrank.caida.org/asns/8551) | Bezeq International | IL | 64 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) (Moldtelecom SA) | 2,394 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (48%) |
| [AS25454](https://asrank.caida.org/asns/25454) (ORANGE MOLDOVA S.A.) | 104 | 0.46 | [AS1299](https://asrank.caida.org/asns/1299) (23%) |
| [AS31204](https://asrank.caida.org/asns/31204) (Sun Communications S.R.L.) | 35 | 0.00 | direct |
| [AS31252](https://asrank.caida.org/asns/31252) (StarNet Solutii SRL) | 1,641 | 0.88 | [AS5405](https://asrank.caida.org/asns/5405) (83%) |
| [AS35346](https://asrank.caida.org/asns/35346) (SC ITNS.NET SRL) | 28 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS48480](https://asrank.caida.org/asns/48480) (S.C. AltNet C.C. S.R.L.) | 73 | 0.95 | [AS174](https://asrank.caida.org/asns/174) (97%) |
| [AS48506](https://asrank.caida.org/asns/48506) (Metical SRL) | 30 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (53%) |
| [AS51056](https://asrank.caida.org/asns/51056) (Inet Tehno SRL) | 131 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (51%) |
| [AS62013](https://asrank.caida.org/asns/62013) (Societatea Comerciala Cl.) | 160 | 1.00 | [AS8772](https://asrank.caida.org/asns/8772) (100%) |
| [AS200640](https://asrank.caida.org/asns/200640) (SC Raznet SRL) | 86 | 0.50 | [AS8926](https://asrank.caida.org/asns/8926) (53%) |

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

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0752), and lowest for **4 AS hops** (mean loss 0.0472). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 650 | 0.0649 | 0.0752 | [0.0316, 0.1088] |
| 3 | 1,151 | 0.0439 | 0.0668 | [0.0250, 0.0955] |
| 4 | 199 | 0.0135 | 0.0472 | [0.0068, 0.0524] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0762), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 929 | 665 | 0.0355 | 0.0526 |
| 1,000–5,000 km | 1,242 | 2,185 | 0.0585 | 0.0762 |

### December 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0823), and lowest for **4 AS hops** (mean loss 0.0652). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,115 | 0.0657 | 0.0823 | [0.0300, 0.1271] |
| 3 | 1,992 | 0.0508 | 0.0690 | [0.0258, 0.0961] |
| 4 | 166 | 0.0149 | 0.0652 | [0.0066, 0.0958] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0827), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,792 | 665 | 0.0412 | 0.0586 |
| 1,000–5,000 km | 1,914 | 2,160 | 0.0664 | 0.0827 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0726), and lowest for **4 AS hops** (mean loss 0.0492). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 769 | 0.0521 | 0.0726 | [0.0292, 0.1040] |
| 3 | 1,942 | 0.0408 | 0.0587 | [0.0183, 0.0869] |
| 4 | 214 | 0.0189 | 0.0492 | [0.0069, 0.0568] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0733), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,773 | 675 | 0.0354 | 0.0499 |
| 1,000–5,000 km | 1,511 | 2,146 | 0.0543 | 0.0733 |
| $>5{,}000$ km | 2 | 12,530 | 0.0403 | 0.0403 |

### February 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0810), and lowest for **5 AS hops** (mean loss 0.0365). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,455 | 0.0647 | 0.0810 | [0.0335, 0.1238] |
| 3 | 3,877 | 0.0480 | 0.0658 | [0.0216, 0.0989] |
| 4 | 196 | 0.0231 | 0.0726 | [0.0041, 0.1473] |
| 5 | 3 | 0.0378 | 0.0365 | [0.0353, 0.0384] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0837), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,923 | 675 | 0.0369 | 0.0534 |
| 1,000–5,000 km | 3,579 | 2,146 | 0.0673 | 0.0837 |

### March 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1302), and lowest for **3 AS hops** (mean loss 0.0634). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,571 | 0.0757 | 0.0843 | [0.0351, 0.1277] |
| 3 | 3,095 | 0.0446 | 0.0634 | [0.0207, 0.0937] |
| 4 | 12 | 0.1590 | 0.1273 | [0.0211, 0.1939] |
| 5 | 1 | 0.1302 | 0.1302 | [0.1302, 0.1302] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1302), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,357 | 665 | 0.0368 | 0.0532 |
| 1,000–5,000 km | 3,049 | 2,095 | 0.0713 | 0.0838 |
| $>5{,}000$ km | 1 | 15,942 | 0.1302 | 0.1302 |

### April 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1306), and lowest for **5 AS hops** (mean loss 0.0279). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 953 | 0.0689 | 0.0843 | [0.0364, 0.1270] |
| 3 | 2,676 | 0.0409 | 0.0627 | [0.0200, 0.0954] |
| 4 | 39 | 0.1623 | 0.1306 | [0.0186, 0.2000] |
| 5 | 37 | 0.0231 | 0.0279 | [0.0009, 0.0478] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0828), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,045 | 665 | 0.0347 | 0.0515 |
| 1,000–5,000 km | 2,207 | 2,123 | 0.0632 | 0.0828 |
| $>5{,}000$ km | 1 | 5,461 | 0.0475 | 0.0475 |

### May 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0994), and lowest for **5 AS hops** (mean loss 0.0188). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 864 | 0.0978 | 0.0994 | [0.0468, 0.1445] |
| 3 | 3,840 | 0.0424 | 0.0600 | [0.0188, 0.0887] |
| 4 | 181 | 0.0008 | 0.0208 | [0.0000, 0.0324] |
| 5 | 16 | 0.0001 | 0.0188 | [0.0000, 0.0107] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0920), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,167 | 665 | 0.0360 | 0.0493 |
| 1,000–5,000 km | 1,790 | 2,081 | 0.0864 | 0.0920 |
| $>5{,}000$ km | 772 | 17,308 | 0.0628 | 0.0853 |

### June 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1145), and lowest for **4 AS hops** (mean loss 0.0319). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 299 | 0.1256 | 0.1145 | [0.0806, 0.1574] |
| 3 | 2,330 | 0.0378 | 0.0558 | [0.0183, 0.0788] |
| 4 | 109 | 0.0190 | 0.0319 | [0.0000, 0.0374] |
| 5 | 3 | 0.0476 | 0.0461 | [0.0443, 0.0486] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0856), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,338 | 675 | 0.0294 | 0.0415 |
| 1,000–5,000 km | 1,446 | 2,904 | 0.0564 | 0.0770 |
| $>5{,}000$ km | 366 | 17,308 | 0.0642 | 0.0856 |

### July 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1260), and lowest for **6 AS hops** (mean loss 0.0128). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 314 | 0.1360 | 0.1260 | [0.0928, 0.1665] |
| 3 | 2,113 | 0.0414 | 0.0581 | [0.0225, 0.0773] |
| 4 | 276 | 0.0270 | 0.0411 | [0.0085, 0.0447] |
| 5 | 4 | 0.0175 | 0.0203 | [0.0000, 0.0378] |
| 6 | 46 | 0.0001 | 0.0128 | [0.0000, 0.0255] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0795), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 654 | 742 | 0.0235 | 0.0339 |
| 1,000–5,000 km | 2,166 | 2,925 | 0.0568 | 0.0795 |
| $>5{,}000$ km | 319 | 17,308 | 0.0392 | 0.0730 |

### August 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1039), and lowest for **4 AS hops** (mean loss 0.0635). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 360 | 0.1099 | 0.1039 | [0.0461, 0.1543] |
| 3 | 2,440 | 0.0453 | 0.0651 | [0.0235, 0.0876] |
| 4 | 431 | 0.0359 | 0.0635 | [0.0043, 0.0965] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0922), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 763 | 737 | 0.0299 | 0.0356 |
| 1,000–5,000 km | 2,457 | 3,314 | 0.0579 | 0.0785 |
| $>5{,}000$ km | 54 | 6,559 | 0.0660 | 0.0922 |

### September 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0895), and lowest for **4 AS hops** (mean loss 0.0669). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 656 | 0.0789 | 0.0895 | [0.0217, 0.1482] |
| 3 | 3,930 | 0.0501 | 0.0670 | [0.0229, 0.0975] |
| 4 | 596 | 0.0371 | 0.0669 | [0.0107, 0.0993] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0834), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,537 | 684 | 0.0350 | 0.0514 |
| 1,000–5,000 km | 3,624 | 3,399 | 0.0590 | 0.0769 |
| $>5{,}000$ km | 320 | 6,567 | 0.0502 | 0.0834 |

### October 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1000), and lowest for **3 AS hops** (mean loss 0.0673). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 566 | 0.0997 | 0.1000 | [0.0296, 0.1505] |
| 3 | 3,159 | 0.0502 | 0.0673 | [0.0214, 0.1009] |
| 4 | 399 | 0.0441 | 0.0710 | [0.0243, 0.0955] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0886), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,358 | 686 | 0.0359 | 0.0530 |
| 1,000–5,000 km | 2,658 | 3,365 | 0.0605 | 0.0779 |
| $>5{,}000$ km | 576 | 17,626 | 0.0534 | 0.0886 |

### November 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0930), and lowest for **3 AS hops** (mean loss 0.0759). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 505 | 0.0835 | 0.0930 | [0.0397, 0.1390] |
| 3 | 3,694 | 0.0568 | 0.0759 | [0.0247, 0.1097] |
| 4 | 329 | 0.0457 | 0.0765 | [0.0280, 0.1075] |
| 5 | 1 | 0.0880 | 0.0880 | [0.0880, 0.0880] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0909), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,442 | 679 | 0.0338 | 0.0493 |
| 1,000–5,000 km | 3,052 | 3,378 | 0.0713 | 0.0909 |
| $>5{,}000$ km | 189 | 5,913 | 0.0446 | 0.0769 |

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

Only 8.9% of schools (4 of 45) are underserved (RTT $\geq 59.9$ ms and loss $\geq 0.0913$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **45**
- Underserved (top quartile RTT + loss): **4** (8.9%)
- Thresholds: RTT $\geq 59.9$ ms, loss $\geq 0.0913$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | 21 | 44.9 | 76.9 | 0.0623 | 2 |
| [AS8926](https://asrank.caida.org/asns/8926) | 17 | 40.0 | 75.6 | 0.0400 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 2 | 64.8 | 139.1 | 0.0349 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 2 | 51.1 | 61.3 | 0.0947 | 1 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 51.7 | 12.8 | 0.1181 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 41.4 | 90.4 | 0.0370 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 1 | 61.6 | 34.4 | 0.1650 | 1 |

### December 2025

Only 5.0% of schools (3 of 60) are underserved (RTT $\geq 58.3$ ms and loss $\geq 0.0963$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **60**
- Underserved (top quartile RTT + loss): **3** (5.0%)
- Thresholds: RTT $\geq 58.3$ ms, loss $\geq 0.0963$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | 28 | 43.9 | 56.1 | 0.0639 | 1 |
| [AS8926](https://asrank.caida.org/asns/8926) | 20 | 38.2 | 72.2 | 0.0387 | 1 |
| [AS25454](https://asrank.caida.org/asns/25454) | 3 | 80.1 | 10.9 | 0.0010 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 2 | 62.1 | 58.7 | 0.0330 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 2 | 28.1 | 46.6 | 0.0256 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 2 | 51.8 | 59.7 | 0.1200 | 1 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 41.8 | 12.0 | 0.1000 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 54.0 | 53.9 | 0.0458 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 1 | 57.8 | 31.5 | 0.1973 | 0 |

### January 2026

Only 9.5% of schools (7 of 74) are underserved (RTT $\geq 52.8$ ms and loss $\geq 0.0764$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **74**
- Underserved (top quartile RTT + loss): **7** (9.5%)
- Thresholds: RTT $\geq 52.8$ ms, loss $\geq 0.0764$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | 33 | 39.0 | 67.1 | 0.0566 | 2 |
| [AS8926](https://asrank.caida.org/asns/8926) | 22 | 33.4 | 78.7 | 0.0368 | 1 |
| [AS8708](https://asrank.caida.org/asns/8708) | 4 | 52.3 | 149.6 | 0.0332 | 0 |
| [AS25454](https://asrank.caida.org/asns/25454) | 4 | 70.2 | 26.1 | 0.0393 | 2 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 59.6 | 80.1 | 0.0706 | 1 |
| [AS48506](https://asrank.caida.org/asns/48506) | 2 | 46.0 | 73.1 | 0.0217 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 2 | 24.2 | 55.6 | 0.0243 | 0 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 55.1 | 16.0 | 0.1220 | 1 |
| [AS21228](https://asrank.caida.org/asns/21228) | 1 | 20.6 | 29.1 | 0.0716 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 61.2 | 77.6 | 0.0730 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 1 | 52.6 | 36.3 | 0.1928 | 0 |

### February 2026

Only 7.6% of schools (8 of 105) are underserved (RTT $\geq 53.3$ ms and loss $\geq 0.0934$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **105**
- Underserved (top quartile RTT + loss): **8** (7.6%)
- Thresholds: RTT $\geq 53.3$ ms, loss $\geq 0.0934$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 42 | 35.8 | 83.4 | 0.0415 | 3 |
| [AS31252](https://asrank.caida.org/asns/31252) | 41 | 45.0 | 75.7 | 0.0601 | 2 |
| [AS25454](https://asrank.caida.org/asns/25454) | 8 | 70.4 | 35.2 | 0.0015 | 1 |
| [AS48480](https://asrank.caida.org/asns/48480) | 3 | 27.4 | 92.7 | 0.0259 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 59.8 | 79.2 | 0.0639 | 1 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 44.8 | 28.5 | 0.1721 | 0 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 53.3 | 8.3 | 0.1201 | 1 |
| [AS8708](https://asrank.caida.org/asns/8708) | 1 | 40.6 | 201.8 | 0.0210 | 0 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 32.0 | 31.1 | 0.0000 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 61.5 | 80.5 | 0.0662 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 53.3 | 89.2 | 0.0410 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 55.7 | 210.6 | 0.0807 | 0 |

### March 2026

Only 7.3% of schools (7 of 96) are underserved (RTT $\geq 51.9$ ms and loss $\geq 0.1013$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **96**
- Underserved (top quartile RTT + loss): **7** (7.3%)
- Thresholds: RTT $\geq 51.9$ ms, loss $\geq 0.1013$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 38 | 34.8 | 71.1 | 0.0449 | 2 |
| [AS31252](https://asrank.caida.org/asns/31252) | 38 | 45.3 | 76.4 | 0.0606 | 2 |
| [AS25454](https://asrank.caida.org/asns/25454) | 7 | 74.4 | 34.9 | 0.0003 | 2 |
| [AS8708](https://asrank.caida.org/asns/8708) | 3 | 56.0 | 76.3 | 0.0067 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 2 | 60.4 | 54.1 | 0.1139 | 1 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 48.3 | 32.0 | 0.1559 | 0 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 49.8 | 9.0 | 0.0982 | 0 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 36.3 | 27.8 | 0.0000 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 44.7 | 56.2 | 0.0494 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 1 | 17.6 | 183.3 | 0.0339 | 0 |
| [AS64453](https://asrank.caida.org/asns/64453) | 1 | 30.4 | 45.6 | 0.0744 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 54.6 | 213.6 | 0.0841 | 0 |

### April 2026

Only 9.5% of schools (9 of 95) are underserved (RTT $\geq 52.2$ ms and loss $\geq 0.1011$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **95**
- Underserved (top quartile RTT + loss): **9** (9.5%)
- Thresholds: RTT $\geq 52.2$ ms, loss $\geq 0.1011$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 39 | 34.3 | 69.2 | 0.0460 | 4 |
| [AS31252](https://asrank.caida.org/asns/31252) | 37 | 42.2 | 76.7 | 0.0683 | 2 |
| [AS25454](https://asrank.caida.org/asns/25454) | 5 | 61.0 | 31.5 | 0.0005 | 1 |
| [AS48480](https://asrank.caida.org/asns/48480) | 3 | 28.4 | 87.3 | 0.0331 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 21.6 | 93.0 | 0.0372 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 54.4 | 25.8 | 0.1801 | 2 |
| [AS8708](https://asrank.caida.org/asns/8708) | 2 | 46.6 | 44.9 | 0.0133 | 0 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 56.0 | 4.4 | 0.0002 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 60.4 | 76.6 | 0.0835 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 50.2 | 72.9 | 0.0425 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 56.0 | 239.1 | 0.0508 | 0 |

### May 2026

Only 9.1% of schools (9 of 99) are underserved (RTT $\geq 47.4$ ms and loss $\geq 0.0952$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **99**
- Underserved (top quartile RTT + loss): **9** (9.1%)
- Thresholds: RTT $\geq 47.4$ ms, loss $\geq 0.0952$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 42 | 38.4 | 70.8 | 0.0457 | 5 |
| [AS31252](https://asrank.caida.org/asns/31252) | 38 | 40.3 | 67.2 | 0.0676 | 2 |
| [AS25454](https://asrank.caida.org/asns/25454) | 3 | 52.7 | 28.7 | 0.0056 | 1 |
| [AS48480](https://asrank.caida.org/asns/48480) | 3 | 20.9 | 85.6 | 0.0282 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 21.6 | 93.4 | 0.0003 | 0 |
| [AS8708](https://asrank.caida.org/asns/8708) | 2 | 52.2 | 130.7 | 0.0114 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 41.8 | 28.8 | 0.1758 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 60.6 | 79.1 | 0.0677 | 0 |
| [AS15836](https://asrank.caida.org/asns/15836) | 1 | 58.6 | 12.2 | 0.1344 | 1 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 52.2 | 87.9 | 0.0427 | 0 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 31.3 | 30.1 | 0.0000 | 0 |
| [AS64453](https://asrank.caida.org/asns/64453) | 1 | 51.1 | 25.9 | 0.0633 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 58.1 | 229.9 | 0.0676 | 0 |

### June 2026

15.4% of schools (10 of 65) are underserved (RTT $\geq 56.7$ ms and loss $\geq 0.0960$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **65**
- Underserved (top quartile RTT + loss): **10** (15.4%)
- Thresholds: RTT $\geq 56.7$ ms, loss $\geq 0.0960$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 29 | 47.0 | 87.1 | 0.0313 | 6 |
| [AS31252](https://asrank.caida.org/asns/31252) | 25 | 51.9 | 85.4 | 0.0575 | 2 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 21.5 | 93.3 | 0.0002 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 53.9 | 36.3 | 0.1653 | 1 |
| [AS48480](https://asrank.caida.org/asns/48480) | 2 | 28.4 | 154.0 | 0.0384 | 0 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 30.6 | 29.4 | 0.0000 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 61.3 | 88.4 | 0.0484 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 55.1 | 88.2 | 0.0412 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 64.2 | 207.7 | 0.0960 | 1 |

### July 2026

Only 7.3% of schools (4 of 55) are underserved (RTT $\geq 62.0$ ms and loss $\geq 0.1042$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **55**
- Underserved (top quartile RTT + loss): **4** (7.3%)
- Thresholds: RTT $\geq 62.0$ ms, loss $\geq 0.1042$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 26 | 57.3 | 87.5 | 0.0326 | 2 |
| [AS31252](https://asrank.caida.org/asns/31252) | 19 | 59.3 | 83.7 | 0.0622 | 2 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 21.3 | 93.3 | 0.0000 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 60.6 | 26.1 | 0.1031 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 63.9 | 87.0 | 0.0582 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 1 | 27.9 | 88.3 | 0.0367 | 0 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 30.6 | 22.2 | 0.0000 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 56.0 | 88.4 | 0.0407 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 64.1 | 192.3 | 0.0905 | 0 |

### August 2026

Only 9.6% of schools (7 of 73) are underserved (RTT $\geq 60.8$ ms and loss $\geq 0.0858$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **73**
- Underserved (top quartile RTT + loss): **7** (9.6%)
- Thresholds: RTT $\geq 60.8$ ms, loss $\geq 0.0858$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 37 | 51.7 | 79.8 | 0.0409 | 3 |
| [AS31252](https://asrank.caida.org/asns/31252) | 24 | 60.1 | 81.1 | 0.0656 | 3 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 21.3 | 93.1 | 0.0000 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 2 | 54.7 | 79.1 | 0.0201 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 2 | 22.1 | 159.0 | 0.0369 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 60.8 | 36.2 | 0.1681 | 1 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 31.3 | 25.5 | 0.0000 | 0 |
| [AS64453](https://asrank.caida.org/asns/64453) | 1 | 54.2 | 34.9 | 0.0920 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 66.4 | 204.1 | 0.0503 | 0 |

### September 2026

Only 9.1% of schools (8 of 88) are underserved (RTT $\geq 63.3$ ms and loss $\geq 0.1019$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **88**
- Underserved (top quartile RTT + loss): **8** (9.1%)
- Thresholds: RTT $\geq 63.3$ ms, loss $\geq 0.1019$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 42 | 50.0 | 80.5 | 0.0493 | 4 |
| [AS31252](https://asrank.caida.org/asns/31252) | 33 | 59.9 | 77.2 | 0.0754 | 3 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 38.2 | 90.8 | 0.0000 | 0 |
| [AS25454](https://asrank.caida.org/asns/25454) | 2 | 82.2 | 4.6 | 0.1037 | 1 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 62.8 | 23.5 | 0.1780 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 2 | 17.2 | 140.2 | 0.0367 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 54.2 | 88.8 | 0.0127 | 0 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 30.4 | 29.4 | 0.0000 | 0 |
| [AS64453](https://asrank.caida.org/asns/64453) | 1 | 53.5 | 23.7 | 0.0082 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 66.1 | 252.6 | 0.0325 | 0 |

### October 2026

Only 6.7% of schools (6 of 90) are underserved (RTT $\geq 64.1$ ms and loss $\geq 0.1059$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **90**
- Underserved (top quartile RTT + loss): **6** (6.7%)
- Thresholds: RTT $\geq 64.1$ ms, loss $\geq 0.1059$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 44 | 55.4 | 72.6 | 0.0505 | 4 |
| [AS31252](https://asrank.caida.org/asns/31252) | 30 | 60.0 | 65.2 | 0.0768 | 0 |
| [AS25454](https://asrank.caida.org/asns/25454) | 3 | 64.3 | 11.8 | 0.0009 | 1 |
| [AS48480](https://asrank.caida.org/asns/48480) | 3 | 18.4 | 125.2 | 0.0253 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 44.4 | 91.3 | 0.0003 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 3 | 63.2 | 19.6 | 0.1992 | 1 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 25.4 | 28.9 | 0.0000 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 62.0 | 84.2 | 0.0670 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 51.9 | 383.1 | 0.0059 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 66.2 | 249.1 | 0.0327 | 0 |

### November 2026

Only 6.6% of schools (6 of 91) are underserved (RTT $\geq 63.7$ ms and loss $\geq 0.0971$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **91**
- Underserved (top quartile RTT + loss): **6** (6.6%)
- Thresholds: RTT $\geq 63.7$ ms, loss $\geq 0.0971$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 46 | 58.0 | 74.6 | 0.0425 | 5 |
| [AS31252](https://asrank.caida.org/asns/31252) | 31 | 59.9 | 66.9 | 0.0832 | 0 |
| [AS48480](https://asrank.caida.org/asns/48480) | 4 | 25.4 | 92.7 | 0.0129 | 0 |
| [AS62013](https://asrank.caida.org/asns/62013) | 3 | 37.4 | 92.1 | 0.0000 | 0 |
| [AS51056](https://asrank.caida.org/asns/51056) | 2 | 61.0 | 26.6 | 0.1921 | 0 |
| [AS25454](https://asrank.caida.org/asns/25454) | 1 | 64.4 | 6.9 | 0.1837 | 1 |
| [AS35346](https://asrank.caida.org/asns/35346) | 1 | 29.6 | 30.4 | 0.0000 | 0 |
| [AS31204](https://asrank.caida.org/asns/31204) | 1 | 61.0 | 87.3 | 0.0547 | 0 |
| [AS48506](https://asrank.caida.org/asns/48506) | 1 | 50.8 | 380.9 | 0.0097 | 0 |
| [AS200640](https://asrank.caida.org/asns/200640) | 1 | 64.8 | 252.0 | 0.0309 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 4,579 of 4,683 traceroutes (97.8%) were attributed to a school, covering 74 of 74 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 163 client IPs carry 74 schools: counting IPs overstates the school count by $2.20\times$. 1 IPs (0.6%) serve more than one school (up to 2), and 21 schools (28.4%) appear on more than one IP (up to 22). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 73 schools with at least 5 attributed tests, median RTT across schools is 58 ms and 7 (9.6%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 9.5% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 13% of the variance in school median RTT (log scale; 3 ISPs, 66 schools), leaving 87% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.15$ | $0.198$ | 73 | no |
| AS path length vs median RTT | $-0.20$ | $0.094$ | 73 | no |
| Transit countries vs median RTT | $+0.60$ | $<10^{-4}$ | 73 | yes |
| Path churn vs median loss | $-0.10$ | $0.378$ | 73 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 4 distinct IXPs; 341 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [InterLAN-IX](https://www.peeringdb.com/search?q=InterLAN-IX) | 272 | 5.9% | 6 | StarNet Solutii SRL ([AS31252](https://asrank.caida.org/asns/31252)) |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 90 | 2.0% | 5 | StarNet Solutii SRL ([AS31252](https://asrank.caida.org/asns/31252)) |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 61 | 1.3% | 3 | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 8 | 0.2% | 2 | Societatea Comerciala Click-COM SRL ([AS62013](https://asrank.caida.org/asns/62013)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `b0a33c2e` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Bălți-Bălţi-MD | 48 | 69 | 37.0 | 0.156 | 0% | — | 3 | yes |
| `a67185fb` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Bălți-Bălţi-MD | 41 | 69 | 10.9 | 0.168 | 0% | — | 2 | yes |
| `4c2797d1` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Chișinău-Chişinău-MD | 182 | 69 | 89.1 | 0.043 | 0% | — | 3 |  |
| `26a1884b` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Chișinău-Chişinău-MD | 15 | 67 | 128.7 | 0.044 | 0% | — | 2 |  |
| `1f9fe5fe` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Chișinău-Chişinău-MD | 65 | 66 | 23.9 | 0.097 | 0% | — | 3 | yes |
| `d4f3f988` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Cahul-Cahul-MD | 31 | 65 | 58.7 | 0.197 | 0% | — | 3 | yes |
| `ec5f00b1` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Tiraspol-Bender-MD | 59 | 65 | 40.1 | 0.135 | 0% | — | 3 | yes |
| `a793b9ac` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Chișinău-Chişinău-MD | 128 | 65 | 88.2 | 0.035 | 0% | — | 4 |  |
| `b0478942` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Chișinău-Chişinău-MD | 76 | 65 | 85.5 | 0.040 | 0% | — | 3 |  |
| `7d48d47e` | Moldtelecom SA ([AS8926](https://asrank.caida.org/asns/8926)) | Chișinău-Chişinău-MD | 73 | 65 | 87.5 | 0.029 | 0% | — | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Moldtelecom SA | [AS8926](https://asrank.caida.org/asns/8926) | 38 | 56 | 25 | 3% ± 15% | 5 |
| StarNet Solutii SRL | [AS31252](https://asrank.caida.org/asns/31252) | 25 | 60 | 6 | 23% ± 41% | 1 |
| Societatea Comerciala Click-COM SRL | [AS62013](https://asrank.caida.org/asns/62013) | 3 | 37 | 0 | 4% ± 4% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,319 of 4,579 attributed tests (28.8%) reported a Wi-Fi link, across 42 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **4% of Wi-Fi tests (59, across 8 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.06 km from the school GIGA has registered, but 1 km at the 90th percentile and 7 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 34 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 13 | 50% |
| Generation | 802.11ac | 12 | 46% |
| Generation | 802.11ax | 1 | 4% |
| Band | 2.4 GHz | 14 | 54% |
| Band | 5 GHz | 12 | 46% |
| Security | WPA2 | 25 | 96% |
| Security | Open | 1 | 4% |

1 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 234 Mb/s against a median measured 45.0 Mb/s — a ratio of 0.21. Only 18.5% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

33 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.16$ | $0.446$ | 26 | no |
| Signal strength vs RTT | $-0.34$ | $0.087$ | 26 | no |
| Signal strength vs loss | $-0.03$ | $0.890$ | 26 | no |
| Radio rate vs throughput | $+0.35$ | $0.084$ | 26 | no |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 15% (2 groups, 26 schools); Wi-Fi generation explains 28% (2 groups, 25 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 14 | 37.1 | 137 | -51 | 61 |
| 5 GHz | 12 | 74.5 | 433 | -54 | 57 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 13 | 36.3 | 144 | 61 |
| 802.11ac | 12 | 74.5 | 433 | 55 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### February 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### March 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### April 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### May 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### June 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### July 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### August 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### September 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### October 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._


### November 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **47.2 ms** between the best hour (01:00, 0.0 ms) and the worst (22:00, 47.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (453 tests); quietest: 01:00 (3)
- Median RTT: best at 01:00 (0.0 ms), worst at 22:00 (47.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 355 | 43.9 | 48.5 | 0.0547 |
| Tuesday | 385 | 43.1 | 67.3 | 0.0536 |
| Wednesday | 443 | 42.9 | 71.8 | 0.0439 |
| Thursday | 409 | 43.6 | 72.0 | 0.0470 |
| Friday | 410 | 43.5 | 71.3 | 0.0487 |
| Saturday | 87 | 42.9 | 77.0 | 0.0323 |
| Sunday | 82 | 44.3 | 87.0 | 0.0266 |

- Tests/day: mean=99, min=1, max=221
- IPs/day: mean=21

### December 2025

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **38.2 ms** between the best hour (05:00, 29.0 ms) and the worst (20:00, 67.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (880 tests); quietest: 04:00 (1)
- Median RTT: best at 05:00 (29.0 ms), worst at 20:00 (67.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 848 | 42.4 | 72.1 | 0.0537 |
| Tuesday | 847 | 43.0 | 65.4 | 0.0544 |
| Wednesday | 637 | 42.4 | 79.3 | 0.0531 |
| Thursday | 544 | 42.0 | 78.1 | 0.0553 |
| Friday | 607 | 42.9 | 67.9 | 0.0528 |
| Saturday | 135 | 44.1 | 76.7 | 0.0371 |
| Sunday | 88 | 43.9 | 77.4 | 0.0324 |

- Tests/day: mean=100, min=1, max=221
- IPs/day: mean=27

### January 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **31.1 ms** between the best hour (15:00, 35.6 ms) and the worst (21:00, 66.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (709 tests); quietest: 02:00 (1)
- Median RTT: best at 15:00 (35.6 ms), worst at 21:00 (66.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 602 | 38.4 | 79.8 | 0.0411 |
| Tuesday | 607 | 38.9 | 82.1 | 0.0455 |
| Wednesday | 508 | 37.3 | 76.5 | 0.0422 |
| Thursday | 575 | 39.4 | 74.3 | 0.0422 |
| Friday | 701 | 42.1 | 76.9 | 0.0444 |
| Saturday | 171 | 43.9 | 82.2 | 0.0359 |
| Sunday | 122 | 35.9 | 76.0 | 0.0274 |

- Tests/day: mean=100, min=2, max=203
- IPs/day: mean=29

### February 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **29.1 ms** between the best hour (03:00, 29.8 ms) and the worst (02:00, 58.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,450 tests); quietest: 21:00 (3)
- Median RTT: best at 03:00 (29.8 ms), worst at 02:00 (58.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,177 | 42.4 | 77.0 | 0.0568 |
| Tuesday | 1,225 | 44.0 | 79.3 | 0.0526 |
| Wednesday | 1,259 | 44.2 | 76.0 | 0.0573 |
| Thursday | 1,225 | 42.9 | 79.3 | 0.0505 |
| Friday | 1,130 | 44.5 | 76.4 | 0.0466 |
| Saturday | 272 | 42.5 | 87.8 | 0.0426 |
| Sunday | 214 | 40.0 | 85.6 | 0.0305 |

- Tests/day: mean=203, min=1, max=339
- IPs/day: mean=53

### March 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **31.3 ms** between the best hour (05:00, 23.1 ms) and the worst (22:00, 54.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,159 tests); quietest: 23:00 (1)
- Median RTT: best at 05:00 (23.1 ms), worst at 22:00 (54.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,322 | 43.9 | 73.2 | 0.0548 |
| Tuesday | 1,223 | 44.1 | 75.5 | 0.0526 |
| Wednesday | 913 | 44.5 | 70.0 | 0.0553 |
| Thursday | 780 | 44.3 | 75.8 | 0.0597 |
| Friday | 749 | 44.5 | 73.6 | 0.0545 |
| Saturday | 188 | 44.2 | 89.1 | 0.0356 |
| Sunday | 232 | 44.4 | 87.8 | 0.0334 |

- Tests/day: mean=139, min=1, max=418
- IPs/day: mean=36

### April 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

RTT variation across the day is modest (16.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (959 tests); quietest: 05:00 (1)
- Median RTT: best at 12:00 (39.1 ms), worst at 02:00 (55.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 529 | 41.0 | 80.3 | 0.0449 |
| Tuesday | 750 | 41.0 | 78.9 | 0.0493 |
| Wednesday | 965 | 40.9 | 76.6 | 0.0521 |
| Thursday | 997 | 40.8 | 78.5 | 0.0471 |
| Friday | 693 | 40.1 | 76.6 | 0.0470 |
| Saturday | 173 | 42.1 | 89.0 | 0.0296 |
| Sunday | 146 | 41.2 | 89.2 | 0.0304 |

- Tests/day: mean=137, min=9, max=319
- IPs/day: mean=37

### May 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **23.8 ms** between the best hour (21:00, 30.5 ms) and the worst (22:00, 54.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,346 tests); quietest: 02:00 (4)
- Median RTT: best at 21:00 (30.5 ms), worst at 22:00 (54.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,080 | 38.6 | 75.9 | 0.0562 |
| Tuesday | 1,109 | 39.9 | 77.2 | 0.0510 |
| Wednesday | 1,106 | 40.0 | 74.2 | 0.0552 |
| Thursday | 986 | 38.7 | 79.0 | 0.0454 |
| Friday | 972 | 38.9 | 74.2 | 0.0501 |
| Saturday | 243 | 38.1 | 84.1 | 0.0357 |
| Sunday | 233 | 39.0 | 84.9 | 0.0370 |

- Tests/day: mean=164, min=1, max=325
- IPs/day: mean=48

### June 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **59.2 ms** between the best hour (02:00, 16.3 ms) and the worst (21:00, 75.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (645 tests); quietest: 02:00 (1)
- Median RTT: best at 02:00 (16.3 ms), worst at 21:00 (75.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 609 | 48.0 | 87.4 | 0.0440 |
| Tuesday | 685 | 47.9 | 86.9 | 0.0423 |
| Wednesday | 651 | 41.7 | 87.5 | 0.0395 |
| Thursday | 447 | 42.7 | 88.3 | 0.0425 |
| Friday | 504 | 49.0 | 87.3 | 0.0407 |
| Saturday | 129 | 52.4 | 88.1 | 0.0337 |
| Sunday | 125 | 52.0 | 79.0 | 0.0343 |

- Tests/day: mean=93, min=1, max=199
- IPs/day: mean=31

### July 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **25.1 ms** between the best hour (23:00, 42.2 ms) and the worst (21:00, 67.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (535 tests); quietest: 01:00 (1)
- Median RTT: best at 23:00 (42.2 ms), worst at 21:00 (67.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 557 | 56.8 | 87.5 | 0.0445 |
| Tuesday | 577 | 55.3 | 87.8 | 0.0430 |
| Wednesday | 627 | 56.9 | 87.0 | 0.0431 |
| Thursday | 578 | 55.8 | 87.3 | 0.0449 |
| Friday | 538 | 55.4 | 87.3 | 0.0444 |
| Saturday | 136 | 60.0 | 80.6 | 0.0548 |
| Sunday | 126 | 59.9 | 80.2 | 0.0503 |

- Tests/day: mean=95, min=6, max=221
- IPs/day: mean=30

### August 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **36.0 ms** between the best hour (05:00, 41.8 ms) and the worst (23:00, 77.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (572 tests); quietest: 01:00 (1)
- Median RTT: best at 05:00 (41.8 ms), worst at 23:00 (77.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 748 | 55.1 | 85.4 | 0.0441 |
| Tuesday | 608 | 55.0 | 85.0 | 0.0458 |
| Wednesday | 583 | 55.0 | 84.4 | 0.0456 |
| Thursday | 463 | 56.8 | 85.9 | 0.0464 |
| Friday | 553 | 54.9 | 86.2 | 0.0442 |
| Saturday | 164 | 58.8 | 81.0 | 0.0624 |
| Sunday | 155 | 57.6 | 75.6 | 0.0547 |

- Tests/day: mean=86, min=2, max=187
- IPs/day: mean=29

### September 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **40.4 ms** between the best hour (04:00, 31.4 ms) and the worst (23:00, 71.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,438 tests); quietest: 04:00 (1)
- Median RTT: best at 04:00 (31.4 ms), worst at 23:00 (71.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 976 | 55.2 | 80.3 | 0.0517 |
| Tuesday | 1,149 | 56.2 | 81.4 | 0.0517 |
| Wednesday | 1,217 | 55.7 | 80.1 | 0.0512 |
| Thursday | 962 | 55.3 | 81.8 | 0.0529 |
| Friday | 908 | 54.3 | 82.9 | 0.0489 |
| Saturday | 128 | 59.8 | 81.5 | 0.0520 |
| Sunday | 141 | 55.4 | 80.1 | 0.0386 |

- Tests/day: mean=177, min=2, max=261
- IPs/day: mean=53

### October 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **24.5 ms** between the best hour (23:00, 40.0 ms) and the worst (06:00, 64.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,231 tests); quietest: 23:00 (2)
- Median RTT: best at 23:00 (40.0 ms), worst at 06:00 (64.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 783 | 56.9 | 81.6 | 0.0542 |
| Tuesday | 796 | 56.8 | 78.7 | 0.0522 |
| Wednesday | 793 | 55.7 | 79.2 | 0.0499 |
| Thursday | 972 | 55.9 | 78.5 | 0.0530 |
| Friday | 950 | 57.6 | 76.5 | 0.0513 |
| Saturday | 160 | 60.0 | 73.5 | 0.0561 |
| Sunday | 138 | 60.0 | 61.8 | 0.0335 |

- Tests/day: mean=118, min=1, max=278
- IPs/day: mean=38

### November 2026

_Day-of-week and hour-of-day are in local time (Europe/Chisinau)._

There is a pronounced diurnal RTT swing of **44.1 ms** between the best hour (04:00, 24.6 ms) and the worst (01:00, 68.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,290 tests); quietest: 01:00 (1)
- Median RTT: best at 04:00 (24.6 ms), worst at 01:00 (68.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,057 | 54.6 | 80.6 | 0.0576 |
| Tuesday | 835 | 54.7 | 80.0 | 0.0563 |
| Wednesday | 905 | 54.9 | 75.5 | 0.0589 |
| Thursday | 805 | 55.4 | 78.5 | 0.0547 |
| Friday | 789 | 54.8 | 77.8 | 0.0642 |
| Saturday | 149 | 56.2 | 76.8 | 0.0657 |
| Sunday | 143 | 55.6 | 79.0 | 0.0526 |

- Tests/day: mean=151, min=4, max=240
- IPs/day: mean=51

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

Reachability stands at 92.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 15 |
| sof01 (Sofia) | 91.5% | 908 |
| sof02 (Sofia) | 90.7% | 985 |
| waw02 (Warsaw) | 99.2% | 263 |

The median detour ratio $\rho = 2.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.61, median=2.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 1.46 | 1.45 | 15 |
| sof01 (Sofia) | 1.88 | 1.20 | 908 |
| sof02 (Sofia) | 2.98 | 3.26 | 985 |
| waw02 (Warsaw) | 3.81 | 3.68 | 263 |

Path stability is moderate: 79.5% of flows use a single AS path, with an average of 1.24 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 83
- Mean distinct AS paths per flow: 1.24
- Flows with a single stable path: 79.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 2,171 measurements have a reverse traceroute (0.2%)

### December 2025

Reachability stands at 88.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 88.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 75 |
| sof01 (Sofia) | 86.0% | 1,564 |
| sof02 (Sofia) | 87.0% | 1,640 |
| waw02 (Warsaw) | 100.0% | 427 |

The median detour ratio $\rho = 2.18$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.43, median=2.18
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 2.32 | 1.59 | 75 |
| sof01 (Sofia) | 1.68 | 1.18 | 1,564 |
| sof02 (Sofia) | 2.78 | 3.21 | 1,640 |
| waw02 (Warsaw) | 3.81 | 3.68 | 427 |

Path stability is moderate: 77.8% of flows use a single AS path, with an average of 1.22 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 108
- Mean distinct AS paths per flow: 1.22
- Flows with a single stable path: 77.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 22 / 3,706 measurements have a reverse traceroute (0.6%)

### January 2026

Reachability stands at 89.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 83.4% | 163 |
| sof01 (Sofia) | 87.3% | 1,398 |
| sof02 (Sofia) | 88.6% | 1,373 |
| waw02 (Warsaw) | 100.0% | 352 |

The median detour ratio $\rho = 1.45$ indicates moderate routing inefficiency. Typical paths are about 45\% longer than the geographic optimum.

The mean is $\rho = 2.38$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.38, median=1.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 3.29 | 1.61 | 163 |
| sof01 (Sofia) | 1.99 | 1.26 | 1,398 |
| sof02 (Sofia) | 2.41 | 3.17 | 1,373 |
| waw02 (Warsaw) | 3.34 | 3.68 | 352 |

Path stability is moderate: 63.7% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 135
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 63.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 19 / 3,286 measurements have a reverse traceroute (0.6%)

### February 2026

Reachability stands at 85.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 85.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 92.6% | 202 |
| sof01 (Sofia) | 83.0% | 2,798 |
| sof02 (Sofia) | 82.9% | 2,785 |
| waw02 (Warsaw) | 99.6% | 717 |

The median detour ratio $\rho = 3.01$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.65, median=3.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 3.01 | 1.61 | 202 |
| sof01 (Sofia) | 2.37 | 1.26 | 2,798 |
| sof02 (Sofia) | 2.65 | 3.17 | 2,785 |
| waw02 (Warsaw) | 3.64 | 3.68 | 717 |

Path stability is high: 83.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 204
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 83.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 6,502 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability stands at 86.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 86.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 71.2% | 170 |
| sof01 (Sofia) | 85.5% | 2,356 |
| sof02 (Sofia) | 85.3% | 2,295 |
| waw02 (Warsaw) | 100.0% | 586 |

The median detour ratio $\rho = 3.17$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.64, median=3.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 1.54 | 1.45 | 170 |
| sof01 (Sofia) | 2.40 | 1.23 | 2,356 |
| sof02 (Sofia) | 2.70 | 3.17 | 2,295 |
| waw02 (Warsaw) | 3.70 | 3.68 | 586 |

Path stability is high: 84.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 181
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 84.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 5,407 measurements have a reverse traceroute (0.1%)

### April 2026

Reachability stands at 87.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 87.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 48.3% | 87 |
| sof01 (Sofia) | 87.1% | 1,894 |
| sof02 (Sofia) | 86.7% | 1,941 |
| waw02 (Warsaw) | 100.0% | 331 |

The median detour ratio $\rho = 2.56$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.57, median=2.56
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 3.03 | 3.55 | 87 |
| sof01 (Sofia) | 2.44 | 1.22 | 1,894 |
| sof02 (Sofia) | 2.57 | 3.17 | 1,941 |
| waw02 (Warsaw) | 3.15 | 3.48 | 331 |

Path stability is moderate: 66.9% of flows use a single AS path, with an average of 1.41 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 172
- Mean distinct AS paths per flow: 1.41
- Flows with a single stable path: 66.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 15 / 4,253 measurements have a reverse traceroute (0.4%)

### May 2026

Reachability stands at 85.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 85.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 94.4% | 197 |
| sof01 (Sofia) | 80.6% | 2,407 |
| sof02 (Sofia) | 86.1% | 2,523 |
| waw02 (Warsaw) | 100.0% | 602 |

The median detour ratio $\rho = 1.39$ indicates moderate routing inefficiency. Typical paths are about 39\% longer than the geographic optimum.

The mean is $\rho = 5.55$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.55, median=1.39
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 12.34 | 2.24 | 197 |
| sof01 (Sofia) | 9.37 | 1.36 | 2,407 |
| sof02 (Sofia) | 1.99 | 1.23 | 2,523 |
| waw02 (Warsaw) | 2.96 | 3.48 | 602 |

Path stability is low: only 44.3% of flows consistently use the same AS path, averaging 1.68 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 194
- Mean distinct AS paths per flow: 1.68
- Flows with a single stable path: 44.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 41 / 5,729 measurements have a reverse traceroute (0.7%)

### June 2026

Reachability stands at 87.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 87.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 88 |
| sof01 (Sofia) | 82.0% | 1,357 |
| sof02 (Sofia) | 88.5% | 1,434 |
| waw02 (Warsaw) | 100.0% | 271 |

The median detour ratio $\rho = 3.34$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.63$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.63, median=3.34
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 2.71 | 1.86 | 88 |
| sof01 (Sofia) | 8.63 | 1.38 | 1,357 |
| sof02 (Sofia) | 3.50 | 4.39 | 1,434 |
| waw02 (Warsaw) | 2.85 | 3.48 | 271 |

Path stability is moderate: 64.8% of flows use a single AS path, with an average of 1.39 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 122
- Mean distinct AS paths per flow: 1.39
- Flows with a single stable path: 64.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 22 / 3,150 measurements have a reverse traceroute (0.7%)

### July 2026

Reachability stands at 87.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 87.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 100 |
| sof01 (Sofia) | 80.2% | 1,324 |
| sof02 (Sofia) | 90.9% | 1,364 |
| waw02 (Warsaw) | 100.0% | 16 |
| waw03 | 100.0% | 335 |

The median detour ratio $\rho = 4.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.21, median=4.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 3.22 | 4.22 | 100 |
| sof01 (Sofia) | 8.49 | 5.04 | 1,324 |
| sof02 (Sofia) | 5.04 | 4.58 | 1,364 |
| waw02 (Warsaw) | 3.32 | 3.68 | 16 |
| waw03 | 3.01 | 3.62 | 335 |

Path stability is high: 92.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 106
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 92.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 28 / 3,139 measurements have a reverse traceroute (0.9%)

### August 2026

Reachability is high at 98.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 78 |
| sof01 (Sofia) | 98.2% | 1,465 |
| sof02 (Sofia) | 98.8% | 1,363 |
| waw03 | 100.0% | 368 |

The median detour ratio $\rho = 4.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.22, median=4.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 1.63 | 1.50 | 78 |
| sof01 (Sofia) | 4.24 | 5.17 | 1,465 |
| sof02 (Sofia) | 4.63 | 4.59 | 1,363 |
| waw03 | 3.24 | 4.06 | 368 |

Path stability is high: 92.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 137
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 49 / 3,274 measurements have a reverse traceroute (1.5%)

### September 2026

Reachability stands at 94.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 94.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 99.5% | 184 |
| sof01 (Sofia) | 93.6% | 2,344 |
| sof02 (Sofia) | 93.7% | 2,332 |
| waw03 | 99.5% | 621 |

The median detour ratio $\rho = 5.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.87, median=5.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 2.53 | 1.51 | 184 |
| sof01 (Sofia) | 4.81 | 5.17 | 2,344 |
| sof02 (Sofia) | 5.41 | 6.83 | 2,332 |
| waw03 | 3.77 | 4.13 | 621 |

Path stability is high: 87.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 169
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 87.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 102 / 5,481 measurements have a reverse traceroute (1.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.5, reverse: 2.5

### October 2026

Reachability stands at 89.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 167 |
| sof01 (Sofia) | 87.9% | 1,926 |
| sof02 (Sofia) | 87.9% | 1,939 |
| waw03 | 100.0% | 560 |

The median detour ratio $\rho = 5.13$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.44, median=5.13
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 2.73 | 1.49 | 167 |
| sof01 (Sofia) | 7.44 | 5.18 | 1,926 |
| sof02 (Sofia) | 6.61 | 6.80 | 1,939 |
| waw03 | 3.55 | 4.13 | 560 |

Path stability is high: 90.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 169
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 90.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 87 / 4,592 measurements have a reverse traceroute (1.9%)

### November 2026

Reachability is high at 96.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 (Belgrade) | 100.0% | 168 |
| sof01 (Sofia) | 96.2% | 1,973 |
| sof02 (Sofia) | 96.2% | 2,061 |
| waw03 | 100.0% | 481 |

The median detour ratio $\rho = 4.58$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.42, median=4.58
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 (Belgrade) | 2.61 | 1.59 | 168 |
| sof01 (Sofia) | 4.02 | 5.10 | 1,973 |
| sof02 (Sofia) | 5.19 | 6.37 | 2,061 |
| waw03 | 3.37 | 4.13 | 481 |

Path stability is high: 96.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 165
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 92 / 4,683 measurements have a reverse traceroute (2.0%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### November 2025

The single largest RTT contributor is **AS8926**, adding a mean of **11.7 ms** per traceroute (32.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 11.7 | 10.8 | 32.2% | 1,088 |
| [AS1299](https://asrank.caida.org/asns/1299) | 110.0 | 41.1 | 222.6% | 979 |
| [AS174](https://asrank.caida.org/asns/174) | 25.1 | 24.7 | 76.6% | 918 |
| [AS31252](https://asrank.caida.org/asns/31252) | 15.4 | 7.0 | 29.9% | 845 |
| [AS3257](https://asrank.caida.org/asns/3257) | 15.0 | 9.1 | 35.0% | 770 |
| [AS15169](https://asrank.caida.org/asns/15169) | 45.8 | 46.2 | 73.9% | 263 |
| [AS3356](https://asrank.caida.org/asns/3356) | 31.9 | 35.0 | 94.8% | 164 |
| [AS41221](https://asrank.caida.org/asns/41221) | 3.8 | 1.2 | 12.9% | 156 |
| [AS28917](https://asrank.caida.org/asns/28917) | 13.5 | 13.4 | 22.2% | 87 |
| [AS5405](https://asrank.caida.org/asns/5405) | 36546.8 | 59373.9 | 70371.6% | 77 |

By country, **MD** contributes the most to RTT with a mean of 4.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 4.0 | 0.0 | 9,762 |
| RO | 8.6 | 7.5 | 2,150 |
| BG | 14.9 | 15.7 | 1,957 |
| AT | 3097.4 | 13.8 | 911 |
| DE | 99.5 | 20.2 | 889 |
| PL | 10.6 | 10.1 | 217 |
| UA | 6.1 | 1.2 | 174 |
| TR | 5.5 | 1.2 | 161 |

### December 2025

The single largest RTT contributor is **AS31252**, adding a mean of **13.8 ms** per traceroute (28.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | 13.8 | 6.5 | 28.2% | 1,661 |
| [AS1299](https://asrank.caida.org/asns/1299) | 36.6 | 41.0 | 81.6% | 1,651 |
| [AS8926](https://asrank.caida.org/asns/8926) | 11.0 | 9.3 | 31.3% | 1,378 |
| [AS174](https://asrank.caida.org/asns/174) | 23.6 | 23.7 | 72.3% | 1,321 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.5 | 9.0 | 25.3% | 1,306 |
| [AS3356](https://asrank.caida.org/asns/3356) | 36.1 | 39.4 | 95.3% | 585 |
| [AS15169](https://asrank.caida.org/asns/15169) | 39.6 | 46.8 | 63.7% | 427 |
| [AS62013](https://asrank.caida.org/asns/62013) | 4.5 | 3.2 | 9.9% | 146 |
| [AS41221](https://asrank.caida.org/asns/41221) | 4.3 | 1.3 | 15.6% | 105 |
| [AS9002](https://asrank.caida.org/asns/9002) | 34.4 | 41.2 | 78.9% | 104 |

By country, **MD** contributes the most to RTT with a mean of 3.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 3.7 | 0.0 | 15,812 |
| RO | 8.8 | 7.6 | 4,441 |
| BG | 14.2 | 15.7 | 3,510 |
| AT | 12.9 | 14.7 | 1,302 |
| DE | 22.1 | 20.2 | 897 |
| PL | 8.1 | 0.8 | 277 |
| RS | 16.5 | 16.4 | 148 |
| SE | 3.5 | 0.0 | 146 |

### January 2026

The single largest RTT contributor is **AS31252**, adding a mean of **14.2 ms** per traceroute (32.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS31252](https://asrank.caida.org/asns/31252) | 14.2 | 6.4 | 32.3% | 1,447 |
| [AS1299](https://asrank.caida.org/asns/1299) | 32.8 | 33.6 | 79.0% | 1,385 |
| [AS3257](https://asrank.caida.org/asns/3257) | 14.8 | 9.1 | 32.7% | 1,351 |
| [AS174](https://asrank.caida.org/asns/174) | 16.4 | 12.3 | 53.8% | 1,227 |
| [AS8926](https://asrank.caida.org/asns/8926) | 10.0 | 4.9 | 28.1% | 1,217 |
| [AS3356](https://asrank.caida.org/asns/3356) | 35.5 | 35.7 | 107.6% | 492 |
| [AS15169](https://asrank.caida.org/asns/15169) | 42.3 | 46.0 | 72.2% | 352 |
| [AS28917](https://asrank.caida.org/asns/28917) | 26.6 | 25.8 | 40.7% | 179 |
| [AS13004](https://asrank.caida.org/asns/13004) | 11.9 | 5.2 | 23.3% | 161 |
| [AS41221](https://asrank.caida.org/asns/41221) | 3.3 | 0.3 | 7.0% | 141 |

By country, **MD** contributes the most to RTT with a mean of 3.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 3.2 | 0.0 | 13,977 |
| RO | 8.3 | 7.7 | 3,863 |
| BG | 15.5 | 15.7 | 3,254 |
| AT | 12.6 | 14.7 | 967 |
| DE | 22.6 | 20.1 | 628 |
| LT | 6.5 | 0.0 | 486 |
| SE | 4.2 | 5.7 | 357 |
| RS | 10.8 | 7.2 | 342 |

### February 2026

The single largest RTT contributor is **AS8926**, adding a mean of **9.3 ms** per traceroute (24.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 9.3 | 4.8 | 24.3% | 3,107 |
| [AS1299](https://asrank.caida.org/asns/1299) | 35.1 | 39.6 | 81.3% | 2,797 |
| [AS3257](https://asrank.caida.org/asns/3257) | 19.9 | 9.2 | 42.4% | 2,723 |
| [AS174](https://asrank.caida.org/asns/174) | 19.1 | 17.4 | 61.5% | 2,532 |
| [AS31252](https://asrank.caida.org/asns/31252) | 12.5 | 5.3 | 24.4% | 2,035 |
| [AS15169](https://asrank.caida.org/asns/15169) | 48.3 | 46.3 | 78.6% | 717 |
| [AS3356](https://asrank.caida.org/asns/3356) | 38.2 | 39.1 | 112.6% | 494 |
| [AS28917](https://asrank.caida.org/asns/28917) | 25.0 | 24.8 | 38.2% | 487 |
| [AS9002](https://asrank.caida.org/asns/9002) | 9.1 | 4.5 | 20.7% | 287 |
| [AS13004](https://asrank.caida.org/asns/13004) | 12.1 | 4.4 | 23.4% | 202 |

By country, **MD** contributes the most to RTT with a mean of 3.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 3.0 | 0.0 | 25,977 |
| RO | 8.5 | 7.2 | 6,401 |
| BG | 17.1 | 15.9 | 6,100 |
| AT | 12.5 | 14.1 | 2,375 |
| DE | 21.6 | 20.0 | 1,789 |
| LT | 6.0 | 0.0 | 1,376 |
| SE | 4.4 | 6.1 | 968 |
| UA | 7.1 | 1.2 | 564 |

### March 2026

The single largest RTT contributor is **AS8926**, adding a mean of **10.2 ms** per traceroute (25.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 10.2 | 6.6 | 25.6% | 2,728 |
| [AS3257](https://asrank.caida.org/asns/3257) | 47.1 | 9.2 | 123.7% | 2,340 |
| [AS1299](https://asrank.caida.org/asns/1299) | 36.6 | 41.4 | 85.3% | 2,302 |
| [AS174](https://asrank.caida.org/asns/174) | 22.5 | 28.2 | 64.6% | 2,135 |
| [AS31252](https://asrank.caida.org/asns/31252) | 15.0 | 5.2 | 28.2% | 1,875 |
| [AS15169](https://asrank.caida.org/asns/15169) | 51.6 | 47.9 | 82.2% | 586 |
| [AS28917](https://asrank.caida.org/asns/28917) | 21.4 | 21.9 | 31.8% | 509 |
| [AS3356](https://asrank.caida.org/asns/3356) | 41.4 | 40.8 | 132.2% | 272 |
| [AS9002](https://asrank.caida.org/asns/9002) | 3.3 | 1.2 | 8.7% | 218 |
| [AS13004](https://asrank.caida.org/asns/13004) | 4.9 | 4.2 | 13.3% | 170 |

By country, **MD** contributes the most to RTT with a mean of 3.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 3.9 | 0.0 | 23,168 |
| RO | 8.2 | 7.2 | 5,090 |
| BG | 29.9 | 16.1 | 4,928 |
| AT | 12.8 | 14.4 | 2,227 |
| DE | 25.1 | 25.7 | 1,358 |
| LT | 4.9 | 0.0 | 1,059 |
| SE | 3.8 | 4.2 | 1,014 |
| UA | 7.6 | 1.4 | 689 |

### April 2026

The single largest RTT contributor is **AS8926**, adding a mean of **9.9 ms** per traceroute (24.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 9.9 | 4.8 | 24.9% | 2,264 |
| [AS1299](https://asrank.caida.org/asns/1299) | 34.4 | 39.5 | 83.3% | 1,950 |
| [AS3257](https://asrank.caida.org/asns/3257) | 22.9 | 9.1 | 47.1% | 1,839 |
| [AS174](https://asrank.caida.org/asns/174) | 19.6 | 16.6 | 62.4% | 1,798 |
| [AS31252](https://asrank.caida.org/asns/31252) | 11.1 | 4.4 | 23.7% | 1,310 |
| [AS28917](https://asrank.caida.org/asns/28917) | 18.3 | 17.0 | 27.6% | 448 |
| [AS15169](https://asrank.caida.org/asns/15169) | 44.8 | 47.9 | 80.6% | 328 |
| [AS9002](https://asrank.caida.org/asns/9002) | 4.7 | 1.6 | 11.4% | 190 |
| [AS5405](https://asrank.caida.org/asns/5405) | 18.6 | 14.6 | 46.5% | 189 |
| [AS3356](https://asrank.caida.org/asns/3356) | 39.5 | 39.7 | 124.1% | 182 |

By country, **MD** contributes the most to RTT with a mean of 3.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 3.1 | 0.0 | 18,031 |
| RO | 7.9 | 7.2 | 4,134 |
| BG | 17.6 | 16.0 | 4,122 |
| AT | 9.6 | 10.7 | 2,269 |
| DE | 18.2 | 20.1 | 1,035 |
| SE | 4.0 | 0.5 | 895 |
| UA | 7.6 | 4.4 | 841 |
| PL | 4.0 | 0.0 | 467 |

### May 2026

The single largest RTT contributor is **AS8926**, adding a mean of **9.3 ms** per traceroute (25.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 9.3 | 4.5 | 25.1% | 2,851 |
| [AS174](https://asrank.caida.org/asns/174) | 18.0 | 15.0 | 57.2% | 2,806 |
| [AS1299](https://asrank.caida.org/asns/1299) | 29.1 | 21.2 | 76.2% | 2,546 |
| [AS3257](https://asrank.caida.org/asns/3257) | 38.2 | 27.5 | 58.3% | 2,112 |
| [AS31252](https://asrank.caida.org/asns/31252) | 14.2 | 4.8 | 28.2% | 1,661 |
| [AS15169](https://asrank.caida.org/asns/15169) | 42.3 | 47.8 | 81.3% | 601 |
| [AS28917](https://asrank.caida.org/asns/28917) | 15.4 | 17.2 | 27.5% | 488 |
| [AS5405](https://asrank.caida.org/asns/5405) | 43.3 | 28.8 | 39.1% | 355 |
| [AS13004](https://asrank.caida.org/asns/13004) | 11.2 | 7.0 | 24.0% | 197 |
| [AS62013](https://asrank.caida.org/asns/62013) | 1.3 | 1.2 | 5.8% | 190 |

By country, **MD** contributes the most to RTT with a mean of 4.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 4.5 | 0.0 | 23,799 |
| RO | 8.4 | 7.2 | 5,459 |
| BG | 21.5 | 19.5 | 4,657 |
| DE | 16.5 | 3.9 | 2,587 |
| UA | 6.5 | 0.4 | 1,891 |
| AT | 9.6 | 10.7 | 1,867 |
| US | 13.6 | 0.8 | 1,296 |
| GB | 2.1 | 0.0 | 972 |

### June 2026

The single largest RTT contributor is **AS8926**, adding a mean of **10.8 ms** per traceroute (27.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 10.8 | 8.7 | 27.4% | 1,601 |
| [AS1299](https://asrank.caida.org/asns/1299) | 41.9 | 44.1 | 86.0% | 1,445 |
| [AS3257](https://asrank.caida.org/asns/3257) | 29.3 | 8.8 | 53.1% | 1,413 |
| [AS5405](https://asrank.caida.org/asns/5405) | 22.6 | 28.4 | 48.7% | 1,032 |
| [AS31252](https://asrank.caida.org/asns/31252) | 10.3 | 4.9 | 21.4% | 974 |
| [AS174](https://asrank.caida.org/asns/174) | 20.1 | 16.8 | 63.5% | 823 |
| [AS28917](https://asrank.caida.org/asns/28917) | 15.5 | 14.8 | 26.4% | 373 |
| [AS15169](https://asrank.caida.org/asns/15169) | 37.0 | 45.9 | 78.0% | 271 |
| [AS9002](https://asrank.caida.org/asns/9002) | 5.0 | 3.4 | 10.4% | 161 |
| [AS62013](https://asrank.caida.org/asns/62013) | 2.2 | 1.4 | 9.9% | 105 |

By country, **MD** contributes the most to RTT with a mean of 2.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 2.9 | 0.0 | 12,165 |
| BG | 15.8 | 15.6 | 3,943 |
| AT | 2.3 | 0.0 | 3,939 |
| RO | 9.5 | 7.1 | 3,254 |
| DE | 12.4 | 1.1 | 3,016 |
| UA | 7.1 | 0.7 | 1,117 |
| HU | 0.3 | 0.0 | 477 |
| US | 4.5 | 0.7 | 465 |

### July 2026

The single largest RTT contributor is **AS8926**, adding a mean of **11.2 ms** per traceroute (26.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 11.2 | 10.6 | 26.3% | 1,591 |
| [AS3257](https://asrank.caida.org/asns/3257) | 34.8 | 31.5 | 62.2% | 1,517 |
| [AS1299](https://asrank.caida.org/asns/1299) | 55.9 | 65.0 | 104.3% | 1,361 |
| [AS5405](https://asrank.caida.org/asns/5405) | 21.0 | 17.8 | 34.8% | 1,041 |
| [AS31252](https://asrank.caida.org/asns/31252) | 7.8 | 5.0 | 14.5% | 1,002 |
| [AS174](https://asrank.caida.org/asns/174) | 24.4 | 26.1 | 80.2% | 578 |
| [AS28917](https://asrank.caida.org/asns/28917) | 12.4 | 11.8 | 20.4% | 472 |
| [AS15169](https://asrank.caida.org/asns/15169) | 35.7 | 45.5 | 67.8% | 351 |
| [AS9002](https://asrank.caida.org/asns/9002) | 6.1 | 6.4 | 12.4% | 178 |
| [AS62013](https://asrank.caida.org/asns/62013) | 1.2 | 0.8 | 5.2% | 130 |

By country, **MD** contributes the most to RTT with a mean of 3.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 3.0 | 0.0 | 11,698 |
| DE | 9.2 | 0.0 | 5,500 |
| AT | 1.4 | 0.0 | 4,366 |
| RO | 9.4 | 7.3 | 2,892 |
| BG | 30.8 | 27.6 | 2,772 |
| UA | 5.5 | 1.6 | 1,369 |
| US | 4.0 | 0.8 | 318 |
| PL | 5.4 | 0.9 | 233 |

### August 2026

The single largest RTT contributor is **AS8926**, adding a mean of **18.3 ms** per traceroute (41.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 18.3 | 14.1 | 41.7% | 1,787 |
| [AS3257](https://asrank.caida.org/asns/3257) | 28.4 | 27.5 | 47.1% | 1,220 |
| [AS31252](https://asrank.caida.org/asns/31252) | 19.8 | 13.2 | 34.1% | 1,215 |
| [AS5405](https://asrank.caida.org/asns/5405) | 26.1 | 25.9 | 44.2% | 1,068 |
| [AS1299](https://asrank.caida.org/asns/1299) | 51.1 | 43.1 | 89.7% | 1,013 |
| [AS174](https://asrank.caida.org/asns/174) | 36.8 | 38.8 | 114.6% | 718 |
| [AS28917](https://asrank.caida.org/asns/28917) | 32.8 | 34.8 | 54.5% | 564 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.2 | 1.0 | 15.3% | 210 |
| [AS51056](https://asrank.caida.org/asns/51056) | 1.3 | 0.0 | 2.1% | 173 |
| [AS9002](https://asrank.caida.org/asns/9002) | 27.8 | 26.6 | 57.6% | 148 |

By country, **MD** contributes the most to RTT with a mean of 6.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 6.5 | 1.3 | 13,400 |
| DE | 6.6 | 0.0 | 5,486 |
| AT | 14.0 | 0.1 | 3,308 |
| RO | 9.1 | 1.4 | 3,175 |
| UA | 14.8 | 13.6 | 1,359 |
| PL | 4.6 | 0.7 | 522 |
| SE | 36.8 | 38.5 | 417 |
| BG | 24.3 | 42.9 | 146 |

### September 2026

The single largest RTT contributor is **AS8926**, adding a mean of **14.6 ms** per traceroute (33.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 14.6 | 11.6 | 33.8% | 3,136 |
| [AS3257](https://asrank.caida.org/asns/3257) | 31.4 | 29.6 | 54.6% | 2,303 |
| [AS1299](https://asrank.caida.org/asns/1299) | 50.1 | 45.5 | 90.2% | 1,957 |
| [AS31252](https://asrank.caida.org/asns/31252) | 18.3 | 11.1 | 35.9% | 1,754 |
| [AS5405](https://asrank.caida.org/asns/5405) | 23.1 | 25.0 | 38.3% | 1,572 |
| [AS174](https://asrank.caida.org/asns/174) | 30.9 | 31.3 | 94.4% | 1,333 |
| [AS28917](https://asrank.caida.org/asns/28917) | 23.4 | 22.8 | 38.2% | 963 |
| [AS15169](https://asrank.caida.org/asns/15169) | 35.7 | 45.9 | 59.7% | 476 |
| [AS9002](https://asrank.caida.org/asns/9002) | 16.8 | 13.9 | 35.0% | 295 |
| [AS62013](https://asrank.caida.org/asns/62013) | 1.3 | 0.9 | 2.8% | 187 |

By country, **MD** contributes the most to RTT with a mean of 5.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 5.6 | 0.4 | 22,013 |
| DE | 8.5 | 0.1 | 8,468 |
| RO | 9.2 | 7.8 | 5,361 |
| AT | 4.1 | 0.0 | 4,090 |
| BG | 26.8 | 27.6 | 3,099 |
| UA | 14.2 | 12.0 | 1,406 |
| SE | 24.6 | 35.1 | 1,072 |
| PL | 6.7 | 4.8 | 811 |

### October 2026

The single largest RTT contributor is **AS8926**, adding a mean of **9.2 ms** per traceroute (20.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 9.2 | 4.4 | 20.6% | 2,556 |
| [AS3257](https://asrank.caida.org/asns/3257) | 33.5 | 31.3 | 59.4% | 2,167 |
| [AS1299](https://asrank.caida.org/asns/1299) | 51.5 | 64.6 | 92.2% | 1,923 |
| [AS31252](https://asrank.caida.org/asns/31252) | 9.5 | 5.3 | 18.1% | 1,324 |
| [AS5405](https://asrank.caida.org/asns/5405) | 20.6 | 23.5 | 33.6% | 1,323 |
| [AS174](https://asrank.caida.org/asns/174) | 24.0 | 22.7 | 71.1% | 1,073 |
| [AS28917](https://asrank.caida.org/asns/28917) | 14.5 | 13.3 | 23.4% | 745 |
| [AS15169](https://asrank.caida.org/asns/15169) | 44.4 | 47.2 | 76.0% | 548 |
| [AS9002](https://asrank.caida.org/asns/9002) | 6.7 | 4.8 | 12.6% | 261 |
| [AS13004](https://asrank.caida.org/asns/13004) | 12.7 | 5.4 | 33.3% | 165 |

By country, **MD** contributes the most to RTT with a mean of 2.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 2.9 | 0.0 | 17,753 |
| DE | 10.3 | 0.1 | 6,636 |
| BG | 25.8 | 26.8 | 4,368 |
| RO | 9.6 | 8.1 | 4,175 |
| AT | 2.6 | 0.0 | 3,356 |
| UA | 8.7 | 9.9 | 1,527 |
| TR | 0.2 | 0.0 | 840 |
| RU | 5.5 | 0.1 | 539 |

### November 2026

The single largest RTT contributor is **AS8926**, adding a mean of **14.6 ms** per traceroute (32.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8926](https://asrank.caida.org/asns/8926) | 14.6 | 8.1 | 32.3% | 2,611 |
| [AS31252](https://asrank.caida.org/asns/31252) | 20.5 | 12.1 | 38.0% | 1,629 |
| [AS3257](https://asrank.caida.org/asns/3257) | 27.2 | 27.4 | 44.9% | 1,522 |
| [AS1299](https://asrank.caida.org/asns/1299) | 50.2 | 43.0 | 85.3% | 1,423 |
| [AS5405](https://asrank.caida.org/asns/5405) | 25.2 | 25.1 | 42.9% | 1,359 |
| [AS174](https://asrank.caida.org/asns/174) | 35.9 | 37.9 | 101.8% | 1,253 |
| [AS28917](https://asrank.caida.org/asns/28917) | 33.1 | 35.8 | 52.6% | 687 |
| [AS15169](https://asrank.caida.org/asns/15169) | 18.6 | 19.3 | 37.6% | 277 |
| [AS9002](https://asrank.caida.org/asns/9002) | 29.3 | 28.4 | 58.3% | 212 |
| [AS8772](https://asrank.caida.org/asns/8772) | 23.9 | 22.6 | 60.5% | 160 |

By country, **MD** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MD | 5.2 | 1.4 | 17,899 |
| DE | 6.6 | 0.0 | 6,554 |
| RO | 9.5 | 7.1 | 4,504 |
| AT | 5.8 | 0.0 | 3,428 |
| UA | 17.2 | 16.0 | 1,808 |
| SE | 39.7 | 42.8 | 1,116 |
| BG | 38.1 | 46.6 | 416 |
| HU | 32.1 | 42.8 | 322 |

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

