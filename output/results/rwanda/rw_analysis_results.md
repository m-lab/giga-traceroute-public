# Rwanda School Traceroute Analysis Results

**Country:** Rwanda (RW)  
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
| School measurements | 2,907 | 6,970 | 7,942 | 1,471 | 4,045 | 4,737 | 2,129 | 492 | 618 | 1,042 | 602 | 401 | 407 | 311 | 541 | 279 | 838 | 876 | 970 | 1,065 | 1,240 | 1,265 | 1,107 |
| …with a usable traceroute | 2,907 (100.0%) | 6,970 (100.0%) | 7,942 (100.0%) | 1,471 (100.0%) | 4,045 (100.0%) | 4,737 (100.0%) | 2,129 (100.0%) | 492 (100.0%) | 618 (100.0%) | 1,042 (100.0%) | 602 (100.0%) | 401 (100.0%) | 407 (100.0%) | 311 (100.0%) | 541 (100.0%) | 279 (100.0%) | 838 (100.0%) | 876 (100.0%) | 970 (100.0%) | 1,065 (100.0%) | 1,240 (100.0%) | 1,265 (100.0%) | 1,107 (100.0%) |
| Total rows | 2,907 | 6,970 | 7,942 | 1,471 | 4,045 | 4,737 | 2,129 | 492 | 618 | 1,042 | 602 | 401 | 407 | 311 | 541 | 279 | 838 | 876 | 970 | 1,065 | 1,240 | 1,265 | 1,107 |
| Unique school IPs | 103 | 183 | 192 | 183 | 383 | 461 | 346 | 305 | 302 | 481 | 324 | 283 | 287 | 245 | 352 | 198 | 451 | 491 | 469 | 476 | 523 | 503 | 479 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 5 | 15 | 2 | 11 | 26 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| …not run by the Giga Meter app | 2,907 | 6,970 | 7,942 | 1,471 | 4,045 | 4,737 | 2,129 | 492 | 618 | 1,042 | 401 | 175 | 141 | 114 | 147 | 45 | 130 | 175 | 196 | 208 | 292 | 258 | 218 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mpm02 | 343 | 383 | 478 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11.8% | 5.5% | 6.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nbo01 | 2,564 | 6,587 | 7,233 | 746 | 2,146 | 2,639 | 1,317 | 485 | 534 | 467 | 332 | 323 | 407 | 311 | 541 | 279 | 813 | 819 | 928 | 1,014 | 1,169 | 1,199 | 1,061 | 88.2% | 94.5% | 91.1% | 50.7% | 53.1% | 55.7% | 61.9% | 98.6% | 86.4% | 44.8% | 55.1% | 80.5% | 100.0% | 100.0% | 100.0% | 100.0% | 97.0% | 93.5% | 95.7% | 95.2% | 94.3% | 94.8% | 95.8% |
| nbo328977 | -- | -- | 231 | 725 | 1,899 | 2,098 | 812 | 7 | 84 | 575 | 270 | 78 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 2.9% | 49.3% | 46.9% | 44.3% | 38.1% | 1.4% | 13.6% | 55.2% | 44.9% | 19.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tnr01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 25 | 57 | 42 | 51 | 71 | 66 | 46 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.0% | 6.5% | 4.3% | 4.8% | 5.7% | 5.2% | 4.2% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | 175 | 27 | 2,309 | 48 | 6,611 | 88 | 426 | 60 | 271 | 50 | 491 | 94 | 557 | 127 | 124 | 92 | 49 | 36 | 56 | 38 | 56 | 44 | 74 | 56 | 84 | 64 | 92 | 75 | 77 | 53 | 43 | 32 | 208 | 101 | 160 | 83 | 192 | 103 | 165 | 91 | 172 | 80 | 183 | 69 | 81 | 42 |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 2,508 | 28 | 4,066 | 69 | 886 | 53 | 671 | 54 | 1,590 | 95 | 2,079 | 92 | 843 | 56 | 45 | 20 | 228 | 54 | 209 | 51 | -- | -- | -- | -- | 2 | 1 | -- | -- | 39 | 16 | -- | -- | 3 | 2 | -- | -- | -- | -- | 122 | 32 | 361 | 81 | 415 | 87 | 318 | 75 |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | 22 | 6 | 148 | 9 | 134 | 13 | 88 | 20 | 1,077 | 120 | 1,161 | 137 | 239 | 53 | 81 | 58 | 56 | 38 | 21 | 13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | 49 | 11 | 210 | 26 | 98 | 10 | 172 | 25 | 906 | 82 | 777 | 87 | 389 | 85 | 221 | 119 | 232 | 135 | 326 | 138 | 244 | 111 | 141 | 86 | 104 | 68 | 58 | 47 | 181 | 97 | 108 | 75 | 292 | 170 | 391 | 229 | 564 | 237 | 504 | 207 | 406 | 184 | 287 | 134 | 185 | 87 |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 117 | 25 | 211 | 30 | 213 | 28 | 53 | 14 | 144 | 28 | 154 | 32 | 88 | 22 | 21 | 16 | 50 | 37 | 283 | 159 | 110 | 77 | 70 | 56 | 105 | 82 | 58 | 44 | 97 | 78 | 49 | 35 | 240 | 127 | 282 | 169 | 201 | 124 | 214 | 124 | 274 | 165 | 313 | 180 | 392 | 195 |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | 30 | 8 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 147 | 86 | 188 | 91 | 116 | 85 | 108 | 68 | 103 | 79 | 147 | 108 | 79 | 56 | 69 | 48 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 34 | 17 | 96 | 56 |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Limited | 6 | 1 | 26 | 1 | -- | -- | 61 | 10 | 57 | 8 | 75 | 19 | 13 | 3 | -- | -- | 3 | 2 | -- | -- | 4 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 4 | -- | -- | -- | -- | -- | -- | 26 | 9 | 43 | 10 | 13 | 5 | 60 | 22 | 27 | 13 | 33 | 17 | 35 | 24 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 18 autonomous systems connected by 30 observed edges, built from 1,649 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 63 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 30 | 1,649 |
| AS-city | 63 | 92 | 2,907 |
- IXP nodes in AS-city graph: **6**

### February 2025

The AS-level graph for this period contains 19 autonomous systems connected by 32 observed edges, built from 4,870 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 65 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 32 | 4,870 |
| AS-city | 65 | 104 | 6,970 |
- IXP nodes in AS-city graph: **6**

### March 2025

The AS-level graph for this period contains 19 autonomous systems connected by 32 observed edges, built from 7,712 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 32 | 7,712 |
| AS-city | 69 | 118 | 7,936 |
- IXP nodes in AS-city graph: **6**

### April 2025

The AS-level graph for this period contains 18 autonomous systems connected by 34 observed edges, built from 1,258 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 73 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 34 | 1,258 |
| AS-city | 73 | 117 | 1,258 |
- IXP nodes in AS-city graph: **4**

### May 2025

The AS-level graph for this period contains 17 autonomous systems connected by 28 observed edges, built from 3,137 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 28 | 3,137 |
| AS-city | 69 | 110 | 3,137 |
- IXP nodes in AS-city graph: **4**

### June 2025

The AS-level graph for this period contains 18 autonomous systems connected by 30 observed edges, built from 3,974 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 30 | 3,974 |
| AS-city | 68 | 115 | 3,974 |
- IXP nodes in AS-city graph: **4**

### July 2025

The AS-level graph for this period contains 18 autonomous systems connected by 32 observed edges, built from 1,828 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 66 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 32 | 1,828 |
| AS-city | 66 | 110 | 1,828 |
- IXP nodes in AS-city graph: **4**

### August 2025

The AS-level graph for this period contains 15 autonomous systems connected by 16 observed edges, built from 459 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 64 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 16 | 459 |
| AS-city | 64 | 80 | 459 |
- IXP nodes in AS-city graph: **2**

### September 2025

The AS-level graph for this period contains 19 autonomous systems connected by 28 observed edges, built from 490 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 58 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 28 | 490 |
| AS-city | 58 | 81 | 490 |
- IXP nodes in AS-city graph: **2**

### October 2025

The AS-level graph for this period contains 21 autonomous systems connected by 44 observed edges, built from 837 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 44 | 837 |
| AS-city | 69 | 114 | 837 |
- IXP nodes in AS-city graph: **4**

### November 2025

The AS-level graph for this period contains 19 autonomous systems connected by 31 observed edges, built from 480 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 64 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 31 | 480 |
| AS-city | 64 | 98 | 480 |
- IXP nodes in AS-city graph: **2**

### December 2025

The AS-level graph for this period contains 15 autonomous systems connected by 17 observed edges, built from 368 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 44 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 17 | 368 |
| AS-city | 44 | 56 | 368 |
- IXP nodes in AS-city graph: **1**

### January 2026

The AS-level graph for this period contains 16 autonomous systems connected by 22 observed edges, built from 407 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 76 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 22 | 407 |
| AS-city | 76 | 111 | 407 |
- IXP nodes in AS-city graph: **3**

### February 2026

The AS-level graph for this period contains 16 autonomous systems connected by 21 observed edges, built from 310 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 21 | 310 |
| AS-city | 68 | 91 | 311 |
- IXP nodes in AS-city graph: **3**

### March 2026

The AS-level graph for this period contains 18 autonomous systems connected by 26 observed edges, built from 525 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 94 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 26 | 525 |
| AS-city | 94 | 133 | 525 |
- IXP nodes in AS-city graph: **2**

### April 2026

The AS-level graph for this period contains 13 autonomous systems connected by 14 observed edges, built from 278 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 35 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 14 | 278 |
| AS-city | 35 | 42 | 278 |
- IXP nodes in AS-city graph: **2**

### May 2026

The AS-level graph for this period contains 20 autonomous systems connected by 35 observed edges, built from 835 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 59 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 35 | 835 |
| AS-city | 59 | 99 | 838 |
- IXP nodes in AS-city graph: **2**

### June 2026

The AS-level graph for this period contains 16 autonomous systems connected by 29 observed edges, built from 874 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 50 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 29 | 874 |
| AS-city | 50 | 103 | 876 |
- IXP nodes in AS-city graph: **2**

### July 2026

The AS-level graph for this period contains 15 autonomous systems connected by 29 observed edges, built from 967 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 83 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 29 | 967 |
| AS-city | 83 | 185 | 967 |
- IXP nodes in AS-city graph: **3**

### August 2026

The AS-level graph for this period contains 20 autonomous systems connected by 40 observed edges, built from 1,065 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 76 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 40 | 1,065 |
| AS-city | 76 | 138 | 1,065 |
- IXP nodes in AS-city graph: **4**

### September 2026

The AS-level graph for this period contains 20 autonomous systems connected by 42 observed edges, built from 1,157 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 89 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 42 | 1,157 |
| AS-city | 89 | 165 | 1,157 |
- IXP nodes in AS-city graph: **4**

### October 2026

The AS-level graph for this period contains 18 autonomous systems connected by 39 observed edges, built from 1,084 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 95 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 39 | 1,084 |
| AS-city | 95 | 185 | 1,084 |
- IXP nodes in AS-city graph: **4**

### November 2026

The AS-level graph for this period contains 19 autonomous systems connected by 48 observed edges, built from 1,107 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 98 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 48 | 1,107 |
| AS-city | 98 | 175 | 1,107 |
- IXP nodes in AS-city graph: **5**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **6.0 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 2,586 km (median 929 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.0 / 5.0 | 6.0 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 2586.0 / 929.3 | 2586.0 / 929.3 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 4,284 km (median 929 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 5.0 | 6.8 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 4284.0 / 929.3 | 4284.0 / 929.3 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 6,443 km (median 5,897 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 9.0 | 9.1 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 6443.2 / 5897.2 | 6443.2 / 5897.2 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 2,362 km (median 893 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 7.0 | 7.2 / 7.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 2361.7 / 893.4 | 2361.7 / 893.4 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 1,647 km (median 893 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.2 / 6.0 | 6.2 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 1647.4 / 893.4 | 1647.4 / 893.4 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 2,433 km (median 789 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 7.0 | 6.7 / 7.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 2433.4 / 788.8 | 2433.4 / 788.8 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **8.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 6,318 km (median 1,546 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.7 / 9.0 | 8.7 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 6318.2 / 1546.3 | 6318.2 / 1546.3 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 3,510 km (median 795 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 7.0 | 8.1 / 7.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 3510.0 / 794.6 | 3510.0 / 794.6 |
| **Countries Traversed** | 2.1 / 1.5 | 2.1 / 1.5 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 2,861 km (median 789 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 7.0 | 7.0 / 7.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 2860.6 / 788.6 | 2860.6 / 788.6 |
| **Countries Traversed** | 2.0 / 1.0 | 2.0 / 1.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 2,556 km (median 785 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 7.0 | 7.1 / 7.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 2555.8 / 785.5 | 2555.8 / 785.5 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 2,816 km (median 769 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 7.0 | 7.0 / 7.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 2815.8 / 768.5 | 2815.8 / 768.5 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 3,862 km (median 769 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 7.0 | 8.5 / 7.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 3862.0 / 768.5 | 3862.0 / 768.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 4,340 km (median 769 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 7.0 | 9.5 / 7.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 4340.3 / 768.5 | 4340.3 / 768.5 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **8.4 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 3,790 km (median 769 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.4 / 8.0 | 8.4 / 8.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 3789.5 / 768.5 | 3789.5 / 768.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 3,417 km (median 769 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 7.0 | 8.2 / 7.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 3417.3 / 768.5 | 3417.3 / 768.5 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 3,114 km (median 769 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 7.0 | 8.3 / 7.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 3114.4 / 768.5 | 3114.4 / 768.5 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 4,397 km (median 1,546 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 9.0 | 10.6 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 4396.8 / 1546.2 | 4396.8 / 1546.2 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 4,945 km (median 1,959 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 10.0 | 11.1 / 10.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 4944.6 / 1959.2 | 4944.6 / 1959.2 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 4,627 km (median 1,822 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 9.0 | 9.7 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 4626.6 / 1821.9 | 4626.6 / 1821.9 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **8.9 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 1,925 km (median 850 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.9 / 8.0 | 8.9 / 8.0 |
| **AS Path Length** | 2.6 / 2.0 | 2.6 / 2.0 |
| **Geographic Distance (km)** | 1924.6 / 850.3 | 1924.6 / 850.3 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 2,317 km (median 893 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 7.0 | 8.0 / 7.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 2317.1 / 893.4 | 2317.1 / 893.4 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 2,541 km (median 1,173 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 6.0 | 7.3 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 2541.5 / 1172.5 | 2541.5 / 1172.5 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 3,195 km (median 902 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 8.0 | 9.1 / 8.0 |
| **AS Path Length** | 2.6 / 2.0 | 2.6 / 2.0 |
| **Geographic Distance (km)** | 3195.5 / 901.9 | 3195.5 / 901.9 |
| **Countries Traversed** | 2.8 / 2.0 | 2.8 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 585 / 2,907 = 20.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 20.1% of tests cross at least one IXP (585 / 2,907)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mpm02 | 100.0% | 1.00 | 343 |
| nbo01 | 9.4% | 0.09 | 2,564 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 175 | [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (90.3%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (9.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.6%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **100.0%** | 30 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (86.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (13.3%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **83.7%** | 49 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (81.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.0%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **81.8%** | 22 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (81.8%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 15.4% | 117 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (14.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.9%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 12.1% | 2,508 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (12.1%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 336 | ZA | mpm02 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 158 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 84 | KE | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 5 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1 | ZA | mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 1 | ZA | mpm02 |

### February 2025

With a crossing rate of $f_{\text{IXP}} = 2,955 / 6,970 = 42.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 42.4% of tests cross at least one IXP (2,955 / 6,970)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mpm02 | 100.0% | 1.00 | 383 |
| nbo01 | 39.0% | 0.39 | 6,587 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 2,309 | [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (95.1%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.3%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.2%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **100.0%** | 210 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (6.2%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **98.0%** | 148 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.4%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 23.2% | 211 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (23.2%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 6.0% | 4,066 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (6.0%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 26 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 2,197 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 368 | ZA | mpm02, nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 337 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 31 | ZA | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 18 | ZA | mpm02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 4 | NL | mpm02 |

### March 2025

A crossing rate this high ($f_{\text{IXP}} = 7,053 / 7,942 = 88.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 88.8% of tests cross at least one IXP (7,053 / 7,942)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mpm02 | 100.0% | 1.00 | 478 |
| nbo01 | 90.9% | 0.91 | 7,233 |
| nbo328977 | 0.0% | 0.00 | 231 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **100.0%** | 98 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.9%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.1%) |
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **99.2%** | 6,611 | [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (95.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (2.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.7%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.2%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **89.6%** | 134 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (82.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (7.5%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 30.0% | 213 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (30.0%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 24.0% | 886 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (24.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 6,311 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 464 | ZA | mpm02, nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 205 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 45 | ZA | mpm02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 15 | NL | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 13 | ZA | mpm02 |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 398 / 1,471 = 27.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 27.1% of tests cross at least one IXP (398 / 1,471)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 51.6% | 0.53 | 746 |
| nbo328977 | 1.8% | 0.02 | 725 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **63.4%** | 172 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (59.9%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.5%) |
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **54.2%** | 426 | [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (54.2%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | 50.0% | 88 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (45.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (4.5%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 26.4% | 53 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (20.8%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (15.1%), [TIX Tanzania - Dar es Salaam](https://www.peeringdb.com/search?q=TIX%20Tanzania%20-%20Dar%20es%20Salaam) (5.7%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 61 | -- |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 671 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 231 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 151 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 21 | ZA | nbo01, nbo328977 |
| [TIX Tanzania - Dar es Salaam](https://www.peeringdb.com/search?q=TIX%20Tanzania%20-%20Dar%20es%20Salaam) | 3 | TZ | nbo328977 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 1,242 / 4,045 = 30.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 30.7% of tests cross at least one IXP (1,242 / 4,045)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 57.5% | 0.58 | 2,146 |
| nbo328977 | 0.4% | 0.00 | 1,899 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **63.8%** | 271 | [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (63.8%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **55.8%** | 1,077 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (55.8%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | 49.7% | 906 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (49.6%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.1%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 12.5% | 144 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (8.3%), [TIX Tanzania - Dar es Salaam](https://www.peeringdb.com/search?q=TIX%20Tanzania%20-%20Dar%20es%20Salaam) (4.2%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 57 | -- |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 1,590 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,050 | KE | nbo01 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 173 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 13 | ZA | nbo01, nbo328977 |
| [TIX Tanzania - Dar es Salaam](https://www.peeringdb.com/search?q=TIX%20Tanzania%20-%20Dar%20es%20Salaam) | 6 | TZ | nbo328977 |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 1,321 / 4,737 = 27.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 27.9% of tests cross at least one IXP (1,321 / 4,737)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 50.1% | 0.50 | 2,639 |
| nbo328977 | 0.0% | 0.00 | 2,098 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **56.8%** | 491 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (36.7%), [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (20.2%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **54.6%** | 777 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (54.6%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **50.9%** | 1,161 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (50.9%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 17.5% | 154 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (17.5%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 75 | -- |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 2,079 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,015 | KE | nbo01 |
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 180 | KE | nbo01 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 99 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 27 | ZA | nbo01 |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 409 / 2,129 = 19.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 19.2% of tests cross at least one IXP (409 / 2,129)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 31.1% | 0.31 | 1,317 |
| nbo328977 | 0.0% | 0.00 | 812 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **56.6%** | 557 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (42.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (14.5%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | 16.3% | 239 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (16.3%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | 12.3% | 389 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (12.3%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 8.0% | 88 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (4.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.4%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 13 | -- |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 843 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 234 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 168 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 4 | ZA | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 | ZA | nbo01 |

### August 2025

A crossing rate this high ($f_{\text{IXP}} = 426 / 492 = 86.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 86.6% of tests cross at least one IXP (426 / 492)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 87.8% | 0.88 | 485 |
| nbo328977 | 0.0% | 0.00 | 7 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 124 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **97.5%** | 81 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (97.5%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **96.4%** | 221 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.4%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 47.6% | 21 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (47.6%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 45 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 416 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 10 | ZA | nbo01 |

### September 2025

With a crossing rate of $f_{\text{IXP}} = 310 / 618 = 50.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 50.2% of tests cross at least one IXP (310 / 618)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 57.7% | 0.58 | 534 |
| nbo328977 | 2.4% | 0.02 | 84 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 49 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **88.4%** | 232 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (88.4%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **85.7%** | 56 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (85.7%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | 16.0% | 50 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.0%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 3 | -- |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 228 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 302 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 8 | ZA | nbo01, nbo328977 |

### October 2025

With a crossing rate of $f_{\text{IXP}} = 438 / 1,042 = 42.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 42.0% of tests cross at least one IXP (438 / 1,042)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 82.0% | 0.88 | 467 |
| nbo328977 | 9.6% | 0.10 | 575 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 56 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **54.8%** | 283 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (36.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (28.6%), [RINEX](https://www.peeringdb.com/search?q=RINEX) (0.4%), [TIX Tanzania - Dar es Salaam](https://www.peeringdb.com/search?q=TIX%20Tanzania%20-%20Dar%20es%20Salaam) (0.4%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | 46.6% | 326 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (46.6%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | 44.9% | 147 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (44.9%) |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | 42.9% | 21 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (42.9%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 209 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 385 | KE | nbo01, nbo328977 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 81 | ZA | nbo01, nbo328977 |
| [RINEX](https://www.peeringdb.com/search?q=RINEX) | 1 | RW | nbo01 |
| [TIX Tanzania - Dar es Salaam](https://www.peeringdb.com/search?q=TIX%20Tanzania%20-%20Dar%20es%20Salaam) | 1 | TZ | nbo01 |

### November 2025

With a crossing rate of $f_{\text{IXP}} = 333 / 602 = 55.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.3% of tests cross at least one IXP (333 / 602)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 98.8% | 0.99 | 332 |
| nbo328977 | 1.9% | 0.02 | 270 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 56 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **53.6%** | 110 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (53.6%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **51.6%** | 188 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (50.0%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (1.6%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | 49.6% | 244 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (48.8%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.8%) |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 328 | KE | nbo01, nbo328977 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 5 | GB | nbo01 |

### December 2025

A crossing rate this high ($f_{\text{IXP}} = 323 / 401 = 80.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 80.5% of tests cross at least one IXP (323 / 401)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 100.0% | 1.00 | 323 |
| nbo328977 | 0.0% | 0.00 | 78 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 74 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **78.4%** | 116 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (78.4%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **76.6%** | 141 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (76.6%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **71.4%** | 70 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (71.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 323 | KE | nbo01 |

### January 2026

A crossing rate this high ($f_{\text{IXP}} = 407 / 407 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (407 / 407)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 100.0% | 1.04 | 407 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 4 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 84 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **100.0%** | 108 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 105 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (15.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.0%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | **100.0%** | 2 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (50.0%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **100.0%** | 104 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 407 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 16 | ZA | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | ZA | nbo01 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 309 / 311 = 99.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.4% of tests cross at least one IXP (309 / 311)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 99.4% | 1.00 | 311 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 92 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 58 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.7%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **99.0%** | 103 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.0%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **98.3%** | 58 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 309 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1 | ZA | nbo01 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 501 / 541 = 92.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 92.6% of tests cross at least one IXP (501 / 541)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 92.6% | 0.93 | 541 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 77 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.3%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 97 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **100.0%** | 181 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **99.3%** | 147 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.3%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 39 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 500 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | nbo01 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 278 / 279 = 99.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.6% of tests cross at least one IXP (278 / 279)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 99.6% | 1.00 | 279 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 43 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **100.0%** | 79 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 49 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.9%), [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (6.1%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **99.1%** | 108 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 275 | KE | nbo01 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 3 | KE | nbo01 |

### May 2026

A crossing rate this high ($f_{\text{IXP}} = 825 / 838 = 98.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 98.4% of tests cross at least one IXP (825 / 838)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 98.4% | 1.09 | 813 |
| tnr01 | 100.0% | 1.00 | 25 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 208 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (97.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.4%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **99.2%** | 240 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (42.1%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **98.6%** | 292 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.7%) |
| [AS37124](https://asrank.caida.org/asns/37124) | TIGO RWANDA S.A | **98.6%** | 69 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **88.5%** | 26 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (88.5%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 800 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 114 | ZA | nbo01, tnr01 |

### June 2026

A crossing rate this high ($f_{\text{IXP}} = 874 / 876 = 99.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.8% of tests cross at least one IXP (874 / 876)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 99.8% | 1.18 | 819 |
| tnr01 | 100.0% | 1.00 | 57 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 160 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (90.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.4%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 282 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (58.9%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **99.7%** | 391 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **97.7%** | 43 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (88.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 817 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 208 | ZA | nbo01, tnr01 |

### July 2026

A crossing rate this high ($f_{\text{IXP}} = 965 / 970 = 99.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.5% of tests cross at least one IXP (965 / 970)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 99.5% | 1.09 | 928 |
| tnr01 | 100.0% | 1.00 | 42 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 13 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 192 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.1%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **99.5%** | 201 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (10.0%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **99.3%** | 564 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 923 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 113 | ZA | nbo01, tnr01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 20 | ZA | nbo01 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 936 / 1,065 = 87.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 87.9% of tests cross at least one IXP (936 / 1,065)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 87.3% | 0.88 | 1,014 |
| tnr01 | 100.0% | 1.00 | 51 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 165 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.8%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **100.0%** | 504 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **98.3%** | 60 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (91.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **95.8%** | 214 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (91.1%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (4.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%), [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (0.5%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 2.5% | 122 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 884 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 51 | ZA | tnr01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 10 | ZA | nbo01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 1 | KE | nbo01 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 940 / 1,240 = 75.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 75.8% of tests cross at least one IXP (940 / 1,240)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 74.3% | 0.74 | 1,169 |
| tnr01 | 100.0% | 1.00 | 71 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 27 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.4%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 274 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.9%), [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (1.1%), [RINEX](https://www.peeringdb.com/search?q=RINEX) (0.4%) |
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **98.8%** | 172 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.2%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **98.3%** | 406 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (91.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.4%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 19.4% | 361 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (15.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 811 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 71 | ZA | tnr01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 58 | KE | nbo01 |
| [RINEX](https://www.peeringdb.com/search?q=RINEX) | 1 | RW | nbo01 |

### October 2026

A crossing rate this high ($f_{\text{IXP}} = 898 / 1,265 = 71.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 71.0% of tests cross at least one IXP (898 / 1,265)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 69.4% | 0.70 | 1,199 |
| tnr01 | 100.0% | 1.00 | 66 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 183 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (90.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.8%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 313 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%), [RINEX](https://www.peeringdb.com/search?q=RINEX) (1.3%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **100.0%** | 34 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (97.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.9%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **93.0%** | 287 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (89.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **84.8%** | 33 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (81.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.0%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 17.6% | 415 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (13.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 778 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 66 | ZA | tnr01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 54 | KE | nbo01 |
| [RINEX](https://www.peeringdb.com/search?q=RINEX) | 4 | RW | nbo01 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 878 / 1,107 = 79.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 79.3% of tests cross at least one IXP (878 / 1,107)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 78.4% | 0.88 | 1,061 |
| tnr01 | 100.0% | 1.00 | 46 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | **100.0%** | 81 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.2%) |
| [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | **100.0%** | 392 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.9%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (22.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.1%) |
| [AS327707](https://asrank.caida.org/asns/327707) | Airtel Rwanda Ltd. | **99.5%** | 185 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.8%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **94.8%** | 96 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (88.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **82.9%** | 35 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (77.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.6%) |
| [AS37654](https://asrank.caida.org/asns/37654) | Rwanda Ministry of Education | 31.8% | 318 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (27.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 745 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 88 | GB | nbo01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 87 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 52 | ZA | nbo01, tnr01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 | ZA | nbo01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **UG** is the most common transit country (46.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 46.7% | 1,358 |
| ZA | 17.1% | 497 |
| KE | 7.3% | 213 |
| TZ | 4.0% | 117 |
| FR | 3.7% | 107 |
| GB | 3.6% | 105 |
| ES | 3.2% | 93 |
| PT | 3.2% | 93 |
| NL | 0.2% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 46.6% | 1,355 |
| ZA | 17.2% | 501 |
| GB | 4.2% | 123 |
| US | 3.8% | 111 |
| MU | 0.4% | 13 |
| KE | 0.1% | 3 |
| IN | 0.0% | 1 |

### February 2025

By IP geolocation, **ZA** is the most common transit country (37.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 37.5% | 2,614 |
| UG | 31.6% | 2,200 |
| GB | 3.7% | 256 |
| FR | 3.2% | 220 |
| KE | 2.7% | 189 |
| ES | 2.6% | 184 |
| PT | 2.6% | 184 |
| TZ | 1.2% | 82 |
| NL | 0.5% | 36 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 37.1% | 2,584 |
| MW | 30.9% | 2,152 |
| US | 3.2% | 220 |
| GB | 2.8% | 193 |
| UG | 0.6% | 44 |
| MU | 0.3% | 18 |
| IN | 0.0% | 3 |

### March 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 87.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 87.3% **DOMINANT** | 6,931 |
| UG | 10.5% | 837 |
| GB | 2.6% | 207 |
| FR | 1.9% | 148 |
| ES | 1.8% | 145 |
| PT | 1.8% | 145 |
| KE | 1.3% | 101 |
| TZ | 1.1% | 91 |
| NL | 0.3% | 22 |
| DE | 0.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 86.1% **DOMINANT** | 6,842 |
| MW | 9.5% | 751 |
| US | 1.9% | 148 |
| GB | 1.9% | 147 |
| UG | 0.8% | 66 |
| MU | 0.2% | 16 |
| FR | 0.0% | 3 |

### April 2025

By IP geolocation, **UG** is the most common transit country (33.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 33.4% | 491 |
| ZA | 17.1% | 252 |
| NL | 1.8% | 27 |
| FR | 1.2% | 18 |
| GB | 0.8% | 12 |
| TZ | 0.8% | 12 |
| ES | 0.6% | 9 |
| PT | 0.6% | 9 |
| US | 0.6% | 9 |
| SS | 0.4% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 36.2% | 533 |
| ZA | 29.0% | 426 |
| GB | 5.5% | 81 |
| MU | 2.7% | 40 |
| UG | 2.2% | 33 |
| US | 1.6% | 24 |
| IN | 0.4% | 6 |

### May 2025

By IP geolocation, **UG** is the most common transit country (36.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 36.5% | 1,476 |
| ZA | 6.7% | 271 |
| ES | 2.2% | 91 |
| PT | 2.2% | 91 |
| FR | 2.2% | 91 |
| GB | 2.2% | 91 |
| NL | 2.0% | 82 |
| TZ | 0.1% | 6 |
| US | 0.0% | 2 |
| SS | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 30.2% | 1,220 |
| ZA | 6.7% | 271 |
| GB | 3.8% | 154 |
| US | 2.2% | 91 |
| UG | 1.7% | 68 |
| MU | 0.2% | 7 |

### June 2025

By IP geolocation, **UG** is the most common transit country (22.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 22.1% | 1,047 |
| ZA | 8.0% | 381 |
| NL | 5.9% | 281 |
| GB | 5.1% | 241 |
| FR | 3.6% | 169 |
| ES | 1.7% | 79 |
| PT | 1.7% | 79 |
| IN | 0.8% | 37 |
| TZ | 0.5% | 22 |
| MZ | 0.2% | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 38.5% | 1,824 |
| ZA | 10.3% | 487 |
| US | 4.6% | 218 |
| GB | 3.3% | 154 |
| MU | 1.8% | 86 |
| UG | 1.6% | 75 |
| IN | 1.0% | 49 |

### July 2025

By IP geolocation, **UG** is the most common transit country (24.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 24.7% | 526 |
| GB | 23.3% | 497 |
| NL | 23.3% | 496 |
| ZA | 18.4% | 392 |
| FR | 16.0% | 340 |
| IN | 4.7% | 100 |
| ES | 2.9% | 62 |
| PT | 2.9% | 62 |
| DE | 0.6% | 12 |
| TZ | 0.2% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 51.4% **DOMINANT** | 1,094 |
| ZA | 26.0% | 554 |
| US | 22.8% | 486 |
| MU | 13.3% | 284 |
| IN | 6.9% | 146 |
| GB | 3.5% | 75 |
| UG | 1.2% | 26 |
| FR | 0.6% | 12 |

### August 2025

By IP geolocation, **ZA** is the most common transit country (29.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 29.3% | 144 |
| UG | 14.6% | 72 |
| GB | 4.1% | 20 |
| NL | 3.0% | 15 |
| ES | 2.0% | 10 |
| PT | 2.0% | 10 |
| FR | 2.0% | 10 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 25.2% | 124 |
| MW | 7.7% | 38 |
| UG | 2.2% | 11 |
| US | 2.0% | 10 |
| GB | 2.0% | 10 |

### September 2025

By IP geolocation, **UG** is the most common transit country (22.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 22.8% | 141 |
| ZA | 12.3% | 76 |
| NL | 5.7% | 35 |
| GB | 5.3% | 33 |
| FR | 4.5% | 28 |
| ES | 3.1% | 19 |
| PT | 3.1% | 19 |
| US | 1.0% | 6 |
| DJ | 0.3% | 2 |
| NG | 0.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 24.4% | 151 |
| ZA | 8.3% | 51 |
| GB | 7.0% | 43 |
| US | 6.1% | 38 |
| UG | 2.9% | 18 |
| DJ | 0.3% | 2 |

### October 2025

By IP geolocation, **UG** is the most common transit country (28.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 28.3% | 295 |
| ZA | 13.2% | 138 |
| DJ | 7.8% | 81 |
| GB | 4.3% | 45 |
| FR | 4.2% | 44 |
| NL | 0.3% | 3 |
| TZ | 0.3% | 3 |
| HK | 0.3% | 3 |
| ET | 0.1% | 1 |
| CN | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 26.8% | 279 |
| MW | 17.1% | 178 |
| ZA | 13.1% | 137 |
| GB | 12.0% | 125 |
| DJ | 7.8% | 81 |
| US | 4.3% | 45 |
| MU | 3.1% | 32 |
| HK | 0.3% | 3 |

### November 2025

By IP geolocation, **UG** is the most common transit country (14.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 14.5% | 87 |
| ZA | 13.1% | 79 |
| GB | 4.7% | 28 |
| FR | 4.2% | 25 |
| PT | 2.8% | 17 |
| ES | 2.3% | 14 |
| CN | 1.7% | 10 |
| NG | 1.7% | 10 |
| DJ | 0.8% | 5 |
| HK | 0.8% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 18.3% | 110 |
| ZA | 9.3% | 56 |
| GB | 4.5% | 27 |
| US | 3.8% | 23 |
| HK | 1.7% | 10 |
| MU | 1.3% | 8 |
| DJ | 0.8% | 5 |
| MW | 0.8% | 5 |
| IT | 0.5% | 3 |
| IN | 0.2% | 1 |

### December 2025

By IP geolocation, **ZA** is the most common transit country (25.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 25.7% | 103 |
| UG | 15.0% | 60 |
| FR | 7.2% | 29 |
| PT | 7.2% | 29 |
| ES | 6.0% | 24 |
| GB | 6.0% | 24 |
| NG | 3.0% | 12 |
| DJ | 0.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 18.5% | 74 |
| UG | 17.5% | 70 |
| US | 7.2% | 29 |
| GB | 6.0% | 24 |
| MU | 1.2% | 5 |

### January 2026

By IP geolocation, **ZA** is the most common transit country (28.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 28.3% | 115 |
| UG | 12.3% | 50 |
| FR | 7.1% | 29 |
| PT | 7.1% | 29 |
| TZ | 6.6% | 27 |
| DJ | 3.9% | 16 |
| US | 0.7% | 3 |
| IN | 0.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 20.6% | 84 |
| UG | 19.9% | 81 |
| MU | 14.0% | 57 |
| US | 8.1% | 33 |
| IN | 5.4% | 22 |
| GB | 4.4% | 18 |

### February 2026

By IP geolocation, **ZA** is the most common transit country (29.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 29.9% | 93 |
| UG | 11.3% | 35 |
| ET | 5.8% | 18 |
| CN | 5.8% | 18 |
| DJ | 5.8% | 18 |
| TZ | 0.6% | 2 |
| CD | 0.3% | 1 |
| IN | 0.3% | 1 |
| ZM | 0.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 29.6% | 92 |
| UG | 18.0% | 56 |
| DJ | 5.8% | 18 |
| HK | 5.8% | 18 |
| MU | 1.0% | 3 |
| IN | 0.3% | 1 |
| GB | 0.3% | 1 |
| ZM | 0.3% | 1 |

### March 2026

By IP geolocation, **ZA** is the most common transit country (17.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 17.7% | 96 |
| UG | 16.8% | 91 |
| FR | 5.0% | 27 |
| GB | 4.8% | 26 |
| ES | 3.5% | 19 |
| PT | 3.5% | 19 |
| ET | 2.4% | 13 |
| CN | 2.4% | 13 |
| DJ | 2.4% | 13 |
| TZ | 2.2% | 12 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 16.6% | 90 |
| ZA | 14.2% | 77 |
| US | 5.4% | 29 |
| GB | 5.2% | 28 |
| MW | 4.3% | 23 |
| DJ | 2.4% | 13 |
| HK | 2.4% | 13 |
| MU | 1.3% | 7 |

### April 2026

By IP geolocation, **CN** is the most common transit country (6.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CN | 6.1% | 17 |
| DJ | 6.1% | 17 |
| ZA | 6.1% | 17 |
| UG | 5.0% | 14 |
| ES | 4.7% | 13 |
| PT | 4.7% | 13 |
| FR | 4.7% | 13 |
| GB | 0.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 17.6% | 49 |
| ZA | 15.4% | 43 |
| DJ | 6.1% | 17 |
| HK | 6.1% | 17 |
| US | 4.7% | 13 |
| GB | 4.7% | 13 |

### May 2026

By IP geolocation, **ZA** is the most common transit country (30.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 30.9% | 259 |
| TZ | 11.3% | 95 |
| UG | 8.6% | 72 |
| ES | 3.8% | 32 |
| PT | 3.8% | 32 |
| KE | 2.4% | 20 |
| NG | 2.4% | 20 |
| DJ | 2.3% | 19 |
| AO | 1.9% | 16 |
| FR | 1.7% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 36.2% | 303 |
| MU | 23.3% | 195 |
| GB | 15.4% | 129 |
| US | 6.9% | 58 |
| UG | 6.2% | 52 |
| DJ | 2.3% | 19 |
| MW | 0.4% | 3 |
| HK | 0.1% | 1 |

### June 2026

By IP geolocation, **ZA** is the most common transit country (40.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 40.3% | 353 |
| TZ | 25.9% | 227 |
| UG | 10.6% | 93 |
| KE | 4.6% | 40 |
| US | 2.4% | 21 |
| MU | 0.9% | 8 |
| GB | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 37.0% | 324 |
| MU | 36.4% | 319 |
| GB | 18.5% | 162 |
| US | 4.5% | 39 |
| MW | 0.1% | 1 |
| KE | 0.1% | 1 |

### July 2026

By IP geolocation, **ZA** is the most common transit country (33.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 33.0% | 320 |
| TZ | 29.3% | 284 |
| UG | 8.0% | 78 |
| KE | 3.0% | 29 |
| US | 1.1% | 11 |
| MU | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 35.4% | 343 |
| ZA | 27.5% | 267 |
| GB | 10.1% | 98 |
| US | 1.3% | 13 |
| UG | 0.9% | 9 |

### August 2026

By IP geolocation, **TZ** is the most common transit country (15.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| TZ | 15.0% | 160 |
| UG | 14.1% | 150 |
| ZA | 8.0% | 85 |
| KE | 3.4% | 36 |
| ES | 2.1% | 22 |
| PT | 2.1% | 22 |
| FR | 2.1% | 22 |
| GB | 2.1% | 22 |
| US | 1.7% | 18 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 19.7% | 210 |
| ZA | 16.0% | 170 |
| UG | 12.3% | 131 |
| MW | 11.7% | 125 |
| US | 7.7% | 82 |
| GB | 4.8% | 51 |
| HK | 1.7% | 18 |

### September 2026

By IP geolocation, **UG** is the most common transit country (14.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 14.1% | 175 |
| ZA | 9.7% | 120 |
| TZ | 9.2% | 114 |
| KE | 5.2% | 65 |
| US | 2.4% | 30 |
| MZ | 0.7% | 9 |
| PT | 0.4% | 5 |
| FR | 0.4% | 5 |
| GB | 0.4% | 5 |
| ES | 0.3% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 21.0% | 260 |
| MW | 18.5% | 229 |
| UG | 16.1% | 200 |
| ZA | 13.7% | 170 |
| US | 2.4% | 30 |
| GB | 1.0% | 12 |

### October 2026

By IP geolocation, **UG** is the most common transit country (35.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 35.4% | 448 |
| ZA | 11.1% | 140 |
| KE | 4.5% | 57 |
| TZ | 2.8% | 35 |
| US | 2.1% | 27 |
| MZ | 0.6% | 8 |
| MW | 0.5% | 6 |
| FR | 0.5% | 6 |
| DJ | 0.4% | 5 |
| PT | 0.4% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 24.3% | 307 |
| MW | 15.4% | 195 |
| ZA | 15.1% | 191 |
| MU | 8.9% | 113 |
| US | 4.3% | 55 |
| GB | 1.7% | 21 |

### November 2026

By IP geolocation, **UG** is the most common transit country (38.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 38.6% | 427 |
| ZA | 8.9% | 99 |
| GB | 8.0% | 89 |
| FR | 6.1% | 67 |
| TZ | 6.0% | 66 |
| KE | 3.4% | 38 |
| MU | 1.3% | 14 |
| US | 1.2% | 13 |
| ES | 0.8% | 9 |
| PT | 0.8% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| UG | 29.7% | 329 |
| MW | 20.8% | 230 |
| ZA | 15.4% | 170 |
| MU | 13.5% | 149 |
| US | 11.1% | 123 |
| GB | 9.7% | 107 |
| IN | 0.7% | 8 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from RW is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

2,907 of 2,907 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 46.2% | 1,343 |
| `RW -> UG -> KE` | 32.9% | 956 |
| `RW -> UG -> KE -> ZA -> MZ` | 6.9% | 200 |
| `RW -> ZA -> KE` | 5.3% | 154 |
| `RW -> UG -> TZ -> ZA -> MZ` | 3.4% | 99 |
| `RW -> UG -> GB -> PT -> ES -> FR -> KE` | 3.2% | 93 |
| `RW -> ZA -> MZ` | 0.6% | 17 |
| `RW -> TZ -> ZA -> MZ` | 0.5% | 14 |
| `RW -> KE -> ZA -> MZ` | 0.3% | 9 |
| `RW -> FR -> GB -> KE` | 0.3% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → UG | 46.7% | 1,358 |
| RW → KE | 46.5% | 1,352 |
| UG → KE | 39.9% | 1,160 |
| ZA → MZ | 11.8% | 343 |
| KE → ZA | 7.2% | 209 |
| RW → ZA | 5.9% | 171 |
| ZA → KE | 5.3% | 154 |
| TZ → ZA | 4.0% | 117 |
| UG → TZ | 3.4% | 99 |
| UG → GB | 3.2% | 93 |
| GB → PT | 3.2% | 93 |
| PT → ES | 3.2% | 93 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 2,777 | 6 | RW (49%) *(first hop)* | -- |
| UG | 1,358 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 497 | 3 | KE (42%) | -- |
| MZ | 343 | 1 | ZA (100%) **gated** | ZA |
| TZ | 117 | 3 | UG (85%) **gated** | -- |
| FR | 107 | 3 | ES (87%) **gated** | -- |
| GB | 105 | 3 | UG (89%) **gated** | -- |
| PT | 93 | 1 | GB (100%) **gated** | GB, UG |
| ES | 93 | 1 | PT (100%) **gated** | GB, PT, UG |
| NL | 6 | 1 | FR (100%) **gated** | FR, UG |

Gated relationships found: **MZ** behind **ZA** (100%), **TZ** behind **UG** (85%), **FR** behind **ES** (87%), **GB** behind **UG** (89%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

6,970 of 6,970 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 33.0% | 2,299 |
| `RW -> ZA -> KE` | 31.5% | 2,197 |
| `RW -> UG -> KE` | 26.3% | 1,833 |
| `RW -> UG -> GB -> PT -> ES -> FR -> KE` | 2.6% | 184 |
| `RW -> KE -> ZA -> MZ` | 1.8% | 127 |
| `RW -> ZA -> MZ` | 1.5% | 108 |
| `RW -> UG -> KE -> ZA -> MZ` | 0.9% | 62 |
| `RW -> UG -> TZ -> ZA -> MZ` | 0.6% | 42 |
| `RW -> UG -> ZA -> GB -> KE` | 0.5% | 36 |
| `RW -> TZ -> UG -> ZA -> MZ` | 0.5% | 33 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 34.8% | 2,426 |
| RW → ZA | 33.1% | 2,305 |
| ZA → KE | 31.5% | 2,199 |
| RW → UG | 31.1% | 2,167 |
| UG → KE | 27.2% | 1,895 |
| ZA → MZ | 5.4% | 379 |
| FR → KE | 3.2% | 220 |
| KE → ZA | 2.7% | 189 |
| UG → GB | 2.7% | 188 |
| GB → PT | 2.6% | 184 |
| PT → ES | 2.6% | 184 |
| ES → FR | 2.6% | 184 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 6,776 | 5 | RW (36%) *(first hop)* | -- |
| ZA | 2,614 | 4 | RW (88%) *(first hop)* | -- |
| UG | 2,200 | 2 | RW (98%) *(first hop)* | -- |
| MZ | 383 | 2 | ZA (99%) **gated** | -- |
| GB | 256 | 3 | UG (73%) | -- |
| FR | 220 | 2 | ES (84%) **gated** | GB |
| PT | 184 | 1 | GB (100%) **gated** | GB, UG |
| ES | 184 | 1 | PT (100%) **gated** | GB, PT, UG |
| TZ | 82 | 2 | UG (51%) | -- |
| NL | 36 | 2 | RW (89%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (99%), **FR** behind **ES** (84%), **PT** behind **GB** (100%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

7,942 of 7,942 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> ZA -> KE` | 79.4% | 6,303 |
| `RW -> KE` | 6.3% | 499 |
| `RW -> UG -> KE` | 5.7% | 455 |
| `RW -> ZA -> MZ` | 3.0% | 241 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> GB -> KE` | 1.3% | 106 |
| `RW -> UG -> TZ -> ZA -> MZ` | 0.8% | 66 |
| `RW -> UG -> KE -> ZA -> MZ` | 0.7% | 59 |
| `RW -> UG -> ZA -> GB -> KE` | 0.7% | 56 |
| `RW -> KE -> ZA -> MZ` | 0.5% | 40 |
| `RW -> UG -> GB -> PT -> ES -> FR -> KE` | 0.4% | 35 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → ZA | 82.4% | 6,544 |
| ZA → KE | 79.4% | 6,306 |
| RW → UG | 10.4% | 823 |
| RW → KE | 6.8% | 539 |
| UG → KE | 6.5% | 516 |
| ZA → MZ | 5.8% | 463 |
| UG → ZA | 2.6% | 209 |
| GB → KE | 2.0% | 162 |
| PT → ES | 1.8% | 145 |
| ES → FR | 1.8% | 141 |
| FR → GB | 1.4% | 110 |
| ZA → PT | 1.3% | 106 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 7,565 | 7 | ZA (83%) **gated** | -- |
| ZA | 6,931 | 5 | RW (94%) *(first hop)* | -- |
| UG | 837 | 2 | RW (98%) *(first hop)* | -- |
| MZ | 478 | 2 | ZA (97%) **gated** | -- |
| GB | 207 | 5 | FR (53%) | UG |
| FR | 148 | 2 | ES (95%) **gated** | UG |
| PT | 145 | 2 | ZA (73%) | UG |
| ES | 145 | 1 | PT (100%) **gated** | PT, UG |
| TZ | 91 | 2 | UG (77%) | -- |
| NL | 22 | 3 | RW (68%) *(first hop)* | -- |
| DE | 3 | 1 | FR (100%) **gated** | FR, UG |

Gated relationships found: **KE** behind **ZA** (83%), **MZ** behind **ZA** (97%), **FR** behind **ES** (95%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

1,471 of 1,471 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 50.1% | 737 |
| `RW -> UG -> KE` | 30.7% | 452 |
| `RW -> ZA -> KE` | 15.7% | 231 |
| `RW -> UG -> ZA -> KE` | 0.5% | 8 |
| `RW -> NL -> FR -> KE` | 0.4% | 6 |
| `RW -> UG -> US -> FR -> GB -> PT -> ES -> NL -> KE` | 0.3% | 5 |
| `RW -> UG -> FR -> GB -> PT -> ES -> NL -> KE` | 0.3% | 4 |
| `RW -> UG -> ZA -> US -> KE` | 0.3% | 4 |
| `RW -> GB -> UG -> KE` | 0.2% | 3 |
| `RW -> UG -> TZ -> KE` | 0.2% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 50.1% | 737 |
| RW → UG | 33.0% | 485 |
| UG → KE | 30.9% | 455 |
| ZA → KE | 16.7% | 245 |
| RW → ZA | 15.7% | 231 |
| UG → ZA | 1.0% | 15 |
| NL → KE | 0.8% | 12 |
| FR → GB | 0.6% | 9 |
| GB → PT | 0.6% | 9 |
| PT → ES | 0.6% | 9 |
| ES → NL | 0.6% | 9 |
| NL → FR | 0.6% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,471 | 8 | RW (50%) *(first hop)* | -- |
| UG | 491 | 3 | RW (99%) *(first hop)* | -- |
| ZA | 252 | 4 | RW (92%) *(first hop)* | -- |
| NL | 27 | 5 | ES (33%) | -- |
| FR | 18 | 3 | NL (50%) | -- |
| GB | 12 | 2 | FR (75%) | -- |
| TZ | 12 | 3 | UG (50%) | -- |
| PT | 9 | 1 | GB (100%) **gated** | FR, GB, UG |
| ES | 9 | 1 | PT (100%) **gated** | FR, GB, PT, UG |
| US | 9 | 2 | UG (56%) | UG |
| SS | 6 | 1 | RW (100%) *(first hop)* | -- |
| MZ | 6 | 2 | UG (50%) | -- |

Gated relationships found: **PT** behind **GB** (100%), **ES** behind **PT** (100%), **MU** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

4,045 of 4,045 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 58.9% | 2,381 |
| `RW -> UG -> KE` | 34.1% | 1,378 |
| `RW -> ZA -> KE` | 4.4% | 176 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> GB -> NL -> KE` | 1.5% | 59 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.4% | 16 |
| `RW -> UG -> ZA -> NL -> KE` | 0.3% | 12 |
| `RW -> UG -> FR -> GB -> PT -> ES -> NL -> KE` | 0.2% | 9 |
| `RW -> TZ -> KE` | 0.1% | 6 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.1% | 3 |
| `RW -> UG -> US -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 58.9% | 2,381 |
| RW → UG | 36.5% | 1,476 |
| UG → KE | 34.1% | 1,378 |
| RW → ZA | 4.5% | 181 |
| ZA → KE | 4.4% | 177 |
| PT → ES | 2.2% | 91 |
| FR → GB | 2.2% | 91 |
| UG → ZA | 2.2% | 87 |
| ZA → PT | 2.0% | 82 |
| ES → FR | 2.0% | 82 |
| NL → KE | 2.0% | 82 |
| GB → NL | 1.5% | 61 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 4,045 | 6 | RW (59%) *(first hop)* | -- |
| UG | 1,476 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 271 | 4 | RW (67%) *(first hop)* | -- |
| PT | 91 | 2 | ZA (90%) **gated** | -- |
| ES | 91 | 1 | PT (100%) **gated** | PT |
| FR | 91 | 2 | ES (90%) **gated** | -- |
| GB | 91 | 1 | FR (100%) **gated** | FR |
| NL | 82 | 3 | GB (74%) | -- |
| TZ | 6 | 1 | RW (100%) *(first hop)* | -- |
| US | 2 | 1 | UG (100%) **gated** | UG |
| SS | 1 | 1 | RW (100%) *(first hop)* | -- |

Gated relationships found: **PT** behind **ZA** (90%), **ES** behind **PT** (100%), **FR** behind **ES** (90%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

4,737 of 4,737 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 66.8% | 3,164 |
| `RW -> UG -> KE` | 21.2% | 1,005 |
| `RW -> ZA -> KE` | 5.9% | 279 |
| `RW -> FR -> GB -> NL -> KE` | 1.8% | 86 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> NL -> KE` | 1.6% | 75 |
| `RW -> GB -> IN -> NL -> KE` | 0.7% | 35 |
| `RW -> ZA -> GB -> NL -> KE` | 0.3% | 15 |
| `RW -> GB -> NL -> KE` | 0.3% | 12 |
| `RW -> NL -> KE` | 0.3% | 12 |
| `RW -> UG -> TZ -> NL -> KE` | 0.2% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 66.8% | 3,164 |
| RW → UG | 22.0% | 1,044 |
| UG → KE | 21.2% | 1,005 |
| RW → ZA | 7.9% | 373 |
| NL → KE | 5.9% | 281 |
| ZA → KE | 5.9% | 279 |
| GB → NL | 4.1% | 196 |
| FR → GB | 3.5% | 165 |
| RW → FR | 2.0% | 94 |
| PT → ES | 1.7% | 79 |
| ZA → PT | 1.6% | 75 |
| ES → FR | 1.6% | 75 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 4,737 | 6 | RW (67%) *(first hop)* | -- |
| UG | 1,047 | 2 | RW (100%) *(first hop)* | -- |
| ZA | 381 | 2 | RW (98%) *(first hop)* | -- |
| NL | 281 | 6 | GB (70%) | -- |
| GB | 241 | 4 | FR (68%) | -- |
| FR | 169 | 2 | RW (56%) *(first hop)* | -- |
| PT | 79 | 2 | ZA (95%) **gated** | -- |
| ES | 79 | 1 | PT (100%) **gated** | PT |
| IN | 37 | 1 | GB (100%) **gated** | GB |
| TZ | 22 | 2 | UG (64%) | UG |
| MZ | 11 | 2 | UG (73%) | -- |

Gated relationships found: **PT** behind **ZA** (95%), **ES** behind **PT** (100%), **IN** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

2,129 of 2,129 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 41.1% | 874 |
| `RW -> UG -> KE` | 19.5% | 416 |
| `RW -> ZA -> KE` | 15.5% | 330 |
| `RW -> FR -> GB -> NL -> KE` | 12.3% | 261 |
| `RW -> UG -> GB -> IN -> NL -> KE` | 3.2% | 69 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> NL -> KE` | 2.3% | 50 |
| `RW -> GB -> IN -> NL -> KE` | 1.5% | 31 |
| `RW -> GB -> NL -> KE` | 1.4% | 29 |
| `RW -> UG -> GB -> NL -> KE` | 0.8% | 17 |
| `RW -> FR -> GB -> PT -> ES -> KE` | 0.4% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 41.1% | 874 |
| RW → UG | 24.7% | 526 |
| NL → KE | 22.7% | 484 |
| UG → KE | 19.5% | 416 |
| RW → ZA | 18.0% | 384 |
| GB → NL | 17.3% | 369 |
| ZA → KE | 15.5% | 330 |
| FR → GB | 15.4% | 328 |
| RW → FR | 13.1% | 278 |
| GB → IN | 4.7% | 100 |
| IN → NL | 4.7% | 100 |
| UG → GB | 4.0% | 86 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 2,129 | 6 | RW (41%) *(first hop)* | -- |
| UG | 526 | 1 | RW (100%) *(first hop)* | -- |
| GB | 497 | 5 | FR (66%) | -- |
| NL | 496 | 7 | GB (74%) | -- |
| ZA | 392 | 2 | RW (98%) *(first hop)* | -- |
| FR | 340 | 3 | RW (82%) *(first hop)* | -- |
| IN | 100 | 1 | GB (100%) **gated** | GB |
| PT | 62 | 2 | ZA (82%) **gated** | -- |
| ES | 62 | 1 | PT (100%) **gated** | PT |
| DE | 12 | 1 | FR (100%) **gated** | FR |
| TZ | 4 | 1 | UG (100%) **gated** | UG |

Gated relationships found: **IN** behind **GB** (100%), **PT** behind **ZA** (82%), **ES** behind **PT** (100%), **DE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

492 of 492 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 58.9% | 290 |
| `RW -> ZA -> KE` | 25.2% | 124 |
| `RW -> UG -> KE` | 11.6% | 57 |
| `RW -> UG -> ZA -> GB -> NL -> KE` | 1.6% | 8 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> GB -> NL -> KE` | 0.8% | 4 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> NL -> KE` | 0.6% | 3 |
| `RW -> UG -> ZA -> GB -> KE` | 0.4% | 2 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.4% | 2 |
| `RW -> UG -> ZA -> KE` | 0.2% | 1 |
| `RW -> FR -> GB -> PT -> ES -> KE` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 58.9% | 290 |
| RW → ZA | 26.2% | 129 |
| ZA → KE | 25.4% | 125 |
| RW → UG | 14.6% | 72 |
| UG → KE | 11.6% | 57 |
| UG → ZA | 3.0% | 15 |
| GB → NL | 3.0% | 15 |
| NL → KE | 3.0% | 15 |
| ZA → GB | 2.0% | 10 |
| PT → ES | 2.0% | 10 |
| FR → GB | 2.0% | 10 |
| ZA → PT | 1.8% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 492 | 6 | RW (59%) *(first hop)* | -- |
| ZA | 144 | 2 | RW (90%) *(first hop)* | -- |
| UG | 72 | 1 | RW (100%) *(first hop)* | -- |
| GB | 20 | 2 | ZA (50%) | -- |
| NL | 15 | 1 | GB (100%) **gated** | GB, ZA |
| PT | 10 | 2 | ZA (90%) **gated** | -- |
| ES | 10 | 1 | PT (100%) **gated** | PT |
| FR | 10 | 2 | ES (90%) **gated** | -- |

Gated relationships found: **NL** behind **GB** (100%), **PT** behind **ZA** (90%), **ES** behind **PT** (100%), **FR** behind **ES** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

618 of 618 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 62.8% | 388 |
| `RW -> UG -> KE` | 21.8% | 135 |
| `RW -> ZA -> KE` | 7.9% | 49 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> NL -> KE` | 2.4% | 15 |
| `RW -> NL -> KE` | 1.3% | 8 |
| `RW -> FR -> US -> GB -> KE` | 1.0% | 6 |
| `RW -> UG -> ZA -> GB -> NL -> KE` | 1.0% | 6 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.5% | 3 |
| `RW -> FR -> NL -> KE` | 0.5% | 3 |
| `RW -> NL -> GB -> KE` | 0.3% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 62.8% | 388 |
| RW → UG | 22.8% | 141 |
| UG → KE | 21.8% | 135 |
| RW → ZA | 11.3% | 70 |
| ZA → KE | 7.9% | 49 |
| NL → KE | 5.3% | 33 |
| GB → NL | 3.6% | 22 |
| PT → ES | 3.1% | 19 |
| ES → FR | 3.1% | 19 |
| FR → GB | 3.1% | 19 |
| ZA → PT | 2.9% | 18 |
| GB → KE | 1.8% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 618 | 6 | RW (63%) *(first hop)* | -- |
| UG | 141 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 76 | 2 | RW (92%) *(first hop)* | -- |
| NL | 35 | 3 | GB (63%) | -- |
| GB | 33 | 4 | FR (58%) | -- |
| FR | 28 | 2 | ES (68%) | -- |
| PT | 19 | 2 | ZA (95%) **gated** | ZA |
| ES | 19 | 1 | PT (100%) **gated** | PT, ZA |
| US | 6 | 1 | FR (100%) **gated** | FR |
| DJ | 2 | 1 | ZA (100%) **gated** | ZA |
| NG | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **PT** behind **ZA** (95%), **ES** behind **PT** (100%), **US** behind **FR** (100%), **DJ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

1,042 of 1,042 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 55.3% | 576 |
| `RW -> UG -> KE` | 26.8% | 279 |
| `RW -> ZA -> DJ -> KE` | 6.3% | 66 |
| `RW -> ZA -> KE` | 5.4% | 56 |
| `RW -> FR -> GB -> KE` | 4.0% | 42 |
| `RW -> UG -> ZA -> DJ -> KE` | 1.2% | 13 |
| `RW -> NL -> ZA -> TZ -> UG -> KE` | 0.1% | 1 |
| `RW -> DJ -> ET -> HK -> KE` | 0.1% | 1 |
| `RW -> HK -> KE` | 0.1% | 1 |
| `RW -> HK -> CN -> KE` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 55.3% | 576 |
| RW → UG | 28.2% | 294 |
| UG → KE | 26.9% | 280 |
| RW → ZA | 11.7% | 122 |
| ZA → DJ | 7.7% | 80 |
| DJ → KE | 7.7% | 80 |
| ZA → KE | 5.5% | 57 |
| RW → FR | 4.1% | 43 |
| FR → GB | 4.1% | 43 |
| GB → KE | 4.1% | 43 |
| UG → ZA | 1.3% | 14 |
| HK → KE | 0.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,042 | 10 | RW (55%) *(first hop)* | -- |
| UG | 295 | 2 | RW (100%) *(first hop)* | -- |
| ZA | 138 | 4 | RW (88%) *(first hop)* | -- |
| DJ | 81 | 2 | ZA (99%) **gated** | -- |
| GB | 45 | 3 | FR (96%) **gated** | -- |
| FR | 44 | 2 | RW (98%) *(first hop)* | -- |
| NL | 3 | 3 | RW (33%) *(first hop)* | -- |
| TZ | 3 | 2 | RW (67%) *(first hop)* | -- |
| HK | 3 | 2 | RW (67%) *(first hop)* | -- |
| ET | 1 | 1 | DJ (100%) **gated** | DJ |
| CN | 1 | 1 | HK (100%) **gated** | HK |
| BW | 1 | 1 | UG (100%) **gated** | UG |

Gated relationships found: **DJ** behind **ZA** (99%), **GB** behind **FR** (96%), **ET** behind **DJ** (100%), **CN** behind **HK** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

602 of 602 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 71.6% | 431 |
| `RW -> UG -> KE` | 12.8% | 77 |
| `RW -> ZA -> KE` | 9.3% | 56 |
| `RW -> UG -> ZA -> NG -> PT -> ES -> FR -> GB -> KE` | 1.0% | 6 |
| `RW -> CN -> KE` | 0.8% | 5 |
| `RW -> DJ -> HK -> CN -> KE` | 0.8% | 5 |
| `RW -> FR -> GB -> KE` | 0.7% | 4 |
| `RW -> FR -> ZA -> GB -> NL -> KE` | 0.7% | 4 |
| `RW -> UG -> ZA -> NG -> PT -> GB -> KE` | 0.5% | 3 |
| `RW -> ZA -> FR -> GB -> PT -> ES -> KE` | 0.5% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 71.6% | 431 |
| RW → UG | 14.5% | 87 |
| UG → KE | 12.8% | 77 |
| RW → ZA | 10.8% | 65 |
| ZA → KE | 9.3% | 56 |
| FR → GB | 3.3% | 20 |
| GB → KE | 3.2% | 19 |
| PT → ES | 2.3% | 14 |
| CN → KE | 1.7% | 10 |
| ZA → NG | 1.7% | 10 |
| NG → PT | 1.7% | 10 |
| ES → FR | 1.7% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 602 | 7 | RW (72%) *(first hop)* | -- |
| UG | 87 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 79 | 3 | RW (82%) *(first hop)* | -- |
| GB | 28 | 3 | FR (71%) | -- |
| FR | 25 | 4 | ES (40%) | -- |
| PT | 17 | 3 | NG (59%) | -- |
| ES | 14 | 1 | PT (100%) **gated** | PT |
| CN | 10 | 2 | RW (50%) *(first hop)* | -- |
| NG | 10 | 1 | ZA (100%) **gated** | ZA |
| DJ | 5 | 1 | RW (100%) *(first hop)* | -- |
| HK | 5 | 1 | DJ (100%) **gated** | DJ |
| NL | 5 | 1 | GB (100%) **gated** | FR, GB, ZA |

Gated relationships found: **ES** behind **PT** (100%), **NG** behind **ZA** (100%), **HK** behind **DJ** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

401 of 401 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 64.1% | 257 |
| `RW -> ZA -> KE` | 18.5% | 74 |
| `RW -> UG -> KE` | 10.2% | 41 |
| `RW -> UG -> ZA -> NG -> PT -> ES -> FR -> GB -> KE` | 3.0% | 12 |
| `RW -> UG -> FR -> ZA -> PT -> ES -> GB -> KE` | 1.7% | 7 |
| `RW -> FR -> ZA -> PT -> ES -> GB -> KE` | 1.2% | 5 |
| `RW -> ZA -> PT -> FR -> KE` | 0.7% | 3 |
| `RW -> ZA -> PT -> FR -> DJ -> KE` | 0.5% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 64.1% | 257 |
| RW → ZA | 19.7% | 79 |
| ZA → KE | 18.5% | 74 |
| RW → UG | 15.0% | 60 |
| UG → KE | 10.2% | 41 |
| PT → ES | 6.0% | 24 |
| GB → KE | 6.0% | 24 |
| ZA → PT | 4.2% | 17 |
| UG → ZA | 3.0% | 12 |
| ZA → NG | 3.0% | 12 |
| NG → PT | 3.0% | 12 |
| ES → FR | 3.0% | 12 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 401 | 6 | RW (64%) *(first hop)* | -- |
| ZA | 103 | 3 | RW (77%) *(first hop)* | -- |
| UG | 60 | 1 | RW (100%) *(first hop)* | -- |
| PT | 29 | 2 | ZA (59%) | ZA |
| FR | 29 | 4 | ES (41%) | -- |
| ES | 24 | 1 | PT (100%) **gated** | PT, ZA |
| GB | 24 | 2 | FR (50%) | ES, FR, PT, ZA |
| NG | 12 | 1 | ZA (100%) **gated** | UG, ZA |
| DJ | 2 | 1 | FR (100%) **gated** | FR, PT, ZA |

Gated relationships found: **ES** behind **PT** (100%), **NG** behind **ZA** (100%), **DJ** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

407 of 407 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 52.3% | 213 |
| `RW -> ZA -> KE` | 20.9% | 85 |
| `RW -> UG -> KE` | 12.3% | 50 |
| `RW -> TZ -> KE` | 6.4% | 26 |
| `RW -> ZA -> PT -> FR -> DJ -> KE` | 3.7% | 15 |
| `RW -> ZA -> PT -> FR -> KE` | 2.9% | 12 |
| `RW -> US -> KE` | 0.7% | 3 |
| `RW -> ZA -> TZ -> KE` | 0.2% | 1 |
| `RW -> ZA -> IN -> PT -> FR -> DJ -> KE` | 0.2% | 1 |
| `RW -> ZA -> IN -> PT -> FR -> KE` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 52.3% | 213 |
| RW → ZA | 28.3% | 115 |
| ZA → KE | 20.9% | 85 |
| RW → UG | 12.3% | 50 |
| UG → KE | 12.3% | 50 |
| PT → FR | 7.1% | 29 |
| TZ → KE | 6.6% | 27 |
| ZA → PT | 6.6% | 27 |
| RW → TZ | 6.4% | 26 |
| FR → DJ | 3.9% | 16 |
| DJ → KE | 3.9% | 16 |
| FR → KE | 3.2% | 13 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 407 | 7 | RW (52%) *(first hop)* | -- |
| ZA | 115 | 1 | RW (100%) *(first hop)* | -- |
| UG | 50 | 1 | RW (100%) *(first hop)* | -- |
| PT | 29 | 2 | ZA (93%) **gated** | ZA |
| FR | 29 | 1 | PT (100%) **gated** | PT, ZA |
| TZ | 27 | 2 | RW (96%) *(first hop)* | -- |
| DJ | 16 | 1 | FR (100%) **gated** | FR, PT, ZA |
| US | 3 | 1 | RW (100%) *(first hop)* | -- |
| IN | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **PT** behind **ZA** (93%), **FR** behind **PT** (100%), **DJ** behind **FR** (100%), **IN** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

311 of 311 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 52.4% | 163 |
| `RW -> ZA -> KE` | 29.6% | 92 |
| `RW -> UG -> KE` | 11.3% | 35 |
| `RW -> DJ -> ET -> CN -> KE` | 5.8% | 18 |
| `RW -> TZ -> KE` | 0.6% | 2 |
| `RW -> ZA -> ZM -> CD -> IN -> KE` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 52.4% | 163 |
| RW → ZA | 29.9% | 93 |
| ZA → KE | 29.6% | 92 |
| RW → UG | 11.3% | 35 |
| UG → KE | 11.3% | 35 |
| RW → DJ | 5.8% | 18 |
| DJ → ET | 5.8% | 18 |
| ET → CN | 5.8% | 18 |
| CN → KE | 5.8% | 18 |
| RW → TZ | 0.6% | 2 |
| TZ → KE | 0.6% | 2 |
| ZA → ZM | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 311 | 6 | RW (52%) *(first hop)* | -- |
| ZA | 93 | 1 | RW (100%) *(first hop)* | -- |
| UG | 35 | 1 | RW (100%) *(first hop)* | -- |
| DJ | 18 | 1 | RW (100%) *(first hop)* | -- |
| ET | 18 | 1 | DJ (100%) **gated** | DJ |
| CN | 18 | 1 | ET (100%) **gated** | DJ, ET |
| TZ | 2 | 1 | RW (100%) *(first hop)* | -- |
| ZM | 1 | 1 | ZA (100%) **gated** | ZA |
| CD | 1 | 1 | ZM (100%) **gated** | ZA, ZM |
| IN | 1 | 1 | CD (100%) **gated** | CD, ZA, ZM |

Gated relationships found: **ET** behind **DJ** (100%), **CN** behind **ET** (100%), **ZM** behind **ZA** (100%), **CD** behind **ZM** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

541 of 541 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 64.0% | 346 |
| `RW -> ZA -> KE` | 14.0% | 76 |
| `RW -> UG -> KE` | 12.8% | 69 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> GB -> KE` | 2.4% | 13 |
| `RW -> DJ -> ET -> CN -> KE` | 2.4% | 13 |
| `RW -> TZ -> KE` | 1.3% | 7 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.6% | 3 |
| `RW -> UG -> FR -> GB -> KE` | 0.6% | 3 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> KE` | 0.6% | 3 |
| `RW -> TZ -> FR -> GB -> KE` | 0.6% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 64.0% | 346 |
| RW → UG | 16.8% | 91 |
| RW → ZA | 14.8% | 80 |
| ZA → KE | 14.0% | 76 |
| UG → KE | 12.8% | 69 |
| GB → KE | 4.6% | 25 |
| FR → GB | 4.4% | 24 |
| ZA → PT | 3.5% | 19 |
| PT → ES | 3.5% | 19 |
| ES → FR | 3.5% | 19 |
| UG → ZA | 3.0% | 16 |
| RW → DJ | 2.4% | 13 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 541 | 9 | RW (64%) *(first hop)* | -- |
| ZA | 96 | 2 | RW (83%) *(first hop)* | -- |
| UG | 91 | 1 | RW (100%) *(first hop)* | -- |
| FR | 27 | 3 | ES (70%) | -- |
| GB | 26 | 3 | FR (92%) **gated** | -- |
| PT | 19 | 1 | ZA (100%) **gated** | ZA |
| ES | 19 | 1 | PT (100%) **gated** | PT, ZA |
| DJ | 13 | 1 | RW (100%) *(first hop)* | -- |
| ET | 13 | 1 | DJ (100%) **gated** | DJ |
| CN | 13 | 1 | ET (100%) **gated** | DJ, ET |
| TZ | 12 | 2 | RW (83%) *(first hop)* | -- |
| US | 1 | 1 | RW (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **FR** (92%), **PT** behind **ZA** (100%), **ES** behind **PT** (100%), **ET** behind **DJ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

279 of 279 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 85.3% | 238 |
| `RW -> DJ -> CN -> KE` | 6.1% | 17 |
| `RW -> UG -> KE` | 2.5% | 7 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> KE` | 2.5% | 7 |
| `RW -> ZA -> PT -> ES -> FR -> KE` | 1.8% | 5 |
| `RW -> ZA -> KE` | 1.4% | 4 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> KE` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 85.3% | 238 |
| RW → DJ | 6.1% | 17 |
| DJ → CN | 6.1% | 17 |
| CN → KE | 6.1% | 17 |
| RW → UG | 5.0% | 14 |
| ZA → PT | 4.7% | 13 |
| PT → ES | 4.7% | 13 |
| ES → FR | 4.7% | 13 |
| FR → KE | 4.3% | 12 |
| RW → ZA | 3.6% | 10 |
| UG → KE | 2.5% | 7 |
| UG → ZA | 2.5% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 279 | 6 | RW (85%) *(first hop)* | -- |
| DJ | 17 | 1 | RW (100%) *(first hop)* | -- |
| CN | 17 | 1 | DJ (100%) **gated** | DJ |
| ZA | 17 | 2 | RW (59%) *(first hop)* | -- |
| UG | 14 | 1 | RW (100%) *(first hop)* | -- |
| PT | 13 | 1 | ZA (100%) **gated** | ZA |
| ES | 13 | 1 | PT (100%) **gated** | PT, ZA |
| FR | 13 | 1 | ES (100%) **gated** | ES, PT, ZA |
| GB | 1 | 1 | FR (100%) **gated** | ES, FR, PT, ZA |

Gated relationships found: **CN** behind **DJ** (100%), **PT** behind **ZA** (100%), **ES** behind **PT** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

838 of 838 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 57.0% | 478 |
| `RW -> ZA -> KE` | 19.2% | 161 |
| `RW -> TZ -> KE` | 10.5% | 88 |
| `RW -> UG -> ZA -> KE` | 4.9% | 41 |
| `RW -> UG -> KE` | 1.4% | 12 |
| `RW -> UG -> ZA -> AO -> NG -> PT -> ES -> DJ -> KE` | 1.0% | 8 |
| `RW -> KE -> ZA -> US -> MG` | 0.7% | 6 |
| `RW -> KE -> ZA -> MG` | 0.6% | 5 |
| `RW -> TZ -> KE -> ZA -> MG` | 0.6% | 5 |
| `RW -> ZA -> AO -> NG -> PT -> ES -> DJ -> KE` | 0.6% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 58.5% | 490 |
| ZA → KE | 24.1% | 202 |
| RW → ZA | 21.5% | 180 |
| RW → TZ | 11.3% | 95 |
| TZ → KE | 11.3% | 95 |
| RW → UG | 8.6% | 72 |
| UG → ZA | 7.0% | 59 |
| PT → ES | 3.8% | 32 |
| NG → PT | 2.4% | 20 |
| KE → ZA | 2.1% | 18 |
| ES → DJ | 2.1% | 18 |
| DJ → KE | 2.1% | 18 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 833 | 8 | RW (59%) *(first hop)* | -- |
| ZA | 259 | 4 | RW (69%) *(first hop)* | -- |
| TZ | 95 | 1 | RW (100%) *(first hop)* | -- |
| UG | 72 | 1 | RW (100%) *(first hop)* | -- |
| PT | 32 | 2 | NG (62%) | ZA |
| ES | 32 | 1 | PT (100%) **gated** | PT, ZA |
| MG | 25 | 2 | ZA (56%) | ZA |
| NG | 20 | 2 | AO (80%) **gated** | ZA |
| DJ | 19 | 2 | ES (95%) **gated** | -- |
| AO | 16 | 1 | ZA (100%) **gated** | ZA |
| FR | 14 | 1 | ES (100%) **gated** | ES, PT, ZA |
| US | 11 | 2 | ZA (91%) **gated** | ZA |

Gated relationships found: **ES** behind **PT** (100%), **NG** behind **AO** (80%), **DJ** behind **ES** (95%), **AO** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

876 of 876 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 47.8% | 419 |
| `RW -> ZA -> KE` | 18.7% | 164 |
| `RW -> TZ -> KE` | 11.9% | 104 |
| `RW -> UG -> ZA -> TZ -> KE` | 7.9% | 69 |
| `RW -> ZA -> TZ -> KE` | 4.6% | 40 |
| `RW -> UG -> ZA -> KE` | 2.5% | 22 |
| `RW -> KE -> ZA -> MG` | 1.3% | 11 |
| `RW -> KE -> ZA -> US -> MG` | 1.1% | 10 |
| `RW -> TZ -> KE -> ZA -> MG` | 0.9% | 8 |
| `RW -> ZA -> MG` | 0.9% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 51.0% | 447 |
| TZ → KE | 25.6% | 224 |
| RW → ZA | 25.0% | 219 |
| ZA → KE | 21.2% | 186 |
| RW → TZ | 13.2% | 116 |
| ZA → TZ | 12.6% | 110 |
| RW → UG | 10.6% | 93 |
| UG → ZA | 10.4% | 91 |
| ZA → MG | 3.9% | 34 |
| KE → ZA | 3.8% | 33 |
| ZA → US | 2.4% | 21 |
| US → MG | 2.4% | 21 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 859 | 4 | RW (52%) *(first hop)* | -- |
| ZA | 353 | 6 | RW (62%) *(first hop)* | -- |
| TZ | 227 | 3 | RW (51%) *(first hop)* | -- |
| UG | 93 | 1 | RW (100%) *(first hop)* | -- |
| MG | 57 | 3 | ZA (60%) | ZA |
| US | 21 | 1 | ZA (100%) **gated** | ZA |
| MU | 8 | 2 | KE (75%) | KE |
| GB | 1 | 1 | RW (100%) *(first hop)* | -- |

Gated relationships found: **US** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

970 of 970 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 49.2% | 477 |
| `RW -> ZA -> KE` | 19.0% | 184 |
| `RW -> TZ -> KE` | 17.0% | 165 |
| `RW -> UG -> ZA -> TZ -> KE` | 6.3% | 61 |
| `RW -> ZA -> TZ -> KE` | 2.5% | 24 |
| `RW -> TZ -> KE -> ZA -> MG` | 1.9% | 18 |
| `RW -> UG -> KE` | 0.5% | 5 |
| `RW -> ZA -> MG` | 0.5% | 5 |
| `RW -> TZ -> ZA -> MG` | 0.5% | 5 |
| `RW -> UG -> TZ -> ZA -> KE` | 0.4% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 49.8% | 483 |
| TZ → KE | 27.8% | 270 |
| RW → ZA | 22.4% | 217 |
| RW → TZ | 20.0% | 194 |
| ZA → KE | 19.6% | 190 |
| ZA → TZ | 8.8% | 85 |
| RW → UG | 7.5% | 73 |
| UG → ZA | 6.5% | 63 |
| ZA → MG | 3.5% | 34 |
| KE → ZA | 2.7% | 26 |
| TZ → ZA | 1.3% | 13 |
| UG → KE | 1.1% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 957 | 5 | RW (50%) *(first hop)* | -- |
| ZA | 320 | 5 | RW (68%) *(first hop)* | -- |
| TZ | 284 | 4 | RW (68%) *(first hop)* | -- |
| UG | 78 | 3 | RW (94%) *(first hop)* | -- |
| MG | 42 | 2 | ZA (81%) **gated** | ZA |
| US | 11 | 2 | ZA (73%) | -- |
| MU | 1 | 1 | TZ (100%) **gated** | TZ |

Gated relationships found: **MG** behind **ZA** (81%), **MU** behind **TZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

1,065 of 1,065 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 68.0% | 724 |
| `RW -> TZ -> KE` | 12.3% | 131 |
| `RW -> UG -> KE` | 11.7% | 125 |
| `RW -> KE -> ZA -> MG` | 1.5% | 16 |
| `RW -> ZA -> PT -> ES -> FR -> GB -> KE` | 1.0% | 11 |
| `RW -> UG -> ZA -> PT -> ES -> FR -> GB -> KE` | 1.0% | 11 |
| `RW -> TZ -> ZA -> MG` | 0.7% | 7 |
| `RW -> UG -> KE -> ZA -> US -> MG` | 0.6% | 6 |
| `RW -> UG -> ZA -> TZ -> KE` | 0.6% | 6 |
| `RW -> TZ -> KE -> ZA -> MG` | 0.5% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 70.0% | 746 |
| RW → UG | 14.1% | 150 |
| RW → TZ | 13.9% | 148 |
| TZ → KE | 13.8% | 147 |
| UG → KE | 12.5% | 133 |
| KE → ZA | 3.2% | 34 |
| ZA → MG | 3.1% | 33 |
| ZA → PT | 2.1% | 22 |
| PT → ES | 2.1% | 22 |
| ES → FR | 2.1% | 22 |
| FR → GB | 2.1% | 22 |
| GB → KE | 2.1% | 22 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,050 | 5 | RW (71%) *(first hop)* | -- |
| TZ | 160 | 3 | RW (92%) *(first hop)* | -- |
| UG | 150 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 85 | 4 | KE (40%) | -- |
| MG | 51 | 2 | ZA (65%) | ZA |
| PT | 22 | 1 | ZA (100%) **gated** | ZA |
| ES | 22 | 1 | PT (100%) **gated** | PT, ZA |
| FR | 22 | 1 | ES (100%) **gated** | ES, PT, ZA |
| GB | 22 | 1 | FR (100%) **gated** | ES, FR, PT, ZA |
| US | 18 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **PT** behind **ZA** (100%), **ES** behind **PT** (100%), **FR** behind **ES** (100%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

1,240 of 1,240 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 69.1% | 857 |
| `RW -> UG -> KE` | 12.6% | 156 |
| `RW -> TZ -> KE` | 8.1% | 101 |
| `RW -> ZA -> KE` | 3.5% | 43 |
| `RW -> KE -> ZA -> MG` | 2.1% | 26 |
| `RW -> KE -> ZA -> US -> MG` | 0.8% | 10 |
| `RW -> UG -> KE -> ZA -> MG` | 0.6% | 7 |
| `RW -> TZ -> KE -> ZA -> MG` | 0.5% | 6 |
| `RW -> ZA -> MG` | 0.4% | 5 |
| `RW -> US -> KE` | 0.4% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 72.3% | 897 |
| RW → UG | 14.1% | 175 |
| UG → KE | 13.9% | 172 |
| RW → TZ | 8.9% | 110 |
| TZ → KE | 8.9% | 110 |
| KE → ZA | 4.5% | 56 |
| RW → ZA | 4.0% | 50 |
| ZA → MG | 3.9% | 48 |
| ZA → KE | 3.5% | 44 |
| ZA → US | 1.9% | 23 |
| US → MG | 1.9% | 23 |
| MZ → ZA | 0.7% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,234 | 7 | RW (73%) *(first hop)* | -- |
| UG | 175 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 120 | 5 | KE (47%) | -- |
| TZ | 114 | 2 | RW (96%) *(first hop)* | -- |
| MG | 71 | 2 | ZA (68%) | ZA |
| US | 30 | 2 | ZA (77%) | -- |
| MZ | 9 | 3 | KE (56%) | KE |
| PT | 5 | 1 | ZA (100%) **gated** | ZA |
| FR | 5 | 2 | ES (80%) **gated** | PT, ZA |
| GB | 5 | 2 | FR (80%) **gated** | -- |
| ES | 4 | 1 | PT (100%) **gated** | PT, ZA |
| DJ | 1 | 1 | FR (100%) **gated** | FR, PT, US, ZA |

Gated relationships found: **PT** behind **ZA** (100%), **FR** behind **ES** (80%), **GB** behind **FR** (80%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

1,265 of 1,265 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 53.7% | 679 |
| `RW -> UG -> KE` | 32.7% | 414 |
| `RW -> ZA -> KE` | 5.3% | 67 |
| `RW -> TZ -> KE` | 2.1% | 27 |
| `RW -> UG -> KE -> ZA -> MG` | 1.6% | 20 |
| `RW -> KE -> ZA -> MG` | 0.9% | 12 |
| `RW -> ZA -> MG` | 0.6% | 7 |
| `RW -> UG -> KE -> ZA -> US -> MG` | 0.6% | 7 |
| `RW -> KE -> ZA -> US -> MG` | 0.6% | 7 |
| `RW -> US -> KE` | 0.3% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 55.6% | 703 |
| RW → UG | 35.3% | 447 |
| UG → KE | 35.3% | 447 |
| RW → ZA | 6.1% | 77 |
| ZA → KE | 5.4% | 68 |
| KE → ZA | 3.8% | 48 |
| ZA → MG | 3.5% | 44 |
| RW → TZ | 2.1% | 27 |
| TZ → KE | 2.1% | 27 |
| US → MG | 1.3% | 17 |
| ZA → US | 1.3% | 16 |
| RW → US | 0.8% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,256 | 8 | RW (56%) *(first hop)* | -- |
| UG | 448 | 2 | RW (100%) *(first hop)* | -- |
| ZA | 140 | 5 | RW (55%) *(first hop)* | -- |
| MG | 66 | 3 | ZA (67%) | ZA |
| TZ | 35 | 2 | RW (77%) *(first hop)* | -- |
| US | 27 | 3 | ZA (59%) | -- |
| MZ | 8 | 1 | TZ (100%) **gated** | KE, TZ |
| MW | 6 | 1 | ZA (100%) **gated** | KE, ZA |
| FR | 6 | 3 | PT (67%) | -- |
| PT | 5 | 1 | ZA (100%) **gated** | US, ZA |
| DJ | 5 | 1 | FR (100%) **gated** | FR, PT, US, ZA |
| MU | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **TZ** (100%), **MW** behind **ZA** (100%), **PT** behind **ZA** (100%), **DJ** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

1,107 of 1,107 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `RW -> KE` | 50.9% | 564 |
| `RW -> UG -> KE` | 28.5% | 316 |
| `RW -> TZ -> KE` | 5.3% | 59 |
| `RW -> UG -> FR -> GB -> KE` | 5.1% | 57 |
| `RW -> UG -> ZA -> GB -> KE` | 2.0% | 22 |
| `RW -> UG -> KE -> ZA -> MG` | 1.4% | 15 |
| `RW -> ZA -> KE` | 1.4% | 15 |
| `RW -> UG -> GB -> KE` | 0.8% | 9 |
| `RW -> KE -> ZA -> MG` | 0.8% | 9 |
| `RW -> MU -> ZA -> PT -> ES -> FR -> KE` | 0.5% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| RW → KE | 52.3% | 579 |
| RW → UG | 38.6% | 427 |
| UG → KE | 30.6% | 339 |
| GB → KE | 8.0% | 89 |
| RW → TZ | 5.5% | 61 |
| TZ → KE | 5.3% | 59 |
| FR → GB | 5.2% | 58 |
| UG → FR | 5.1% | 57 |
| KE → ZA | 3.0% | 33 |
| ZA → MG | 2.9% | 32 |
| RW → ZA | 2.6% | 29 |
| UG → ZA | 2.0% | 22 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,099 | 8 | RW (53%) *(first hop)* | -- |
| UG | 427 | 1 | RW (100%) *(first hop)* | -- |
| ZA | 99 | 7 | KE (33%) | -- |
| GB | 89 | 3 | FR (65%) | -- |
| FR | 67 | 3 | UG (85%) **gated** | -- |
| TZ | 66 | 2 | RW (92%) *(first hop)* | -- |
| MG | 46 | 3 | ZA (70%) | ZA |
| MU | 14 | 2 | RW (64%) *(first hop)* | -- |
| US | 13 | 2 | ZA (85%) **gated** | ZA |
| PT | 9 | 1 | ZA (100%) **gated** | ZA |
| ES | 9 | 1 | PT (100%) **gated** | PT, ZA |
| IN | 8 | 1 | MU (100%) **gated** | MU |

Gated relationships found: **FR** behind **UG** (85%), **US** behind **ZA** (85%), **PT** behind **ZA** (100%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **46.6%** of international tests traverse the single most-used transit AS (AS36944), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.462$, top operator AS36944 carries 63.8% of tests (1,258 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.461$, top operator AS36944 carries 63.7% of tests (1,264 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.462$, top operator AS36944 carries 63.8% of tests (1,258 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1,355 | 46.6% |
| 2 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 343 | 11.8% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 175 | 6.0% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 123 | 4.2% |
| 5 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 117 | 4.0% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 111 | 3.8% |
| 7 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 91 | 3.1% |
| 8 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 22 | 0.8% |
| 9 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 13 | 0.4% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 6 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 175 | 0.82 | [AS16637](https://asrank.caida.org/asns/16637) (90%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 6 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 22 | 0.70 | [AS36926](https://asrank.caida.org/asns/36926) (82%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 30 | 0.77 | [AS36926](https://asrank.caida.org/asns/36926) (87%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 117 | 0.66 | [AS36944](https://asrank.caida.org/asns/36944) (79%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 2,508 | 0.63 | [AS36944](https://asrank.caida.org/asns/36944) (38%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 49 | 0.69 | [AS36926](https://asrank.caida.org/asns/36926) (82%) |


### February 2025

Chokepoint coverage: **33.1%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.363$, top operator AS16637 carries 45.1% of tests (2,100 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.364$, top operator AS16637 carries 45.2% of tests (2,105 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.364$, top operator AS16637 carries 45.1% of tests (2,103 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 2,309 | 33.1% |
| 2 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 2,152 | 30.9% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 383 | 5.5% |
| 4 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 337 | 4.8% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 220 | 3.2% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 193 | 2.8% |
| 7 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 167 | 2.4% |
| 8 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 148 | 2.1% |
| 9 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 44 | 0.6% |
| 10 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 18 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 2,309 | 0.91 | [AS16637](https://asrank.caida.org/asns/16637) (95%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 26 | 0.55 | [AS36944](https://asrank.caida.org/asns/36944) (65%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 148 | 0.90 | [AS36926](https://asrank.caida.org/asns/36926) (95%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 211 | 0.67 | [AS36944](https://asrank.caida.org/asns/36944) (80%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 4,066 | 0.76 | [AS36944](https://asrank.caida.org/asns/36944) (42%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 210 | 0.88 | [AS36926](https://asrank.caida.org/asns/36926) (94%) |


### March 2025

Chokepoint coverage: **83.2%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.691$, top operator AS16637 carries 82.5% of tests (230 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.692$, top operator AS16637 carries 82.6% of tests (236 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.691$, top operator AS16637 carries 82.5% of tests (230 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 6,611 | 83.2% |
| 2 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 751 | 9.5% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 478 | 6.0% |
| 4 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 216 | 2.7% |
| 5 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 150 | 1.9% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 148 | 1.9% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 147 | 1.9% |
| 8 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 134 | 1.7% |
| 9 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 66 | 0.8% |
| 10 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 16 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 6,611 | 0.93 | [AS16637](https://asrank.caida.org/asns/16637) (96%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 134 | 0.82 | [AS36926](https://asrank.caida.org/asns/36926) (90%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 213 | 0.46 | [AS174](https://asrank.caida.org/asns/174) (51%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 886 | 0.56 | [AS36944](https://asrank.caida.org/asns/36944) (50%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 98 | 0.94 | [AS36926](https://asrank.caida.org/asns/36926) (97%) |


### April 2025

Chokepoint coverage: **36.2%** of international tests traverse the single most-used transit AS (AS36944), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.312$, top operator AS36944 carries 41.2% of tests (213 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.311$, top operator AS36944 carries 41.0% of tests (216 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.312$, top operator AS36944 carries 41.2% of tests (213 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 533 | 36.2% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 426 | 29.0% |
| 3 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 199 | 13.5% |
| 4 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 88 | 6.0% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 81 | 5.5% |
| 6 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 33 | 2.2% |
| 7 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 32 | 2.2% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 24 | 1.6% |
| 9 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 20 | 1.4% |
| 10 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 18 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 426 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 61 | 0.88 | [AS30844](https://asrank.caida.org/asns/30844) (93%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 88 | 0.91 | [AS36926](https://asrank.caida.org/asns/36926) (95%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 53 | 0.40 | [AS37273](https://asrank.caida.org/asns/37273) (57%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 671 | 0.94 | [AS36944](https://asrank.caida.org/asns/36944) (75%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 172 | 0.90 | [AS36926](https://asrank.caida.org/asns/36926) (60%) |


### May 2025

Chokepoint coverage: **30.2%** of international tests traverse the single most-used transit AS (AS36944), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.296$, top operator AS36944 carries 38.9% of tests (908 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.377$, top operator AS36944 carries 45.6% of tests (1,367 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.377$, top operator AS36944 carries 45.6% of tests (1,367 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1,220 | 30.2% |
| 2 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 1,077 | 26.6% |
| 3 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 1,067 | 26.4% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 271 | 6.7% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 154 | 3.8% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 91 | 2.2% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 91 | 2.2% |
| 8 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 68 | 1.7% |
| 9 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 7 | 0.2% |
| 10 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 271 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 57 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 1,077 | 0.51 | [AS36926](https://asrank.caida.org/asns/36926) (57%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 144 | 0.48 | [AS36944](https://asrank.caida.org/asns/36944) (57%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 1,590 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (72%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 906 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (50%) |


### June 2025

Chokepoint coverage: **38.5%** of international tests traverse the single most-used transit AS (AS36944), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.310$, top operator AS36944 carries 45.9% of tests (763 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.316$, top operator AS36944 carries 46.4% of tests (879 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.385$, top operator AS36944 carries 52.4% of tests (1,256 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1,824 | 38.5% |
| 2 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 1,156 | 24.4% |
| 3 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 1,092 | 23.1% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 487 | 10.3% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 214 | 4.5% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 154 | 3.3% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 86 | 1.8% |
| 8 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 79 | 1.7% |
| 9 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 75 | 1.6% |
| 10 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 49 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 491 | 0.98 | [AS16637](https://asrank.caida.org/asns/16637) (99%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 75 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 1,161 | 0.47 | [AS36926](https://asrank.caida.org/asns/36926) (53%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 154 | 0.57 | [AS36944](https://asrank.caida.org/asns/36944) (69%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 2,079 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (76%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 777 | 0.72 | [AS36926](https://asrank.caida.org/asns/36926) (55%) |


### July 2025

Chokepoint coverage: **51.4%** of international tests traverse the single most-used transit AS (AS36944), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.457$, top operator AS36944 carries 59.9% of tests (304 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.455$, top operator AS36944 carries 59.7% of tests (314 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.457$, top operator AS36944 carries 59.9% of tests (304 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1,094 | 51.4% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 554 | 26.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 486 | 22.8% |
| 4 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 287 | 13.5% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 284 | 13.3% |
| 6 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 236 | 11.1% |
| 7 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 146 | 6.9% |
| 8 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 75 | 3.5% |
| 9 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 62 | 2.9% |
| 10 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 26 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 557 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (99%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 13 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 239 | 0.53 | [AS36944](https://asrank.caida.org/asns/36944) (65%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 88 | 0.54 | [AS36944](https://asrank.caida.org/asns/36944) (69%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 843 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (73%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 389 | 0.72 | [AS36944](https://asrank.caida.org/asns/36944) (68%) |


### August 2025

Chokepoint coverage: **59.8%** of international tests traverse the single most-used transit AS (AS36926), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.490$, top operator AS36926 carries 64.1% of tests (33 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.490$, top operator AS36926 carries 64.1% of tests (33 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.490$, top operator AS36926 carries 64.1% of tests (33 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 294 | 59.8% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 124 | 25.2% |
| 3 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 81 | 16.5% |
| 4 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 38 | 7.7% |
| 5 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 11 | 2.2% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 10 | 2.0% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 10 | 2.0% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 10 | 2.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 124 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 81 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (100%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 21 | 0.76 | [AS36944](https://asrank.caida.org/asns/36944) (86%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 45 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (44%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 221 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (96%) |


### September 2025

Chokepoint coverage: **42.1%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.388$, top operator AS36926 carries 53.1% of tests (128 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.390$, top operator AS36926 carries 53.2% of tests (129 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.390$, top operator AS36926 carries 53.2% of tests (129 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 260 | 42.1% |
| 2 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 151 | 24.4% |
| 3 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 56 | 9.1% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 49 | 7.9% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 43 | 7.0% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 40 | 6.5% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 38 | 6.1% |
| 8 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 18 | 2.9% |
| 9 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 7 | 1.1% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 6 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 49 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 56 | 0.96 | [AS36926](https://asrank.caida.org/asns/36926) (98%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 50 | 0.37 | [AS36944](https://asrank.caida.org/asns/36944) (48%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 228 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (56%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 232 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (88%) |


### October 2025

Chokepoint coverage: **26.8%** of international tests traverse the single most-used transit AS (AS37273), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.288$, top operator AS37273 carries 36.4% of tests (286 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.292$, top operator AS37273 carries 36.7% of tests (292 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.292$, top operator AS37273 carries 36.7% of tests (292 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 279 | 26.8% |
| 2 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 233 | 22.4% |
| 3 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 178 | 17.1% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 125 | 12.0% |
| 5 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 94 | 9.0% |
| 6 | [AS30990](https://asrank.caida.org/asns/30990) | Djibouti Telecom | DJ | 81 | 7.8% |
| 7 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 80 | 7.7% |
| 8 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 57 | 5.5% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 45 | 4.3% |
| 10 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 42 | 4.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 56 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37075](https://asrank.caida.org/asns/37075) (Airtel Uganda Limited) | 21 | 0.59 | [AS36926](https://asrank.caida.org/asns/36926) (71%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 147 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (45%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 283 | 0.95 | [AS37273](https://asrank.caida.org/asns/37273) (97%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 209 | 0.99 | [AS36944](https://asrank.caida.org/asns/36944) (84%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 326 | 0.97 | [AS36926](https://asrank.caida.org/asns/36926) (47%) |


### November 2025

Chokepoint coverage: **35.5%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.384$, top operator AS36926 carries 54.5% of tests (211 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.384$, top operator AS36926 carries 54.5% of tests (211 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.384$, top operator AS36926 carries 54.5% of tests (211 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 214 | 35.5% |
| 2 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 110 | 18.3% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 56 | 9.3% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 27 | 4.5% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 23 | 3.8% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 23 | 3.8% |
| 7 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 10 | 1.7% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 8 | 1.3% |
| 9 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 6 | 1.0% |
| 10 | [AS30990](https://asrank.caida.org/asns/30990) | Djibouti Telecom | DJ | 5 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 56 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 188 | 0.90 | [AS36926](https://asrank.caida.org/asns/36926) (50%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 110 | 0.83 | [AS37273](https://asrank.caida.org/asns/37273) (91%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 244 | 0.95 | [AS36926](https://asrank.caida.org/asns/36926) (49%) |


### December 2025

Chokepoint coverage: **49.6%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.425$, top operator AS36926 carries 58.0% of tests (58 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.425$, top operator AS36926 carries 58.0% of tests (58 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.425$, top operator AS36926 carries 58.0% of tests (58 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 199 | 49.6% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 74 | 18.5% |
| 3 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 70 | 17.5% |
| 4 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 24 | 6.0% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 24 | 6.0% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 24 | 6.0% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 5 | 1.2% |
| 8 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 5 | 1.2% |
| 9 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 5 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 74 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 116 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (78%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 70 | 1.00 | [AS37273](https://asrank.caida.org/asns/37273) (100%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 141 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (77%) |


### January 2026

Chokepoint coverage: **52.1%** of international tests traverse the single most-used transit AS (AS36926), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.364$, top operator AS36926 carries 52.6% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.364$, top operator AS36926 carries 52.6% of tests (4 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.364$, top operator AS36926 carries 52.6% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 212 | 52.1% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 84 | 20.6% |
| 3 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 81 | 19.9% |
| 4 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 57 | 14.0% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 30 | 7.4% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 29 | 7.1% |
| 7 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 22 | 5.4% |
| 8 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 18 | 4.4% |
| 9 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 18 | 4.4% |
| 10 | [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | RW | 1 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 84 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 108 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (100%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 105 | 0.64 | [AS37273](https://asrank.caida.org/asns/37273) (76%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 104 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (100%) |


### February 2026

Chokepoint coverage: **51.1%** of international tests traverse the single most-used transit AS (AS36926), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.372$, top operator AS36926 carries 51.5% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.372$, top operator AS36926 carries 51.5% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.372$, top operator AS36926 carries 51.5% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 159 | 51.1% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 92 | 29.6% |
| 3 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 56 | 18.0% |
| 4 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 18 | 5.8% |
| 5 | [AS30990](https://asrank.caida.org/asns/30990) | Djibouti Telecom | DJ | 18 | 5.8% |
| 6 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 3 | 1.0% |
| 7 | [AS37146](https://asrank.caida.org/asns/37146) | Hai Telecommunications Limited | ZM | 1 | 0.3% |
| 8 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 1 | 0.3% |
| 9 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 1 | 0.3% |
| 10 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 1 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 92 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 103 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (99%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 58 | 0.53 | [AS37273](https://asrank.caida.org/asns/37273) (66%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 58 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (98%) |


### March 2026

Chokepoint coverage: **60.4%** of international tests traverse the single most-used transit AS (AS36926), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.435$, top operator AS36926 carries 62.4% of tests (17 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.435$, top operator AS36926 carries 62.4% of tests (17 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.435$, top operator AS36926 carries 62.4% of tests (17 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 327 | 60.4% |
| 2 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 90 | 16.6% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 77 | 14.2% |
| 4 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 28 | 5.2% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 28 | 5.2% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 28 | 5.2% |
| 7 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 23 | 4.3% |
| 8 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 13 | 2.4% |
| 9 | [AS30990](https://asrank.caida.org/asns/30990) | Djibouti Telecom | DJ | 13 | 2.4% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 9 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 77 | 0.97 | [AS16637](https://asrank.caida.org/asns/16637) (99%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 147 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (99%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 97 | 0.65 | [AS37273](https://asrank.caida.org/asns/37273) (79%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 39 | 0.92 | [AS36944](https://asrank.caida.org/asns/36944) (56%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 181 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (100%) |


### April 2026

Chokepoint coverage: **66.7%** of international tests traverse the single most-used transit AS (AS36926), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.489$, top operator AS36926 carries 66.9% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.489$, top operator AS36926 carries 66.9% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.489$, top operator AS36926 carries 66.9% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 186 | 66.7% |
| 2 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 49 | 17.6% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 43 | 15.4% |
| 4 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 17 | 6.1% |
| 5 | [AS30990](https://asrank.caida.org/asns/30990) | Djibouti Telecom | DJ | 17 | 6.1% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 13 | 4.7% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 13 | 4.7% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 13 | 4.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 43 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 79 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (100%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 49 | 0.55 | [AS37273](https://asrank.caida.org/asns/37273) (65%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 108 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (99%) |


### May 2026

Chokepoint coverage: **41.2%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.308$, top operator AS36926 carries 42.5% of tests (26 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.309$, top operator AS36926 carries 42.5% of tests (27 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.309$, top operator AS36926 carries 42.5% of tests (27 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 345 | 41.2% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 209 | 24.9% |
| 3 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 195 | 23.3% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 129 | 15.4% |
| 5 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 126 | 15.0% |
| 6 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 94 | 11.2% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 89 | 10.6% |
| 8 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 63 | 7.5% |
| 9 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 52 | 6.2% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 32 | 3.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 26 | 0.62 | [AS30844](https://asrank.caida.org/asns/30844) (12%) |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 208 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37124](https://asrank.caida.org/asns/37124) (Airtel Rwanda Ltd) | 69 | 1.00 | [AS36926](https://asrank.caida.org/asns/36926) (99%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 240 | 0.63 | [AS37100](https://asrank.caida.org/asns/37100) (76%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 292 | 0.92 | [AS36926](https://asrank.caida.org/asns/36926) (95%) |


### June 2026

Chokepoint coverage: **39.7%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.351$, top operator AS36926 carries 41.5% of tests (40 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.351$, top operator AS36926 carries 41.5% of tests (40 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.351$, top operator AS36926 carries 41.5% of tests (40 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 348 | 39.7% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 318 | 36.3% |
| 3 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 169 | 19.3% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 164 | 18.7% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 162 | 18.5% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 160 | 18.3% |
| 7 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 160 | 18.3% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 152 | 17.4% |
| 9 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 1 | 0.1% |
| 10 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | RW | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 43 | 1.00 | [AS327996](https://asrank.caida.org/asns/327996) (9%) |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 160 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 282 | 0.84 | [AS37100](https://asrank.caida.org/asns/37100) (91%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 391 | 0.75 | [AS36926](https://asrank.caida.org/asns/36926) (85%) |


### July 2026

Chokepoint coverage: **41.6%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.350$, top operator AS36926 carries 42.4% of tests (17 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.351$, top operator AS36926 carries 42.4% of tests (18 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.351$, top operator AS36926 carries 42.4% of tests (18 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 404 | 41.6% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 343 | 35.4% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 192 | 19.8% |
| 4 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 170 | 17.5% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 98 | 10.1% |
| 6 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 95 | 9.8% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 86 | 8.9% |
| 8 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 75 | 7.7% |
| 9 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 9 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 13 | 0.00 | direct |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 192 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 201 | 0.73 | [AS37100](https://asrank.caida.org/asns/37100) (85%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 564 | 0.57 | [AS36926](https://asrank.caida.org/asns/36926) (69%) |


### August 2026

Chokepoint coverage: **34.6%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.227$, top operator AS36926 carries 36.4% of tests (54 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.233$, top operator AS36926 carries 37.3% of tests (78 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.227$, top operator AS36926 carries 36.4% of tests (54 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 369 | 34.6% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 207 | 19.4% |
| 3 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 161 | 15.1% |
| 4 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 133 | 12.5% |
| 5 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 131 | 12.3% |
| 6 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 122 | 11.5% |
| 7 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 54 | 5.1% |
| 8 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 51 | 4.8% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 22 | 2.1% |
| 10 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 18 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 60 | 0.33 | [AS327996](https://asrank.caida.org/asns/327996) (5%) |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 165 | 0.95 | [AS16637](https://asrank.caida.org/asns/16637) (98%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 214 | 0.38 | [AS37273](https://asrank.caida.org/asns/37273) (53%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 122 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (100%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 504 | 0.59 | [AS36926](https://asrank.caida.org/asns/36926) (72%) |


### September 2026

Chokepoint coverage: **21.9%** of international tests traverse the single most-used transit AS (AS36926), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.202$, top operator AS36926 carries 23.7% of tests (106 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.202$, top operator AS36926 carries 23.7% of tests (106 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.202$, top operator AS36926 carries 23.7% of tests (107 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 271 | 21.9% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 259 | 20.9% |
| 3 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 229 | 18.5% |
| 4 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 200 | 16.1% |
| 5 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 167 | 13.5% |
| 6 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 137 | 11.0% |
| 7 | [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | RW | 55 | 4.4% |
| 8 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 12 | 1.0% |
| 9 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 11 | 0.9% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 27 | 0.38 | [AS30844](https://asrank.caida.org/asns/30844) (7%) |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 172 | 0.93 | [AS16637](https://asrank.caida.org/asns/16637) (97%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 274 | 0.46 | [AS37273](https://asrank.caida.org/asns/37273) (53%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 361 | 0.68 | [AS36944](https://asrank.caida.org/asns/36944) (63%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 406 | 0.54 | [AS36926](https://asrank.caida.org/asns/36926) (64%) |


### October 2026

Chokepoint coverage: **24.3%** of international tests traverse the single most-used transit AS (AS37273), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.210$, top operator AS37273 carries 28.9% of tests (202 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.211$, top operator AS37273 carries 29.2% of tests (213 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.210$, top operator AS37273 carries 28.9% of tests (202 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 307 | 24.3% |
| 2 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 244 | 19.3% |
| 3 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 195 | 15.4% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 191 | 15.1% |
| 5 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 109 | 8.6% |
| 6 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 58 | 4.6% |
| 7 | [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | RW | 41 | 3.2% |
| 8 | [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologie. | US | 22 | 1.7% |
| 9 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 21 | 1.7% |
| 10 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 21 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 33 | 0.43 | [AS30844](https://asrank.caida.org/asns/30844) (18%) |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 183 | 0.91 | [AS16637](https://asrank.caida.org/asns/16637) (95%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 313 | 0.76 | [AS37273](https://asrank.caida.org/asns/37273) (86%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 415 | 0.61 | [AS36944](https://asrank.caida.org/asns/36944) (47%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 287 | 0.81 | [AS36926](https://asrank.caida.org/asns/36926) (83%) |
| [AS327708](https://asrank.caida.org/asns/327708) (Airtel Rwanda Ltd.) | 34 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |


### November 2026

Chokepoint coverage: **29.7%** of international tests traverse the single most-used transit AS (AS37273), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.206$, top operator AS37273 carries 30.0% of tests (10 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.219$, top operator AS37273 carries 33.8% of tests (134 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.211$, top operator AS37273 carries 30.3% of tests (22 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37273](https://asrank.caida.org/asns/37273) | Bandwidth and Cloud Services . | UG | 329 | 29.7% |
| 2 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 230 | 20.8% |
| 3 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 199 | 18.0% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 170 | 15.4% |
| 5 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 142 | 12.8% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 107 | 9.7% |
| 7 | [AS37124](https://asrank.caida.org/asns/37124) | Airtel Rwanda Ltd | RW | 96 | 8.7% |
| 8 | [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwan. | RW | 92 | 8.3% |
| 9 | [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologie. | US | 89 | 8.0% |
| 10 | [AS37228](https://asrank.caida.org/asns/37228) | KT RWANDA NETWORK Ltd | RW | 88 | 7.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 35 | 0.31 | [AS6939](https://asrank.caida.org/asns/6939) (26%) |
| [AS36890](https://asrank.caida.org/asns/36890) (MTN Rwandacell) | 81 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37228](https://asrank.caida.org/asns/37228) (KT RWANDA NETWORK Ltd) | 392 | 0.73 | [AS37273](https://asrank.caida.org/asns/37273) (84%) |
| [AS37654](https://asrank.caida.org/asns/37654) (Rwanda Ministry of Educa.) | 318 | 0.60 | [AS36944](https://asrank.caida.org/asns/36944) (72%) |
| [AS327707](https://asrank.caida.org/asns/327707) (Airtel Rwanda Ltd.) | 185 | 0.93 | [AS36926](https://asrank.caida.org/asns/36926) (96%) |
| [AS327708](https://asrank.caida.org/asns/327708) (Airtel Rwanda Ltd.) | 96 | 0.58 | [AS37100](https://asrank.caida.org/asns/37100) (73%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0309), and lowest for **5 AS hops** (mean loss 0.0107). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 196 | 0.0023 | 0.0309 | [0.0006, 0.0332] |
| 4 | 17 | 0.0009 | 0.0247 | [0.0000, 0.0161] |
| 5 | 2 | 0.0107 | 0.0107 | [0.0060, 0.0154] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0855), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,261 | 799 | 0.0801 | 0.0740 |
| 1,000–5,000 km | 241 | 4,941 | 0.0760 | 0.0855 |
| $>5{,}000$ km | 405 | 9,066 | 0.0135 | 0.0529 |

### February 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1074), and lowest for **4 AS hops** (mean loss 0.0392). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 2,196 | 0.0077 | 0.0444 | [0.0009, 0.0683] |
| 4 | 110 | 0.0084 | 0.0392 | [0.0005, 0.0530] |
| 5 | 18 | 0.0920 | 0.1074 | [0.0570, 0.1632] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0943), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,936 | 799 | 0.1004 | 0.0943 |
| 1,000–5,000 km | 367 | 1,134 | 0.0504 | 0.0726 |
| $>5{,}000$ km | 2,667 | 8,749 | 0.0105 | 0.0531 |

### March 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0428), and lowest for **4 AS hops** (mean loss 0.0271). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 6,340 | 0.0035 | 0.0428 | [0.0007, 0.0597] |
| 4 | 140 | 0.0008 | 0.0271 | [0.0001, 0.0311] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1016), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 837 | 893 | 0.0968 | 0.1016 |
| 1,000–5,000 km | 351 | 3,165 | 0.0213 | 0.0837 |
| $>5{,}000$ km | 6,754 | 5,897 | 0.0039 | 0.0474 |

### April 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0500), and lowest for **4 AS hops** (mean loss 0.0095). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 515 | 0.0066 | 0.0500 | [0.0003, 0.0703] |
| 4 | 7 | 0.0166 | 0.0095 | [0.0000, 0.0166] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0788), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 988 | 893 | 0.0772 | 0.0788 |
| 1,000–5,000 km | 198 | 1,546 | 0.0054 | 0.0553 |
| $>5{,}000$ km | 270 | 5,897 | 0.0045 | 0.0523 |

### May 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0364), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 363 | 0.0047 | 0.0364 | [0.0006, 0.0582] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0707), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,647 | 789 | 0.0184 | 0.0559 |
| 1,000–5,000 km | 105 | 1,546 | 0.0047 | 0.0396 |
| $>5{,}000$ km | 278 | 5,897 | 0.0258 | 0.0707 |

### June 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0889), and lowest for **3 AS hops** (mean loss 0.0691). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 598 | 0.0312 | 0.0691 | [0.0014, 0.1138] |
| 4 | 3 | 0.0889 | 0.0889 | [0.0889, 0.0889] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0981), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,905 | 789 | 0.0193 | 0.0646 |
| 1,000–5,000 km | 221 | 1,546 | 0.0420 | 0.0981 |
| $>5{,}000$ km | 568 | 14,107 | 0.0075 | 0.0592 |

### July 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1209), and lowest for **2 AS hops** (mean loss 0.0055). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3 | 0.0055 | 0.0055 | [0.0055, 0.0055] |
| 3 | 565 | 0.0171 | 0.0462 | [0.0025, 0.0645] |
| 4 | 6 | 0.0078 | 0.1209 | [0.0078, 0.2622] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0694), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,061 | 768 | 0.0718 | 0.0694 |
| 1,000–5,000 km | 211 | 1,546 | 0.0085 | 0.0397 |
| $>5{,}000$ km | 829 | 14,703 | 0.0086 | 0.0418 |

### August 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1033), and lowest for **3 AS hops** (mean loss 0.0422). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 124 | 0.0127 | 0.0422 | [0.0004, 0.0641] |
| 4 | 1 | 0.1033 | 0.1033 | [0.1033, 0.1033] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0576), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 347 | 789 | 0.0012 | 0.0151 |
| $>5{,}000$ km | 145 | 8,198 | 0.0173 | 0.0576 |

### September 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0308), and lowest for **3 AS hops** (mean loss 0.0308). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 52 | 0.0014 | 0.0308 | [0.0002, 0.0430] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0769), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 523 | 789 | 0.0076 | 0.0453 |
| $>5{,}000$ km | 89 | 8,186 | 0.0101 | 0.0769 |

### October 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1760), and lowest for **4 AS hops** (mean loss 0.0025). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 80 | 0.0012 | 0.0064 | [0.0004, 0.0045] |
| 3 | 119 | 0.0016 | 0.0208 | [0.0004, 0.0099] |
| 4 | 1 | 0.0025 | 0.0025 | [0.0025, 0.0025] |
| 5 | 4 | 0.2021 | 0.1760 | [0.1559, 0.2222] |
| 6 | 1 | 0.0301 | 0.0301 | [0.0301, 0.0301] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1006), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 849 | 784 | 0.0033 | 0.0317 |
| 1,000–5,000 km | 2 | 2,561 | 0.1006 | 0.1006 |
| $>5{,}000$ km | 185 | 10,679 | 0.0090 | 0.0484 |

### November 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0972), and lowest for **4 AS hops** (mean loss 0.0099). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 89 | 0.0031 | 0.0157 | [0.0005, 0.0103] |
| 3 | 156 | 0.0013 | 0.0335 | [0.0002, 0.0225] |
| 4 | 7 | 0.0082 | 0.0099 | [0.0041, 0.0137] |
| 5 | 6 | 0.1057 | 0.0972 | [0.0224, 0.1578] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1123), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 503 | 769 | 0.0027 | 0.0205 |
| 1,000–5,000 km | 3 | 1,547 | 0.0927 | 0.1123 |
| $>5{,}000$ km | 89 | 8,186 | 0.0235 | 0.0800 |

### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0344), and lowest for **2 AS hops** (mean loss 0.0142). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 25 | 0.0016 | 0.0142 | [0.0006, 0.0126] |
| 3 | 166 | 0.0034 | 0.0344 | [0.0005, 0.0219] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0575), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 296 | 769 | 0.0022 | 0.0214 |
| $>5{,}000$ km | 91 | 5,917 | 0.0062 | 0.0575 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1119), and lowest for **3 AS hops** (mean loss 0.0278). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 4 | 0.0944 | 0.1119 | [0.0019, 0.2044] |
| 3 | 223 | 0.0026 | 0.0278 | [0.0002, 0.0181] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0709), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 263 | 769 | 0.0015 | 0.0226 |
| 1,000–5,000 km | 21 | 3,221 | 0.0120 | 0.0573 |
| $>5{,}000$ km | 117 | 5,917 | 0.0131 | 0.0709 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0717), and lowest for **3 AS hops** (mean loss 0.0346). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0373 | 0.0373 | [0.0373, 0.0373] |
| 3 | 199 | 0.0023 | 0.0346 | [0.0004, 0.0293] |
| 5 | 18 | 0.0345 | 0.0717 | [0.0210, 0.1185] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0644), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 198 | 769 | 0.0017 | 0.0229 |
| 1,000–5,000 km | 1 | 3,859 | 0.0644 | 0.0644 |
| $>5{,}000$ km | 111 | 8,186 | 0.0193 | 0.0509 |

### March 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2516), and lowest for **2 AS hops** (mean loss 0.0021). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0021 | 0.0021 | [0.0021, 0.0021] |
| 3 | 236 | 0.0014 | 0.0268 | [0.0001, 0.0106] |
| 4 | 1 | 0.2516 | 0.2516 | [0.2516, 0.2516] |
| 5 | 13 | 0.0034 | 0.0631 | [0.0027, 0.1452] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1323), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 414 | 769 | 0.0015 | 0.0246 |
| 1,000–5,000 km | 8 | 1,881 | 0.1264 | 0.1323 |
| $>5{,}000$ km | 119 | 8,186 | 0.0040 | 0.0631 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0936), and lowest for **3 AS hops** (mean loss 0.0103). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 110 | 0.0013 | 0.0103 | [0.0004, 0.0046] |
| 5 | 17 | 0.0673 | 0.0936 | [0.0022, 0.1565] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0905), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 203 | 767 | 0.0018 | 0.0170 |
| 1,000–5,000 km | 42 | 1,547 | 0.0012 | 0.0201 |
| $>5{,}000$ km | 34 | 20,040 | 0.0223 | 0.0905 |

### May 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.4106), and lowest for **3 AS hops** (mean loss 0.0497). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 23 | 0.0886 | 0.0848 | [0.0663, 0.1056] |
| 3 | 354 | 0.0059 | 0.0497 | [0.0010, 0.0692] |
| 4 | 1 | 0.4106 | 0.4106 | [0.4106, 0.4106] |
| 5 | 1 | 0.3520 | 0.3520 | [0.3520, 0.3520] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0638), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 393 | 767 | 0.0049 | 0.0260 |
| 1,000–5,000 km | 167 | 1,547 | 0.0076 | 0.0638 |
| $>5{,}000$ km | 267 | 8,186 | 0.0085 | 0.0569 |

### June 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2284), and lowest for **3 AS hops** (mean loss 0.0323). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 38 | 0.0882 | 0.0788 | [0.0537, 0.1085] |
| 3 | 268 | 0.0044 | 0.0323 | [0.0007, 0.0369] |
| 4 | 1 | 0.2284 | 0.2284 | [0.2284, 0.2284] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0529), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 384 | 767 | 0.0059 | 0.0334 |
| 1,000–5,000 km | 120 | 1,962 | 0.0092 | 0.0529 |
| $>5{,}000$ km | 351 | 8,186 | 0.0064 | 0.0507 |

### July 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0868), and lowest for **3 AS hops** (mean loss 0.0490). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 14 | 0.0528 | 0.0868 | [0.0022, 0.1155] |
| 3 | 308 | 0.0043 | 0.0490 | [0.0005, 0.0899] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0680), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 426 | 767 | 0.0285 | 0.0680 |
| 1,000–5,000 km | 203 | 1,831 | 0.0020 | 0.0317 |
| $>5{,}000$ km | 330 | 8,186 | 0.0034 | 0.0489 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1007), and lowest for **5 AS hops** (mean loss 0.0095). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 54 | 0.0471 | 0.0955 | [0.0083, 0.1447] |
| 3 | 326 | 0.0131 | 0.0597 | [0.0007, 0.1044] |
| 4 | 25 | 0.0371 | 0.1007 | [0.0077, 0.1499] |
| 5 | 4 | 0.0010 | 0.0095 | [0.0000, 0.0105] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0785), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 632 | 768 | 0.0354 | 0.0785 |
| 1,000–5,000 km | 352 | 1,663 | 0.0031 | 0.0371 |
| $>5{,}000$ km | 81 | 7,262 | 0.0056 | 0.0474 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1005), and lowest for **5 AS hops** (mean loss 0.0487). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 23 | 0.0343 | 0.0733 | [0.0126, 0.1368] |
| 3 | 325 | 0.0068 | 0.0583 | [0.0012, 0.1008] |
| 4 | 5 | 0.0761 | 0.1005 | [0.0760, 0.0788] |
| 5 | 4 | 0.0201 | 0.0487 | [0.0092, 0.0596] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0768), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 689 | 768 | 0.0662 | 0.0768 |
| 1,000–5,000 km | 415 | 1,651 | 0.0051 | 0.0504 |
| $>5{,}000$ km | 121 | 7,095 | 0.0111 | 0.0649 |

### October 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1411), and lowest for **6 AS hops** (mean loss 0.0005). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 21 | 0.0082 | 0.0614 | [0.0011, 0.1155] |
| 3 | 171 | 0.0017 | 0.0205 | [0.0004, 0.0057] |
| 4 | 11 | 0.0815 | 0.0914 | [0.0098, 0.0878] |
| 5 | 7 | 0.0196 | 0.1411 | [0.0145, 0.1982] |
| 6 | 1 | 0.0005 | 0.0005 | [0.0005, 0.0005] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0766), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 622 | 768 | 0.0689 | 0.0766 |
| 1,000–5,000 km | 489 | 1,390 | 0.0048 | 0.0472 |
| $>5{,}000$ km | 128 | 8,185 | 0.0019 | 0.0454 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0481), and lowest for **2 AS hops** (mean loss 0.0158). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 10 | 0.0027 | 0.0158 | [0.0012, 0.0060] |
| 3 | 196 | 0.0053 | 0.0404 | [0.0016, 0.0521] |
| 4 | 7 | 0.0082 | 0.0481 | [0.0003, 0.0520] |
| 5 | 3 | 0.0063 | 0.0265 | [0.0032, 0.0397] |
| 6 | 8 | 0.0289 | 0.0481 | [0.0024, 0.0702] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0642), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 623 | 836 | 0.0222 | 0.0642 |
| 1,000–5,000 km | 324 | 1,573 | 0.0082 | 0.0614 |
| $>5{,}000$ km | 158 | 15,443 | 0.0136 | 0.0634 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 2.0% of schools (1 of 49) are underserved (RTT $\geq 193.0$ ms and loss $\geq 0.0949$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **49**
- Underserved (top quartile RTT + loss): **1** (2.0%)
- Thresholds: RTT $\geq 193.0$ ms, loss $\geq 0.0949$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 20 | 18.4 | 24.2 | 0.0972 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 14 | 189.7 | 4.8 | 0.0100 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 6 | 207.4 | 5.4 | 0.0077 | 1 |
| [AS37075](https://asrank.caida.org/asns/37075) | 4 | 55.7 | 3.2 | 0.0265 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 3 | 52.2 | 3.8 | 0.0039 | 0 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1 | 19.0 | 31.5 | 0.0936 | 0 |
| [AS37124](https://asrank.caida.org/asns/37124) | 1 | 37.4 | 11.7 | 0.0000 | 0 |

### February 2025

Only 2.2% of schools (3 of 139) are underserved (RTT $\geq 196.4$ ms and loss $\geq 0.0965$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **139**
- Underserved (top quartile RTT + loss): **3** (2.2%)
- Thresholds: RTT $\geq 196.4$ ms, loss $\geq 0.0965$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 54 | 18.5 | 19.1 | 0.0987 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 48 | 196.4 | 5.2 | 0.0064 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 18 | 55.8 | 3.5 | 0.0124 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 9 | 219.1 | 5.0 | 0.0172 | 3 |
| [AS37075](https://asrank.caida.org/asns/37075) | 9 | 41.9 | 7.1 | 0.0014 | 0 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1 | 381.7 | 5.5 | 0.0914 | 0 |

### March 2025

Only 5.6% of schools (9 of 160) are underserved (RTT $\geq 204.8$ ms and loss $\geq 0.0863$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **160**
- Underserved (top quartile RTT + loss): **9** (5.6%)
- Thresholds: RTT $\geq 204.8$ ms, loss $\geq 0.0863$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | 87 | 200.8 | 5.5 | 0.0026 | 3 |
| [AS37654](https://asrank.caida.org/asns/37654) | 38 | 18.9 | 18.1 | 0.1099 | 1 |
| [AS37228](https://asrank.caida.org/asns/37228) | 18 | 230.2 | 2.6 | 0.0031 | 5 |
| [AS37075](https://asrank.caida.org/asns/37075) | 9 | 43.2 | 5.0 | 0.0047 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 8 | 45.0 | 3.5 | 0.0120 | 0 |

### April 2025

Only 3.8% of schools (4 of 106) are underserved (RTT $\geq 169.2$ ms and loss $\geq 0.1196$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **106**
- Underserved (top quartile RTT + loss): **4** (3.8%)
- Thresholds: RTT $\geq 169.2$ ms, loss $\geq 0.1196$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | 40 | 187.7 | 3.9 | 0.0177 | 3 |
| [AS37654](https://asrank.caida.org/asns/37654) | 39 | 17.5 | 20.7 | 0.0909 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 17 | 86.6 | 0.3 | 0.1292 | 1 |
| [AS37075](https://asrank.caida.org/asns/37075) | 5 | 40.5 | 18.7 | 0.0003 | 0 |
| [AS37006](https://asrank.caida.org/asns/37006) | 3 | 15.9 | 59.1 | 0.0461 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 2 | 160.3 | 5.8 | 0.0632 | 0 |

### May 2025

Only 6.3% of schools (16 of 252) are underserved (RTT $\geq 49.2$ ms and loss $\geq 0.0885$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **252**
- Underserved (top quartile RTT + loss): **16** (6.3%)
- Thresholds: RTT $\geq 49.2$ ms, loss $\geq 0.0885$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37075](https://asrank.caida.org/asns/37075) | 77 | 40.9 | 7.4 | 0.0018 | 3 |
| [AS37654](https://asrank.caida.org/asns/37654) | 75 | 18.0 | 20.1 | 0.0961 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 61 | 40.0 | 6.6 | 0.0014 | 3 |
| [AS36890](https://asrank.caida.org/asns/36890) | 19 | 189.6 | 6.4 | 0.0168 | 5 |
| [AS37228](https://asrank.caida.org/asns/37228) | 15 | 208.4 | 6.6 | 0.0517 | 5 |
| [AS37006](https://asrank.caida.org/asns/37006) | 5 | 17.3 | 5.6 | 0.0597 | 0 |

### June 2025

Only 5.3% of schools (15 of 283) are underserved (RTT $\geq 126.1$ ms and loss $\geq 0.0980$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **283**
- Underserved (top quartile RTT + loss): **15** (5.3%)
- Thresholds: RTT $\geq 126.1$ ms, loss $\geq 0.0980$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37075](https://asrank.caida.org/asns/37075) | 88 | 43.0 | 3.9 | 0.0039 | 5 |
| [AS37654](https://asrank.caida.org/asns/37654) | 79 | 18.3 | 20.5 | 0.0965 | 1 |
| [AS327707](https://asrank.caida.org/asns/327707) | 56 | 44.2 | 7.1 | 0.0019 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 38 | 188.1 | 4.3 | 0.0208 | 6 |
| [AS37228](https://asrank.caida.org/asns/37228) | 14 | 212.0 | 4.2 | 0.0565 | 3 |
| [AS37006](https://asrank.caida.org/asns/37006) | 8 | 14.2 | 108.0 | 0.1167 | 0 |

### July 2025

Only 3.0% of schools (4 of 133) are underserved (RTT $\geq 327.5$ ms and loss $\geq 0.0920$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **133**
- Underserved (top quartile RTT + loss): **4** (3.0%)
- Thresholds: RTT $\geq 327.5$ ms, loss $\geq 0.0920$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36890](https://asrank.caida.org/asns/36890) | 41 | 192.2 | 2.1 | 0.0155 | 1 |
| [AS37654](https://asrank.caida.org/asns/37654) | 37 | 17.5 | 22.0 | 0.0932 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 30 | 346.3 | 4.6 | 0.0044 | 3 |
| [AS37075](https://asrank.caida.org/asns/37075) | 18 | 330.9 | 2.5 | 0.0008 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 6 | 210.5 | 9.9 | 0.0761 | 0 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1 | 15.0 | 29.2 | 0.1103 | 0 |

### August 2025

Only 0.0% of schools (0 of 5) are underserved (RTT $\geq 40.5$ ms and loss $\geq 0.0809$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 40.5$ ms, loss $\geq 0.0809$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 2 | 18.0 | 23.7 | 0.0945 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 2 | 39.4 | 15.8 | 0.0006 | 0 |
| [AS37075](https://asrank.caida.org/asns/37075) | 1 | 49.2 | 4.9 | 0.0025 | 0 |

### September 2025

Only 7.7% of schools (1 of 13) are underserved (RTT $\geq 18.9$ ms and loss $\geq 0.1020$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **13**
- Underserved (top quartile RTT + loss): **1** (7.7%)
- Thresholds: RTT $\geq 18.9$ ms, loss $\geq 0.1020$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 12 | 17.9 | 21.9 | 0.0926 | 1 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1 | 196.6 | 1.4 | 0.0658 | 0 |

### October 2025

Only 6.2% of schools (2 of 32) are underserved (RTT $\geq 43.8$ ms and loss $\geq 0.0472$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **32**
- Underserved (top quartile RTT + loss): **2** (6.2%)
- Thresholds: RTT $\geq 43.8$ ms, loss $\geq 0.0472$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 11 | 19.2 | 23.8 | 0.0487 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 11 | 39.8 | 6.5 | 0.0003 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 4 | 104.3 | 5.7 | 0.0377 | 2 |
| [AS37124](https://asrank.caida.org/asns/37124) | 4 | 44.1 | 9.7 | 0.0005 | 0 |
| [AS37075](https://asrank.caida.org/asns/37075) | 1 | 37.9 | 2.6 | 0.0053 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1 | 520.9 | 0.1 | 0.0197 | 0 |

### November 2025

13.3% of schools (2 of 15) are underserved (RTT $\geq 52.0$ ms and loss $\geq 0.0058$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **2** (13.3%)
- Thresholds: RTT $\geq 52.0$ ms, loss $\geq 0.0058$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | 8 | 46.0 | 3.0 | 0.0049 | 2 |
| [AS37124](https://asrank.caida.org/asns/37124) | 6 | 50.4 | 9.9 | 0.0007 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 1 | 33.7 | 12.1 | 0.0106 | 0 |

### December 2025

A notable 40.0% of schools (2 of 5) fall into the underserved category (RTT $\geq 59.2$ ms and loss $\geq 0.0039$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **5**
- Underserved (top quartile RTT + loss): **2** (40.0%)
- Thresholds: RTT $\geq 59.2$ ms, loss $\geq 0.0039$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | 4 | 41.0 | 6.0 | 0.0004 | 1 |
| [AS37124](https://asrank.caida.org/asns/37124) | 1 | 63.0 | 1.1 | 0.0039 | 1 |

### January 2026

16.7% of schools (1 of 6) are underserved (RTT $\geq 48.0$ ms and loss $\geq 0.0023$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **6**
- Underserved (top quartile RTT + loss): **1** (16.7%)
- Thresholds: RTT $\geq 48.0$ ms, loss $\geq 0.0023$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37124](https://asrank.caida.org/asns/37124) | 3 | 44.2 | 7.8 | 0.0005 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 2 | 31.9 | 9.6 | 0.0008 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1 | 231.6 | 0.1 | 0.1340 | 1 |

### February 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### March 2026

Only 0.0% of schools (0 of 6) are underserved (RTT $\geq 38.1$ ms and loss $\geq 0.0017$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **6**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 38.1$ ms, loss $\geq 0.0017$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | 3 | 38.3 | 8.0 | 0.0000 | 0 |
| [AS37654](https://asrank.caida.org/asns/37654) | 2 | 19.0 | 69.8 | 0.0779 | 0 |
| [AS37124](https://asrank.caida.org/asns/37124) | 1 | 37.5 | 11.7 | 0.0023 | 0 |

### April 2026

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 45.5$ ms and loss $\geq 0.0028$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 45.5$ ms, loss $\geq 0.0028$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37124](https://asrank.caida.org/asns/37124) | 1 | 47.5 | 3.1 | 0.0037 | 1 |
| [AS327707](https://asrank.caida.org/asns/327707) | 1 | 39.6 | 10.8 | 0.0004 | 0 |

### May 2026

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 194.7$ ms and loss $\geq 0.0940$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 194.7$ ms, loss $\geq 0.0940$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37228](https://asrank.caida.org/asns/37228) | 6 | 107.3 | 1.0 | 0.1024 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 4 | 197.8 | 1.1 | 0.0140 | 0 |
| [AS37124](https://asrank.caida.org/asns/37124) | 1 | 45.4 | 0.9 | 0.0509 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 1 | 54.2 | 2.5 | 0.0018 | 0 |

### June 2026

Only 6.7% of schools (1 of 15) are underserved (RTT $\geq 189.4$ ms and loss $\geq 0.0576$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **1** (6.7%)
- Thresholds: RTT $\geq 189.4$ ms, loss $\geq 0.0576$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | 6 | 61.3 | 4.0 | 0.0038 | 1 |
| [AS36890](https://asrank.caida.org/asns/36890) | 4 | 189.4 | 1.6 | 0.0021 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 3 | 88.4 | 3.6 | 0.0305 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 22.6 | 26.8 | 0.0882 | 0 |

### July 2026

Only 7.1% of schools (2 of 28) are underserved (RTT $\geq 110.8$ ms and loss $\geq 0.1052$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **28**
- Underserved (top quartile RTT + loss): **2** (7.1%)
- Thresholds: RTT $\geq 110.8$ ms, loss $\geq 0.1052$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | 25 | 47.2 | 4.1 | 0.0539 | 1 |
| [AS36890](https://asrank.caida.org/asns/36890) | 2 | 208.2 | 28.1 | 0.0593 | 1 |
| [AS37228](https://asrank.caida.org/asns/37228) | 1 | 110.6 | 2.2 | 0.0004 | 0 |

### August 2026

Only 0.0% of schools (0 of 37) are underserved (RTT $\geq 102.8$ ms and loss $\geq 0.1321$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **37**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 102.8$ ms, loss $\geq 0.1321$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327707](https://asrank.caida.org/asns/327707) | 23 | 48.3 | 6.5 | 0.0138 | 0 |
| [AS37654](https://asrank.caida.org/asns/37654) | 6 | 18.6 | 23.7 | 0.0106 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 3 | 102.8 | 1.3 | 0.0101 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 3 | 190.3 | 0.7 | 0.0012 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 26.6 | 4.0 | 0.1007 | 0 |

### September 2026

Only 6.4% of schools (3 of 47) are underserved (RTT $\geq 48.3$ ms and loss $\geq 0.1299$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **47**
- Underserved (top quartile RTT + loss): **3** (6.4%)
- Thresholds: RTT $\geq 48.3$ ms, loss $\geq 0.1299$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 26 | 18.8 | 21.1 | 0.0841 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 14 | 46.6 | 9.5 | 0.1117 | 2 |
| [AS36890](https://asrank.caida.org/asns/36890) | 6 | 239.8 | 1.1 | 0.0772 | 1 |
| [AS37228](https://asrank.caida.org/asns/37228) | 1 | 47.3 | 4.7 | 0.0065 | 0 |

### October 2026

Only 0.0% of schools (0 of 61) are underserved (RTT $\geq 179.8$ ms and loss $\geq 0.1123$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **61**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 179.8$ ms, loss $\geq 0.1123$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 32 | 18.9 | 19.5 | 0.0794 | 0 |
| [AS36890](https://asrank.caida.org/asns/36890) | 13 | 208.5 | 3.0 | 0.0015 | 0 |
| [AS327707](https://asrank.caida.org/asns/327707) | 9 | 48.7 | 5.2 | 0.0122 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 5 | 136.7 | 1.5 | 0.0026 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 23.6 | 4.2 | 0.0011 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1 | 47.6 | 25.4 | 0.0017 | 0 |

### November 2026

Only 5.0% of schools (2 of 40) are underserved (RTT $\geq 69.8$ ms and loss $\geq 0.1076$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **40**
- Underserved (top quartile RTT + loss): **2** (5.0%)
- Thresholds: RTT $\geq 69.8$ ms, loss $\geq 0.1076$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37654](https://asrank.caida.org/asns/37654) | 20 | 19.4 | 21.4 | 0.0952 | 0 |
| [AS37228](https://asrank.caida.org/asns/37228) | 10 | 138.5 | 1.4 | 0.0276 | 1 |
| [AS327707](https://asrank.caida.org/asns/327707) | 6 | 63.7 | 0.2 | 0.0469 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 3 | 48.4 | 0.7 | 0.0131 | 1 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1 | 200.7 | 2.4 | 0.0030 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 962 of 1,107 traceroutes (86.9%) were attributed to a school, covering 21 of 27 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 448 client IPs carry 21 schools: counting IPs overstates the school count by $21.33\times$. 37 IPs (8.3%) serve more than one school (up to 3), and 21 schools (100.0%) appear on more than one IP (up to 57). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 21 schools with at least 5 attributed tests, median RTT across schools is 53 ms and 0 (0.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 77.8% of their tests on average, and take a median of 5 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 87% of the variance in school median RTT (log scale; 3 ISPs, 17 schools), leaving 13% unexplained. Most of the gap between schools is therefore explained by *which* ISP they are on, making procurement the lever rather than routing. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.65$ | $0.001$ | 21 | yes |
| AS path length vs median RTT | $+0.50$ | $0.021$ | 21 | yes |
| Transit countries vs median RTT | $+0.28$ | $0.218$ | 21 | no |
| Path churn vs median loss | $-0.20$ | $0.385$ | 21 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 5 distinct IXPs; 749 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 623 | 64.8% | 21 | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)), Airtel Rwanda Ltd. ([AS327707](https://asrank.caida.org/asns/327707)) |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 84 | 8.7% | 8 | MTN Rwandacell ([AS37654](https://asrank.caida.org/asns/37654)) |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 69 | 7.2% | 9 | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 48 | 5.0% | 16 | MTN Rwandacell ([AS37654](https://asrank.caida.org/asns/37654)), Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 | 0.3% | 1 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `00ee4fa1` | MTN Rwandacell ([AS36890](https://asrank.caida.org/asns/36890)) | Kigali-Kigali City-RW | 34 | 210 | 2.5 | 0.004 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3 |  |
| `b2d19b68` | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) | Kigali-Kigali City-RW | 90 | 164 | 1.3 | 0.028 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `fb6d70b8` | MTN Rwandacell ([AS36890](https://asrank.caida.org/asns/36890)) | Kigali-Kigali City-RW | 18 | 102 | 3.0 | 0.004 | 83% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3 |  |
| `4e272d78` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Kigali-Kigali City-RW | 34 | 78 | 18.2 | 0.008 | 94% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 |  |
| `2b562ba7` | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) | Kigali-Kigali City-RW | 50 | 77 | 2.1 | 0.004 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `7d70190a` | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) | Kigali-Kigali City-RW | 21 | 75 | 1.2 | 0.013 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `8d616f86` | Airtel Rwanda Ltd. ([AS327707](https://asrank.caida.org/asns/327707)) | Kigali-Kigali City-RW | 19 | 69 | 1.1 | 0.012 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `83c0e336` | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) | Kigali-Kigali City-RW | 59 | 60 | 2.4 | 0.006 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `b995b65c` | Airtel Rwanda Ltd. ([AS37228](https://asrank.caida.org/asns/37228)) | Kigali-Kigali City-RW | 112 | 58 | 1.5 | 0.034 | 96% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `7fdc6b48` | Airtel Rwanda Ltd. ([AS327707](https://asrank.caida.org/asns/327707)) | Kigali-Kigali City-RW | 15 | 53 | 0.9 | 0.030 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| MTN Rwandacell | [AS37654](https://asrank.caida.org/asns/37654) | 7 | 21 | 2 | 38% ± 7% | 0 |
| Airtel Rwanda Ltd. | [AS37228](https://asrank.caida.org/asns/37228) | 5 | 75 | 18 | 99% ± 2% | 0 |
| Airtel Rwanda Ltd. | [AS327707](https://asrank.caida.org/asns/327707) | 5 | 52 | 4 | 100% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 624 of 962 attributed tests (64.9%) reported a Wi-Fi link, across 12 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **12% of Wi-Fi tests (76, across 7 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.09 km from the school GIGA has registered, but 63 km at the 90th percentile and 63 km at worst, with 81 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 12 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 7 | 58% |
| Generation | 802.11ac | 4 | 33% |
| Generation | 802.11ax | 1 | 8% |
| Band | 2.4 GHz | 7 | 58% |
| Band | 5 GHz | 5 | 42% |
| Security | WPA2 | 12 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 130 Mb/s against a median measured 3.4 Mb/s — a ratio of 0.02. Only 1.6% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

4 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.19$ | $0.544$ | 12 | no |
| Signal strength vs RTT | $-0.09$ | $0.791$ | 12 | no |
| Signal strength vs loss | $+0.35$ | $0.263$ | 12 | no |
| Radio rate vs throughput | $+0.14$ | $0.661$ | 12 | no |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 3% (2 groups, 12 schools); Wi-Fi generation explains 0% (2 groups, 11 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 7 | 4.3 | 72 | -50 | 75 |
| 5 GHz | 5 | 2.4 | 173 | -50 | 58 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 7 | 4.3 | 72 | 75 |
| 802.11ac | 4 | 4.2 | 303 | 40 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **182.8 ms** between the best hour (02:00, 18.5 ms) and the worst (00:00, 201.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **12:00** (317 tests); quietest: 00:00 (2)
- Median RTT: best at 02:00 (18.5 ms), worst at 00:00 (201.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 239 | 23.7 | 20.7 | 0.1040 |
| Tuesday | 257 | 19.4 | 25.7 | 0.1080 |
| Wednesday | 378 | 19.7 | 32.7 | 0.0963 |
| Thursday | 646 | 20.6 | 8.3 | 0.0135 |
| Friday | 1,152 | 20.1 | 30.6 | 0.0797 |
| Saturday | 92 | 189.6 | 2.0 | 0.0025 |
| Sunday | 143 | 89.1 | 11.6 | 0.0499 |

- Tests/day: mean=208, min=13, max=1,109
- IPs/day: mean=12

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **194.5 ms** between the best hour (08:00, 19.8 ms) and the worst (03:00, 214.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (905 tests); quietest: 02:00 (10)
- Median RTT: best at 08:00 (19.8 ms), worst at 03:00 (214.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,145 | 30.3 | 10.9 | 0.0389 |
| Tuesday | 1,636 | 20.5 | 22.0 | 0.1010 |
| Wednesday | 1,232 | 20.6 | 22.9 | 0.0902 |
| Thursday | 1,076 | 20.8 | 16.9 | 0.0876 |
| Friday | 541 | 183.0 | 7.9 | 0.0340 |
| Saturday | 760 | 184.6 | 8.4 | 0.0614 |
| Sunday | 580 | 187.0 | 6.3 | 0.0289 |

- Tests/day: mean=199, min=48, max=1,007
- IPs/day: mean=21

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **29.4 ms** between the best hour (00:00, 189.8 ms) and the worst (20:00, 219.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (580 tests); quietest: 03:00 (39)
- Median RTT: best at 00:00 (189.8 ms), worst at 20:00 (219.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,041 | 195.7 | 6.6 | 0.0017 |
| Tuesday | 1,257 | 197.4 | 8.5 | 0.0017 |
| Wednesday | 822 | 197.4 | 6.6 | 0.0073 |
| Thursday | 821 | 199.0 | 5.5 | 0.0026 |
| Friday | 1,604 | 200.3 | 4.5 | 0.0090 |
| Saturday | 1,385 | 201.9 | 4.2 | 0.0155 |
| Sunday | 1,012 | 197.8 | 4.3 | 0.0127 |

- Tests/day: mean=209, min=4, max=993
- IPs/day: mean=23

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **193.0 ms** between the best hour (09:00, 18.2 ms) and the worst (20:00, 211.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (216 tests); quietest: 05:00 (3)
- Median RTT: best at 09:00 (18.2 ms), worst at 20:00 (211.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 163 | 35.0 | 10.4 | 0.0992 |
| Tuesday | 260 | 35.7 | 11.5 | 0.0175 |
| Wednesday | 299 | 19.4 | 19.5 | 0.0797 |
| Thursday | 296 | 19.8 | 16.1 | 0.0144 |
| Friday | 263 | 19.6 | 9.4 | 0.0657 |
| Saturday | 106 | 43.3 | 8.6 | 0.0284 |
| Sunday | 84 | 146.7 | 1.3 | 0.0232 |

- Tests/day: mean=42, min=1, max=111
- IPs/day: mean=8

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **192.4 ms** between the best hour (04:00, 18.0 ms) and the worst (22:00, 210.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (687 tests); quietest: 04:00 (3)
- Median RTT: best at 04:00 (18.0 ms), worst at 22:00 (210.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 911 | 34.3 | 13.3 | 0.0119 |
| Tuesday | 796 | 35.3 | 10.7 | 0.0329 |
| Wednesday | 775 | 36.6 | 8.9 | 0.0246 |
| Thursday | 539 | 36.7 | 12.9 | 0.0217 |
| Friday | 611 | 37.9 | 10.7 | 0.0244 |
| Saturday | 202 | 41.5 | 8.3 | 0.0248 |
| Sunday | 211 | 36.9 | 12.6 | 0.0032 |

- Tests/day: mean=109, min=2, max=358
- IPs/day: mean=15

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **328.5 ms** between the best hour (05:00, 18.6 ms) and the worst (03:00, 347.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (896 tests); quietest: 01:00 (6)
- Median RTT: best at 05:00 (18.6 ms), worst at 03:00 (347.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 933 | 39.4 | 8.7 | 0.0196 |
| Tuesday | 742 | 35.1 | 11.5 | 0.0101 |
| Wednesday | 829 | 32.0 | 12.4 | 0.0126 |
| Thursday | 873 | 32.5 | 11.1 | 0.0237 |
| Friday | 736 | 38.4 | 13.3 | 0.0131 |
| Saturday | 256 | 35.4 | 10.8 | 0.0239 |
| Sunday | 368 | 43.5 | 4.1 | 0.0531 |

- Tests/day: mean=128, min=1, max=308
- IPs/day: mean=19

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **334.6 ms** between the best hour (02:00, 17.8 ms) and the worst (01:00, 352.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (381 tests); quietest: 02:00 (2)
- Median RTT: best at 02:00 (17.8 ms), worst at 01:00 (352.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 292 | 165.7 | 7.5 | 0.0302 |
| Tuesday | 489 | 125.3 | 5.8 | 0.0171 |
| Wednesday | 399 | 20.7 | 14.0 | 0.0604 |
| Thursday | 327 | 41.7 | 10.7 | 0.0305 |
| Friday | 235 | 62.0 | 14.1 | 0.0344 |
| Saturday | 204 | 138.3 | 4.2 | 0.0451 |
| Sunday | 183 | 208.6 | 4.1 | 0.0084 |

- Tests/day: mean=58, min=4, max=141
- IPs/day: mean=13

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **163.4 ms** between the best hour (03:00, 33.4 ms) and the worst (00:00, 196.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (72 tests); quietest: 02:00 (1)
- Median RTT: best at 03:00 (33.4 ms), worst at 00:00 (196.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 74 | 40.3 | 7.9 | 0.0007 |
| Tuesday | 60 | 41.7 | 6.8 | 0.0025 |
| Wednesday | 82 | 41.8 | 5.4 | 0.0032 |
| Thursday | 72 | 40.5 | 7.7 | 0.0024 |
| Friday | 61 | 39.9 | 7.3 | 0.0022 |
| Saturday | 80 | 48.9 | 4.0 | 0.0024 |
| Sunday | 63 | 43.7 | 6.6 | 0.0023 |

- Tests/day: mean=14, min=2, max=31
- IPs/day: mean=10

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **182.0 ms** between the best hour (07:00, 18.8 ms) and the worst (21:00, 200.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (86 tests); quietest: 01:00 (2)
- Median RTT: best at 07:00 (18.8 ms), worst at 21:00 (200.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 106 | 36.4 | 11.4 | 0.0098 |
| Tuesday | 136 | 37.8 | 10.1 | 0.0181 |
| Wednesday | 103 | 35.7 | 12.4 | 0.0031 |
| Thursday | 94 | 36.1 | 12.9 | 0.0053 |
| Friday | 109 | 35.7 | 8.6 | 0.0074 |
| Saturday | 33 | 38.7 | 15.3 | 0.0406 |
| Sunday | 37 | 38.7 | 11.7 | 0.0056 |

- Tests/day: mean=21, min=4, max=52
- IPs/day: mean=14

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **161.4 ms** between the best hour (04:00, 19.8 ms) and the worst (22:00, 181.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (152 tests); quietest: 04:00 (1)
- Median RTT: best at 04:00 (19.8 ms), worst at 22:00 (181.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 184 | 40.8 | 8.0 | 0.0035 |
| Tuesday | 169 | 40.4 | 8.1 | 0.0080 |
| Wednesday | 207 | 39.5 | 6.5 | 0.0048 |
| Thursday | 192 | 40.3 | 6.0 | 0.0038 |
| Friday | 154 | 39.9 | 7.6 | 0.0028 |
| Saturday | 82 | 40.7 | 6.4 | 0.0030 |
| Sunday | 54 | 40.4 | 8.2 | 0.0025 |

- Tests/day: mean=34, min=10, max=60
- IPs/day: mean=20

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **180.3 ms** between the best hour (05:00, 40.5 ms) and the worst (21:00, 220.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (89 tests); quietest: 00:00 (1)
- Median RTT: best at 05:00 (40.5 ms), worst at 21:00 (220.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 104 | 48.7 | 4.3 | 0.0035 |
| Tuesday | 91 | 47.3 | 5.4 | 0.0035 |
| Wednesday | 102 | 50.0 | 3.0 | 0.0043 |
| Thursday | 60 | 45.0 | 3.6 | 0.0040 |
| Friday | 83 | 46.8 | 4.1 | 0.0047 |
| Saturday | 89 | 44.9 | 4.9 | 0.0018 |
| Sunday | 73 | 48.5 | 4.4 | 0.0048 |

- Tests/day: mean=20, min=9, max=31
- IPs/day: mean=12

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **147.4 ms** between the best hour (06:00, 40.5 ms) and the worst (22:00, 187.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (65 tests); quietest: 02:00 (1)
- Median RTT: best at 06:00 (40.5 ms), worst at 22:00 (187.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 91 | 63.2 | 3.7 | 0.0064 |
| Tuesday | 82 | 47.4 | 6.4 | 0.0025 |
| Wednesday | 53 | 45.6 | 3.1 | 0.0050 |
| Thursday | 47 | 41.8 | 4.7 | 0.0020 |
| Friday | 70 | 44.9 | 4.5 | 0.0024 |
| Saturday | 35 | 47.8 | 4.9 | 0.0029 |
| Sunday | 23 | 42.3 | 2.4 | 0.0043 |

- Tests/day: mean=13, min=1, max=35
- IPs/day: mean=9

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **229.6 ms** between the best hour (03:00, 37.9 ms) and the worst (21:00, 267.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (58 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (37.9 ms), worst at 21:00 (267.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 68 | 54.4 | 5.2 | 0.0055 |
| Tuesday | 54 | 54.1 | 3.1 | 0.0073 |
| Wednesday | 60 | 45.1 | 4.1 | 0.0051 |
| Thursday | 78 | 43.3 | 4.3 | 0.0020 |
| Friday | 67 | 48.0 | 3.4 | 0.0033 |
| Saturday | 38 | 50.5 | 3.5 | 0.0017 |
| Sunday | 42 | 71.7 | 3.2 | 0.0012 |

- Tests/day: mean=13, min=1, max=26
- IPs/day: mean=10

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **153.7 ms** between the best hour (14:00, 40.1 ms) and the worst (02:00, 193.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (47 tests); quietest: 02:00 (1)
- Median RTT: best at 14:00 (40.1 ms), worst at 02:00 (193.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 51 | 44.9 | 4.0 | 0.0054 |
| Tuesday | 56 | 43.6 | 4.9 | 0.0022 |
| Wednesday | 67 | 44.6 | 4.2 | 0.0035 |
| Thursday | 46 | 70.2 | 5.2 | 0.0047 |
| Friday | 52 | 43.9 | 4.6 | 0.0013 |
| Saturday | 20 | 169.7 | 3.5 | 0.0054 |
| Sunday | 19 | 183.6 | 4.1 | 0.0085 |

- Tests/day: mean=11, min=1, max=21
- IPs/day: mean=9

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **174.8 ms** between the best hour (03:00, 33.3 ms) and the worst (00:00, 208.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (70 tests); quietest: 23:00 (1)
- Median RTT: best at 03:00 (33.3 ms), worst at 00:00 (208.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 132 | 43.9 | 6.5 | 0.0017 |
| Tuesday | 85 | 38.9 | 5.6 | 0.0034 |
| Wednesday | 99 | 42.8 | 4.9 | 0.0017 |
| Thursday | 69 | 40.2 | 8.7 | 0.0014 |
| Friday | 57 | 40.0 | 6.8 | 0.0019 |
| Saturday | 45 | 48.6 | 6.2 | 0.0040 |
| Sunday | 54 | 42.3 | 8.5 | 0.0012 |

- Tests/day: mean=15, min=2, max=58
- IPs/day: mean=11

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **132.1 ms** between the best hour (22:00, 37.5 ms) and the worst (23:00, 169.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (41 tests); quietest: 02:00 (1)
- Median RTT: best at 22:00 (37.5 ms), worst at 23:00 (169.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 29 | 43.5 | 5.3 | 0.0009 |
| Tuesday | 42 | 51.0 | 2.4 | 0.0046 |
| Wednesday | 71 | 43.8 | 4.5 | 0.0016 |
| Thursday | 52 | 49.1 | 5.8 | 0.0013 |
| Friday | 32 | 42.4 | 3.3 | 0.0024 |
| Saturday | 28 | 42.1 | 3.8 | 0.0025 |
| Sunday | 25 | 42.3 | 5.3 | 0.0009 |

- Tests/day: mean=10, min=1, max=20
- IPs/day: mean=8

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **200.7 ms** between the best hour (21:00, 35.3 ms) and the worst (23:00, 236.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (132 tests); quietest: 00:00 (1)
- Median RTT: best at 21:00 (35.3 ms), worst at 23:00 (236.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 134 | 109.1 | 2.5 | 0.0038 |
| Tuesday | 153 | 140.6 | 2.3 | 0.0071 |
| Wednesday | 109 | 178.5 | 1.7 | 0.0053 |
| Thursday | 148 | 92.6 | 2.3 | 0.0070 |
| Friday | 127 | 98.7 | 4.5 | 0.0062 |
| Saturday | 113 | 95.4 | 1.4 | 0.0143 |
| Sunday | 54 | 66.1 | 4.4 | 0.0030 |

- Tests/day: mean=25, min=4, max=47
- IPs/day: mean=15

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **132.8 ms** between the best hour (05:00, 51.6 ms) and the worst (19:00, 184.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (139 tests); quietest: 02:00 (3)
- Median RTT: best at 05:00 (51.6 ms), worst at 19:00 (184.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 155 | 100.1 | 5.4 | 0.0064 |
| Tuesday | 153 | 103.4 | 3.5 | 0.0047 |
| Wednesday | 140 | 91.0 | 4.9 | 0.0056 |
| Thursday | 117 | 95.4 | 5.4 | 0.0054 |
| Friday | 113 | 88.2 | 3.5 | 0.0066 |
| Saturday | 104 | 98.3 | 3.5 | 0.0218 |
| Sunday | 94 | 98.8 | 3.9 | 0.0054 |

- Tests/day: mean=27, min=1, max=45
- IPs/day: mean=17

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **142.8 ms** between the best hour (04:00, 45.3 ms) and the worst (02:00, 188.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (110 tests); quietest: 03:00 (2)
- Median RTT: best at 04:00 (45.3 ms), worst at 02:00 (188.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 150 | 99.2 | 3.1 | 0.0125 |
| Tuesday | 161 | 54.8 | 2.9 | 0.0055 |
| Wednesday | 195 | 64.0 | 4.5 | 0.0030 |
| Thursday | 172 | 66.2 | 2.8 | 0.0067 |
| Friday | 139 | 58.1 | 3.0 | 0.0116 |
| Saturday | 77 | 89.6 | 3.2 | 0.0132 |
| Sunday | 76 | 64.6 | 3.6 | 0.0094 |

- Tests/day: mean=27, min=1, max=71
- IPs/day: mean=15

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **174.5 ms** between the best hour (03:00, 18.9 ms) and the worst (05:00, 193.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (169 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (18.9 ms), worst at 05:00 (193.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 179 | 51.1 | 5.0 | 0.0113 |
| Tuesday | 178 | 48.2 | 7.9 | 0.0066 |
| Wednesday | 162 | 48.9 | 5.9 | 0.0056 |
| Thursday | 177 | 49.9 | 5.9 | 0.0146 |
| Friday | 143 | 52.5 | 3.3 | 0.0160 |
| Saturday | 105 | 52.9 | 5.3 | 0.0303 |
| Sunday | 121 | 49.1 | 2.9 | 0.0267 |

- Tests/day: mean=29, min=3, max=57
- IPs/day: mean=15

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **193.1 ms** between the best hour (03:00, 32.1 ms) and the worst (05:00, 225.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (188 tests); quietest: 02:00 (1)
- Median RTT: best at 03:00 (32.1 ms), worst at 05:00 (225.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 232 | 43.2 | 9.1 | 0.0254 |
| Tuesday | 241 | 46.0 | 9.1 | 0.0114 |
| Wednesday | 225 | 45.5 | 9.9 | 0.0295 |
| Thursday | 172 | 43.5 | 8.6 | 0.0226 |
| Friday | 192 | 45.0 | 5.8 | 0.0205 |
| Saturday | 89 | 45.1 | 5.6 | 0.0665 |
| Sunday | 89 | 48.6 | 4.5 | 0.0228 |

- Tests/day: mean=39, min=2, max=67
- IPs/day: mean=20

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **167.7 ms** between the best hour (03:00, 17.5 ms) and the worst (23:00, 185.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (186 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (17.5 ms), worst at 23:00 (185.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 197 | 48.1 | 6.8 | 0.0251 |
| Tuesday | 214 | 43.6 | 8.3 | 0.0045 |
| Wednesday | 219 | 44.2 | 6.9 | 0.0107 |
| Thursday | 236 | 45.0 | 6.5 | 0.0159 |
| Friday | 250 | 44.4 | 6.6 | 0.0258 |
| Saturday | 84 | 51.9 | 5.5 | 0.0272 |
| Sunday | 65 | 51.4 | 2.3 | 0.0479 |

- Tests/day: mean=36, min=1, max=79
- IPs/day: mean=18

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Kigali)._

There is a pronounced diurnal RTT swing of **201.9 ms** between the best hour (06:00, 18.7 ms) and the worst (00:00, 220.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (172 tests); quietest: 04:00 (1)
- Median RTT: best at 06:00 (18.7 ms), worst at 00:00 (220.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 250 | 51.6 | 3.4 | 0.0120 |
| Tuesday | 183 | 52.0 | 2.8 | 0.0187 |
| Wednesday | 178 | 49.3 | 5.3 | 0.0181 |
| Thursday | 213 | 50.2 | 4.0 | 0.0343 |
| Friday | 166 | 48.6 | 3.5 | 0.0090 |
| Saturday | 62 | 51.0 | 6.5 | 0.0320 |
| Sunday | 55 | 51.8 | 3.4 | 0.0036 |

- Tests/day: mean=36, min=1, max=62
- IPs/day: mean=20

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 7.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mpm02 | 5.5% | 343 |
| nbo01 | 7.6% | 2,564 |

The median detour ratio $\rho = 1.21$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.68$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.68, median=1.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mpm02 | 2.35 | 1.84 | 343 |
| nbo01 | 2.72 | 1.04 | 2,564 |

Path stability is moderate: 79.3% of flows use a single AS path, with an average of 1.22 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 87
- Mean distinct AS paths per flow: 1.22
- Flows with a single stable path: 79.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,907 measurements have a reverse traceroute (0.0%)

### February 2025

Reachability is low at 33.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 33.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mpm02 | 26.6% | 383 |
| nbo01 | 33.7% | 6,587 |

The median detour ratio $\rho = 1.21$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.29$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.29, median=1.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mpm02 | 2.21 | 2.04 | 383 |
| nbo01 | 5.46 | 1.21 | 6,587 |

Path stability is moderate: 78.7% of flows use a single AS path, with an average of 1.22 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 207
- Mean distinct AS paths per flow: 1.22
- Flows with a single stable path: 78.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 6,970 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability stands at 81.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 81.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mpm02 | 29.3% | 478 |
| nbo01 | 87.0% | 7,233 |
| nbo328977 | 19.5% | 231 |

The median detour ratio $\rho = 7.69$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.08, median=7.69
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mpm02 | 2.16 | 2.04 | 478 |
| nbo01 | 8.69 | 7.69 | 7,233 |
| nbo328977 | 1.27 | 1.17 | 231 |

Path stability is high: 88.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.12. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 249
- Mean distinct AS paths per flow: 1.12
- Flows with a single stable path: 88.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 7,942 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability is low at 35.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 41.0% | 746 |
| nbo328977 | 29.8% | 725 |

The median detour ratio $\rho = 1.17$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.08$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.08, median=1.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 4.18 | 1.18 | 746 |
| nbo328977 | 1.95 | 1.17 | 725 |

Path stability is high: 94.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 217
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 94.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,471 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability is low at 9.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 9.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 11.6% | 2,146 |
| nbo328977 | 6.1% | 1,899 |

The median detour ratio $\rho = 1.17$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.15$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.15, median=1.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 2.74 | 1.17 | 2,146 |
| nbo328977 | 1.48 | 1.00 | 1,899 |

Path stability is high: 95.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 493
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,045 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 12.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 12.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 14.1% | 2,639 |
| nbo328977 | 11.4% | 2,098 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.17$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.17, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 4.76 | 1.04 | 2,639 |
| nbo328977 | 1.17 | 1.00 | 2,098 |

Path stability is high: 93.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 569
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,737 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 27.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 27.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 26.0% | 1,317 |
| nbo328977 | 30.8% | 812 |

The median detour ratio $\rho = 2.02$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.24$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.24, median=2.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 12.39 | 10.69 | 1,317 |
| nbo328977 | 1.52 | 1.17 | 812 |

Path stability is high: 92.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 304
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,129 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 25.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 25.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 25.8% | 485 |
| nbo328977 | 0.0% | 7 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 4.56$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.56, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 4.61 | 1.03 | 485 |
| nbo328977 | 1.03 | 1.00 | 7 |

Path stability is high: 83.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 43
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 83.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 492 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 8.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 9.7% | 534 |
| nbo328977 | 0.0% | 84 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.72$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.72, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 3.65 | 1.03 | 534 |
| nbo328977 | 4.11 | 1.00 | 84 |

Path stability is moderate: 69.5% of flows use a single AS path, with an average of 1.32 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 59
- Mean distinct AS paths per flow: 1.32
- Flows with a single stable path: 69.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 618 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is low at 19.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 19.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 26.6% | 467 |
| nbo328977 | 14.3% | 575 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.34$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.34, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 3.31 | 1.03 | 467 |
| nbo328977 | 3.35 | 1.00 | 575 |

Path stability is moderate: 76.8% of flows use a single AS path, with an average of 1.23 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 82
- Mean distinct AS paths per flow: 1.23
- Flows with a single stable path: 76.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,042 measurements have a reverse traceroute (0.0%)

### November 2025

Reachability is low at 42.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 48.8% | 332 |
| nbo328977 | 35.6% | 270 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.67, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 5.43 | 1.00 | 332 |
| nbo328977 | 1.51 | 1.00 | 270 |

Path stability is high: 95.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 43
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 95.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 602 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is low at 47.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 47.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 51.4% | 323 |
| nbo328977 | 32.1% | 78 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.04$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.04, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 6.00 | 1.00 | 323 |
| nbo328977 | 1.06 | 1.00 | 78 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 21
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 401 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is low at 55.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 55.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 55.8% | 407 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.67, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 5.67 | 1.00 | 407 |

Path stability is high: 95.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 22
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 407 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 70.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 70.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 70.1% | 311 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 4.94$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.94, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 4.94 | 1.00 | 311 |

Path stability is high: 91.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 12
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 91.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 311 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 46.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 46.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 46.4% | 541 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 4.46$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.46, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 4.46 | 1.00 | 541 |

Path stability is high: 88.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 36
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 88.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 541 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 45.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 45.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 45.5% | 279 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 4.06$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.06, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 4.06 | 1.00 | 279 |

Path stability is high: 85.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 14
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 85.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 279 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 45.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 45.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 45.1% | 813 |
| tnr01 | 48.0% | 25 |

The median detour ratio $\rho = 2.02$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.17$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.17, median=2.02
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 5.08 | 2.02 | 813 |
| tnr01 | 7.82 | 4.52 | 25 |

Path stability is high: 90.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 85
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 90.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 838 measurements have a reverse traceroute (0.2%)

### June 2026

Reachability is low at 35.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 34.8% | 819 |
| tnr01 | 38.6% | 57 |

The median detour ratio $\rho = 2.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.34$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.34, median=2.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 5.23 | 2.19 | 819 |
| tnr01 | 6.84 | 3.40 | 57 |

Path stability is high: 95.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 89
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 95.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 9 / 876 measurements have a reverse traceroute (1.0%)

### July 2026

Reachability is low at 33.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 33.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 33.8% | 928 |
| tnr01 | 19.0% | 42 |

The median detour ratio $\rho = 2.36$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.51$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.51, median=2.36
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 5.54 | 2.19 | 928 |
| tnr01 | 4.65 | 2.57 | 42 |

Path stability is high: 96.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 100
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 970 measurements have a reverse traceroute (0.4%)

### August 2026

Reachability is low at 38.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 38.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 38.4% | 1,014 |
| tnr01 | 39.2% | 51 |

The median detour ratio $\rho = 1.11$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.22$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.22, median=1.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 2.21 | 1.04 | 1,014 |
| tnr01 | 2.45 | 2.38 | 51 |

Path stability is high: 99.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 111
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 1,065 measurements have a reverse traceroute (0.6%)

### September 2026

Reachability is low at 28.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 28.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 28.9% | 1,169 |
| tnr01 | 26.8% | 71 |

The median detour ratio $\rho = 1.16$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.36$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.36, median=1.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 2.23 | 1.16 | 1,169 |
| tnr01 | 4.62 | 2.51 | 71 |

Path stability is moderate: 75.8% of flows use a single AS path, with an average of 1.30 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 132
- Mean distinct AS paths per flow: 1.30
- Flows with a single stable path: 75.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 11 / 1,240 measurements have a reverse traceroute (0.9%)

### October 2026

Reachability is low at 16.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 15.9% | 1,199 |
| tnr01 | 30.3% | 66 |

The median detour ratio $\rho = 1.45$ indicates moderate routing inefficiency. Typical paths are about 45\% longer than the geographic optimum.

The mean is $\rho = 2.60$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.60, median=1.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 2.44 | 1.17 | 1,199 |
| tnr01 | 5.47 | 2.69 | 66 |

Path stability is moderate: 70.1% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 157
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 70.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 13 / 1,265 measurements have a reverse traceroute (1.0%)

### November 2026

Reachability is low at 20.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 20.7% | 1,061 |
| tnr01 | 8.7% | 46 |

The median detour ratio $\rho = 1.18$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.89$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.89, median=1.18
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 3.95 | 1.18 | 1,061 |
| tnr01 | 2.56 | 2.28 | 46 |

Path stability is moderate: 77.0% of flows use a single AS path, with an average of 1.23 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 139
- Mean distinct AS paths per flow: 1.23
- Flows with a single stable path: 77.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 1,107 measurements have a reverse traceroute (0.1%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS36914**, adding a mean of **25.9 ms** per traceroute (64.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 25.9 | 13.6 | 64.6% | 2,564 |
| [AS36944](https://asrank.caida.org/asns/36944) | 20.9 | 5.8 | 38.8% | 1,355 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8.4 | 6.6 | 8.7% | 343 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 2.4% | 343 |
| [AS16637](https://asrank.caida.org/asns/16637) | 166.7 | 170.2 | 85.6% | 175 |
| [AS36890](https://asrank.caida.org/asns/36890) | 5.7 | 0.3 | 2.9% | 173 |
| [AS30844](https://asrank.caida.org/asns/30844) | 91.0 | 109.4 | 42.4% | 123 |
| [AS37006](https://asrank.caida.org/asns/37006) | 2.0 | 0.7 | 4.8% | 123 |
| [AS174](https://asrank.caida.org/asns/174) | 39.6 | 37.3 | 15.9% | 111 |
| [AS36926](https://asrank.caida.org/asns/36926) | 7.9 | 2.3 | 14.5% | 91 |

By country, **KE** contributes the most to RTT with a mean of 11.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 11.1 | 0.6 | 8,766 |
| UG | 5.5 | 5.8 | 1,358 |
| ZA | 14.8 | 7.6 | 1,167 |
| MZ | 9.2 | 6.4 | 916 |
| RW | 2.4 | 0.0 | 607 |
| GB | 20.8 | 0.6 | 517 |
| PT | 1.9 | 0.0 | 279 |
| FR | 14.8 | 12.3 | 131 |

### February 2025

The single largest RTT contributor is **AS36914**, adding a mean of **32.1 ms** per traceroute (50.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 32.1 | 9.7 | 50.4% | 6,557 |
| [AS16637](https://asrank.caida.org/asns/16637) | 179.4 | 174.6 | 89.9% | 2,288 |
| [AS36890](https://asrank.caida.org/asns/36890) | 4.1 | 0.0 | 2.0% | 2,277 |
| [AS36944](https://asrank.caida.org/asns/36944) | 19.5 | 5.9 | 37.8% | 2,147 |
| [AS36994](https://asrank.caida.org/asns/36994) | 14.2 | 6.9 | 11.5% | 383 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 2.3% | 383 |
| [AS36926](https://asrank.caida.org/asns/36926) | 4.0 | 2.3 | 7.1% | 337 |
| [AS174](https://asrank.caida.org/asns/174) | 878.4 | 58.5 | 441.5% | 218 |
| [AS30844](https://asrank.caida.org/asns/30844) | 149.1 | 153.4 | 57.5% | 191 |
| [AS37006](https://asrank.caida.org/asns/37006) | 8.7 | 0.0 | 2.2% | 191 |

By country, **KE** contributes the most to RTT with a mean of 22.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 22.1 | 0.6 | 27,617 |
| ZA | 10.9 | 0.5 | 3,536 |
| RW | 3.4 | 0.0 | 3,333 |
| UG | 6.6 | 5.8 | 2,228 |
| GB | 204.8 | 0.6 | 1,055 |
| MZ | 10.5 | 6.2 | 864 |
| PT | 8.5 | 4.3 | 540 |
| FR | 10.4 | 12.0 | 258 |

### March 2025

The single largest RTT contributor is **AS36914**, adding a mean of **58.1 ms** per traceroute (32.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 58.1 | 7.3 | 32.2% | 7,114 |
| [AS16637](https://asrank.caida.org/asns/16637) | 179.3 | 180.7 | 87.9% | 6,498 |
| [AS36890](https://asrank.caida.org/asns/36890) | 3.3 | 0.4 | 1.7% | 6,367 |
| [AS36944](https://asrank.caida.org/asns/36944) | 42.7 | 14.2 | 61.2% | 747 |
| [AS36994](https://asrank.caida.org/asns/36994) | 22.7 | 7.1 | 15.8% | 474 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 2.1% | 474 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.3 | 0.3 | 1.3% | 231 |
| [AS36926](https://asrank.caida.org/asns/36926) | 5.7 | 2.2 | 11.6% | 210 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1.5 | 0.7 | 0.7% | 150 |
| [AS174](https://asrank.caida.org/asns/174) | 33.9 | 30.2 | 15.3% | 148 |

By country, **KE** contributes the most to RTT with a mean of 36.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 36.8 | 0.6 | 41,561 |
| RW | 2.5 | 0.1 | 9,458 |
| ZA | 7.5 | 0.0 | 8,201 |
| MZ | 14.7 | 6.5 | 1,133 |
| UG | 6.0 | 6.0 | 886 |
| GB | 23.2 | 0.4 | 573 |
| PT | 2.6 | 0.5 | 435 |
| FR | 12.5 | 12.2 | 155 |

### April 2025

The single largest RTT contributor is **AS36914**, adding a mean of **14.8 ms** per traceroute (38.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 14.8 | 7.9 | 38.0% | 741 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.4 | 0.3 | 1.3% | 725 |
| [AS36944](https://asrank.caida.org/asns/36944) | 19.1 | 13.6 | 66.2% | 533 |
| [AS16637](https://asrank.caida.org/asns/16637) | 113.2 | 174.0 | 52.9% | 421 |
| [AS36890](https://asrank.caida.org/asns/36890) | 46.5 | 3.4 | 34.2% | 421 |
| [AS36926](https://asrank.caida.org/asns/36926) | 13.6 | 9.0 | 22.0% | 199 |
| [AS37124](https://asrank.caida.org/asns/37124) | 13.5 | 6.5 | 21.7% | 88 |
| [AS30844](https://asrank.caida.org/asns/30844) | 14.4 | 13.9 | 67.4% | 81 |
| [AS37006](https://asrank.caida.org/asns/37006) | 4.6 | 3.9 | 23.7% | 81 |
| [AS37273](https://asrank.caida.org/asns/37273) | 17.3 | 17.5 | 21.8% | 33 |

By country, **KE** contributes the most to RTT with a mean of 13.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 13.2 | 0.6 | 5,201 |
| RW | 17.1 | 2.9 | 1,476 |
| UG | 6.5 | 6.1 | 553 |
| ZA | 2.8 | 0.0 | 324 |
| NL | 7.6 | 1.0 | 99 |
| GB | 0.4 | 0.0 | 40 |
| PT | 2.0 | 0.6 | 27 |
| FR | 7.6 | 12.1 | 27 |

### May 2025

The single largest RTT contributor is **AS36914**, adding a mean of **14.3 ms** per traceroute (32.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 14.3 | 7.0 | 32.6% | 2,142 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.7 | 0.3 | 2.3% | 1,899 |
| [AS36944](https://asrank.caida.org/asns/36944) | 15.2 | 13.7 | 64.9% | 1,216 |
| [AS37124](https://asrank.caida.org/asns/37124) | 11.4 | 5.5 | 24.7% | 1,077 |
| [AS36926](https://asrank.caida.org/asns/36926) | 3.9 | 2.2 | 9.1% | 1,067 |
| [AS36890](https://asrank.caida.org/asns/36890) | 35.3 | 2.2 | 26.1% | 271 |
| [AS16637](https://asrank.caida.org/asns/16637) | 131.5 | 175.2 | 63.7% | 271 |
| [AS30844](https://asrank.caida.org/asns/30844) | 15.7 | 15.5 | 27.2% | 150 |
| [AS37006](https://asrank.caida.org/asns/37006) | 3.2 | 2.6 | 9.1% | 144 |
| [AS174](https://asrank.caida.org/asns/174) | 62.8 | 31.8 | 29.8% | 87 |

By country, **KE** contributes the most to RTT with a mean of 6.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 6.8 | 0.6 | 11,286 |
| RW | 9.5 | 4.3 | 3,275 |
| UG | 7.0 | 6.4 | 2,101 |
| ZA | 12.7 | 0.8 | 472 |
| PT | 2.8 | 0.6 | 240 |
| GB | 14.9 | 0.0 | 194 |
| NL | 21.2 | 7.4 | 150 |
| FR | 10.3 | 12.1 | 96 |

### June 2025

The single largest RTT contributor is **AS36914**, adding a mean of **25.6 ms** per traceroute (36.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 25.6 | 8.6 | 36.7% | 2,633 |
| [AS328977](https://asrank.caida.org/asns/328977) | 1.8 | 1.0 | 5.6% | 2,098 |
| [AS36944](https://asrank.caida.org/asns/36944) | 17.3 | 13.0 | 56.6% | 1,824 |
| [AS37124](https://asrank.caida.org/asns/37124) | 12.7 | 5.4 | 24.5% | 1,156 |
| [AS36926](https://asrank.caida.org/asns/36926) | 5.6 | 2.2 | 10.8% | 1,089 |
| [AS36890](https://asrank.caida.org/asns/36890) | 44.5 | 3.4 | 30.1% | 484 |
| [AS16637](https://asrank.caida.org/asns/16637) | 134.8 | 175.4 | 65.8% | 484 |
| [AS174](https://asrank.caida.org/asns/174) | 45.1 | 33.1 | 15.1% | 214 |
| [AS30844](https://asrank.caida.org/asns/30844) | 14.0 | 12.8 | 46.4% | 154 |
| [AS37006](https://asrank.caida.org/asns/37006) | 4.4 | 3.7 | 19.2% | 154 |

By country, **KE** contributes the most to RTT with a mean of 10.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 10.3 | 1.3 | 15,958 |
| RW | 10.3 | 2.8 | 3,408 |
| UG | 6.8 | 6.2 | 1,059 |
| GB | 17.4 | 1.3 | 832 |
| ZA | 17.7 | 0.3 | 733 |
| FR | 18.4 | 9.5 | 435 |
| NL | 24.5 | 5.5 | 281 |
| PT | 2.7 | 0.6 | 237 |

### July 2025

The single largest RTT contributor is **AS36914**, adding a mean of **62.0 ms** per traceroute (39.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 62.0 | 14.7 | 39.6% | 1,313 |
| [AS36944](https://asrank.caida.org/asns/36944) | 15.4 | 11.8 | 37.1% | 1,094 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.5 | 0.3 | 1.6% | 812 |
| [AS36890](https://asrank.caida.org/asns/36890) | 43.1 | 3.2 | 27.6% | 553 |
| [AS16637](https://asrank.caida.org/asns/16637) | 129.1 | 178.3 | 61.5% | 550 |
| [AS174](https://asrank.caida.org/asns/174) | 48.1 | 73.7 | 13.8% | 486 |
| [AS36926](https://asrank.caida.org/asns/36926) | 13.9 | 14.8 | 12.1% | 287 |
| [AS37662](https://asrank.caida.org/asns/37662) | 79.6 | 79.0 | 21.6% | 284 |
| [AS37124](https://asrank.caida.org/asns/37124) | 5.5 | 4.2 | 5.9% | 236 |
| [AS9498](https://asrank.caida.org/asns/9498) | 142.4 | 143.2 | 41.1% | 146 |

By country, **KE** contributes the most to RTT with a mean of 21.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 21.7 | 0.7 | 7,974 |
| GB | 15.3 | 1.2 | 1,941 |
| RW | 16.2 | 3.1 | 1,806 |
| FR | 18.4 | 9.4 | 1,157 |
| UG | 7.2 | 7.0 | 532 |
| NL | 8.7 | 5.1 | 526 |
| ZA | 10.9 | 0.0 | 478 |
| PT | 2.2 | 0.6 | 169 |

### August 2025

The single largest RTT contributor is **AS36914**, adding a mean of **10.9 ms** per traceroute (13.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 10.9 | 1.3 | 13.1% | 484 |
| [AS36926](https://asrank.caida.org/asns/36926) | 9.1 | 11.7 | 21.7% | 293 |
| [AS16637](https://asrank.caida.org/asns/16637) | 207.9 | 181.7 | 98.6% | 124 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.7 | 1.3 | 0.8% | 124 |
| [AS37124](https://asrank.caida.org/asns/37124) | 2.2 | 1.4 | 4.6% | 81 |
| [AS36944](https://asrank.caida.org/asns/36944) | 74.1 | 8.9 | 49.8% | 38 |
| [AS37273](https://asrank.caida.org/asns/37273) | 17.3 | 17.8 | 7.3% | 11 |
| [AS174](https://asrank.caida.org/asns/174) | 32.4 | 32.4 | 15.0% | 10 |
| [AS30844](https://asrank.caida.org/asns/30844) | 107.3 | 129.9 | 49.5% | 10 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1.7 | 1.7 | 0.8% | 10 |

By country, **KE** contributes the most to RTT with a mean of 14.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 14.6 | 0.8 | 2,527 |
| RW | 1.4 | 0.3 | 296 |
| ZA | 8.2 | 0.0 | 185 |
| UG | 6.3 | 6.7 | 84 |
| GB | 42.4 | 1.5 | 40 |
| PT | 2.1 | 1.2 | 30 |
| NL | 5.5 | 5.4 | 15 |
| FR | 11.8 | 12.3 | 11 |

### September 2025

The single largest RTT contributor is **AS36914**, adding a mean of **18.3 ms** per traceroute (34.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 18.3 | 2.5 | 34.1% | 534 |
| [AS36926](https://asrank.caida.org/asns/36926) | 11.1 | 12.0 | 25.3% | 260 |
| [AS36944](https://asrank.caida.org/asns/36944) | 19.5 | 6.0 | 44.9% | 151 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.6% | 84 |
| [AS37124](https://asrank.caida.org/asns/37124) | 3.8 | 1.8 | 9.4% | 56 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.9 | 1.3 | 0.9% | 49 |
| [AS16637](https://asrank.caida.org/asns/16637) | 198.9 | 182.0 | 90.3% | 49 |
| [AS30844](https://asrank.caida.org/asns/30844) | 116.1 | 122.9 | 116.1% | 43 |
| [AS37006](https://asrank.caida.org/asns/37006) | 2.0 | 2.4 | 3.9% | 43 |
| [AS174](https://asrank.caida.org/asns/174) | 52.1 | 39.0 | 23.7% | 38 |

By country, **KE** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 11.8 | 0.7 | 2,410 |
| RW | 2.5 | 0.5 | 295 |
| UG | 6.2 | 5.9 | 151 |
| ZA | 9.5 | 0.4 | 119 |
| NL | 5.2 | 0.5 | 99 |
| GB | 35.8 | 3.3 | 58 |
| PT | 3.2 | 3.2 | 57 |
| FR | 16.9 | 12.6 | 30 |

### October 2025

The single largest RTT contributor is **AS328977**, adding a mean of **0.2 ms** per traceroute (0.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.4% | 575 |
| [AS36914](https://asrank.caida.org/asns/36914) | 5.3 | 1.1 | 15.4% | 465 |
| [AS37273](https://asrank.caida.org/asns/37273) | 37.9 | 17.9 | 41.8% | 279 |
| [AS36926](https://asrank.caida.org/asns/36926) | 12.8 | 12.7 | 29.9% | 231 |
| [AS36944](https://asrank.caida.org/asns/36944) | 12.2 | 12.8 | 60.8% | 178 |
| [AS37124](https://asrank.caida.org/asns/37124) | 14.2 | 16.5 | 30.9% | 168 |
| [AS30844](https://asrank.caida.org/asns/30844) | 138.5 | 141.7 | 84.4% | 125 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1.8 | 0.2 | 1.2% | 94 |
| [AS30990](https://asrank.caida.org/asns/30990) | 94.9 | 99.0 | 61.7% | 81 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.1 | 0.0 | 0.0% | 80 |

By country, **KE** contributes the most to RTT with a mean of 12.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 12.5 | 0.7 | 3,489 |
| RW | 5.2 | 1.2 | 735 |
| UG | 5.3 | 4.6 | 437 |
| ZA | 4.5 | 0.0 | 343 |
| GB | 36.8 | 0.3 | 130 |
| DJ | 94.9 | 99.0 | 81 |
| FR | 6.4 | 0.7 | 60 |
| TZ | 4.4 | 0.5 | 6 |

### November 2025

The single largest RTT contributor is **AS36914**, adding a mean of **6.1 ms** per traceroute (6.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 6.1 | 1.1 | 6.3% | 329 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.3% | 270 |
| [AS36926](https://asrank.caida.org/asns/36926) | 12.7 | 12.9 | 26.1% | 211 |
| [AS37124](https://asrank.caida.org/asns/37124) | 16.7 | 16.7 | 29.8% | 187 |
| [AS37273](https://asrank.caida.org/asns/37273) | 46.3 | 18.0 | 45.2% | 110 |
| [AS16637](https://asrank.caida.org/asns/16637) | 229.6 | 177.3 | 106.2% | 56 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.0 | 0.2 | 0.4% | 56 |
| [AS30844](https://asrank.caida.org/asns/30844) | 126.9 | 126.2 | 160.0% | 27 |
| [AS37006](https://asrank.caida.org/asns/37006) | 3.2 | 2.8 | 5.5% | 27 |
| [AS174](https://asrank.caida.org/asns/174) | 41.2 | 49.9 | 15.3% | 23 |

By country, **KE** contributes the most to RTT with a mean of 13.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 13.0 | 0.8 | 2,053 |
| RW | 7.5 | 1.8 | 464 |
| UG | 3.8 | 3.6 | 151 |
| ZA | 4.6 | 0.1 | 95 |
| GB | 20.1 | 0.8 | 58 |
| PT | 9.0 | 4.5 | 48 |
| FR | 21.1 | 12.4 | 35 |
| ES | 11.5 | 12.9 | 14 |

### December 2025

The single largest RTT contributor is **AS36914**, adding a mean of **1.7 ms** per traceroute (2.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 1.7 | 1.2 | 2.8% | 320 |
| [AS36926](https://asrank.caida.org/asns/36926) | 12.5 | 13.0 | 27.2% | 199 |
| [AS37124](https://asrank.caida.org/asns/37124) | 10.5 | 5.3 | 20.3% | 116 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.3% | 78 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.2 | 0.2 | 0.6% | 71 |
| [AS16637](https://asrank.caida.org/asns/16637) | 188.3 | 171.2 | 90.5% | 71 |
| [AS37273](https://asrank.caida.org/asns/37273) | 71.8 | 18.2 | 51.8% | 70 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1.5 | 0.6 | 0.6% | 24 |
| [AS174](https://asrank.caida.org/asns/174) | 55.3 | 48.7 | 22.8% | 24 |
| [AS30844](https://asrank.caida.org/asns/30844) | 117.0 | 120.2 | 47.9% | 24 |

By country, **KE** contributes the most to RTT with a mean of 14.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 14.7 | 0.9 | 1,822 |
| RW | 4.2 | 0.6 | 322 |
| ZA | 1.5 | 0.0 | 134 |
| UG | 2.8 | 3.4 | 86 |
| PT | 16.5 | 3.2 | 82 |
| FR | 6.7 | 10.8 | 43 |
| GB | 4.7 | 0.0 | 24 |
| ES | 18.9 | 14.3 | 24 |

### January 2026

The single largest RTT contributor is **AS36914**, adding a mean of **1.9 ms** per traceroute (3.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 1.9 | 1.2 | 3.0% | 405 |
| [AS36926](https://asrank.caida.org/asns/36926) | 13.9 | 14.4 | 31.1% | 211 |
| [AS37124](https://asrank.caida.org/asns/37124) | 3.2 | 2.2 | 6.6% | 108 |
| [AS16637](https://asrank.caida.org/asns/16637) | 194.3 | 171.1 | 92.5% | 84 |
| [AS36890](https://asrank.caida.org/asns/36890) | 2.5 | 0.4 | 1.2% | 84 |
| [AS37273](https://asrank.caida.org/asns/37273) | 25.0 | 17.4 | 30.8% | 80 |
| [AS37100](https://asrank.caida.org/asns/37100) | 26.4 | 9.5 | 28.1% | 57 |
| [AS37662](https://asrank.caida.org/asns/37662) | 83.9 | 19.1 | 24.7% | 30 |
| [AS6939](https://asrank.caida.org/asns/6939) | 299.4 | 304.8 | 100.9% | 29 |
| [AS37228](https://asrank.caida.org/asns/37228) | 3.5 | 3.1 | 4.8% | 26 |

By country, **KE** contributes the most to RTT with a mean of 15.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 15.5 | 0.9 | 2,252 |
| RW | 2.1 | 0.3 | 319 |
| ZA | 2.4 | 0.0 | 244 |
| TZ | 14.3 | 1.2 | 76 |
| UG | 3.1 | 2.2 | 67 |
| FR | 11.1 | 11.5 | 53 |
| PT | 95.7 | 152.0 | 49 |
| DJ | 80.6 | 82.5 | 16 |

### February 2026

The single largest RTT contributor is **AS36914**, adding a mean of **9.8 ms** per traceroute (10.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 9.8 | 1.2 | 10.7% | 309 |
| [AS36926](https://asrank.caida.org/asns/36926) | 9.6 | 12.0 | 23.2% | 159 |
| [AS37124](https://asrank.caida.org/asns/37124) | 2.1 | 0.5 | 4.5% | 103 |
| [AS16637](https://asrank.caida.org/asns/16637) | 182.4 | 169.6 | 82.6% | 91 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.1 | 0.7 | 0.5% | 91 |
| [AS37273](https://asrank.caida.org/asns/37273) | 25.4 | 18.9 | 37.4% | 55 |
| [AS37228](https://asrank.caida.org/asns/37228) | 2.3 | 2.5 | 2.5% | 22 |
| [AS30990](https://asrank.caida.org/asns/30990) | 0.2 | 0.1 | 0.2% | 18 |
| [AS58453](https://asrank.caida.org/asns/58453) | 5.3 | 4.5 | 5.2% | 18 |
| [AS37100](https://asrank.caida.org/asns/37100) | 37.0 | 31.0 | 43.5% | 3 |

By country, **KE** contributes the most to RTT with a mean of 14.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 14.8 | 0.9 | 1,616 |
| RW | 1.5 | 0.4 | 267 |
| ZA | 1.5 | 0.0 | 101 |
| UG | 3.0 | 3.6 | 59 |
| ET | 0.0 | 0.0 | 18 |
| CN | 0.0 | 0.0 | 18 |
| DJ | 0.2 | 0.1 | 18 |
| TZ | 4.8 | 1.1 | 6 |

### March 2026

The single largest RTT contributor is **AS36914**, adding a mean of **6.6 ms** per traceroute (13.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 6.6 | 1.1 | 13.6% | 539 |
| [AS36926](https://asrank.caida.org/asns/36926) | 12.6 | 12.7 | 28.6% | 327 |
| [AS37124](https://asrank.caida.org/asns/37124) | 2.1 | 0.5 | 4.4% | 147 |
| [AS37273](https://asrank.caida.org/asns/37273) | 66.6 | 19.1 | 51.8% | 90 |
| [AS16637](https://asrank.caida.org/asns/16637) | 173.2 | 167.8 | 89.5% | 75 |
| [AS36890](https://asrank.caida.org/asns/36890) | 0.7 | 0.0 | 0.4% | 75 |
| [AS174](https://asrank.caida.org/asns/174) | 33.6 | 42.3 | 15.0% | 28 |
| [AS30844](https://asrank.caida.org/asns/30844) | 34.0 | 31.9 | 16.2% | 28 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1.7 | 0.6 | 0.8% | 28 |
| [AS36944](https://asrank.caida.org/asns/36944) | 8.8 | 6.2 | 32.7% | 23 |

By country, **KE** contributes the most to RTT with a mean of 11.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 11.6 | 0.9 | 2,563 |
| RW | 2.0 | 0.5 | 311 |
| UG | 2.6 | 0.5 | 128 |
| ZA | 5.2 | 0.0 | 120 |
| GB | 6.8 | 0.0 | 62 |
| PT | 5.6 | 0.6 | 57 |
| FR | 8.6 | 12.2 | 27 |
| TZ | 3.9 | 0.6 | 22 |

### April 2026

The single largest RTT contributor is **AS36914**, adding a mean of **11.2 ms** per traceroute (10.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 11.2 | 1.1 | 10.3% | 278 |
| [AS36926](https://asrank.caida.org/asns/36926) | 8.1 | 11.6 | 18.0% | 185 |
| [AS37124](https://asrank.caida.org/asns/37124) | 2.4 | 0.4 | 5.2% | 79 |
| [AS37273](https://asrank.caida.org/asns/37273) | 54.6 | 18.1 | 40.3% | 49 |
| [AS16637](https://asrank.caida.org/asns/16637) | 163.8 | 165.6 | 84.5% | 43 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.5 | 0.9 | 0.8% | 27 |
| [AS37228](https://asrank.caida.org/asns/37228) | 9.1 | 9.0 | 7.2% | 20 |
| [AS30990](https://asrank.caida.org/asns/30990) | 1.2 | 0.0 | 0.4% | 17 |
| [AS58453](https://asrank.caida.org/asns/58453) | 24.2 | 4.5 | 27.0% | 17 |
| [AS30844](https://asrank.caida.org/asns/30844) | 33.4 | 34.4 | 13.4% | 13 |

By country, **KE** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 11.8 | 0.8 | 1,410 |
| RW | 2.5 | 0.4 | 169 |
| PT | 5.6 | 0.4 | 39 |
| DJ | 0.6 | 0.0 | 34 |
| ZA | 5.0 | 1.9 | 32 |
| CN | 21.0 | 0.0 | 17 |
| UG | 0.5 | 0.0 | 14 |
| ES | 10.2 | 11.4 | 13 |

### May 2026

The single largest RTT contributor is **AS36914**, adding a mean of **3.8 ms** per traceroute (3.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 3.8 | 0.9 | 3.8% | 805 |
| [AS36926](https://asrank.caida.org/asns/36926) | 48.4 | 26.2 | 40.6% | 340 |
| [AS16637](https://asrank.caida.org/asns/16637) | 167.6 | 165.1 | 81.1% | 208 |
| [AS37100](https://asrank.caida.org/asns/37100) | 99.1 | 83.4 | 94.4% | 193 |
| [AS36890](https://asrank.caida.org/asns/36890) | 2.9 | 0.6 | 1.3% | 183 |
| [AS37124](https://asrank.caida.org/asns/37124) | 2.5 | 0.3 | 2.1% | 129 |
| [AS30844](https://asrank.caida.org/asns/30844) | 39.4 | 37.4 | 29.5% | 129 |
| [AS37006](https://asrank.caida.org/asns/37006) | 5.6 | 8.8 | 4.1% | 126 |
| [AS37228](https://asrank.caida.org/asns/37228) | 10.1 | 9.3 | 16.3% | 94 |
| [AS327996](https://asrank.caida.org/asns/327996) | 3.3 | 0.5 | 2.8% | 94 |

By country, **KE** contributes the most to RTT with a mean of 16.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 16.1 | 0.5 | 5,118 |
| RW | 2.8 | 0.3 | 893 |
| ZA | 6.5 | 0.1 | 779 |
| TZ | 5.0 | 0.3 | 276 |
| MG | 7.5 | 0.5 | 104 |
| PT | 8.8 | 4.2 | 96 |
| UG | 0.5 | 0.0 | 72 |
| ES | 17.5 | 13.0 | 32 |

### June 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.5 ms** per traceroute (2.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.5 | 0.9 | 2.6% | 816 |
| [AS36926](https://asrank.caida.org/asns/36926) | 131.3 | 31.9 | 95.4% | 346 |
| [AS37100](https://asrank.caida.org/asns/37100) | 109.6 | 127.9 | 111.5% | 318 |
| [AS37124](https://asrank.caida.org/asns/37124) | 2.6 | 0.7 | 2.2% | 169 |
| [AS327996](https://asrank.caida.org/asns/327996) | 2.8 | 0.0 | 2.4% | 164 |
| [AS30844](https://asrank.caida.org/asns/30844) | 260.6 | 38.2 | 212.5% | 162 |
| [AS37006](https://asrank.caida.org/asns/37006) | 6.6 | 8.1 | 5.8% | 160 |
| [AS16637](https://asrank.caida.org/asns/16637) | 158.8 | 163.1 | 82.0% | 159 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.8 | 0.0 | 1.0% | 159 |
| [AS37662](https://asrank.caida.org/asns/37662) | 6.2 | 3.3 | 5.8% | 152 |

By country, **KE** contributes the most to RTT with a mean of 73.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 73.6 | 0.4 | 5,042 |
| ZA | 6.4 | 0.4 | 1,286 |
| RW | 2.9 | 0.4 | 936 |
| TZ | 31.7 | 0.4 | 679 |
| MG | 7.5 | 0.4 | 261 |
| UG | 2.3 | 0.0 | 104 |
| US | 29.2 | 29.6 | 21 |
| MU | 4.7 | 1.7 | 8 |

### July 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.8 ms** per traceroute (3.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.8 | 0.8 | 3.1% | 917 |
| [AS36926](https://asrank.caida.org/asns/36926) | 27.6 | 27.3 | 51.3% | 399 |
| [AS37100](https://asrank.caida.org/asns/37100) | 80.0 | 38.3 | 86.3% | 340 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.5 | 0.0 | 0.7% | 189 |
| [AS16637](https://asrank.caida.org/asns/16637) | 164.9 | 164.9 | 78.7% | 189 |
| [AS37124](https://asrank.caida.org/asns/37124) | 1.6 | 0.1 | 2.1% | 168 |
| [AS30844](https://asrank.caida.org/asns/30844) | 43.5 | 37.1 | 35.6% | 97 |
| [AS37006](https://asrank.caida.org/asns/37006) | 5.7 | 8.2 | 4.9% | 94 |
| [AS37662](https://asrank.caida.org/asns/37662) | 2.8 | 1.9 | 2.4% | 85 |
| [AS37228](https://asrank.caida.org/asns/37228) | 9.0 | 8.7 | 15.3% | 80 |

By country, **KE** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 11.9 | 0.4 | 4,950 |
| ZA | 5.5 | 0.3 | 965 |
| RW | 2.1 | 0.0 | 872 |
| TZ | 30.6 | 2.6 | 668 |
| MG | 9.3 | 0.5 | 190 |
| UG | 2.4 | 0.0 | 101 |
| US | 19.6 | 25.0 | 13 |
| MU | 6.2 | 6.2 | 1 |

### August 2026

The single largest RTT contributor is **AS36914**, adding a mean of **1.0 ms** per traceroute (2.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 1.0 | 0.5 | 2.4% | 1,014 |
| [AS36926](https://asrank.caida.org/asns/36926) | 0.3 | 0.3 | 0.5% | 369 |
| [AS37100](https://asrank.caida.org/asns/37100) | 18.3 | 9.5 | 24.9% | 207 |
| [AS36890](https://asrank.caida.org/asns/36890) | 11.7 | 4.3 | 5.6% | 165 |
| [AS16637](https://asrank.caida.org/asns/16637) | 7.7 | 7.1 | 3.8% | 161 |
| [AS37124](https://asrank.caida.org/asns/37124) | 28.6 | 27.5 | 50.3% | 133 |
| [AS37273](https://asrank.caida.org/asns/37273) | 24.1 | 23.7 | 40.4% | 131 |
| [AS36944](https://asrank.caida.org/asns/36944) | 16.4 | 14.6 | 79.5% | 122 |
| [AS327707](https://asrank.caida.org/asns/327707) | 0.9 | 0.0 | 2.1% | 118 |
| [AS37228](https://asrank.caida.org/asns/37228) | 22.3 | 21.9 | 45.4% | 66 |

By country, **KE** contributes the most to RTT with a mean of 52.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 52.2 | 0.5 | 3,876 |
| RW | 7.9 | 2.1 | 1,055 |
| ZA | 19.4 | 4.4 | 338 |
| TZ | 0.9 | 0.1 | 297 |
| MG | 3.5 | 0.4 | 174 |
| UG | 6.6 | 6.6 | 156 |
| PT | 9.1 | 4.4 | 66 |
| GB | 169.1 | 167.3 | 22 |

### September 2026

The single largest RTT contributor is **AS36914**, adding a mean of **3.8 ms** per traceroute (14.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 3.8 | 0.6 | 14.6% | 1,168 |
| [AS36926](https://asrank.caida.org/asns/36926) | 16.1 | 0.4 | 40.6% | 270 |
| [AS37100](https://asrank.caida.org/asns/37100) | 30.8 | 26.9 | 48.0% | 257 |
| [AS36944](https://asrank.caida.org/asns/36944) | 16.8 | 13.6 | 61.6% | 229 |
| [AS37273](https://asrank.caida.org/asns/37273) | 27.3 | 19.7 | 52.5% | 200 |
| [AS36890](https://asrank.caida.org/asns/36890) | 14.1 | 1.4 | 6.0% | 172 |
| [AS37228](https://asrank.caida.org/asns/37228) | 12.2 | 12.0 | 23.3% | 169 |
| [AS16637](https://asrank.caida.org/asns/16637) | 57.8 | 7.3 | 26.2% | 167 |
| [AS37124](https://asrank.caida.org/asns/37124) | 15.1 | 11.3 | 23.6% | 137 |
| [AS37054](https://asrank.caida.org/asns/37054) | 47.0 | 45.9 | 32.2% | 69 |

By country, **KE** contributes the most to RTT with a mean of 59.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 59.6 | 0.5 | 5,020 |
| RW | 8.1 | 1.0 | 1,032 |
| ZA | 12.9 | 2.4 | 354 |
| MG | 6.0 | 0.4 | 289 |
| TZ | 4.4 | 0.4 | 255 |
| UG | 6.1 | 5.4 | 233 |
| US | 12.6 | 0.3 | 31 |
| PT | 13.4 | 4.7 | 14 |

### October 2026

The single largest RTT contributor is **AS36914**, adding a mean of **7.5 ms** per traceroute (25.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 7.5 | 6.0 | 25.9% | 1,199 |
| [AS37273](https://asrank.caida.org/asns/37273) | 26.0 | 20.1 | 43.6% | 307 |
| [AS36926](https://asrank.caida.org/asns/36926) | 25.2 | 28.2 | 49.2% | 244 |
| [AS36944](https://asrank.caida.org/asns/36944) | 15.5 | 6.1 | 40.5% | 195 |
| [AS16637](https://asrank.caida.org/asns/16637) | 162.7 | 178.3 | 88.4% | 191 |
| [AS36890](https://asrank.caida.org/asns/36890) | 14.6 | 2.6 | 7.1% | 135 |
| [AS37100](https://asrank.caida.org/asns/37100) | 47.8 | 35.2 | 68.1% | 109 |
| [AS37228](https://asrank.caida.org/asns/37228) | 5.8 | 0.3 | 12.4% | 72 |
| [AS37054](https://asrank.caida.org/asns/37054) | 49.5 | 46.4 | 32.3% | 66 |
| [AS37124](https://asrank.caida.org/asns/37124) | 4.4 | 0.1 | 5.6% | 58 |

By country, **KE** contributes the most to RTT with a mean of 24.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 24.2 | 0.8 | 4,934 |
| UG | 5.2 | 4.9 | 1,047 |
| RW | 6.1 | 0.1 | 478 |
| ZA | 14.8 | 0.7 | 363 |
| MG | 8.1 | 0.5 | 289 |
| TZ | 5.7 | 0.8 | 72 |
| US | 17.6 | 24.6 | 31 |
| FR | 11.0 | 7.5 | 12 |

### November 2026

The single largest RTT contributor is **AS36914**, adding a mean of **1.8 ms** per traceroute (5.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 1.8 | 0.8 | 5.1% | 1,061 |
| [AS37273](https://asrank.caida.org/asns/37273) | 20.0 | 21.1 | 30.5% | 329 |
| [AS36944](https://asrank.caida.org/asns/36944) | 19.3 | 14.5 | 70.0% | 230 |
| [AS36926](https://asrank.caida.org/asns/36926) | 0.2 | 0.3 | 0.4% | 199 |
| [AS16637](https://asrank.caida.org/asns/16637) | 25.1 | 6.7 | 29.1% | 170 |
| [AS37228](https://asrank.caida.org/asns/37228) | 9.4 | 2.4 | 15.5% | 147 |
| [AS37100](https://asrank.caida.org/asns/37100) | 30.0 | 12.8 | 49.5% | 142 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1217.0 | 20.0 | 3146.6% | 123 |
| [AS30844](https://asrank.caida.org/asns/30844) | 165.1 | 170.5 | 89.9% | 107 |
| [AS37124](https://asrank.caida.org/asns/37124) | 27.9 | 28.8 | 48.0% | 96 |

By country, **KE** contributes the most to RTT with a mean of 40.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 40.5 | 0.5 | 3,913 |
| RW | 15.1 | 3.1 | 1,235 |
| UG | 6.1 | 5.3 | 833 |
| ZA | 24.0 | 4.4 | 308 |
| MG | 3.6 | 0.4 | 164 |
| GB | 83.0 | 122.4 | 152 |
| TZ | 3.4 | 0.1 | 139 |
| FR | 12.3 | 0.7 | 88 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| mpm02 | 11.8% | 5.5% | -6.3pp |
| nbo01 | 88.2% | 94.5% | +6.3pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 6.0 | 6.8 | +0.9 |
| **AS Path Length** (mean) | 1.9 | 2.2 | +0.3 |
| **Geo Distance** (mean) | 2586.0 km | 4284.0 km | +1698.0 km |
| **Countries Traversed** (mean) | 2.2 | 2.3 | +0.2 |

### IXP Crossing

- **January 2025:** 20.1% (585 / 2,907)
- **February 2025:** 42.4% (2,955 / 6,970)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| AMS-IX | -- | 4 | NL |
| CINX:_CINX_Peering | 1 | -- | ZA |
| KIXP_-_Mombasa_icolo:_Main | 158 | 2,197 | KE |
| KIXP_-_Nairobi | 84 | 337 | KE |
| NAPAfrica_IX_Cape_Town | 1 | 31 | ZA |
| NAPAfrica_IX_Durban | 5 | 18 | ZA |
| NAPAfrica_IX_Johannesburg:_Peering | 336 | 368 | ZA |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 2,907 | 6,970 |
| Unique transit ASNs | 11 | 12 |
| HHI | 0.366 | 0.290 |
| Top-1 share | 46.6% | 33.1% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| 200–1,000 km | 0.0801 | 0.1004 | 2,261 | 3,936 |
| 1,000–5,000 km | 0.0760 | 0.0504 | 241 | 367 |
| $>5{,}000$ km | 0.0135 | 0.0105 | 405 | 2,667 |
