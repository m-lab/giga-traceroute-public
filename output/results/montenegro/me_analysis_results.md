# Montenegro School Traceroute Analysis Results

**Country:** Montenegro (ME)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 653 | 5,865 | 19,820 | 20,946 | 18,594 | 15,077 | 10,372 | 3,432 | 4,645 | 13,190 | 12,851 | 12,744 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 653 (100.0%) | 5,865 (100.0%) | 19,820 (100.0%) | 20,946 (100.0%) | 18,594 (100.0%) | 15,077 (100.0%) | 10,372 (100.0%) | 3,432 (100.0%) | 4,645 (100.0%) | 13,190 (100.0%) | 12,851 (100.0%) | 12,744 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 653 | 5,865 | 19,820 | 20,946 | 18,594 | 15,077 | 10,372 | 3,432 | 4,645 | 13,190 | 12,851 | 12,744 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 502 | 1,117 | 1,137 | 1,083 | 921 | 894 | 433 | 526 | 1,051 | 1,026 | 890 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 349 | 1,040 | 1,053 | 889 | 770 | 434 | 50 | 240 | 807 | 685 | 709 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 5 | 3 | 0 | 2 | 0 | 0 | 15 | 22 | 46 | 65 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 321 | 221 | 224 | 343 | 183 | 503 | 297 | 405 | 315 | 183 | 230 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2025-12-12 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

709 school tests (5.6%) in November 2026 are from schools GIGA lists in Montenegro that geolocation places elsewhere (HR 657, BA 52). They are counted here.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **April 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-04, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **May 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-05, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **June 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-06, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **July 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-07, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **September 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-09, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **October 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-10, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

> **November 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-11, so this period is filtered with the IPs listed through 2025-12. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| beg01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 29 | 503 | 1,973 | 2,062 | 1,736 | 1,471 | 966 | 228 | 210 | 988 | 1,133 | 1,066 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4.4% | 8.6% | 10.0% | 9.8% | 9.3% | 9.8% | 9.3% | 6.6% | 4.5% | 7.5% | 8.8% | 8.4% |
| fog202870 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 29 | 100 | 305 | 169 | 146 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 2.2% | 2.3% | 1.3% | 1.1% |
| lin202870 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| mil05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 45 | -- | -- | -- | -- | -- | 2 | 7 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.2% | 0.0% | 0.0% | 0.0% |
| mil06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 49 | -- | -- | -- | -- | -- | 4 | 14 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.3% | 0.0% | 0.0% | 0.0% |
| mil07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 55 | -- | -- | -- | -- | -- | -- | 10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% |
| mil09 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 27 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tgd01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 624 | 5,207 | 17,847 | 18,883 | 16,858 | 13,606 | 9,379 | 3,169 | 4,299 | 11,897 | 11,549 | 11,532 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 95.6% | 88.8% | 90.0% | 90.2% | 90.7% | 90.2% | 90.4% | 92.3% | 92.6% | 90.2% | 89.9% | 90.5% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 335 | 16 | 3,080 | 276 | 11,038 | 654 | 12,144 | 651 | 10,570 | 608 | 8,430 | 504 | 6,320 | 546 | 2,266 | 306 | 2,889 | 341 | 6,937 | 584 | 6,734 | 588 | 6,801 | 486 |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL" DOO | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 236 | 15 | 2,135 | 168 | 7,007 | 350 | 7,003 | 347 | 6,367 | 342 | 5,278 | 296 | 3,169 | 255 | 791 | 83 | 1,277 | 120 | 4,893 | 334 | 4,850 | 325 | 4,798 | 301 |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 349 | 16 | 1,038 | 16 | 1,039 | 16 | 889 | 16 | 764 | 16 | 434 | 16 | 50 | 12 | 130 | 15 | 685 | 16 | 662 | 16 | 657 | 16 |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 80 | 1 | 221 | 20 | 529 | 31 | 448 | 33 | 403 | 23 | 381 | 39 | 305 | 25 | 286 | 20 | 273 | 25 | 373 | 29 | 362 | 22 | 115 | 12 |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | 80 | 22 | 191 | 64 | 312 | 90 | 354 | 93 | 211 | 61 | 126 | 48 | 34 | 10 | 69 | 24 | 300 | 87 | 234 | 74 | 213 | 62 |
| [AS43846](https://asrank.caida.org/asns/43846) | Telemach d.o.o. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 152 | 17 |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 1 | -- | -- | 11 | 1 | 7 | 2 | 18 | 4 | 5 | 2 | 7 | 1 | 2 | 1 | 9 | 1 | 8 | 1 |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske" akc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS8400](https://asrank.caida.org/asns/8400) | TELEKOM SRBIJA a.d. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 11 autonomous systems connected by 14 observed edges, built from 337 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 26 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 14 | 337 |
| AS-city | 26 | 33 | 358 |
- IXP nodes in AS-city graph: **1**

### January 2026

The AS-level graph for this period contains 16 autonomous systems connected by 21 observed edges, built from 2,874 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 109 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 21 | 2,874 |
| AS-city | 109 | 148 | 3,044 |
- IXP nodes in AS-city graph: **1**

### February 2026

The AS-level graph for this period contains 16 autonomous systems connected by 22 observed edges, built from 9,377 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 112 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 22 | 9,377 |
| AS-city | 112 | 180 | 19,820 |
- IXP nodes in AS-city graph: **1**

### March 2026

The AS-level graph for this period contains 18 autonomous systems connected by 31 observed edges, built from 9,381 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 115 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 31 | 9,381 |
| AS-city | 115 | 170 | 9,566 |
- IXP nodes in AS-city graph: **1**

### April 2026

The AS-level graph for this period contains 15 autonomous systems connected by 20 observed edges, built from 8,580 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 41 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 20 | 8,580 |
| AS-city | 41 | 65 | 8,659 |
- IXP nodes in AS-city graph: **1**

### May 2026

The AS-level graph for this period contains 19 autonomous systems connected by 28 observed edges, built from 7,117 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 58 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 28 | 7,117 |
| AS-city | 58 | 90 | 14,825 |
- IXP nodes in AS-city graph: **2**

### June 2026

The AS-level graph for this period contains 21 autonomous systems connected by 31 observed edges, built from 4,428 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 60 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 31 | 4,428 |
| AS-city | 60 | 103 | 10,372 |
- IXP nodes in AS-city graph: **1**

### July 2026

The AS-level graph for this period contains 22 autonomous systems connected by 33 observed edges, built from 1,323 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 112 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 33 | 1,323 |
| AS-city | 112 | 157 | 2,157 |
- IXP nodes in AS-city graph: **2**

### August 2026

The AS-level graph for this period contains 20 autonomous systems connected by 31 observed edges, built from 1,860 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 70 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 31 | 1,860 |
| AS-city | 70 | 108 | 1,918 |
- IXP nodes in AS-city graph: **1**

### September 2026

The AS-level graph for this period contains 21 autonomous systems connected by 35 observed edges, built from 6,543 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 70 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 35 | 6,543 |
| AS-city | 70 | 124 | 6,610 |
- IXP nodes in AS-city graph: **1**

### October 2026

The AS-level graph for this period contains 22 autonomous systems connected by 38 observed edges, built from 6,395 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 72 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 38 | 6,395 |
| AS-city | 72 | 130 | 6,395 |
- IXP nodes in AS-city graph: **1**

### November 2026

The AS-level graph for this period contains 20 autonomous systems connected by 36 observed edges, built from 6,235 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 72 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 36 | 6,235 |
| AS-city | 72 | 123 | 6,235 |
- IXP nodes in AS-city graph: **1**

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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 683 km (median 323 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.2 / 5.0 | 6.2 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 683.3 / 322.5 | 683.3 / 322.5 |
| **Countries Traversed** | 2.6 / 1.0 | 2.6 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 608 km (median 164 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 4.0 | 5.9 / 4.0 |
| **AS Path Length** | 2.0 / 1.0 | 2.0 / 1.0 |
| **Geographic Distance (km)** | 607.7 / 163.7 | 607.7 / 163.7 |
| **Countries Traversed** | 2.0 / 1.0 | 2.0 / 1.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 529 km (median 37 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.7 / 4.0 | 5.7 / 4.0 |
| **AS Path Length** | 1.9 / 1.0 | 1.9 / 1.0 |
| **Geographic Distance (km)** | 529.1 / 37.5 | 529.1 / 37.5 |
| **Countries Traversed** | 2.0 / 1.0 | 2.0 / 1.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 486 km (median 9 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 3.0 | 5.5 / 3.0 |
| **AS Path Length** | 1.9 / 1.0 | 1.9 / 1.0 |
| **Geographic Distance (km)** | 485.8 / 9.2 | 485.8 / 9.2 |
| **Countries Traversed** | 1.9 / 1.0 | 1.9 / 1.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **5.6 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 588 km (median 9 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.6 / 3.0 | 5.6 / 3.0 |
| **AS Path Length** | 1.9 / 1.0 | 1.9 / 1.0 |
| **Geographic Distance (km)** | 587.7 / 9.2 | 587.7 / 9.2 |
| **Countries Traversed** | 2.0 / 1.0 | 2.0 / 1.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 646 km (median 37 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.7 / 4.0 | 5.7 / 4.0 |
| **AS Path Length** | 2.0 / 1.0 | 2.0 / 1.0 |
| **Geographic Distance (km)** | 645.5 / 37.5 | 645.5 / 37.5 |
| **Countries Traversed** | 2.0 / 1.0 | 2.0 / 1.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 556 km (median 9 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 3.0 | 5.5 / 3.0 |
| **AS Path Length** | 1.9 / 1.0 | 1.9 / 1.0 |
| **Geographic Distance (km)** | 555.6 / 9.2 | 555.6 / 9.2 |
| **Countries Traversed** | 1.9 / 1.0 | 1.9 / 1.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 454 km (median 9 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 3.0 | 5.3 / 3.0 |
| **AS Path Length** | 1.9 / 1.0 | 1.9 / 1.0 |
| **Geographic Distance (km)** | 454.1 / 9.2 | 454.1 / 9.2 |
| **Countries Traversed** | 1.9 / 1.0 | 1.9 / 1.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 514 km (median 25 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.2 / 4.0 | 6.2 / 4.0 |
| **AS Path Length** | 2.0 / 1.0 | 2.0 / 1.0 |
| **Geographic Distance (km)** | 513.5 / 25.3 | 513.5 / 25.3 |
| **Countries Traversed** | 2.2 / 1.0 | 2.2 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **6.3 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 690 km (median 85 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.3 / 4.0 | 6.3 / 4.0 |
| **AS Path Length** | 2.1 / 1.0 | 2.1 / 1.0 |
| **Geographic Distance (km)** | 689.6 / 85.2 | 689.6 / 85.2 |
| **Countries Traversed** | 2.2 / 1.0 | 2.2 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **6.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 696 km (median 117 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.0 / 4.0 | 6.0 / 4.0 |
| **AS Path Length** | 2.0 / 1.0 | 2.0 / 1.0 |
| **Geographic Distance (km)** | 695.8 / 116.8 | 695.8 / 116.8 |
| **Countries Traversed** | 2.1 / 1.0 | 2.1 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 703 km (median 33 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 4.0 | 6.7 / 4.0 |
| **AS Path Length** | 2.2 / 1.0 | 2.2 / 1.0 |
| **Geographic Distance (km)** | 702.7 / 33.4 | 702.7 / 33.4 |
| **Countries Traversed** | 2.4 / 1.0 | 2.4 / 1.0 |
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

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### December 2025

The low crossing rate ($f_{\text{IXP}} = 17 / 653 = 2.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 2.6% of tests cross at least one IXP (17 / 653)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 58.6% | 0.59 | 29 |
| tgd01 | 0.0% | 0.00 | 624 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 3.8% | 236 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.8%) |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 2.1% | 335 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.1%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 1.2% | 80 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.2%) |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 17 | RS | beg01 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 113 / 5,865 = 1.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.9% of tests cross at least one IXP (113 / 5,865)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 22.5% | 0.22 | 503 |
| mil05 | 0.0% | 0.00 | 45 |
| mil06 | 0.0% | 0.00 | 49 |
| mil07 | 0.0% | 0.00 | 55 |
| mil09 | 0.0% | 0.00 | 6 |
| tgd01 | 0.0% | 0.00 | 5,207 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 6.2% | 80 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (6.2%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 5.4% | 221 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.4%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 4.5% | 2,135 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.5%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 349 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 3,080 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 113 | RS | beg01 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 390 / 19,820 = 2.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 2.0% of tests cross at least one IXP (390 / 19,820)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 19.8% | 0.20 | 1,973 |
| tgd01 | 0.0% | 0.00 | 17,847 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8400](https://asrank.caida.org/asns/8400) | TELEKOM SRBIJA a.d. | **100.0%** | 2 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 5.8% | 191 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.8%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 5.1% | 7,007 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.1%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 4.2% | 529 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.2%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 1,038 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 11,038 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 15 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 390 | RS | beg01 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 379 / 20,946 = 1.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.8% of tests cross at least one IXP (379 / 20,946)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 18.4% | 0.18 | 2,062 |
| sof01 | 0.0% | 0.00 | 1 |
| tgd01 | 0.0% | 0.00 | 18,883 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 5.4% | 7,003 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.4%) |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 0.6% | 312 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.6%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 0.2% | 448 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.2%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 1,039 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 12,144 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 379 | RS | beg01 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 305 / 18,594 = 1.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.6% of tests cross at least one IXP (305 / 18,594)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 17.6% | 0.18 | 1,736 |
| tgd01 | 0.0% | 0.00 | 16,858 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 4.6% | 6,367 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.6%) |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 2.0% | 354 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 1.5% | 403 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.5%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 889 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 10,570 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 11 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 305 | RS | beg01 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 281 / 15,077 = 1.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.9% of tests cross at least one IXP (281 / 15,077)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 19.0% | 0.19 | 1,471 |
| tgd01 | 0.0% | 0.00 | 13,606 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 5.0% | 5,278 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 3.7% | 381 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.4%), [CIX](https://www.peeringdb.com/search?q=CIX) (0.3%) |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 1.9% | 211 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.9%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 764 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 8,430 | -- |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | 0.0% | 6 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 280 | RS | beg01 |
| [CIX](https://www.peeringdb.com/search?q=CIX) | 1 | HR | tgd01 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 204 / 10,372 = 2.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 2.0% of tests cross at least one IXP (204 / 10,372)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 21.1% | 0.21 | 966 |
| oma396982 | 0.0% | 0.00 | 27 |
| tgd01 | 0.0% | 0.00 | 9,379 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 5.9% | 3,169 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.9%) |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 4.0% | 126 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 3.6% | 305 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.6%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 434 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 6,320 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 18 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 204 | RS | beg01 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 54 / 3,432 = 1.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.6% of tests cross at least one IXP (54 / 3,432)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 17.1% | 0.17 | 228 |
| fog202870 | 51.7% | 0.52 | 29 |
| mil05 | 0.0% | 0.00 | 2 |
| mil06 | 0.0% | 0.00 | 4 |
| tgd01 | 0.0% | 0.00 | 3,169 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 30.0% | 50 | [Milan Internet Exchange](https://www.peeringdb.com/search?q=Milan%20Internet%20Exchange) (30.0%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 4.3% | 791 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.3%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 1.7% | 286 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.7%) |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 2,266 | -- |
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 0.0% | 34 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 5 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 39 | RS | beg01 |
| [Milan Internet Exchange](https://www.peeringdb.com/search?q=Milan%20Internet%20Exchange) | 15 | IT | fog202870 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 27 / 4,645 = 0.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.6% of tests cross at least one IXP (27 / 4,645)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 12.9% | 0.13 | 210 |
| fog202870 | 0.0% | 0.00 | 100 |
| lin202870 | 0.0% | 0.00 | 3 |
| mil05 | 0.0% | 0.00 | 7 |
| mil06 | 0.0% | 0.00 | 14 |
| mil07 | 0.0% | 0.00 | 10 |
| mil10 | 0.0% | 0.00 | 2 |
| tgd01 | 0.0% | 0.00 | 4,299 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 4.3% | 69 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.3%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 1.7% | 1,277 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.7%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 0.7% | 273 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.7%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 130 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 2,889 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 27 | RS | beg01 |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 120 / 13,190 = 0.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.9% of tests cross at least one IXP (120 / 13,190)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 12.1% | 0.12 | 988 |
| fog202870 | 0.0% | 0.00 | 305 |
| tgd01 | 0.0% | 0.00 | 11,897 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 5.3% | 300 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.3%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 2.7% | 373 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.7%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 1.9% | 4,893 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.9%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 685 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 6,937 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 120 | RS | beg01 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 169 / 12,851 = 1.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.3% of tests cross at least one IXP (169 / 12,851)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 14.9% | 0.15 | 1,133 |
| fog202870 | 0.0% | 0.00 | 169 |
| tgd01 | 0.0% | 0.00 | 11,549 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 7.7% | 234 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (7.7%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 3.1% | 4,850 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.1%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 0.6% | 362 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.6%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 662 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 6,734 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 9 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 169 | RS | beg01 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 173 / 12,744 = 1.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.4% of tests cross at least one IXP (173 / 12,744)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 16.2% | 0.16 | 1,066 |
| fog202870 | 0.0% | 0.00 | 146 |
| tgd01 | 0.0% | 0.00 | 11,532 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15397](https://asrank.caida.org/asns/15397) | Telenor d.o.o. Podgorica | 5.2% | 213 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.2%) |
| [AS43846](https://asrank.caida.org/asns/43846) | Telemach d.o.o. | 3.9% | 152 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.9%) |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 3.2% | 4,798 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.2%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 0.9% | 115 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.9%) |
| [AS7155](https://asrank.caida.org/asns/7155) | ViaSat,Inc. | 0.0% | 657 | -- |
| [AS8585](https://asrank.caida.org/asns/8585) | Crnogorski Telekom a.d.Podgorica | 0.0% | 6,801 | -- |
| [AS198961](https://asrank.caida.org/asns/198961) | Orion Telekom Tim d.o.o.Beograd | 0.0% | 8 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 173 | RS | beg01 |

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


### December 2025

By IP geolocation, **HR** is the dominant transit country, appearing in 65.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 65.5% **DOMINANT** | 19 |
| AT | 41.4% | 12 |
| CZ | 17.2% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 65.5% **DOMINANT** | 19 |
| GB | 41.4% | 12 |
| PL | 24.1% | 7 |
| US | 24.1% | 7 |
| BA | 3.4% | 1 |

**Local paths crossing foreign countries:** 306 / 624 (49.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### January 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 54.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 54.3% **DOMINANT** | 357 |
| HR | 30.7% | 202 |
| SK | 28.3% | 186 |
| DE | 13.5% | 89 |
| FR | 12.8% | 84 |
| GB | 8.2% | 54 |
| CZ | 5.3% | 35 |
| BA | 0.5% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 37.8% | 249 |
| HR | 30.7% | 202 |
| GB | 30.7% | 202 |
| EU | 6.8% | 45 |
| BA | 1.7% | 11 |

**Local paths crossing foreign countries:** 2,253 / 5,207 (43.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### February 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 77.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 77.9% **DOMINANT** | 1,536 |
| SK | 49.5% | 977 |
| HR | 30.3% | 598 |
| CZ | 2.3% | 45 |
| GB | 1.0% | 19 |
| BA | 0.3% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 49.9% | 985 |
| HR | 30.3% | 598 |
| GB | 30.3% | 598 |
| BA | 0.7% | 13 |

**Local paths crossing foreign countries:** 7,224 / 17,847 (40.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### March 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 80.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 80.7% **DOMINANT** | 1,664 |
| SK | 50.0% | 1,031 |
| HR | 31.5% | 649 |
| GB | 3.2% | 67 |
| RS | 0.0% | 1 |
| BA | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 50.3% **DOMINANT** | 1,037 |
| HR | 31.4% | 648 |
| GB | 31.4% | 647 |
| SE | 0.0% | 1 |

**Local paths crossing foreign countries:** 7,005 / 18,883 (37.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### April 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 82.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 82.0% **DOMINANT** | 1,424 |
| SK | 50.3% **DOMINANT** | 873 |
| GB | 35.7% | 619 |
| HR | 32.0% | 556 |
| BA | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 50.4% **DOMINANT** | 875 |
| HR | 32.0% | 556 |
| GB | 32.0% | 556 |
| BA | 0.3% | 6 |

**Local paths crossing foreign countries:** 6,497 / 16,858 (38.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### May 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 79.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 79.3% **DOMINANT** | 1,167 |
| SK | 49.0% | 721 |
| GB | 48.9% | 719 |
| HR | 32.0% | 470 |
| BA | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 49.0% | 721 |
| HR | 32.0% | 470 |
| GB | 32.0% | 470 |
| BA | 0.2% | 3 |

**Local paths crossing foreign countries:** 5,439 / 13,606 (40.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### June 2026

By IP geolocation, **AT** is the most common transit country (49.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 49.6% | 493 |
| GB | 40.7% | 404 |
| SK | 40.0% | 397 |
| HR | 38.9% | 386 |
| HU | 0.9% | 9 |
| FR | 0.8% | 8 |
| BA | 0.7% | 7 |
| BG | 0.4% | 4 |
| US | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 41.0% | 407 |
| HR | 38.5% | 382 |
| GB | 35.8% | 355 |
| BA | 1.0% | 10 |

**Local paths crossing foreign countries:** 3,313 / 9,379 (35.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### July 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 62.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 62.7% **DOMINANT** | 165 |
| HR | 61.6% **DOMINANT** | 162 |
| GB | 11.8% | 31 |
| SK | 10.6% | 28 |
| RS | 4.6% | 12 |
| DE | 2.3% | 6 |
| BA | 1.9% | 5 |
| HU | 1.1% | 3 |
| FR | 0.8% | 2 |
| BG | 0.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 61.6% **DOMINANT** | 162 |
| GB | 60.8% **DOMINANT** | 160 |
| US | 16.3% | 43 |
| RU | 5.7% | 15 |
| RS | 4.6% | 12 |
| BA | 2.3% | 6 |
| EU | 0.8% | 2 |

**Local paths crossing foreign countries:** 1,037 / 3,169 (32.7%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### August 2026

By IP geolocation, **AT** is the most common transit country (49.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 49.4% | 171 |
| HR | 48.6% | 168 |
| GB | 15.0% | 52 |
| SK | 12.1% | 42 |
| HU | 10.4% | 36 |
| RS | 10.1% | 35 |
| DE | 6.9% | 24 |
| FR | 4.0% | 14 |
| BA | 1.7% | 6 |
| BG | 0.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 48.3% | 167 |
| GB | 40.5% | 140 |
| US | 34.1% | 118 |
| RS | 10.1% | 35 |
| EU | 2.0% | 7 |
| BA | 2.0% | 7 |

**Local paths crossing foreign countries:** 1,515 / 4,299 (35.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### September 2026

By IP geolocation, **GB** is the most common transit country (44.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 44.9% | 581 |
| SK | 44.4% | 574 |
| AT | 34.2% | 442 |
| HU | 33.6% | 435 |
| HR | 27.8% | 360 |
| RS | 12.1% | 156 |
| BA | 1.6% | 21 |
| DE | 0.2% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 63.1% **DOMINANT** | 816 |
| HR | 27.6% | 357 |
| GB | 22.2% | 287 |
| RS | 13.0% | 168 |
| BA | 1.6% | 21 |
| SE | 0.2% | 3 |

**Local paths crossing foreign countries:** 5,034 / 11,897 (42.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### October 2026

By IP geolocation, **AT** is the most common transit country (43.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 43.8% | 570 |
| SK | 42.1% | 548 |
| GB | 41.4% | 539 |
| HR | 29.8% | 388 |
| DE | 11.2% | 146 |
| RS | 8.1% | 106 |
| CZ | 7.4% | 96 |
| FR | 6.9% | 90 |
| BG | 6.9% | 90 |
| HU | 4.1% | 54 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 50.8% **DOMINANT** | 661 |
| HR | 29.3% | 382 |
| GB | 25.0% | 326 |
| RS | 8.7% | 113 |
| IT | 6.9% | 90 |
| FR | 6.9% | 90 |
| SE | 4.3% | 56 |
| BA | 1.0% | 13 |

**Local paths crossing foreign countries:** 4,876 / 11,549 (42.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2026

By IP geolocation, **AT** is the dominant transit country, appearing in 52.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AT | 52.5% **DOMINANT** | 636 |
| DE | 37.3% | 452 |
| FR | 32.4% | 393 |
| BG | 30.5% | 370 |
| HR | 28.1% | 340 |
| SK | 19.0% | 230 |
| GB | 19.0% | 230 |
| CZ | 17.2% | 209 |
| RS | 8.2% | 99 |
| HU | 3.8% | 46 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IT | 32.4% | 393 |
| FR | 32.4% | 393 |
| HR | 27.2% | 330 |
| US | 26.1% | 316 |
| GB | 22.3% | 270 |
| RS | 7.1% | 86 |
| SE | 5.0% | 60 |
| BA | 0.4% | 5 |

**Local paths crossing foreign countries:** 4,821 / 11,532 (41.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from ME is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### December 2025

29 of 29 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **RS**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> HR -> AT -> RS` | 41.4% | 12 |
| `ME -> RS` | 34.5% | 10 |
| `ME -> HR -> CZ -> RS` | 17.2% | 5 |
| `ME -> HR -> RS` | 6.9% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ME → HR | 65.5% | 19 |
| HR → AT | 41.4% | 12 |
| AT → RS | 41.4% | 12 |
| ME → RS | 34.5% | 10 |
| HR → CZ | 17.2% | 5 |
| CZ → RS | 17.2% | 5 |
| HR → RS | 6.9% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 29 | 4 | AT (41%) | -- |
| HR | 19 | 1 | ME (100%) *(first hop)* | -- |
| AT | 12 | 1 | HR (100%) **gated** | HR |
| CZ | 5 | 1 | HR (100%) **gated** | HR |

Gated relationships found: **AT** behind **HR** (100%), **CZ** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

658 of 658 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> HR -> AT -> RS` | 30.7% | 202 |
| `ME -> AT -> SK -> RS` | 18.1% | 119 |
| `ME -> RS` | 16.9% | 111 |
| `ME -> DE -> IT` | 7.0% | 46 |
| `ME -> DE -> FR -> GB -> IT` | 6.5% | 43 |
| `ME -> FR -> IT` | 5.9% | 39 |
| `ME -> CZ -> AT -> SK -> RS` | 4.4% | 29 |
| `ME -> IT` | 3.8% | 25 |
| `ME -> SK -> RS` | 3.5% | 23 |
| `ME -> CZ -> SK -> RS` | 0.9% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| AT → RS | 30.9% | 203 |
| ME → HR | 30.7% | 202 |
| HR → AT | 30.7% | 202 |
| SK → RS | 28.3% | 186 |
| AT → SK | 23.4% | 154 |
| ME → AT | 18.2% | 120 |
| ME → RS | 16.9% | 111 |
| ME → DE | 13.5% | 89 |
| DE → IT | 7.0% | 46 |
| FR → GB | 6.8% | 45 |
| GB → IT | 6.8% | 45 |
| DE → FR | 6.5% | 43 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 503 | 4 | AT (40%) | -- |
| AT | 357 | 4 | HR (57%) | -- |
| HR | 202 | 1 | ME (100%) *(first hop)* | -- |
| SK | 186 | 4 | AT (83%) **gated** | -- |
| IT | 155 | 4 | DE (30%) | -- |
| DE | 89 | 1 | ME (100%) *(first hop)* | -- |
| FR | 84 | 2 | DE (51%) | -- |
| GB | 54 | 2 | FR (83%) **gated** | -- |
| CZ | 35 | 1 | ME (100%) *(first hop)* | -- |
| BA | 3 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **SK** behind **AT** (83%), **GB** behind **FR** (83%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

1,973 of 1,973 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **RS**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> AT -> SK -> RS` | 44.3% | 875 |
| `ME -> HR -> AT -> RS` | 30.3% | 597 |
| `ME -> RS` | 19.6% | 386 |
| `ME -> SK -> RS` | 2.0% | 40 |
| `ME -> CZ -> AT -> SK -> RS` | 2.0% | 40 |
| `ME -> GB -> AT -> SK -> RS` | 0.8% | 16 |
| `ME -> AT -> RS` | 0.3% | 6 |
| `ME -> BA -> RS` | 0.3% | 6 |
| `ME -> CZ -> SK -> RS` | 0.2% | 3 |
| `ME -> GB -> CZ -> AT -> SK -> RS` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SK → RS | 49.5% | 977 |
| AT → SK | 47.3% | 933 |
| ME → AT | 44.7% | 881 |
| AT → RS | 30.6% | 603 |
| ME → HR | 30.3% | 598 |
| HR → AT | 30.3% | 597 |
| ME → RS | 19.6% | 386 |
| ME → CZ | 2.2% | 43 |
| CZ → AT | 2.1% | 42 |
| ME → SK | 2.0% | 40 |
| ME → GB | 1.0% | 19 |
| GB → AT | 0.8% | 16 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 1,973 | 5 | SK (50%) | -- |
| AT | 1,536 | 4 | ME (57%) *(first hop)* | -- |
| SK | 977 | 4 | AT (95%) **gated** | -- |
| HR | 598 | 1 | ME (100%) *(first hop)* | -- |
| CZ | 45 | 2 | ME (96%) *(first hop)* | -- |
| GB | 19 | 1 | ME (100%) *(first hop)* | -- |
| BA | 6 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **SK** behind **AT** (95%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

2,063 of 2,063 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **RS**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> AT -> SK -> RS` | 45.9% | 947 |
| `ME -> HR -> AT -> RS` | 31.4% | 647 |
| `ME -> RS` | 18.4% | 379 |
| `ME -> GB -> AT -> SK -> RS` | 3.2% | 67 |
| `ME -> SK -> RS` | 0.8% | 17 |
| `ME -> AT -> RS` | 0.1% | 3 |
| `ME -> HR -> RS` | 0.0% | 1 |
| `ME -> HR -> RS -> BG` | 0.0% | 1 |
| `ME -> BA -> RS` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SK → RS | 50.0% | 1,031 |
| AT → SK | 49.2% | 1,014 |
| ME → AT | 46.0% | 950 |
| AT → RS | 31.5% | 650 |
| ME → HR | 31.5% | 649 |
| HR → AT | 31.4% | 647 |
| ME → RS | 18.4% | 379 |
| ME → GB | 3.2% | 67 |
| GB → AT | 3.2% | 67 |
| ME → SK | 0.8% | 17 |
| HR → RS | 0.1% | 2 |
| RS → BG | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 2,063 | 5 | SK (50%) | -- |
| AT | 1,664 | 3 | ME (57%) *(first hop)* | -- |
| SK | 1,031 | 2 | AT (98%) **gated** | -- |
| HR | 649 | 1 | ME (100%) *(first hop)* | -- |
| GB | 67 | 1 | ME (100%) *(first hop)* | -- |
| BG | 1 | 1 | RS (100%) **gated** | HR, RS |
| BA | 1 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **SK** behind **AT** (98%), **BG** behind **RS** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

1,736 of 1,736 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **RS**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> GB -> AT -> SK -> RS` | 35.7% | 619 |
| `ME -> HR -> AT -> RS` | 31.9% | 553 |
| `ME -> RS` | 17.6% | 305 |
| `ME -> AT -> SK -> RS` | 14.5% | 252 |
| `ME -> HR -> RS` | 0.2% | 3 |
| `ME -> SK -> RS` | 0.1% | 2 |
| `ME -> BA -> RS` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SK → RS | 50.3% | 873 |
| AT → SK | 50.2% | 871 |
| ME → GB | 35.7% | 619 |
| GB → AT | 35.7% | 619 |
| ME → HR | 32.0% | 556 |
| HR → AT | 31.9% | 553 |
| AT → RS | 31.9% | 553 |
| ME → RS | 17.6% | 305 |
| ME → AT | 14.5% | 252 |
| HR → RS | 0.2% | 3 |
| ME → SK | 0.1% | 2 |
| ME → BA | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 1,736 | 5 | SK (50%) | -- |
| AT | 1,424 | 3 | GB (43%) | -- |
| SK | 873 | 2 | AT (100%) **gated** | -- |
| GB | 619 | 1 | ME (100%) *(first hop)* | -- |
| HR | 556 | 1 | ME (100%) *(first hop)* | -- |
| BA | 2 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **SK** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

1,471 of 1,471 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **RS**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> GB -> AT -> SK -> RS` | 47.2% | 695 |
| `ME -> HR -> AT -> RS` | 32.0% | 470 |
| `ME -> RS` | 18.9% | 278 |
| `ME -> GB -> SK -> RS` | 1.6% | 24 |
| `ME -> BA -> RS` | 0.1% | 2 |
| `ME -> AT -> SK -> RS` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SK → RS | 49.0% | 721 |
| ME → GB | 48.9% | 719 |
| AT → SK | 47.4% | 697 |
| GB → AT | 47.2% | 695 |
| ME → HR | 32.0% | 470 |
| HR → AT | 32.0% | 470 |
| AT → RS | 32.0% | 470 |
| ME → RS | 18.9% | 278 |
| GB → SK | 1.6% | 24 |
| ME → BA | 0.1% | 2 |
| BA → RS | 0.1% | 2 |
| ME → AT | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 1,471 | 4 | SK (49%) | -- |
| AT | 1,167 | 3 | GB (60%) | -- |
| SK | 721 | 2 | AT (97%) **gated** | -- |
| GB | 719 | 1 | ME (100%) *(first hop)* | -- |
| HR | 470 | 1 | ME (100%) *(first hop)* | -- |
| BA | 2 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **SK** behind **AT** (97%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

993 of 993 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> HR -> AT -> RS` | 35.8% | 355 |
| `ME -> GB -> SK -> RS` | 26.3% | 261 |
| `ME -> RS` | 19.8% | 197 |
| `ME -> GB -> AT -> SK -> RS` | 13.1% | 130 |
| `ME -> HR -> US` | 1.8% | 18 |
| `ME -> HR -> HU -> US` | 0.9% | 9 |
| `ME -> BA -> RS` | 0.7% | 7 |
| `ME -> GB -> FR -> SK -> RS` | 0.4% | 4 |
| `ME -> GB -> AT -> RS` | 0.2% | 2 |
| `ME -> GB -> AT -> HR -> RS` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ME → GB | 40.7% | 404 |
| SK → RS | 40.0% | 397 |
| ME → HR | 38.5% | 382 |
| AT → RS | 36.0% | 357 |
| HR → AT | 35.8% | 355 |
| GB → SK | 26.3% | 261 |
| ME → RS | 19.8% | 197 |
| GB → AT | 13.7% | 136 |
| AT → SK | 13.3% | 132 |
| HR → US | 1.8% | 18 |
| HR → HU | 0.9% | 9 |
| HU → US | 0.9% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 966 | 7 | SK (41%) | -- |
| AT | 493 | 3 | HR (72%) | -- |
| GB | 404 | 1 | ME (100%) *(first hop)* | -- |
| SK | 397 | 3 | GB (66%) | -- |
| HR | 386 | 2 | ME (99%) *(first hop)* | -- |
| US | 28 | 3 | HR (64%) | -- |
| HU | 9 | 1 | HR (100%) **gated** | HR |
| FR | 8 | 3 | GB (75%) | -- |
| BA | 7 | 1 | ME (100%) *(first hop)* | -- |
| BG | 4 | 2 | FR (50%) | -- |

Gated relationships found: **HU** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

263 of 263 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> HR -> AT -> RS` | 58.9% | 155 |
| `ME -> RS` | 14.1% | 37 |
| `ME -> GB -> SK -> RS` | 10.6% | 28 |
| `ME -> IT` | 5.7% | 15 |
| `ME -> RS -> AT -> IT` | 3.4% | 9 |
| `ME -> HR -> RS` | 1.9% | 5 |
| `ME -> DE -> IT` | 1.5% | 4 |
| `ME -> BA -> RS -> HU -> IT` | 1.1% | 3 |
| `ME -> BA -> RS` | 0.8% | 2 |
| `ME -> HR -> IT` | 0.8% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ME → HR | 61.6% | 162 |
| HR → AT | 58.9% | 155 |
| AT → RS | 58.9% | 155 |
| ME → RS | 17.5% | 46 |
| ME → GB | 11.0% | 29 |
| GB → SK | 10.6% | 28 |
| SK → RS | 10.6% | 28 |
| ME → IT | 5.7% | 15 |
| RS → AT | 3.4% | 9 |
| AT → IT | 3.4% | 9 |
| ME → DE | 2.3% | 6 |
| ME → BA | 1.9% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 240 | 6 | AT (65%) | -- |
| AT | 165 | 3 | HR (94%) **gated** | -- |
| HR | 162 | 1 | ME (100%) *(first hop)* | -- |
| IT | 35 | 6 | ME (43%) *(first hop)* | -- |
| GB | 31 | 2 | ME (94%) *(first hop)* | -- |
| SK | 28 | 1 | GB (100%) **gated** | GB |
| DE | 6 | 1 | ME (100%) *(first hop)* | -- |
| BA | 5 | 1 | ME (100%) *(first hop)* | -- |
| HU | 3 | 1 | RS (100%) **gated** | BA, RS |
| FR | 2 | 1 | DE (100%) **gated** | DE |
| BG | 1 | 1 | AT (100%) **gated** | AT, GB |

Gated relationships found: **AT** behind **HR** (94%), **SK** behind **GB** (100%), **HU** behind **RS** (100%), **FR** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

346 of 346 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> HR -> AT -> RS` | 40.2% | 139 |
| `ME -> IT` | 12.4% | 43 |
| `ME -> GB -> HU -> SK -> RS` | 9.0% | 31 |
| `ME -> RS -> AT -> IT` | 8.7% | 30 |
| `ME -> HR -> IT` | 7.8% | 27 |
| `ME -> RS` | 7.2% | 25 |
| `ME -> DE -> IT` | 4.9% | 17 |
| `ME -> GB -> SK -> RS` | 3.2% | 11 |
| `ME -> DE -> FR -> GB -> IT` | 2.0% | 7 |
| `ME -> FR -> IT` | 1.7% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ME → HR | 48.0% | 166 |
| HR → AT | 40.5% | 140 |
| AT → RS | 40.5% | 140 |
| ME → RS | 16.2% | 56 |
| ME → GB | 13.0% | 45 |
| ME → IT | 12.4% | 43 |
| SK → RS | 12.1% | 42 |
| GB → HU | 9.0% | 31 |
| HU → SK | 9.0% | 31 |
| RS → AT | 8.7% | 30 |
| AT → IT | 8.7% | 30 |
| HR → IT | 7.8% | 27 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 245 | 5 | AT (57%) | -- |
| AT | 171 | 3 | HR (82%) **gated** | -- |
| HR | 168 | 3 | ME (99%) *(first hop)* | -- |
| IT | 136 | 7 | ME (32%) *(first hop)* | -- |
| GB | 52 | 2 | ME (87%) *(first hop)* | -- |
| SK | 42 | 2 | HU (74%) | GB |
| HU | 36 | 2 | GB (86%) **gated** | -- |
| DE | 24 | 1 | ME (100%) *(first hop)* | -- |
| FR | 14 | 3 | DE (50%) | -- |
| BA | 6 | 1 | ME (100%) *(first hop)* | -- |
| BG | 1 | 1 | HR (100%) **gated** | AT, GB, HR |

Gated relationships found: **AT** behind **HR** (82%), **HU** behind **GB** (86%), **BG** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

1,293 of 1,293 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> GB -> HU -> SK -> RS` | 32.5% | 420 |
| `ME -> HR -> AT -> RS` | 21.6% | 279 |
| `ME -> GB -> SK -> RS` | 11.8% | 153 |
| `ME -> RS -> AT -> IT` | 11.8% | 153 |
| `ME -> RS` | 8.5% | 110 |
| `ME -> HR -> IT` | 5.2% | 67 |
| `ME -> IT` | 5.2% | 67 |
| `ME -> BA -> RS` | 0.8% | 10 |
| `ME -> HR -> RS` | 0.6% | 8 |
| `ME -> BA -> HU -> IT` | 0.5% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ME → GB | 44.9% | 581 |
| SK → RS | 44.4% | 574 |
| GB → HU | 32.7% | 423 |
| HU → SK | 32.6% | 421 |
| ME → HR | 27.6% | 357 |
| HR → AT | 21.6% | 279 |
| AT → RS | 21.6% | 279 |
| ME → RS | 20.3% | 263 |
| AT → IT | 12.1% | 157 |
| GB → SK | 11.8% | 153 |
| RS → AT | 11.8% | 153 |
| HR → IT | 5.3% | 68 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 1,144 | 7 | SK (50%) | -- |
| GB | 581 | 1 | ME (100%) *(first hop)* | -- |
| SK | 574 | 2 | HU (73%) | GB |
| AT | 442 | 5 | HR (63%) | -- |
| HU | 435 | 4 | GB (97%) **gated** | -- |
| HR | 360 | 3 | ME (99%) *(first hop)* | -- |
| IT | 305 | 6 | AT (51%) | -- |
| BA | 21 | 1 | ME (100%) *(first hop)* | -- |
| DE | 3 | 1 | AT (100%) **gated** | AT, HR, HU |

Gated relationships found: **HU** behind **GB** (97%), **DE** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

1,302 of 1,302 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> GB -> SK -> RS` | 31.9% | 415 |
| `ME -> HR -> AT -> RS` | 23.3% | 303 |
| `ME -> RS` | 12.8% | 167 |
| `ME -> RS -> AT -> IT` | 7.2% | 94 |
| `ME -> DE -> FR -> BG -> RS` | 6.9% | 90 |
| `ME -> GB -> CZ -> AT -> SK -> RS` | 5.6% | 73 |
| `ME -> HR -> HU -> AT -> DE -> IT` | 3.0% | 39 |
| `ME -> GB -> AT -> SK -> RS` | 2.8% | 37 |
| `ME -> HR -> RS` | 1.8% | 23 |
| `ME -> GB -> CZ -> SK -> RS` | 1.1% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SK → RS | 42.1% | 548 |
| ME → GB | 41.4% | 539 |
| GB → SK | 31.9% | 415 |
| ME → HR | 29.3% | 382 |
| HR → AT | 23.8% | 310 |
| AT → RS | 23.3% | 303 |
| ME → RS | 20.0% | 261 |
| AT → SK | 9.1% | 119 |
| AT → IT | 7.8% | 102 |
| RS → AT | 7.2% | 94 |
| ME → DE | 6.9% | 90 |
| DE → FR | 6.9% | 90 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 1,239 | 7 | SK (44%) | -- |
| AT | 570 | 6 | HR (54%) | -- |
| SK | 548 | 3 | GB (76%) | -- |
| GB | 539 | 1 | ME (100%) *(first hop)* | -- |
| HR | 388 | 3 | ME (98%) *(first hop)* | -- |
| IT | 169 | 4 | AT (60%) | -- |
| DE | 146 | 4 | ME (62%) *(first hop)* | -- |
| CZ | 96 | 2 | GB (91%) **gated** | -- |
| FR | 90 | 1 | DE (100%) **gated** | DE |
| BG | 90 | 1 | FR (100%) **gated** | DE, FR |
| HU | 54 | 2 | HR (91%) **gated** | HR |
| BA | 13 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **CZ** behind **GB** (91%), **FR** behind **DE** (100%), **BG** behind **FR** (100%), **HU** behind **HR** (91%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

1,212 of 1,212 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `ME -> DE -> FR -> BG -> RS` | 30.5% | 370 |
| `ME -> HR -> AT -> RS` | 22.3% | 270 |
| `ME -> GB -> CZ -> AT -> SK -> RS` | 17.2% | 209 |
| `ME -> RS` | 14.3% | 173 |
| `ME -> RS -> AT -> IT` | 5.8% | 70 |
| `ME -> HR -> AT -> HU -> RS -> DE -> IT` | 2.1% | 26 |
| `ME -> DE -> FR -> RS` | 1.9% | 23 |
| `ME -> GB -> AT -> SK -> RS` | 1.7% | 21 |
| `ME -> HR -> AT -> HU -> DE -> IT` | 1.5% | 18 |
| `ME -> HR -> AT -> DE -> IT` | 1.1% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ME → DE | 32.4% | 393 |
| DE → FR | 32.4% | 393 |
| FR → BG | 30.5% | 370 |
| BG → RS | 30.5% | 370 |
| ME → HR | 27.2% | 330 |
| HR → AT | 27.1% | 328 |
| AT → RS | 22.3% | 270 |
| ME → RS | 20.2% | 245 |
| ME → GB | 19.0% | 230 |
| AT → SK | 19.0% | 230 |
| SK → RS | 19.0% | 230 |
| GB → CZ | 17.2% | 209 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 1,165 | 7 | BG (32%) | -- |
| AT | 636 | 6 | HR (52%) | -- |
| DE | 452 | 4 | ME (87%) *(first hop)* | -- |
| FR | 393 | 1 | DE (100%) **gated** | DE |
| BG | 370 | 1 | FR (100%) **gated** | DE, FR |
| HR | 340 | 3 | ME (97%) *(first hop)* | -- |
| GB | 230 | 1 | ME (100%) *(first hop)* | -- |
| SK | 230 | 1 | AT (100%) **gated** | AT, GB |
| CZ | 209 | 1 | GB (100%) **gated** | GB |
| IT | 146 | 3 | AT (53%) | -- |
| HU | 46 | 2 | AT (96%) **gated** | HR |
| BA | 8 | 1 | ME (100%) *(first hop)* | -- |

Gated relationships found: **FR** behind **DE** (100%), **BG** behind **FR** (100%), **SK** behind **AT** (100%), **CZ** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### December 2025

Chokepoint coverage: **65.5%** of international tests traverse the single most-used transit AS (AS5391), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.327$, top operator AS9002 carries 41.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.327$, top operator AS9002 carries 41.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.327$, top operator AS9002 carries 41.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 19 | 65.5% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 12 | 41.4% |
| 3 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 9 | 31.0% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 7 | 24.1% |
| 5 | [AS31229](https://asrank.caida.org/asns/31229) | Beyond.pl | PL | 7 | 24.1% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 1 | 3.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 19 | 0.53 | [AS9002](https://asrank.caida.org/asns/9002) (63%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 9 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### January 2026

Chokepoint coverage: **30.7%** of international tests traverse the single most-used transit AS (AS9002), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.293$, top operator AS9002 carries 37.0% of tests (112 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.293$, top operator AS9002 carries 37.0% of tests (112 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.293$, top operator AS9002 carries 37.0% of tests (112 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 202 | 30.7% |
| 2 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 202 | 30.7% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 188 | 28.6% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 96 | 14.6% |
| 5 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 43 | 6.5% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 12 | 1.8% |
| 7 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 5 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 343 | 0.70 | [AS6939](https://asrank.caida.org/asns/6939) (55%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 202 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 5 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 12 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 96 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### February 2026

Chokepoint coverage: **49.9%** of international tests traverse the single most-used transit AS (AS6939), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.374$, top operator AS6939 carries 50.0% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.374$, top operator AS6939 carries 50.0% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.374$, top operator AS6939 carries 50.0% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 985 | 49.9% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 598 | 30.3% |
| 3 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 598 | 30.3% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 355 | 18.0% |
| 5 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 22 | 1.1% |
| 6 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 11 | 0.6% |
| 7 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 11 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 985 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 598 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 11 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 22 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 355 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### March 2026

Chokepoint coverage: **50.2%** of international tests traverse the single most-used transit AS (AS6939), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.384$, top operator AS6939 carries 50.2% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.384$, top operator AS6939 carries 50.2% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.384$, top operator AS6939 carries 50.2% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,036 | 50.2% |
| 2 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 648 | 31.4% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 647 | 31.4% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 376 | 18.2% |
| 5 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 2 | 0.1% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 0.0% |
| 7 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 1 | 0.0% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 1,036 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 648 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 376 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### April 2026

Chokepoint coverage: **50.4%** of international tests traverse the single most-used transit AS (AS6939), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.385$, top operator AS6939 carries 50.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.385$, top operator AS6939 carries 50.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.385$, top operator AS6939 carries 50.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 875 | 50.4% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 556 | 32.0% |
| 3 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 556 | 32.0% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 292 | 16.8% |
| 5 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 7 | 0.4% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 6 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 875 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 556 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 7 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 6 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 292 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### May 2026

Chokepoint coverage: **49.0%** of international tests traverse the single most-used transit AS (AS6939), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.374$, top operator AS6939 carries 49.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.374$, top operator AS6939 carries 49.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.374$, top operator AS6939 carries 49.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 721 | 49.0% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 470 | 32.0% |
| 3 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 470 | 32.0% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 263 | 17.9% |
| 5 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 13 | 0.9% |
| 6 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 8 | 0.5% |
| 7 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 4 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 721 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 470 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 13 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 263 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### June 2026

Chokepoint coverage: **41.0%** of international tests traverse the single most-used transit AS (AS6939), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.333$, top operator AS6939 carries 41.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.333$, top operator AS6939 carries 41.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.333$, top operator AS6939 carries 41.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 407 | 41.0% |
| 2 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 382 | 38.5% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 355 | 35.8% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 188 | 18.9% |
| 5 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 11 | 1.1% |
| 6 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 5 | 0.5% |
| 7 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 3 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 407 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (100%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 382 | 0.87 | [AS9002](https://asrank.caida.org/asns/9002) (93%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 5 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 11 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 188 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |


### July 2026

Chokepoint coverage: **61.6%** of international tests traverse the single most-used transit AS (AS5391), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.418$, top operator AS9002 carries 61.8% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.418$, top operator AS9002 carries 61.8% of tests (4 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.418$, top operator AS9002 carries 61.8% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 162 | 61.6% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 160 | 60.8% |
| 3 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 43 | 16.3% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 29 | 11.0% |
| 5 | [AS39238](https://asrank.caida.org/asns/39238) | OKB PROGRESS | RU | 15 | 5.7% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 14 | 5.3% |
| 7 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 8 | 3.0% |
| 8 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 3 | 1.1% |
| 9 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 2 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 50 | 0.51 | [AS6939](https://asrank.caida.org/asns/6939) (58%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 162 | 0.98 | [AS9002](https://asrank.caida.org/asns/9002) (99%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 8 | 0.53 | [AS21215](https://asrank.caida.org/asns/21215) (62%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 43 | 0.67 | [AS8400](https://asrank.caida.org/asns/8400) (79%) |


### August 2026

Chokepoint coverage: **48.3%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.324$, top operator AS9002 carries 49.5% of tests (63 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.324$, top operator AS9002 carries 49.5% of tests (63 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.324$, top operator AS9002 carries 49.5% of tests (63 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 167 | 48.3% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 140 | 40.5% |
| 3 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 62 | 17.9% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 52 | 15.0% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 44 | 12.7% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 10 | 2.9% |
| 7 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 7 | 2.0% |
| 8 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 3 | 0.9% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 117 | 0.70 | [AS6939](https://asrank.caida.org/asns/6939) (38%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 167 | 0.73 | [AS9002](https://asrank.caida.org/asns/9002) (84%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 7 | 0.59 | [AS3356](https://asrank.caida.org/asns/3356) (71%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 52 | 0.51 | [AS3356](https://asrank.caida.org/asns/3356) (58%) |


### September 2026

Chokepoint coverage: **44.9%** of international tests traverse the single most-used transit AS (AS6939), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.322$, top operator AS6939 carries 47.4% of tests (67 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.322$, top operator AS6939 carries 47.4% of tests (67 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.322$, top operator AS6939 carries 47.4% of tests (67 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 581 | 44.9% |
| 2 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 357 | 27.6% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 287 | 22.2% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 251 | 19.4% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 235 | 18.2% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 21 | 1.6% |
| 7 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 16 | 1.2% |
| 8 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 5 | 0.4% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 648 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (90%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 357 | 0.68 | [AS9002](https://asrank.caida.org/asns/9002) (80%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 16 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 21 | 0.50 | [AS3356](https://asrank.caida.org/asns/3356) (52%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 251 | 0.53 | [AS3356](https://asrank.caida.org/asns/3356) (63%) |


### October 2026

Chokepoint coverage: **42.1%** of international tests traverse the single most-used transit AS (AS6939), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.267$, top operator AS6939 carries 42.1% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.267$, top operator AS6939 carries 42.1% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.267$, top operator AS6939 carries 42.1% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 548 | 42.1% |
| 2 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 382 | 29.3% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 326 | 25.0% |
| 4 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 251 | 19.3% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 113 | 8.7% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 90 | 6.9% |
| 7 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 90 | 6.9% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 56 | 4.3% |
| 9 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 18 | 1.4% |
| 10 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 13 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 638 | 0.76 | [AS6939](https://asrank.caida.org/asns/6939) (86%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 382 | 0.75 | [AS9002](https://asrank.caida.org/asns/9002) (85%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 18 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 13 | 0.74 | [AS3356](https://asrank.caida.org/asns/3356) (85%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 251 | 0.52 | [AS8400](https://asrank.caida.org/asns/8400) (59%) |


### November 2026

Chokepoint coverage: **32.4%** of international tests traverse the single most-used transit AS (AS6762), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.215$, top operator AS5511 carries 32.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.215$, top operator AS5511 carries 32.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.215$, top operator AS5511 carries 32.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 393 | 32.4% |
| 2 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 393 | 32.4% |
| 3 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 330 | 27.2% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 270 | 22.3% |
| 5 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 231 | 19.1% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 230 | 19.0% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 86 | 7.1% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 60 | 5.0% |
| 9 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 17 | 1.4% |
| 10 | [AS15958](https://asrank.caida.org/asns/15958) | CETIN Ltd. Belgrade | RS | 11 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7155](https://asrank.caida.org/asns/7155) (ViaSat,Inc.) | 623 | 0.53 | [AS5511](https://asrank.caida.org/asns/5511) (63%) |
| [AS8585](https://asrank.caida.org/asns/8585) (Crnogorski Telekom a.d.P.) | 330 | 0.70 | [AS9002](https://asrank.caida.org/asns/9002) (82%) |
| [AS15397](https://asrank.caida.org/asns/15397) (Telenor d.o.o. Podgorica) | 11 | 1.00 | [AS15958](https://asrank.caida.org/asns/15958) (100%) |
| [AS43846](https://asrank.caida.org/asns/43846) (Telemach d.o.o.) | 14 | 0.51 | [AS3356](https://asrank.caida.org/asns/3356) (57%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 231 | 0.56 | [AS8400](https://asrank.caida.org/asns/8400) (67%) |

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


### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0516), and lowest for **2 AS hops** (mean loss 0.0007). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 316 | 0.0000 | 0.0184 | [0.0000, 0.0022] |
| 2 | 2 | 0.0007 | 0.0007 | [0.0005, 0.0009] |
| 3 | 1 | 0.0516 | 0.0516 | [0.0516, 0.0516] |
| 4 | 98 | 0.0386 | 0.0428 | [0.0018, 0.0663] |
| 5 | 7 | 0.0015 | 0.0202 | [0.0000, 0.0197] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0267), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 297 | 9 | 0.0000 | 0.0195 |
| 50–200 km | 21 | 88 | 0.0000 | 0.0003 |
| 200–1,000 km | 12 | 322 | 0.0036 | 0.0110 |
| 1,000–5,000 km | 323 | 1,377 | 0.0037 | 0.0267 |

### January 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0447), and lowest for **2 AS hops** (mean loss 0.0134). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 2,878 | 0.0010 | 0.0332 | [0.0000, 0.0640] |
| 2 | 75 | 0.0038 | 0.0134 | [0.0014, 0.0237] |
| 3 | 12 | 0.0054 | 0.0191 | [0.0014, 0.0284] |
| 4 | 502 | 0.0305 | 0.0447 | [0.0016, 0.0761] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0368), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,801 | 9 | 0.0011 | 0.0325 |
| 50–200 km | 153 | 86 | 0.0062 | 0.0368 |
| 200–1,000 km | 282 | 772 | 0.0001 | 0.0182 |
| 1,000–5,000 km | 2,629 | 1,117 | 0.0056 | 0.0337 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1334), and lowest for **2 AS hops** (mean loss 0.0172). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 10,440 | 0.0009 | 0.0326 | [0.0000, 0.0628] |
| 2 | 182 | 0.0039 | 0.0172 | [0.0012, 0.0208] |
| 3 | 30 | 0.0142 | 0.0303 | [0.0004, 0.0417] |
| 4 | 1,142 | 0.0297 | 0.0471 | [0.0022, 0.0795] |
| 5 | 43 | 0.1326 | 0.1334 | [0.1045, 0.1670] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0555), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 10,280 | 9 | 0.0008 | 0.0316 |
| 50–200 km | 345 | 76 | 0.0596 | 0.0555 |
| 200–1,000 km | 1,405 | 801 | 0.0000 | 0.0180 |
| 1,000–5,000 km | 7,790 | 1,117 | 0.0167 | 0.0414 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0622), and lowest for **5 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 11,496 | 0.0011 | 0.0326 | [0.0000, 0.0623] |
| 2 | 313 | 0.0033 | 0.0108 | [0.0015, 0.0102] |
| 3 | 11 | 0.0445 | 0.0622 | [0.0308, 0.0995] |
| 4 | 1,303 | 0.0377 | 0.0510 | [0.0051, 0.0780] |
| 5 | 1 | 0.0001 | 0.0001 | [0.0001, 0.0001] |
| 6 | 1 | 0.0024 | 0.0024 | [0.0024, 0.0024] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0435), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 11,668 | 9 | 0.0014 | 0.0323 |
| 50–200 km | 210 | 111 | 0.0009 | 0.0177 |
| 200–1,000 km | 1,503 | 801 | 0.0000 | 0.0195 |
| 1,000–5,000 km | 7,565 | 1,146 | 0.0184 | 0.0435 |

### April 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0569), and lowest for **2 AS hops** (mean loss 0.0131). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 10,014 | 0.0009 | 0.0299 | [0.0000, 0.0576] |
| 2 | 347 | 0.0038 | 0.0131 | [0.0019, 0.0093] |
| 3 | 14 | 0.0326 | 0.0482 | [0.0111, 0.0534] |
| 4 | 1,276 | 0.0433 | 0.0569 | [0.0061, 0.0904] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0404), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 10,096 | 9 | 0.0012 | 0.0295 |
| 50–200 km | 265 | 86 | 0.0000 | 0.0214 |
| 200–1,000 km | 564 | 326 | 0.0000 | 0.0210 |
| 1,000–5,000 km | 7,669 | 1,148 | 0.0125 | 0.0404 |

### May 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1313), and lowest for **2 AS hops** (mean loss 0.0120). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 7,960 | 0.0009 | 0.0321 | [0.0000, 0.0612] |
| 2 | 207 | 0.0037 | 0.0120 | [0.0017, 0.0107] |
| 3 | 35 | 0.0132 | 0.0348 | [0.0000, 0.0587] |
| 4 | 1,008 | 0.0372 | 0.0556 | [0.0033, 0.0962] |
| 5 | 18 | 0.1461 | 0.1313 | [0.1030, 0.1628] |
| 6 | 1 | 0.1071 | 0.1071 | [0.1071, 0.1071] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0904), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 7,648 | 9 | 0.0010 | 0.0307 |
| 50–200 km | 519 | 86 | 0.0387 | 0.0452 |
| 200–1,000 km | 288 | 325 | 0.0086 | 0.0370 |
| 1,000–5,000 km | 6,620 | 1,148 | 0.0106 | 0.0405 |
| $>5{,}000$ km | 2 | 15,461 | 0.0904 | 0.0904 |

### June 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1385), and lowest for **6 AS hops** (mean loss 0.0009). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 5,938 | 0.0006 | 0.0263 | [0.0000, 0.0485] |
| 2 | 140 | 0.0056 | 0.0220 | [0.0020, 0.0210] |
| 3 | 32 | 0.0620 | 0.0596 | [0.0151, 0.0932] |
| 4 | 706 | 0.0290 | 0.0466 | [0.0024, 0.0773] |
| 5 | 19 | 0.1390 | 0.1385 | [0.0908, 0.1761] |
| 6 | 1 | 0.0009 | 0.0009 | [0.0009, 0.0009] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0502), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 5,696 | 9 | 0.0007 | 0.0257 |
| 50–200 km | 370 | 64 | 0.0018 | 0.0332 |
| 200–1,000 km | 384 | 412 | 0.0342 | 0.0502 |
| 1,000–5,000 km | 3,921 | 1,117 | 0.0103 | 0.0394 |
| $>5{,}000$ km | 1 | 20,787 | 0.0000 | 0.0000 |

### July 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0595), and lowest for **2 AS hops** (mean loss 0.0136). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 2,104 | 0.0000 | 0.0223 | [0.0000, 0.0199] |
| 2 | 27 | 0.0037 | 0.0136 | [0.0019, 0.0096] |
| 3 | 7 | 0.0117 | 0.0343 | [0.0026, 0.0514] |
| 4 | 464 | 0.0308 | 0.0439 | [0.0048, 0.0688] |
| 5 | 10 | 0.0700 | 0.0595 | [0.0382, 0.0812] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0412), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,799 | 9 | 0.0001 | 0.0232 |
| 50–200 km | 333 | 64 | 0.0000 | 0.0169 |
| 200–1,000 km | 266 | 992 | 0.0415 | 0.0407 |
| 1,000–5,000 km | 1,034 | 1,117 | 0.0197 | 0.0412 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0465), and lowest for **2 AS hops** (mean loss 0.0096). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 2,722 | 0.0003 | 0.0207 | [0.0000, 0.0298] |
| 2 | 62 | 0.0022 | 0.0096 | [0.0011, 0.0047] |
| 3 | 18 | 0.0177 | 0.0416 | [0.0013, 0.0833] |
| 4 | 1,022 | 0.0291 | 0.0411 | [0.0015, 0.0708] |
| 5 | 34 | 0.0264 | 0.0465 | [0.0042, 0.0637] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0364), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,750 | 21 | 0.0003 | 0.0203 |
| 50–200 km | 34 | 87 | 0.0003 | 0.0271 |
| 200–1,000 km | 110 | 558 | 0.0010 | 0.0260 |
| 1,000–5,000 km | 1,751 | 1,157 | 0.0140 | 0.0364 |

### September 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.2955), and lowest for **2 AS hops** (mean loss 0.0114). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 6,580 | 0.0009 | 0.0325 | [0.0000, 0.0578] |
| 2 | 283 | 0.0042 | 0.0114 | [0.0019, 0.0094] |
| 3 | 51 | 0.0308 | 0.0575 | [0.0046, 0.0928] |
| 4 | 1,902 | 0.0430 | 0.0568 | [0.0026, 0.0955] |
| 5 | 11 | 0.0397 | 0.0368 | [0.0304, 0.0525] |
| 7 | 1 | 0.2955 | 0.2955 | [0.2955, 0.2955] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0460), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6,508 | 22 | 0.0014 | 0.0320 |
| 50–200 km | 355 | 93 | 0.0000 | 0.0244 |
| 200–1,000 km | 380 | 848 | 0.0235 | 0.0460 |
| 1,000–5,000 km | 5,946 | 1,199 | 0.0127 | 0.0436 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0645), and lowest for **2 AS hops** (mean loss 0.0194). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 6,352 | 0.0010 | 0.0333 | [0.0000, 0.0585] |
| 2 | 217 | 0.0050 | 0.0194 | [0.0018, 0.0133] |
| 3 | 24 | 0.0439 | 0.0621 | [0.0008, 0.1261] |
| 4 | 1,281 | 0.0533 | 0.0645 | [0.0066, 0.1050] |
| 5 | 18 | 0.0379 | 0.0603 | [0.0183, 0.0677] |
| 6 | 1 | 0.0367 | 0.0367 | [0.0367, 0.0367] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0499), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6,249 | 36 | 0.0018 | 0.0340 |
| 50–200 km | 424 | 117 | 0.0000 | 0.0161 |
| 200–1,000 km | 394 | 955 | 0.0399 | 0.0499 |
| 1,000–5,000 km | 5,784 | 1,191 | 0.0082 | 0.0429 |

### November 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0437), and lowest for **5 AS hops** (mean loss 0.0249). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 6,471 | 0.0006 | 0.0302 | [0.0000, 0.0534] |
| 2 | 202 | 0.0043 | 0.0338 | [0.0019, 0.0195] |
| 3 | 94 | 0.0061 | 0.0437 | [0.0002, 0.0709] |
| 4 | 2,724 | 0.0178 | 0.0431 | [0.0000, 0.0790] |
| 5 | 15 | 0.0090 | 0.0249 | [0.0000, 0.0364] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0459), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6,385 | 20 | 0.0009 | 0.0308 |
| 50–200 km | 326 | 92 | 0.0000 | 0.0209 |
| 200–1,000 km | 182 | 340 | 0.0078 | 0.0459 |
| 1,000–5,000 km | 5,851 | 1,210 | 0.0069 | 0.0403 |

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

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### December 2025

Only 4.2% of schools (1 of 24) are underserved (RTT $\geq 15.4$ ms and loss $\geq 0.0106$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **24**
- Underserved (top quartile RTT + loss): **1** (4.2%)
- Thresholds: RTT $\geq 15.4$ ms, loss $\geq 0.0106$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 12 | 4.9 | 49.2 | 0.0000 | 0 |
| [AS43940](https://asrank.caida.org/asns/43940) | 11 | 14.0 | 84.2 | 0.0016 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 1 | 32.3 | 78.5 | 0.0326 | 1 |

### January 2026

Only 2.3% of schools (7 of 301) are underserved (RTT $\geq 17.8$ ms and loss $\geq 0.0497$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **301**
- Underserved (top quartile RTT + loss): **7** (2.3%)
- Thresholds: RTT $\geq 17.8$ ms, loss $\geq 0.0497$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 168 | 6.5 | 24.1 | 0.0006 | 4 |
| [AS43940](https://asrank.caida.org/asns/43940) | 105 | 14.2 | 50.3 | 0.0095 | 0 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 33.9 | 21.0 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 6 | 5.7 | 11.4 | 0.0107 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 6 | 31.3 | 146.2 | 0.0540 | 3 |

### February 2026

Only 1.6% of schools (9 of 563) are underserved (RTT $\geq 16.8$ ms and loss $\geq 0.0659$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **563**
- Underserved (top quartile RTT + loss): **9** (1.6%)
- Thresholds: RTT $\geq 16.8$ ms, loss $\geq 0.0659$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 364 | 6.4 | 22.6 | 0.0041 | 6 |
| [AS43940](https://asrank.caida.org/asns/43940) | 164 | 14.6 | 48.0 | 0.0033 | 0 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 41.6 | 22.0 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 12 | 6.2 | 13.5 | 0.0032 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 6 | 32.2 | 146.6 | 0.0528 | 3 |
| [AS198961](https://asrank.caida.org/asns/198961) | 1 | 40.5 | 13.5 | 0.0194 | 0 |

### March 2026

Only 2.8% of schools (16 of 573) are underserved (RTT $\geq 16.6$ ms and loss $\geq 0.0623$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **573**
- Underserved (top quartile RTT + loss): **16** (2.8%)
- Thresholds: RTT $\geq 16.6$ ms, loss $\geq 0.0623$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 371 | 6.4 | 22.2 | 0.0028 | 11 |
| [AS43940](https://asrank.caida.org/asns/43940) | 162 | 14.6 | 49.3 | 0.0067 | 2 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 41.6 | 21.7 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 15 | 6.1 | 15.6 | 0.0028 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 9 | 31.9 | 420.1 | 0.0378 | 3 |

### April 2026

Only 1.6% of schools (9 of 556) are underserved (RTT $\geq 15.9$ ms and loss $\geq 0.0642$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **556**
- Underserved (top quartile RTT + loss): **9** (1.6%)
- Thresholds: RTT $\geq 15.9$ ms, loss $\geq 0.0642$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 360 | 6.2 | 22.9 | 0.0047 | 6 |
| [AS43940](https://asrank.caida.org/asns/43940) | 161 | 14.5 | 49.0 | 0.0050 | 1 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 42.0 | 23.2 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 14 | 7.4 | 22.6 | 0.0041 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 4 | 31.3 | 167.0 | 0.0528 | 2 |
| [AS198961](https://asrank.caida.org/asns/198961) | 1 | 39.8 | 16.6 | 0.0017 | 0 |

### May 2026

Only 2.2% of schools (10 of 453) are underserved (RTT $\geq 15.6$ ms and loss $\geq 0.0607$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **453**
- Underserved (top quartile RTT + loss): **10** (2.2%)
- Thresholds: RTT $\geq 15.6$ ms, loss $\geq 0.0607$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 267 | 6.2 | 22.7 | 0.0019 | 4 |
| [AS43940](https://asrank.caida.org/asns/43940) | 149 | 14.4 | 50.2 | 0.0056 | 4 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 42.3 | 19.1 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 15 | 6.1 | 17.9 | 0.0029 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 5 | 30.5 | 91.0 | 0.0532 | 2 |
| [AS198961](https://asrank.caida.org/asns/198961) | 1 | 46.0 | 7.2 | 0.0538 | 0 |

### June 2026

Only 2.9% of schools (13 of 451) are underserved (RTT $\geq 18.5$ ms and loss $\geq 0.0522$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **451**
- Underserved (top quartile RTT + loss): **13** (2.9%)
- Thresholds: RTT $\geq 18.5$ ms, loss $\geq 0.0522$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 280 | 7.0 | 24.2 | 0.0009 | 10 |
| [AS43940](https://asrank.caida.org/asns/43940) | 126 | 14.0 | 54.5 | 0.0075 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 17 | 31.7 | 209.8 | 0.0260 | 3 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 47.4 | 22.6 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 10 | 8.1 | 20.9 | 0.0051 | 0 |
| [AS198961](https://asrank.caida.org/asns/198961) | 2 | 39.9 | 14.6 | 0.0163 | 0 |

### July 2026

Only 7.6% of schools (13 of 170) are underserved (RTT $\geq 21.1$ ms and loss $\geq 0.0276$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **170**
- Underserved (top quartile RTT + loss): **13** (7.6%)
- Thresholds: RTT $\geq 21.1$ ms, loss $\geq 0.0276$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 118 | 6.5 | 31.4 | 0.0002 | 4 |
| [AS43940](https://asrank.caida.org/asns/43940) | 34 | 15.0 | 83.0 | 0.0112 | 3 |
| [AS42560](https://asrank.caida.org/asns/42560) | 10 | 32.2 | 217.8 | 0.0377 | 6 |
| [AS7155](https://asrank.caida.org/asns/7155) | 5 | 40.5 | 24.7 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 3 | 7.8 | 11.2 | 0.0037 | 0 |

### August 2026

Only 6.0% of schools (15 of 250) are underserved (RTT $\geq 20.2$ ms and loss $\geq 0.0257$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **250**
- Underserved (top quartile RTT + loss): **15** (6.0%)
- Thresholds: RTT $\geq 20.2$ ms, loss $\geq 0.0257$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 169 | 8.2 | 27.8 | 0.0004 | 8 |
| [AS43940](https://asrank.caida.org/asns/43940) | 52 | 13.8 | 78.5 | 0.0104 | 1 |
| [AS42560](https://asrank.caida.org/asns/42560) | 13 | 31.8 | 110.6 | 0.0169 | 5 |
| [AS7155](https://asrank.caida.org/asns/7155) | 12 | 36.6 | 24.3 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 3 | 2.7 | 24.9 | 0.0020 | 0 |
| [AS198961](https://asrank.caida.org/asns/198961) | 1 | 47.2 | 10.7 | 0.0566 | 1 |

### September 2026

Only 3.8% of schools (20 of 523) are underserved (RTT $\geq 17.8$ ms and loss $\geq 0.0577$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **523**
- Underserved (top quartile RTT + loss): **20** (3.8%)
- Thresholds: RTT $\geq 17.8$ ms, loss $\geq 0.0577$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 331 | 7.1 | 22.9 | 0.0005 | 16 |
| [AS43940](https://asrank.caida.org/asns/43940) | 153 | 14.3 | 51.6 | 0.0072 | 1 |
| [AS15397](https://asrank.caida.org/asns/15397) | 17 | 6.4 | 27.7 | 0.0048 | 0 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 36.8 | 21.6 | 0.0000 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 6 | 31.5 | 305.7 | 0.0499 | 3 |

### October 2026

Only 1.5% of schools (7 of 461) are underserved (RTT $\geq 16.6$ ms and loss $\geq 0.0588$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **461**
- Underserved (top quartile RTT + loss): **7** (1.5%)
- Thresholds: RTT $\geq 16.6$ ms, loss $\geq 0.0588$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 284 | 6.7 | 27.8 | 0.0017 | 4 |
| [AS43940](https://asrank.caida.org/asns/43940) | 138 | 14.3 | 49.4 | 0.0065 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 17 | 6.3 | 22.6 | 0.0052 | 0 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 38.0 | 22.8 | 0.0000 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 5 | 32.2 | 227.4 | 0.0613 | 3 |
| [AS198961](https://asrank.caida.org/asns/198961) | 1 | 39.3 | 13.6 | 0.0143 | 0 |

### November 2026

Only 2.2% of schools (10 of 451) are underserved (RTT $\geq 17.1$ ms and loss $\geq 0.0591$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **451**
- Underserved (top quartile RTT + loss): **10** (2.2%)
- Thresholds: RTT $\geq 17.1$ ms, loss $\geq 0.0591$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 283 | 6.8 | 23.1 | 0.0009 | 7 |
| [AS43940](https://asrank.caida.org/asns/43940) | 134 | 14.4 | 45.7 | 0.0049 | 1 |
| [AS7155](https://asrank.caida.org/asns/7155) | 16 | 42.4 | 20.7 | 0.0000 | 0 |
| [AS15397](https://asrank.caida.org/asns/15397) | 11 | 6.3 | 36.8 | 0.0084 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 3 | 31.4 | 455.3 | 0.0314 | 1 |
| [AS43846](https://asrank.caida.org/asns/43846) | 3 | 31.5 | 224.2 | 0.0515 | 1 |
| [AS198961](https://asrank.caida.org/asns/198961) | 1 | 42.5 | 13.5 | 0.0144 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 11,561 of 12,744 traceroutes (90.7%) were attributed to a school, covering 291 of 291 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 857 client IPs carry 291 schools: counting IPs overstates the school count by $2.95\times$. 97 IPs (11.3%) serve more than one school (up to 20), and 204 schools (70.1%) appear on more than one IP (up to 22). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 267 schools with at least 5 attributed tests, median RTT across schools is 14 ms and 7 (2.6%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 1.6% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 20% of the variance in school median RTT (log scale; 4 ISPs, 266 schools), leaving 80% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.16$ | $0.009$ | 267 | yes |
| AS path length vs median RTT | $+0.30$ | $<10^{-4}$ | 267 | yes |
| Transit countries vs median RTT | $+0.36$ | $<10^{-4}$ | 267 | yes |
| Path churn vs median loss | $-0.04$ | $0.502$ | 267 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 1 distinct IXPs; 160 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 160 | 1.4% | 73 | Drustvo za telekomunikacije "MTEL" DOO ([AS43940](https://asrank.caida.org/asns/43940)), Telenor d.o.o. Podgorica ([AS15397](https://asrank.caida.org/asns/15397)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `e79e3e0a` | Drustvo za telekomunikacije "MTEL" DOO ([AS43940](https://asrank.caida.org/asns/43940)) | Podgorica-Podgorica-ME | 15 | 82 | 1.5 | 0.006 | 7% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 3 |  |
| `c4e90b68` | Telemach d.o.o. ([AS8585](https://asrank.caida.org/asns/8585)) | Podgorica-Podgorica-ME | 33 | 82 | 4.1 | 0.022 | 9% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 1 |  |
| `e461107f` | Telemach d.o.o. ([AS8585](https://asrank.caida.org/asns/8585)) | Podgorica-Podgorica-ME | 5 | 70 | 7.1 | 0.000 | 0% | — | 1 |  |
| `affec05a` | Telemach d.o.o. ([AS8585](https://asrank.caida.org/asns/8585)) | Podgorica-Podgorica-ME | 7 | 54 | 1.5 | 0.002 | 0% | — | 1 |  |
| `e4791b7a` | Drustvo za telekomunikacije "MTEL" DOO ([AS43940](https://asrank.caida.org/asns/43940)) | Podgorica-Podgorica-ME | 21 | 47 | 2.0 | 0.000 | 0% | — | 3 |  |
| `6a578738` | Orion Telekom Tim d.o.o.Beograd ([AS198961](https://asrank.caida.org/asns/198961)) | Podgorica-Podgorica-ME | 7 | 44 | 13.6 | 0.013 | 0% | — | 5 |  |
| `cdcfa189` | Drustvo za telekomunikacije "MTEL" DOO ([AS43940](https://asrank.caida.org/asns/43940)) | Podgorica-Podgorica-ME | 36 | 33 | 10.7 | 0.000 | 3% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 3 |  |
| `47a88045` | Telemach d.o.o. ([AS8585](https://asrank.caida.org/asns/8585)) | Podgorica-Podgorica-ME | 5 | 33 | 8.7 | 0.000 | 0% | — | 1 |  |
| `c6b20f3f` | Telemach d.o.o. Sarajevo ([AS43846](https://asrank.caida.org/asns/43846)) | Podgorica-Podgorica-ME | 106 | 32 | 212.1 | 0.048 | 0% | — | 4 |  |
| `80f5f0d5` | Telemach d.o.o. Sarajevo ([AS43846](https://asrank.caida.org/asns/43846)) | Podgorica-Podgorica-ME | 60 | 32 | 269.8 | 0.070 | 0% | — | 4 | yes |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Telemach d.o.o. | [AS8585](https://asrank.caida.org/asns/8585) | 147 | 8 | 13 | 0% ± 1% | 4 |
| Drustvo za telekomunikacije "MTEL" DOO | [AS43940](https://asrank.caida.org/asns/43940) | 108 | 14 | 3 | 3% ± 5% | 1 |
| Telenor d.o.o. Podgorica | [AS15397](https://asrank.caida.org/asns/15397) | 7 | 7 | 5 | 4% ± 4% | 0 |
| Telemach d.o.o. Sarajevo | [AS43846](https://asrank.caida.org/asns/43846) | 4 | 32 | 2 | 3% ± 5% | 2 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 4,708 of 11,561 attributed tests (40.7%) reported a Wi-Fi link, across 187 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **6% of Wi-Fi tests (271, across 44 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.02 km from the school GIGA has registered, but 0 km at the 90th percentile and 83 km at worst, with 72 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 155 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 81 | 52% |
| Generation | 802.11ac | 56 | 36% |
| Generation | 802.11ax | 12 | 8% |
| Generation | 802.11g | 6 | 4% |
| Band | 2.4 GHz | 93 | 60% |
| Band | 5 GHz | 62 | 40% |
| Security | WPA2 | 144 | 93% |
| Security | WPA3 | 8 | 5% |
| Security | Open | 3 | 2% |

3 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 270 Mb/s against a median measured 32.1 Mb/s — a ratio of 0.14. Only 8.6% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

86 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.07$ | $0.375$ | 155 | no |
| Signal strength vs RTT | $+0.19$ | $0.017$ | 155 | yes |
| Signal strength vs loss | $+0.18$ | $0.023$ | 155 | yes |
| Radio rate vs throughput | $+0.51$ | $<10^{-4}$ | 155 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 15% (2 groups, 155 schools); Wi-Fi generation explains 15% (4 groups, 155 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 93 | 19.2 | 144 | -56 | 16 |
| 5 GHz | 62 | 49.6 | 580 | -58 | 14 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 81 | 20.8 | 144 | 16 |
| 802.11ac | 56 | 48.5 | 516 | 14 |
| 802.11ax | 12 | 35.3 | 333 | 4 |
| 802.11g | 6 | 6.6 | 54 | 17 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### February 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### March 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### April 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### May 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### June 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### July 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### August 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### September 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### October 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### November 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._


### December 2025

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (17.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (91 tests); quietest: 04:00 (1)
- Median RTT: best at 19:00 (5.8 ms), worst at 22:00 (23.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 144 | 13.6 | 54.4 | 0.0006 |
| Tuesday | 137 | 12.3 | 64.5 | 0.0005 |
| Wednesday | 120 | 12.0 | 75.3 | 0.0006 |
| Thursday | 106 | 13.5 | 61.1 | 0.0001 |
| Friday | 105 | 12.6 | 51.8 | 0.0000 |
| Saturday | 19 | 14.0 | 18.7 | 0.0001 |
| Sunday | 22 | 14.1 | 29.9 | 0.0000 |

- Tests/day: mean=33, min=1, max=69
- IPs/day: mean=9

### January 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

There is a pronounced diurnal RTT swing of **32.5 ms** between the best hour (16:00, 8.3 ms) and the worst (22:00, 40.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (895 tests); quietest: 05:00 (1)
- Median RTT: best at 16:00 (8.3 ms), worst at 22:00 (40.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 764 | 13.0 | 38.0 | 0.0037 |
| Tuesday | 921 | 13.7 | 31.4 | 0.0011 |
| Wednesday | 1,050 | 13.4 | 28.5 | 0.0025 |
| Thursday | 1,163 | 13.2 | 38.7 | 0.0036 |
| Friday | 1,464 | 13.5 | 36.2 | 0.0040 |
| Saturday | 320 | 13.2 | 65.5 | 0.0001 |
| Sunday | 183 | 13.5 | 86.0 | 0.0017 |

- Tests/day: mean=150, min=3, max=911
- IPs/day: mean=41

### February 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (16.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,605 tests); quietest: 05:00 (6)
- Median RTT: best at 13:00 (8.3 ms), worst at 02:00 (24.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,884 | 13.2 | 36.8 | 0.0035 |
| Tuesday | 3,723 | 12.9 | 40.8 | 0.0036 |
| Wednesday | 3,678 | 13.1 | 40.0 | 0.0032 |
| Thursday | 3,716 | 13.0 | 39.3 | 0.0039 |
| Friday | 3,424 | 13.1 | 39.8 | 0.0033 |
| Saturday | 718 | 13.1 | 77.3 | 0.0019 |
| Sunday | 677 | 12.8 | 69.4 | 0.0006 |

- Tests/day: mean=583, min=1, max=990
- IPs/day: mean=173

### March 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (15.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,916 tests); quietest: 05:00 (10)
- Median RTT: best at 04:00 (5.6 ms), worst at 02:00 (21.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,638 | 13.0 | 37.3 | 0.0041 |
| Tuesday | 4,687 | 12.8 | 37.3 | 0.0033 |
| Wednesday | 3,620 | 12.9 | 37.8 | 0.0026 |
| Thursday | 3,544 | 12.7 | 40.5 | 0.0038 |
| Friday | 3,110 | 12.8 | 41.4 | 0.0025 |
| Saturday | 650 | 12.2 | 84.2 | 0.0017 |
| Sunday | 697 | 12.8 | 84.0 | 0.0037 |

- Tests/day: mean=537, min=3, max=1,117
- IPs/day: mean=165

### April 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

There is a pronounced diurnal RTT swing of **28.0 ms** between the best hour (01:00, 4.5 ms) and the worst (21:00, 32.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,422 tests); quietest: 23:00 (8)
- Median RTT: best at 01:00 (4.5 ms), worst at 21:00 (32.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,926 | 13.2 | 41.9 | 0.0037 |
| Tuesday | 3,415 | 12.6 | 40.8 | 0.0033 |
| Wednesday | 4,185 | 12.8 | 39.5 | 0.0029 |
| Thursday | 4,117 | 13.0 | 39.8 | 0.0027 |
| Friday | 2,632 | 12.8 | 43.7 | 0.0025 |
| Saturday | 672 | 10.0 | 89.2 | 0.0023 |
| Sunday | 647 | 11.8 | 87.1 | 0.0019 |

- Tests/day: mean=600, min=29, max=921
- IPs/day: mean=188

### May 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (11.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,685 tests); quietest: 04:00 (6)
- Median RTT: best at 01:00 (5.9 ms), worst at 21:00 (16.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,258 | 12.7 | 39.8 | 0.0039 |
| Tuesday | 3,078 | 12.6 | 41.4 | 0.0034 |
| Wednesday | 2,878 | 12.4 | 40.3 | 0.0033 |
| Thursday | 2,301 | 12.6 | 42.8 | 0.0043 |
| Friday | 2,149 | 12.4 | 45.4 | 0.0028 |
| Saturday | 725 | 12.4 | 83.8 | 0.0010 |
| Sunday | 688 | 8.6 | 84.0 | 0.0012 |

- Tests/day: mean=443, min=2, max=879
- IPs/day: mean=144

### June 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

There is a pronounced diurnal RTT swing of **24.7 ms** between the best hour (05:00, 4.7 ms) and the worst (23:00, 29.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,203 tests); quietest: 02:00 (10)
- Median RTT: best at 05:00 (4.7 ms), worst at 23:00 (29.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,337 | 12.2 | 43.5 | 0.0025 |
| Tuesday | 2,333 | 12.5 | 40.1 | 0.0023 |
| Wednesday | 1,983 | 12.5 | 43.8 | 0.0038 |
| Thursday | 1,255 | 12.4 | 42.0 | 0.0019 |
| Friday | 1,709 | 12.4 | 39.3 | 0.0026 |
| Saturday | 405 | 13.6 | 45.8 | 0.0016 |
| Sunday | 350 | 12.9 | 67.6 | 0.0005 |

- Tests/day: mean=305, min=1, max=594
- IPs/day: mean=121

### July 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

There is a pronounced diurnal RTT swing of **22.2 ms** between the best hour (01:00, 4.6 ms) and the worst (22:00, 26.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (463 tests); quietest: 02:00 (4)
- Median RTT: best at 01:00 (4.6 ms), worst at 22:00 (26.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 489 | 12.6 | 44.9 | 0.0018 |
| Tuesday | 465 | 13.2 | 65.7 | 0.0044 |
| Wednesday | 743 | 10.0 | 51.3 | 0.0013 |
| Thursday | 630 | 9.8 | 50.4 | 0.0020 |
| Friday | 635 | 10.0 | 50.3 | 0.0017 |
| Saturday | 258 | 13.1 | 58.6 | 0.0024 |
| Sunday | 212 | 13.5 | 29.4 | 0.0021 |

- Tests/day: mean=95, min=1, max=246
- IPs/day: mean=39

### August 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (13.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (780 tests); quietest: 02:00 (8)
- Median RTT: best at 07:00 (12.2 ms), worst at 20:00 (25.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,078 | 13.1 | 49.4 | 0.0017 |
| Tuesday | 738 | 13.0 | 49.6 | 0.0027 |
| Wednesday | 716 | 12.9 | 49.4 | 0.0020 |
| Thursday | 798 | 13.3 | 49.7 | 0.0013 |
| Friday | 726 | 12.8 | 51.7 | 0.0018 |
| Saturday | 284 | 17.4 | 50.3 | 0.0012 |
| Sunday | 305 | 15.9 | 45.7 | 0.0015 |

- Tests/day: mean=119, min=6, max=348
- IPs/day: mean=54

### September 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (12.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,680 tests); quietest: 05:00 (9)
- Median RTT: best at 04:00 (8.4 ms), worst at 21:00 (20.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,392 | 13.6 | 39.6 | 0.0033 |
| Tuesday | 2,805 | 13.5 | 40.2 | 0.0050 |
| Wednesday | 2,946 | 13.2 | 37.4 | 0.0049 |
| Thursday | 2,283 | 13.3 | 37.8 | 0.0038 |
| Friday | 2,039 | 13.2 | 40.9 | 0.0042 |
| Saturday | 360 | 13.4 | 45.6 | 0.0037 |
| Sunday | 365 | 14.0 | 37.3 | 0.0026 |

- Tests/day: mean=347, min=1, max=749
- IPs/day: mean=133

### October 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (19.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,632 tests); quietest: 05:00 (9)
- Median RTT: best at 06:00 (6.0 ms), worst at 21:00 (25.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,214 | 13.3 | 40.5 | 0.0034 |
| Tuesday | 2,254 | 13.5 | 41.2 | 0.0038 |
| Wednesday | 2,322 | 13.2 | 40.5 | 0.0039 |
| Thursday | 2,708 | 13.2 | 41.7 | 0.0028 |
| Friday | 2,591 | 13.4 | 43.4 | 0.0058 |
| Saturday | 446 | 13.5 | 50.5 | 0.0031 |
| Sunday | 316 | 13.3 | 53.7 | 0.0013 |

- Tests/day: mean=367, min=1, max=654
- IPs/day: mean=138

### November 2026

_Day-of-week and hour-of-day are in local time (Europe/Podgorica)._

RTT variation across the day is modest (12.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,720 tests); quietest: 04:00 (9)
- Median RTT: best at 02:00 (5.2 ms), worst at 21:00 (17.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,054 | 13.6 | 36.9 | 0.0026 |
| Tuesday | 2,536 | 13.5 | 36.7 | 0.0028 |
| Wednesday | 2,490 | 13.5 | 36.9 | 0.0033 |
| Thursday | 2,307 | 13.5 | 37.6 | 0.0019 |
| Friday | 1,655 | 13.4 | 37.6 | 0.0019 |
| Saturday | 289 | 13.1 | 53.4 | 0.0005 |
| Sunday | 413 | 13.4 | 53.3 | 0.0005 |

- Tests/day: mean=344, min=1, max=684
- IPs/day: mean=127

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


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is low at 64.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 65.5% | 29 |
| tgd01 | 64.9% | 624 |

The median detour ratio $\rho = 2.29$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 68.06$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=68.06, median=2.29
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 3.64 | 4.56 | 29 |
| tgd01 | 71.06 | 2.29 | 624 |

Path stability is high: 91.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 34
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 91.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 116 / 653 measurements have a reverse traceroute (17.8%)
- Forward/reverse AS path match: 62.9%
- Mean forward AS length: 2.0, reverse: 1.8

### January 2026

Reachability is low at 59.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 34.6% | 503 |
| mil05 | 0.0% | 45 |
| mil06 | 0.0% | 49 |
| mil07 | 0.0% | 55 |
| mil09 | 0.0% | 6 |
| tgd01 | 63.2% | 5,207 |

The median detour ratio $\rho = 1.38$ indicates moderate routing inefficiency. Typical paths are about 38\% longer than the geographic optimum.

The mean is $\rho = 49.68$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=49.68, median=1.38
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 3.21 | 2.25 | 503 |
| mil05 | 7.14 | 7.19 | 45 |
| mil06 | 2.30 | 2.39 | 49 |
| mil07 | 2.62 | 3.30 | 55 |
| mil09 | 1.03 | 1.03 | 6 |
| tgd01 | 55.54 | 1.00 | 5,207 |

Path stability is high: 99.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 416
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 333 / 5,865 measurements have a reverse traceroute (5.7%)
- Forward/reverse AS path match: 63.1%
- Mean forward AS length: 1.8, reverse: 1.6

### February 2026

Reachability is low at 59.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 29.3% | 1,973 |
| tgd01 | 63.1% | 17,847 |

The median detour ratio $\rho = 1.01$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 45.77$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=45.77, median=1.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.90 | 2.25 | 1,973 |
| tgd01 | 50.51 | 1.00 | 17,847 |

Path stability is high: 98.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 853
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 98.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 19,820 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 62.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 29.7% | 2,062 |
| sof01 | 100.0% | 1 |
| tgd01 | 66.3% | 18,883 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 42.24$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=42.24, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 3.09 | 2.25 | 2,062 |
| sof01 | 3.99 | 3.99 | 1 |
| tgd01 | 46.52 | 1.00 | 18,883 |

Path stability is high: 94.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 847
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 593 / 20,946 measurements have a reverse traceroute (2.8%)
- Forward/reverse AS path match: 74.0%
- Mean forward AS length: 1.6, reverse: 1.4

### April 2026

Reachability is low at 62.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 30.6% | 1,736 |
| tgd01 | 66.0% | 16,858 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 45.47$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=45.47, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 5.29 | 4.68 | 1,736 |
| tgd01 | 49.60 | 1.00 | 16,858 |

Path stability is high: 99.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 827
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3,321 / 18,594 measurements have a reverse traceroute (17.9%)
- Forward/reverse AS path match: 75.3%
- Mean forward AS length: 1.5, reverse: 1.4

### May 2026

Reachability is low at 61.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 61.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 30.3% | 1,471 |
| tgd01 | 64.6% | 13,606 |

The median detour ratio $\rho = 1.01$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 45.92$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=45.92, median=1.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 6.16 | 6.22 | 1,471 |
| tgd01 | 50.22 | 1.00 | 13,606 |

Path stability is high: 97.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 682
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,677 / 15,077 measurements have a reverse traceroute (17.8%)
- Forward/reverse AS path match: 69.6%
- Mean forward AS length: 1.6, reverse: 1.5

### June 2026

Reachability is low at 65.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 65.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 36.9% | 966 |
| oma396982 | 100.0% | 27 |
| tgd01 | 68.8% | 9,379 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 40.03$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=40.03, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 5.75 | 4.70 | 966 |
| oma396982 | 1.02 | 1.01 | 27 |
| tgd01 | 43.68 | 1.00 | 9,379 |

Path stability is high: 95.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 643
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,674 / 10,372 measurements have a reverse traceroute (25.8%)
- Forward/reverse AS path match: 73.7%
- Mean forward AS length: 1.6, reverse: 1.5

### July 2026

Reachability stands at 76.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 76.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 64.0% | 228 |
| fog202870 | 31.0% | 29 |
| mil05 | 0.0% | 2 |
| mil06 | 0.0% | 4 |
| tgd01 | 77.5% | 3,169 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 37.52$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=37.52, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 4.60 | 4.67 | 228 |
| fog202870 | 4.35 | 2.47 | 29 |
| mil05 | 7.19 | 7.19 | 2 |
| mil06 | 2.39 | 2.39 | 4 |
| tgd01 | 40.25 | 1.00 | 3,169 |

Path stability is high: 94.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 251
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 94.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,083 / 3,432 measurements have a reverse traceroute (31.6%)
- Forward/reverse AS path match: 70.2%
- Mean forward AS length: 1.8, reverse: 1.7

### August 2026

Reachability stands at 83.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 83.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 75.2% | 210 |
| fog202870 | 49.0% | 100 |
| lin202870 | 0.0% | 3 |
| mil05 | 0.0% | 7 |
| mil06 | 0.0% | 14 |
| mil07 | 0.0% | 10 |
| mil10 | 0.0% | 2 |
| tgd01 | 84.9% | 4,299 |

The median detour ratio $\rho = 1.06$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 36.26$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=36.26, median=1.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 5.64 | 5.19 | 210 |
| fog202870 | 4.36 | 5.67 | 100 |
| lin202870 | 1.03 | 1.03 | 3 |
| mil05 | 7.20 | 7.20 | 7 |
| mil06 | 2.39 | 2.39 | 14 |
| mil07 | 3.54 | 3.69 | 10 |
| mil10 | 1.03 | 1.03 | 2 |
| tgd01 | 38.77 | 1.04 | 4,299 |

Path stability is high: 92.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 367
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,356 / 4,645 measurements have a reverse traceroute (50.7%)
- Forward/reverse AS path match: 72.6%
- Mean forward AS length: 1.8, reverse: 1.5

### September 2026

Reachability is low at 66.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 66.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 32.7% | 988 |
| fog202870 | 51.1% | 305 |
| tgd01 | 70.2% | 11,897 |

The median detour ratio $\rho = 1.17$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 24.88$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=24.88, median=1.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 7.14 | 8.69 | 988 |
| fog202870 | 5.52 | 6.70 | 305 |
| tgd01 | 26.85 | 1.05 | 11,897 |

Path stability is high: 86.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 755
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 86.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,600 / 13,190 measurements have a reverse traceroute (42.5%)
- Forward/reverse AS path match: 69.2%
- Mean forward AS length: 1.8, reverse: 1.5

### October 2026

Reachability is low at 61.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 61.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 28.2% | 1,133 |
| fog202870 | 71.6% | 169 |
| tgd01 | 64.5% | 11,549 |

The median detour ratio $\rho = 2.72$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 19.42$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=19.42, median=2.72
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 6.72 | 8.69 | 1,133 |
| fog202870 | 8.71 | 7.10 | 169 |
| tgd01 | 20.82 | 1.03 | 11,549 |

Path stability is high: 84.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 686
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 84.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,289 / 12,851 measurements have a reverse traceroute (41.2%)
- Forward/reverse AS path match: 68.7%
- Mean forward AS length: 1.7, reverse: 1.5

### November 2026

Reachability is low at 74.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 74.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 34.1% | 1,066 |
| fog202870 | 77.4% | 146 |
| tgd01 | 78.3% | 11,532 |

The median detour ratio $\rho = 1.20$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 30.63$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=30.63, median=1.20
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 6.81 | 8.96 | 1,066 |
| fog202870 | 8.94 | 7.01 | 146 |
| tgd01 | 33.11 | 1.14 | 11,532 |

Path stability is high: 91.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 652
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 91.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,497 / 12,744 measurements have a reverse traceroute (43.1%)
- Forward/reverse AS path match: 69.8%
- Mean forward AS length: 1.9, reverse: 1.4

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### December 2025

The single largest RTT contributor is **AS8585**, adding a mean of **4.6 ms** per traceroute (121.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 4.6 | 5.5 | 121.2% | 641 |
| [AS5391](https://asrank.caida.org/asns/5391) | 15.3 | 11.6 | 90.2% | 324 |
| [AS8400](https://asrank.caida.org/asns/8400) | 0.4 | 0.0 | 4.0% | 235 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.0 | 0.0 | 0.0% | 80 |
| [AS21215](https://asrank.caida.org/asns/21215) | 7.9 | 6.2 | 24.6% | 80 |
| [AS13004](https://asrank.caida.org/asns/13004) | 5.8 | 1.1 | 19.3% | 29 |
| [AS9002](https://asrank.caida.org/asns/9002) | 12.0 | 8.9 | 36.7% | 12 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.7 | 2.4 | 22.2% | 8 |
| [AS6939](https://asrank.caida.org/asns/6939) | 6.1 | 7.5 | 16.1% | 7 |
| [AS31229](https://asrank.caida.org/asns/31229) | 15.1 | 15.1 | 40.0% | 7 |

By country, **ME** contributes the most to RTT with a mean of 2.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ME | 2.4 | 1.0 | 1,214 |
| HR | 3.8 | 2.1 | 1,207 |
| RS | 0.9 | 0.0 | 416 |
| AL | 1.4 | 0.8 | 339 |
| BA | 7.8 | 6.1 | 79 |
| AT | 5.5 | 5.8 | 12 |
| CZ | 4.6 | 5.6 | 6 |

### January 2026

The single largest RTT contributor is **AS8585**, adding a mean of **4.0 ms** per traceroute (89.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 4.0 | 2.7 | 89.1% | 5,363 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.8 | 11.6 | 88.2% | 2,452 |
| [AS8400](https://asrank.caida.org/asns/8400) | 2.8 | 0.0 | 21.5% | 2,130 |
| [AS13004](https://asrank.caida.org/asns/13004) | 5.5 | 0.6 | 16.7% | 503 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.9 | 6.3 | 23.3% | 221 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.1 | 0.0 | 0.3% | 207 |
| [AS9002](https://asrank.caida.org/asns/9002) | 10.4 | 7.5 | 27.9% | 202 |
| [AS6939](https://asrank.caida.org/asns/6939) | 80.4 | 32.2 | 195.4% | 188 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.3 | 1.7 | 17.0% | 145 |
| [AS6762](https://asrank.caida.org/asns/6762) | 7.9 | 9.3 | 45.8% | 97 |

By country, **HR** contributes the most to RTT with a mean of 3.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.1 | 1.3 | 11,962 |
| ME | 2.2 | 1.0 | 10,057 |
| RS | 2.5 | 0.0 | 4,688 |
| AT | 18.5 | 5.8 | 451 |
| SK | 4.5 | 0.8 | 227 |
| IT | 8.2 | 1.8 | 215 |
| FR | 5.1 | 0.3 | 143 |
| AL | 2.2 | 0.7 | 106 |

### February 2026

The single largest RTT contributor is **AS8585**, adding a mean of **4.5 ms** per traceroute (102.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 4.5 | 2.6 | 102.1% | 18,352 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.7 | 11.6 | 90.5% | 7,808 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.0 | 0.0 | 8.0% | 7,009 |
| [AS13004](https://asrank.caida.org/asns/13004) | 4.3 | 0.6 | 14.7% | 1,971 |
| [AS6939](https://asrank.caida.org/asns/6939) | 37.8 | 31.9 | 90.3% | 984 |
| [AS9002](https://asrank.caida.org/asns/9002) | 11.0 | 8.3 | 32.0% | 597 |
| [AS21215](https://asrank.caida.org/asns/21215) | 7.2 | 6.4 | 23.8% | 528 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.2 | 1.8 | 17.4% | 411 |
| [AS31042](https://asrank.caida.org/asns/31042) | 0.1 | 0.0 | 0.2% | 288 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.1 | 0.0 | 0.2% | 259 |

By country, **HR** contributes the most to RTT with a mean of 3.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.0 | 1.2 | 39,075 |
| ME | 2.6 | 1.0 | 32,652 |
| RS | 1.6 | 0.0 | 16,359 |
| AT | 15.4 | 7.3 | 1,965 |
| SK | 2.6 | 0.8 | 1,034 |
| BG | 12.1 | 13.4 | 106 |
| CZ | 17.4 | 18.4 | 61 |
| DE | 0.1 | 0.0 | 53 |

### March 2026

The single largest RTT contributor is **AS8585**, adding a mean of **4.9 ms** per traceroute (113.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 4.9 | 2.5 | 113.8% | 19,452 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.5 | 11.6 | 89.2% | 7,643 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.0 | 0.0 | 9.3% | 6,922 |
| [AS13004](https://asrank.caida.org/asns/13004) | 4.4 | 0.5 | 14.7% | 2,058 |
| [AS6939](https://asrank.caida.org/asns/6939) | 36.8 | 31.9 | 89.0% | 1,054 |
| [AS9002](https://asrank.caida.org/asns/9002) | 10.6 | 7.5 | 30.5% | 646 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.6 | 6.4 | 20.6% | 447 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.1 | 0.0 | 0.3% | 430 |
| [AS15397](https://asrank.caida.org/asns/15397) | 1.0 | 0.0 | 20.4% | 310 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.3 | 1.7 | 18.2% | 286 |

By country, **HR** contributes the most to RTT with a mean of 3.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.0 | 1.3 | 37,918 |
| ME | 2.9 | 1.0 | 33,388 |
| RS | 1.6 | 0.0 | 16,486 |
| AT | 13.9 | 6.8 | 2,375 |
| SK | 1.6 | 0.8 | 1,043 |
| GB | 0.1 | 0.0 | 67 |
| DE | 2.0 | 0.4 | 66 |
| BA | 0.4 | 0.0 | 10 |

### April 2026

The single largest RTT contributor is **AS8585**, adding a mean of **3.4 ms** per traceroute (58.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 3.4 | 2.5 | 58.3% | 17,340 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.8 | 11.6 | 91.8% | 7,039 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.5 | 0.0 | 12.0% | 6,365 |
| [AS13004](https://asrank.caida.org/asns/13004) | 4.0 | 0.5 | 12.9% | 1,730 |
| [AS6939](https://asrank.caida.org/asns/6939) | 46.1 | 33.6 | 112.0% | 874 |
| [AS9002](https://asrank.caida.org/asns/9002) | 13.9 | 15.9 | 38.1% | 553 |
| [AS21215](https://asrank.caida.org/asns/21215) | 7.1 | 6.8 | 22.6% | 403 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.1 | 0.0 | 0.2% | 399 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.2 | 1.7 | 17.0% | 385 |
| [AS15397](https://asrank.caida.org/asns/15397) | 0.7 | 0.0 | 10.0% | 345 |

By country, **HR** contributes the most to RTT with a mean of 3.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.0 | 1.3 | 35,480 |
| ME | 2.2 | 1.0 | 30,479 |
| RS | 1.4 | 0.0 | 14,447 |
| AT | 16.0 | 21.3 | 1,610 |
| GB | 8.7 | 0.0 | 1,088 |
| SK | 2.7 | 2.7 | 873 |
| BA | 0.0 | 0.0 | 76 |
| BG | 16.0 | 17.8 | 29 |

### May 2026

The single largest RTT contributor is **AS8585**, adding a mean of **3.4 ms** per traceroute (54.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 3.4 | 2.4 | 54.9% | 13,999 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.5 | 11.6 | 90.1% | 5,901 |
| [AS8400](https://asrank.caida.org/asns/8400) | 2.0 | 0.0 | 16.5% | 5,276 |
| [AS13004](https://asrank.caida.org/asns/13004) | 4.0 | 0.6 | 11.3% | 1,469 |
| [AS6939](https://asrank.caida.org/asns/6939) | 35.7 | 33.8 | 86.2% | 720 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.2 | 1.8 | 17.5% | 470 |
| [AS9002](https://asrank.caida.org/asns/9002) | 21.9 | 20.8 | 49.2% | 469 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.7 | 6.8 | 22.2% | 381 |
| [AS31042](https://asrank.caida.org/asns/31042) | 0.1 | 0.0 | 0.3% | 220 |
| [AS15397](https://asrank.caida.org/asns/15397) | 0.8 | 0.0 | 11.5% | 204 |

By country, **HR** contributes the most to RTT with a mean of 3.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.1 | 1.4 | 29,709 |
| ME | 2.2 | 1.0 | 25,422 |
| RS | 1.5 | 0.0 | 11,928 |
| AT | 17.0 | 22.8 | 1,171 |
| GB | 1.6 | 0.0 | 833 |
| SK | 3.4 | 2.8 | 740 |
| BG | 13.9 | 14.6 | 86 |
| BA | 0.0 | 0.0 | 68 |

### June 2026

The single largest RTT contributor is **AS8585**, adding a mean of **3.5 ms** per traceroute (60.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 3.5 | 2.4 | 60.8% | 9,712 |
| [AS5391](https://asrank.caida.org/asns/5391) | 15.5 | 11.6 | 90.6% | 3,684 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.5 | 0.0 | 12.8% | 3,168 |
| [AS13004](https://asrank.caida.org/asns/13004) | 5.1 | 0.6 | 13.7% | 964 |
| [AS6939](https://asrank.caida.org/asns/6939) | 42.8 | 34.1 | 88.9% | 407 |
| [AS9002](https://asrank.caida.org/asns/9002) | 21.5 | 20.9 | 47.0% | 355 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.5 | 5.8 | 21.7% | 304 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.0 | 1.6 | 16.3% | 303 |
| [AS31042](https://asrank.caida.org/asns/31042) | 0.3 | 0.0 | 1.0% | 191 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.4 | 0.0 | 1.1% | 133 |

By country, **HR** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.4 | 1.3 | 18,456 |
| ME | 2.1 | 1.0 | 17,722 |
| RS | 2.1 | 0.0 | 7,389 |
| SK | 11.5 | 3.5 | 652 |
| AT | 11.3 | 6.4 | 495 |
| GB | 0.2 | 0.0 | 404 |
| BA | 0.0 | 0.0 | 62 |
| BG | 13.3 | 10.1 | 57 |

### July 2026

The single largest RTT contributor is **AS8585**, adding a mean of **3.1 ms** per traceroute (42.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 3.1 | 2.5 | 42.3% | 3,147 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.3 | 11.7 | 70.7% | 1,181 |
| [AS8400](https://asrank.caida.org/asns/8400) | 2.9 | 0.2 | 15.7% | 793 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.9 | 6.4 | 21.9% | 286 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.3 | 0.0 | 0.8% | 216 |
| [AS13004](https://asrank.caida.org/asns/13004) | 7.9 | 9.1 | 18.8% | 212 |
| [AS9002](https://asrank.caida.org/asns/9002) | 20.9 | 20.4 | 44.9% | 144 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.2 | 1.7 | 14.2% | 127 |
| [AS31042](https://asrank.caida.org/asns/31042) | 0.2 | 0.0 | 0.7% | 77 |
| [AS6939](https://asrank.caida.org/asns/6939) | 35.4 | 34.3 | 84.0% | 30 |

By country, **ME** contributes the most to RTT with a mean of 1.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ME | 1.8 | 1.0 | 5,847 |
| HR | 3.3 | 1.4 | 5,698 |
| RS | 2.9 | 0.1 | 2,037 |
| AT | 7.3 | 6.3 | 165 |
| SK | 13.6 | 12.7 | 56 |
| BA | 0.4 | 0.0 | 48 |
| IT | 4.1 | 0.6 | 33 |
| GB | 0.5 | 0.0 | 31 |

### August 2026

The single largest RTT contributor is **AS8585**, adding a mean of **1.6 ms** per traceroute (45.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 1.6 | 1.0 | 45.9% | 4,064 |
| [AS5391](https://asrank.caida.org/asns/5391) | 16.6 | 14.4 | 94.7% | 1,682 |
| [AS8400](https://asrank.caida.org/asns/8400) | 2.9 | 1.3 | 16.5% | 1,284 |
| [AS43940](https://asrank.caida.org/asns/43940) | 5.5 | 0.2 | 41.6% | 627 |
| [AS21215](https://asrank.caida.org/asns/21215) | 11.6 | 12.1 | 36.4% | 273 |
| [AS42560](https://asrank.caida.org/asns/42560) | 6.2 | 5.9 | 19.3% | 273 |
| [AS9002](https://asrank.caida.org/asns/9002) | 19.9 | 18.1 | 47.9% | 140 |
| [AS202870](https://asrank.caida.org/asns/202870) | 0.7 | 0.6 | 1.5% | 103 |
| [AS15397](https://asrank.caida.org/asns/15397) | 1.5 | 0.3 | 41.0% | 69 |
| [AS3356](https://asrank.caida.org/asns/3356) | 18.7 | 16.4 | 37.2% | 62 |

By country, **HR** contributes the most to RTT with a mean of 3.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.6 | 4.0 | 8,109 |
| ME | 1.6 | 0.2 | 7,799 |
| RS | 2.3 | 1.1 | 2,403 |
| AT | 10.8 | 10.6 | 213 |
| IT | 3.1 | 0.7 | 179 |
| BA | 7.3 | 11.7 | 123 |
| GB | 13.8 | 21.6 | 88 |
| HU | 7.4 | 6.9 | 84 |

### September 2026

The single largest RTT contributor is **AS8585**, adding a mean of **5.5 ms** per traceroute (79.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 5.5 | 2.2 | 79.3% | 11,757 |
| [AS5391](https://asrank.caida.org/asns/5391) | 15.8 | 13.9 | 97.0% | 5,382 |
| [AS8400](https://asrank.caida.org/asns/8400) | 2.4 | 0.9 | 13.1% | 4,750 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.0 | 0.3 | 15.1% | 1,243 |
| [AS6939](https://asrank.caida.org/asns/6939) | 35.6 | 34.7 | 96.0% | 581 |
| [AS13004](https://asrank.caida.org/asns/13004) | 3.9 | 0.5 | 11.5% | 490 |
| [AS21215](https://asrank.caida.org/asns/21215) | 9.8 | 11.6 | 31.0% | 372 |
| [AS42560](https://asrank.caida.org/asns/42560) | 3.5 | 4.3 | 11.1% | 372 |
| [AS15397](https://asrank.caida.org/asns/15397) | 1.1 | 0.2 | 31.9% | 290 |
| [AS9002](https://asrank.caida.org/asns/9002) | 19.6 | 18.4 | 46.2% | 286 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 3.7 | 25,237 |
| ME | 3.0 | 1.0 | 24,052 |
| RS | 1.4 | 0.0 | 9,294 |
| GB | 8.4 | 0.0 | 873 |
| SK | 9.2 | 7.1 | 726 |
| AT | 8.6 | 9.0 | 682 |
| BA | 7.3 | 7.2 | 477 |
| HU | 9.5 | 3.5 | 450 |

### October 2026

The single largest RTT contributor is **AS8585**, adding a mean of **7.2 ms** per traceroute (106.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 7.2 | 2.5 | 106.4% | 11,747 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.9 | 11.6 | 91.8% | 5,250 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.6 | 0.0 | 9.9% | 4,491 |
| [AS13004](https://asrank.caida.org/asns/13004) | 5.2 | 0.6 | 12.7% | 1,069 |
| [AS43940](https://asrank.caida.org/asns/43940) | 2.2 | 1.6 | 16.2% | 611 |
| [AS6939](https://asrank.caida.org/asns/6939) | 34.2 | 34.0 | 90.6% | 549 |
| [AS21215](https://asrank.caida.org/asns/21215) | 7.7 | 6.2 | 23.3% | 362 |
| [AS42560](https://asrank.caida.org/asns/42560) | 0.7 | 0.0 | 1.7% | 362 |
| [AS9002](https://asrank.caida.org/asns/9002) | 19.8 | 20.3 | 47.3% | 326 |
| [AS15397](https://asrank.caida.org/asns/15397) | 1.0 | 0.1 | 19.2% | 216 |

By country, **ME** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ME | 3.5 | 1.0 | 27,065 |
| HR | 3.5 | 2.2 | 22,061 |
| RS | 1.5 | 0.0 | 9,757 |
| SK | 12.2 | 4.1 | 971 |
| AT | 9.3 | 6.9 | 728 |
| GB | 1.3 | 0.0 | 568 |
| BA | 6.0 | 5.8 | 448 |
| IT | 3.8 | 0.8 | 238 |

### November 2026

The single largest RTT contributor is **AS8585**, adding a mean of **7.5 ms** per traceroute (138.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 7.5 | 1.0 | 138.6% | 10,688 |
| [AS5391](https://asrank.caida.org/asns/5391) | 16.9 | 14.2 | 106.5% | 5,151 |
| [AS8400](https://asrank.caida.org/asns/8400) | 2.9 | 1.3 | 18.4% | 4,767 |
| [AS43940](https://asrank.caida.org/asns/43940) | 1.6 | 0.1 | 11.7% | 2,226 |
| [AS6762](https://asrank.caida.org/asns/6762) | 4.8 | 3.3 | 10.1% | 412 |
| [AS5511](https://asrank.caida.org/asns/5511) | 78.2 | 37.9 | 166.4% | 393 |
| [AS9002](https://asrank.caida.org/asns/9002) | 18.8 | 17.2 | 53.5% | 270 |
| [AS21215](https://asrank.caida.org/asns/21215) | 11.5 | 12.1 | 36.5% | 267 |
| [AS6939](https://asrank.caida.org/asns/6939) | 32.8 | 32.0 | 91.4% | 250 |
| [AS15397](https://asrank.caida.org/asns/15397) | 1.8 | 0.2 | 33.1% | 213 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 4.0 | 25,536 |
| ME | 4.4 | 0.2 | 19,673 |
| RS | 1.5 | 0.6 | 9,366 |
| DE | 3.8 | 0.1 | 912 |
| AT | 7.3 | 9.0 | 833 |
| FR | 30.1 | 13.5 | 786 |
| GB | 1.4 | 0.0 | 490 |
| BG | 20.1 | 19.1 | 370 |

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

