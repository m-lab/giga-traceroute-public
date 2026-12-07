# Congo School Traceroute Analysis Results

**Country:** Congo (CG)  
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
| School measurements | 38 | 89 | 79 | 32 | 136 | 54 | 29 | 0 | 6 | 83 | 20 | 16 | 85 | 33 | 4 | 5 | 0 | 0 | 15 | 3 | 12 | 53 | 1 |
| …with a usable traceroute | 38 (100.0%) | 89 (100.0%) | 79 (100.0%) | 32 (100.0%) | 136 (100.0%) | 54 (100.0%) | 29 (100.0%) | 0 | 6 (100.0%) | 83 (100.0%) | 20 (100.0%) | 16 (100.0%) | 85 (100.0%) | 33 (100.0%) | 4 (100.0%) | 5 (100.0%) | 0 | 0 | 15 (100.0%) | 3 (100.0%) | 12 (100.0%) | 53 (100.0%) | 1 (100.0%) |
| Total rows | 38 | 89 | 79 | 32 | 136 | 54 | 29 | 0 | 6 | 83 | 20 | 16 | 85 | 33 | 4 | 5 | 0 | 0 | 15 | 3 | 12 | 53 | 1 |
| Unique school IPs | 9 | 14 | 13 | 8 | 16 | 8 | 5 | 0 | 3 | 26 | 5 | 6 | 17 | 11 | 2 | 3 | 0 | 0 | 2 | 1 | 4 | 15 | 1 |
| …not run by the Giga Meter app | 38 | 89 | 79 | 32 | 136 | 54 | 29 | 0 | 6 | 83 | 20 | 16 | 85 | 33 | 4 | 5 | 0 | 0 | 13 | 3 | 12 | 29 | 1 |
| Date range | 2025-01-26 to 2025-01-29 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-03 to 2025-04-30 | 2025-05-05 to 2025-05-28 | 2025-06-03 to 2025-06-30 | 2025-07-01 to 2025-07-30 | nan to nan | 2025-09-27 to 2025-09-30 | 2025-10-01 to 2025-10-29 | 2025-11-01 to 2025-11-29 | 2025-12-01 to 2025-12-20 | 2026-01-05 to 2026-01-30 | 2026-02-02 to 2026-02-28 | 2026-03-07 to 2026-03-10 | 2026-04-02 to 2026-04-07 | nan to nan | nan to nan | 2026-07-01 to 2026-07-17 | 2026-08-05 to 2026-08-05 | 2026-09-08 to 2026-09-27 | 2026-10-01 to 2026-10-30 | 2026-11-07 to 2026-11-07 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2025-07. Schools that changed address since then are not counted.

> **May 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-05, so this period is filtered with the IPs listed through 2026-04. Schools that changed address since then are not counted.

> **August 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-08, so this period is filtered with the IPs listed through 2026-07. Schools that changed address since then are not counted.

> **November 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-11, so this period is filtered with the IPs listed through 2026-10. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| los02 | 38 | 89 | 79 | 32 | 136 | 54 | 29 | -- | 6 | 83 | 20 | 16 | 84 | 33 | 4 | 5 | -- | -- | 14 | 2 | 12 | 53 | 1 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | -- | 100.0% | 100.0% | 100.0% | 100.0% | 98.8% | 100.0% | 100.0% | 100.0% | -- | -- | 93.3% | 66.7% | 100.0% | 100.0% | 100.0% |
| nbo01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% | 0.0% | -- | -- | 6.7% | 33.3% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 38 | 9 | 89 | 14 | 79 | 13 | 32 | 8 | 136 | 16 | 54 | 8 | 29 | 5 | -- | -- | 6 | 3 | 83 | 26 | 20 | 5 | 16 | 6 | 85 | 17 | 33 | 11 | 4 | 2 | 5 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | 12 | 4 | 52 | 14 | 1 | 1 |
| [AS37463](https://asrank.caida.org/asns/37463) | MTN CONGO | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 2 | 3 | 1 | -- | -- | 1 | 1 | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 6 autonomous systems connected by 7 observed edges, built from 38 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 13 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 7 | 38 |
| AS-city | 13 | 16 | 38 |
- IXP nodes in AS-city graph: **1**

### February 2025

The AS-level graph for this period contains 7 autonomous systems connected by 10 observed edges, built from 89 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 22 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 10 | 89 |
| AS-city | 22 | 31 | 89 |
- IXP nodes in AS-city graph: **1**

### March 2025

The AS-level graph for this period contains 5 autonomous systems connected by 5 observed edges, built from 79 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 13 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 5 | 79 |
| AS-city | 13 | 14 | 79 |
- IXP nodes in AS-city graph: **1**

### April 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 32 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 9 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 32 |
| AS-city | 9 | 8 | 32 |
- IXP nodes in AS-city graph: **1**

### May 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 136 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 9 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 136 |
| AS-city | 9 | 8 | 136 |
- IXP nodes in AS-city graph: **1**

### June 2025

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 54 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 11 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 54 |
| AS-city | 11 | 11 | 54 |
- IXP nodes in AS-city graph: **2**

### July 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 29 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 8 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 29 |
| AS-city | 8 | 8 | 29 |
- IXP nodes in AS-city graph: **2**

### August 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 4 autonomous systems connected by 4 observed edges, built from 6 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 4 | 6 |
| AS-city | 8 | 8 | 6 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 9 autonomous systems connected by 13 observed edges, built from 83 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 23 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 13 | 83 |
| AS-city | 23 | 29 | 83 |
- IXP nodes in AS-city graph: **1**

### November 2025

The AS-level graph for this period contains 4 autonomous systems connected by 4 observed edges, built from 20 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 10 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 4 | 20 |
| AS-city | 10 | 10 | 20 |
- IXP nodes in AS-city graph: **1**

### December 2025

The AS-level graph for this period contains 5 autonomous systems connected by 6 observed edges, built from 16 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 9 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 6 | 16 |
| AS-city | 9 | 10 | 16 |
- IXP nodes in AS-city graph: **1**

### January 2026

The AS-level graph for this period contains 16 autonomous systems connected by 27 observed edges, built from 85 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 50 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 27 | 85 |
| AS-city | 50 | 71 | 85 |
- IXP nodes in AS-city graph: **4**

### February 2026

The AS-level graph for this period contains 12 autonomous systems connected by 16 observed edges, built from 33 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 37 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 16 | 33 |
| AS-city | 37 | 52 | 33 |
- IXP nodes in AS-city graph: **3**

### March 2026

The AS-level graph for this period contains 7 autonomous systems connected by 8 observed edges, built from 4 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 14 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 8 | 4 |
| AS-city | 14 | 16 | 4 |
- IXP nodes in AS-city graph: **2**

### April 2026

The AS-level graph for this period contains 5 autonomous systems connected by 5 observed edges, built from 5 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 10 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 5 | 5 |
| AS-city | 10 | 11 | 5 |
- IXP nodes in AS-city graph: **1**

### May 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### June 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 1 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 17 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 1 |
| AS-city | 17 | 16 | 15 |
- IXP nodes in AS-city graph: **1**

### August 2026

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 1 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 11 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 1 |
| AS-city | 11 | 12 | 1 |
- IXP nodes in AS-city graph: **1**

### September 2026

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 12 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 12 |
| AS-city | 10 | 11 | 12 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 52 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 52 |
| AS-city | 10 | 14 | 52 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 1 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 1 |
| AS-city | 9 | 8 | 1 |
- IXP nodes in AS-city graph: **0**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **13.5 IP hops** and cross **3.7 autonomous systems** on average. The mean geographic path distance is 18,762 km (median 11,398 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.5 / 12.0 | 13.5 / 12.0 |
| **AS Path Length** | 3.7 / 3.0 | 3.7 / 3.0 |
| **Geographic Distance (km)** | 18762.2 / 11397.9 | 18762.2 / 11397.9 |
| **Countries Traversed** | 3.1 / 2.0 | 3.1 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **14.5 IP hops** and cross **3.9 autonomous systems** on average. The mean geographic path distance is 21,805 km (median 19,364 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.5 / 12.0 | 14.5 / 12.0 |
| **AS Path Length** | 3.9 / 3.0 | 3.9 / 3.0 |
| **Geographic Distance (km)** | 21804.6 / 19364.4 | 21804.6 / 19364.4 |
| **Countries Traversed** | 3.6 / 3.0 | 3.6 / 3.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **13.4 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 11,727 km (median 11,398 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.4 / 12.0 | 13.4 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 11726.6 / 11397.9 | 11726.6 / 11397.9 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **12.0 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 10,978 km (median 10,787 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.0 / 12.0 | 12.0 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 10977.8 / 10786.9 | 10977.8 / 10786.9 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **12.4 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 10,917 km (median 10,787 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.4 / 12.0 | 12.4 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 10917.2 / 10786.9 | 10917.2 / 10786.9 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **12.1 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 15,499 km (median 10,787 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.1 / 12.0 | 12.1 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 15498.9 / 10786.9 | 15498.9 / 10786.9 |
| **Countries Traversed** | 2.8 / 2.0 | 2.8 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **11.9 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 23,633 km (median 25,180 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.9 / 12.0 | 11.9 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 23633.2 / 25179.9 | 23633.2 / 25179.9 |
| **Countries Traversed** | 3.7 / 4.0 | 3.7 / 4.0 |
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

Across all destinations this period, traceroutes traverse a mean of **12.0 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 28,650 km (median 28,869 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.0 / 12.0 | 12.0 / 12.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 28650.3 / 28868.6 | 28650.3 / 28868.6 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 7,005 km (median 2,975 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 9.0 | 10.6 / 9.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 7005.3 / 2975.3 | 7005.3 / 2975.3 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **9.2 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 2,821 km (median 2,593 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.2 / 9.0 | 9.2 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 2820.5 / 2593.4 | 2820.5 / 2593.4 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 2,593 km (median 2,593 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 11.0 | 10.9 / 11.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 2593.4 / 2593.4 | 2593.4 / 2593.4 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **12.1 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 17,033 km (median 18,668 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.1 / 12.0 | 12.1 / 12.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 17032.6 / 18668.3 | 17032.6 / 18668.3 |
| **Countries Traversed** | 3.7 / 3.0 | 3.7 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **12.2 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 17,872 km (median 19,882 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.2 / 12.0 | 12.2 / 12.0 |
| **AS Path Length** | 2.9 / 2.0 | 2.9 / 2.0 |
| **Geographic Distance (km)** | 17872.4 / 19882.2 | 17872.4 / 19882.2 |
| **Countries Traversed** | 3.6 / 4.0 | 3.6 / 4.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **12.2 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 10,236 km (median 9,771 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.2 / 11.0 | 12.2 / 11.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 10236.3 / 9771.3 | 10236.3 / 9771.3 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **11.8 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 19,380 km (median 19,392 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.8 / 12.0 | 11.8 / 12.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 19380.5 / 19392.4 | 19380.5 / 19392.4 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### May 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### June 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **6.3 IP hops** and cross **1.1 autonomous systems** on average. The mean geographic path distance is 7,676 km (median 8,113 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.3 / 7.0 | 6.3 / 7.0 |
| **AS Path Length** | 1.1 / 1.0 | 1.1 / 1.0 |
| **Geographic Distance (km)** | 7675.7 / 8112.7 | 7675.7 / 8112.7 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 3,747 km (median 1,794 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 8.0 | 10.0 / 8.0 |
| **AS Path Length** | 1.7 / 1.0 | 1.7 / 1.0 |
| **Geographic Distance (km)** | 3747.3 / 1793.7 | 3747.3 / 1793.7 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 17,585 km (median 18,064 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 8.0 | 8.1 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 17585.4 / 18063.6 | 17585.4 / 18063.6 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 18,199 km (median 18,064 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 8.0 | 8.2 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 18199.1 / 18064.2 | 18199.1 / 18064.2 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **9.0 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 18,808 km (median 18,808 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.0 / 9.0 | 9.0 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 18808.5 / 18808.5 | 18808.5 / 18808.5 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 8 / 38 = 21.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 21.1% of tests cross at least one IXP (8 / 38)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 21.1% | 0.21 | 38 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 21.1% | 38 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (21.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 8 | GB | los02 |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 20 / 89 = 22.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 22.5% of tests cross at least one IXP (20 / 89)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 22.5% | 0.22 | 89 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 22.5% | 89 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (22.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 20 | GB | los02 |

### March 2025

A crossing rate this high ($f_{\text{IXP}} = 73 / 79 = 92.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 92.4% of tests cross at least one IXP (73 / 79)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 92.4% | 0.92 | 79 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **92.4%** | 79 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (92.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 73 | GB | los02 |

### April 2025

A crossing rate this high ($f_{\text{IXP}} = 32 / 32 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (32 / 32)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 100.0% | 1.00 | 32 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **100.0%** | 32 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 32 | GB | los02 |

### May 2025

A crossing rate this high ($f_{\text{IXP}} = 136 / 136 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (136 / 136)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 100.0% | 1.00 | 136 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **100.0%** | 136 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 136 | GB | los02 |

### June 2025

A crossing rate this high ($f_{\text{IXP}} = 54 / 54 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (54 / 54)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 100.0% | 1.00 | 54 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **100.0%** | 54 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (94.4%), [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (5.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 51 | GB | los02 |
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 3 | NG | los02 |

### July 2025

A crossing rate this high ($f_{\text{IXP}} = 29 / 29 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (29 / 29)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 100.0% | 1.00 | 29 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **100.0%** | 29 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (62.1%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (37.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 18 | GB | los02 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 11 | GB | los02 |

### August 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 6 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 6)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 0.0% | 6 | -- |

### October 2025

A crossing rate this high ($f_{\text{IXP}} = 67 / 83 = 80.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 80.7% of tests cross at least one IXP (67 / 83)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 80.7% | 0.81 | 83 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **80.7%** | 83 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (80.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 67 | NG | los02 |

### November 2025

A crossing rate this high ($f_{\text{IXP}} = 20 / 20 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (20 / 20)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 100.0% | 1.00 | 20 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **100.0%** | 20 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 20 | NG | los02 |

### December 2025

A crossing rate this high ($f_{\text{IXP}} = 16 / 16 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (16 / 16)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 100.0% | 1.00 | 16 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **100.0%** | 16 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 16 | NG | los02 |

### January 2026

With a crossing rate of $f_{\text{IXP}} = 46 / 85 = 54.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 54.1% of tests cross at least one IXP (46 / 85)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 53.6% | 0.54 | 84 |
| nbo01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **54.1%** | 85 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (42.4%), [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (9.4%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.2%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (1.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 36 | ZA | los02 |
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 8 | NG | los02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | los02 |

### February 2026

With a crossing rate of $f_{\text{IXP}} = 14 / 33 = 42.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 42.4% of tests cross at least one IXP (14 / 33)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 42.4% | 0.42 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 42.4% | 33 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (27.3%), [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (12.1%), [Equinix Miami](https://www.peeringdb.com/search?q=Equinix%20Miami) (3.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 9 | ZA | los02 |
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 4 | NG | los02 |
| [Equinix Miami](https://www.peeringdb.com/search?q=Equinix%20Miami) | 1 | US | los02 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 3 / 4 = 75.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 75.0% of tests cross at least one IXP (3 / 4)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 75.0% | 0.75 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **75.0%** | 4 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (50.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (25.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 2 | NG | los02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | los02 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 4 / 5 = 80.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 80.0% of tests cross at least one IXP (4 / 5)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 80.0% | 0.80 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | **80.0%** | 5 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (80.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 4 | ZA | los02 |

### May 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### June 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### July 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 15 = 6.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 6.7% of tests cross at least one IXP (1 / 15)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 14 |
| nbo01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37463](https://asrank.caida.org/asns/37463) | MTN CONGO | 6.7% | 15 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | nbo01 |

### August 2026

With a crossing rate of $f_{\text{IXP}} = 1 / 3 = 33.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 33.3% of tests cross at least one IXP (1 / 3)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 2 |
| nbo01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37463](https://asrank.caida.org/asns/37463) | MTN CONGO | 33.3% | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (33.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | nbo01 |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 12 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 12)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 12 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 0.0% | 12 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 53 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 53)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 53 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37463](https://asrank.caida.org/asns/37463) | MTN CONGO | 0.0% | 1 | -- |
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 0.0% | 52 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 1 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | Airtel Congo S.A | 0.0% | 1 | -- |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 38 |
| SG | 34.2% | 13 |
| UK | 34.2% | 13 |
| US | 2.6% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 38 |
| US | 78.9% **DOMINANT** | 30 |
| IN | 55.3% **DOMINANT** | 21 |

### February 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 89 |
| SG | 47.2% | 42 |
| UK | 47.2% | 42 |
| HK | 4.5% | 4 |
| ZA | 3.4% | 3 |
| MY | 3.4% | 3 |
| JP | 3.4% | 3 |
| PT | 2.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 89 |
| US | 77.5% **DOMINANT** | 69 |
| IN | 60.7% **DOMINANT** | 54 |

### March 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 79 |
| ZA | 7.6% | 6 |
| PT | 3.8% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 79 |
| IN | 92.4% **DOMINANT** | 73 |
| US | 7.6% | 6 |

### April 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 32 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IN | 100.0% **DOMINANT** | 32 |
| ZA | 100.0% **DOMINANT** | 32 |

### May 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 136 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IN | 100.0% **DOMINANT** | 136 |
| ZA | 100.0% **DOMINANT** | 136 |

### June 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 94.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 94.4% **DOMINANT** | 51 |
| IN | 37.0% | 20 |
| AO | 5.6% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IN | 94.4% **DOMINANT** | 51 |
| ZA | 94.4% **DOMINANT** | 51 |
| AO | 5.6% | 3 |

### July 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 29 |
| IN | 93.1% **DOMINANT** | 27 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IN | 100.0% **DOMINANT** | 29 |
| ZA | 100.0% **DOMINANT** | 29 |

### August 2025


### September 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 6 |
| ZA | 100.0% **DOMINANT** | 6 |
| FR | 100.0% **DOMINANT** | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 6 |
| FR | 83.3% **DOMINANT** | 5 |

### October 2025

By IP geolocation, **AO** is the dominant transit country, appearing in 80.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 80.7% **DOMINANT** | 67 |
| ZA | 27.7% | 23 |
| GB | 19.3% | 16 |
| KE | 15.7% | 13 |
| PT | 14.5% | 12 |
| FR | 4.8% | 4 |
| IT | 1.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 80.7% **DOMINANT** | 67 |
| ZA | 19.3% | 16 |
| MU | 15.7% | 13 |
| US | 14.5% | 12 |
| FR | 4.8% | 4 |

### November 2025

By IP geolocation, **AO** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 100.0% **DOMINANT** | 20 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 100.0% **DOMINANT** | 20 |

### December 2025

By IP geolocation, **AO** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 100.0% **DOMINANT** | 16 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 100.0% **DOMINANT** | 16 |

### January 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 89.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 89.4% **DOMINANT** | 76 |
| ZA | 77.6% **DOMINANT** | 66 |
| NL | 24.7% | 21 |
| AO | 12.9% | 11 |
| US | 4.7% | 4 |
| FR | 3.5% | 3 |
| PT | 2.4% | 2 |
| IN | 2.4% | 2 |
| CZ | 1.2% | 1 |
| DE | 1.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 89.4% **DOMINANT** | 76 |
| US | 78.8% **DOMINANT** | 67 |
| RW | 42.4% | 36 |
| MU | 30.6% | 26 |
| AO | 9.4% | 8 |
| IN | 2.4% | 2 |

### February 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 87.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 87.9% **DOMINANT** | 29 |
| ZA | 84.8% **DOMINANT** | 28 |
| AO | 15.2% | 5 |
| US | 3.0% | 1 |
| FR | 3.0% | 1 |
| PT | 3.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 87.9% **DOMINANT** | 29 |
| US | 33.3% | 11 |
| RW | 27.3% | 9 |
| AO | 12.1% | 4 |
| MU | 6.1% | 2 |

### March 2026

By IP geolocation, **AO** is the most common transit country (50.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 50.0% | 2 |
| GB | 50.0% | 2 |
| ZA | 50.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AO | 50.0% | 2 |
| ZA | 50.0% | 2 |
| US | 50.0% | 2 |
| RW | 25.0% | 1 |

### April 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 5 |
| ZA | 100.0% **DOMINANT** | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 5 |
| US | 100.0% **DOMINANT** | 5 |
| RW | 80.0% **DOMINANT** | 4 |

### May 2026


### June 2026


### July 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 80.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 80.0% **DOMINANT** | 12 |
| NL | 6.7% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 6.7% | 1 |
| ZA | 6.7% | 1 |

### August 2026

By IP geolocation, **ZA** is the most common transit country (33.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 33.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 33.3% | 1 |
| ZA | 33.3% | 1 |

### September 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 12 |
| ZA | 91.7% **DOMINANT** | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 12 |
| US | 100.0% **DOMINANT** | 12 |

### October 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 98.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 98.1% **DOMINANT** | 52 |
| ZA | 96.2% **DOMINANT** | 51 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.1% **DOMINANT** | 52 |
| US | 98.1% **DOMINANT** | 52 |

### November 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 1 |
| ZA | 100.0% **DOMINANT** | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 1 |
| US | 100.0% **DOMINANT** | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from CG is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

38 of 38 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> NG` | 65.8% | 25 |
| `CG -> GB -> SG -> UK -> NG` | 31.6% | 12 |
| `CG -> GB -> SG -> US -> UK -> NG` | 2.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → GB | 100.0% | 38 |
| GB → NG | 65.8% | 25 |
| GB → SG | 34.2% | 13 |
| UK → NG | 34.2% | 13 |
| SG → UK | 31.6% | 12 |
| SG → US | 2.6% | 1 |
| US → UK | 2.6% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 38 | 1 | CG (100%) *(first hop)* | -- |
| NG | 38 | 2 | GB (66%) | GB |
| SG | 13 | 1 | GB (100%) **gated** | GB |
| UK | 13 | 2 | SG (92%) **gated** | GB, SG |
| US | 1 | 1 | SG (100%) **gated** | GB, SG |

Gated relationships found: **SG** behind **GB** (100%), **UK** behind **SG** (92%), **US** behind **SG** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

89 of 89 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> NG` | 49.4% | 44 |
| `CG -> GB -> SG -> UK -> NG` | 39.3% | 35 |
| `CG -> GB -> SG -> HK -> UK -> NG` | 4.5% | 4 |
| `CG -> GB -> SG -> MY -> JP -> UK -> NG` | 3.4% | 3 |
| `CG -> ZA -> PT -> GB -> NG` | 2.2% | 2 |
| `CG -> ZA -> GB -> NG` | 1.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → GB | 96.6% | 86 |
| GB → NG | 52.8% | 47 |
| GB → SG | 47.2% | 42 |
| UK → NG | 47.2% | 42 |
| SG → UK | 39.3% | 35 |
| SG → HK | 4.5% | 4 |
| HK → UK | 4.5% | 4 |
| CG → ZA | 3.4% | 3 |
| SG → MY | 3.4% | 3 |
| MY → JP | 3.4% | 3 |
| JP → UK | 3.4% | 3 |
| ZA → PT | 2.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 89 | 3 | CG (97%) *(first hop)* | -- |
| NG | 89 | 2 | GB (53%) | GB |
| SG | 42 | 1 | GB (100%) **gated** | GB |
| UK | 42 | 3 | SG (83%) **gated** | GB, SG |
| HK | 4 | 1 | SG (100%) **gated** | GB, SG |
| ZA | 3 | 1 | CG (100%) *(first hop)* | -- |
| MY | 3 | 1 | SG (100%) **gated** | GB, SG |
| JP | 3 | 1 | MY (100%) **gated** | GB, MY, SG |
| PT | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **SG** behind **GB** (100%), **UK** behind **SG** (83%), **HK** behind **SG** (100%), **MY** behind **SG** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

79 of 79 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> NG` | 92.4% | 73 |
| `CG -> ZA -> PT -> GB -> NG` | 3.8% | 3 |
| `CG -> ZA -> GB -> NG` | 3.8% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GB → NG | 100.0% | 79 |
| CG → GB | 92.4% | 73 |
| CG → ZA | 7.6% | 6 |
| ZA → PT | 3.8% | 3 |
| PT → GB | 3.8% | 3 |
| ZA → GB | 3.8% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 79 | 3 | CG (92%) *(first hop)* | -- |
| NG | 79 | 1 | GB (100%) **gated** | GB |
| ZA | 6 | 1 | CG (100%) *(first hop)* | -- |
| PT | 3 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **NG** behind **GB** (100%), **PT** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

32 of 32 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> NG` | 100.0% | 32 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → GB | 100.0% | 32 |
| GB → NG | 100.0% | 32 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 32 | 1 | CG (100%) *(first hop)* | -- |
| NG | 32 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

136 of 136 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> NG` | 100.0% | 136 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → GB | 100.0% | 136 |
| GB → NG | 100.0% | 136 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 136 | 1 | CG (100%) *(first hop)* | -- |
| NG | 136 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

54 of 54 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> NG` | 57.4% | 31 |
| `CG -> GB -> IN -> NG` | 37.0% | 20 |
| `CG -> AO -> NG` | 5.6% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → GB | 94.4% | 51 |
| GB → NG | 57.4% | 31 |
| GB → IN | 37.0% | 20 |
| IN → NG | 37.0% | 20 |
| CG → AO | 5.6% | 3 |
| AO → NG | 5.6% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 54 | 3 | GB (57%) | -- |
| GB | 51 | 1 | CG (100%) *(first hop)* | -- |
| IN | 20 | 1 | GB (100%) **gated** | GB |
| AO | 3 | 1 | CG (100%) *(first hop)* | -- |

Gated relationships found: **IN** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

29 of 29 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> GB -> IN -> NG` | 79.3% | 23 |
| `CG -> IN -> GB -> NG` | 13.8% | 4 |
| `CG -> GB -> NG` | 6.9% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → GB | 86.2% | 25 |
| GB → IN | 79.3% | 23 |
| IN → NG | 79.3% | 23 |
| GB → NG | 20.7% | 6 |
| CG → IN | 13.8% | 4 |
| IN → GB | 13.8% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 29 | 2 | CG (86%) *(first hop)* | -- |
| NG | 29 | 2 | IN (79%) | GB |
| IN | 27 | 2 | GB (85%) **gated** | -- |

Gated relationships found: **IN** behind **GB** (85%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

6 of 6 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> FR -> ZA -> GB -> NG` | 100.0% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → FR | 100.0% | 6 |
| FR → ZA | 100.0% | 6 |
| ZA → GB | 100.0% | 6 |
| GB → NG | 100.0% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 6 | 1 | CG (100%) *(first hop)* | -- |
| ZA | 6 | 1 | FR (100%) **gated** | FR |
| GB | 6 | 1 | ZA (100%) **gated** | FR, ZA |
| NG | 6 | 1 | GB (100%) **gated** | FR, GB, ZA |

Gated relationships found: **ZA** behind **FR** (100%), **GB** behind **ZA** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

83 of 83 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> AO -> NG` | 72.3% | 60 |
| `CG -> ZA -> KE -> PT -> GB -> NG` | 14.5% | 12 |
| `CG -> AO -> ZA -> NG` | 8.4% | 7 |
| `CG -> FR -> ZA -> GB -> NG` | 3.6% | 3 |
| `CG -> ZA -> KE -> FR -> IT -> GB -> NG` | 1.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → AO | 80.7% | 67 |
| AO → NG | 72.3% | 60 |
| GB → NG | 19.3% | 16 |
| CG → ZA | 15.7% | 13 |
| ZA → KE | 15.7% | 13 |
| KE → PT | 14.5% | 12 |
| PT → GB | 14.5% | 12 |
| AO → ZA | 8.4% | 7 |
| ZA → NG | 8.4% | 7 |
| CG → FR | 3.6% | 3 |
| FR → ZA | 3.6% | 3 |
| ZA → GB | 3.6% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 83 | 3 | AO (72%) | -- |
| AO | 67 | 1 | CG (100%) *(first hop)* | -- |
| ZA | 23 | 3 | CG (57%) *(first hop)* | -- |
| GB | 16 | 3 | PT (75%) | ZA |
| KE | 13 | 1 | ZA (100%) **gated** | ZA |
| PT | 12 | 1 | KE (100%) **gated** | KE, ZA |
| FR | 4 | 2 | CG (75%) *(first hop)* | -- |
| IT | 1 | 1 | FR (100%) **gated** | FR, KE, ZA |

Gated relationships found: **KE** behind **ZA** (100%), **PT** behind **KE** (100%), **IT** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

20 of 20 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AO**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> AO -> NG` | 100.0% | 20 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → AO | 100.0% | 20 |
| AO → NG | 100.0% | 20 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AO | 20 | 1 | CG (100%) *(first hop)* | -- |
| NG | 20 | 1 | AO (100%) **gated** | AO |

Gated relationships found: **NG** behind **AO** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

16 of 16 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AO**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> AO -> NG` | 100.0% | 16 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → AO | 100.0% | 16 |
| AO → NG | 100.0% | 16 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AO | 16 | 1 | CG (100%) *(first hop)* | -- |
| NG | 16 | 1 | AO (100%) **gated** | AO |

Gated relationships found: **NG** behind **AO** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

85 of 85 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> GB -> NG` | 50.6% | 43 |
| `CG -> ZA -> GB -> NL -> NG` | 22.4% | 19 |
| `CG -> AO -> NG` | 9.4% | 8 |
| `CG -> GB -> NG` | 5.9% | 5 |
| `CG -> AO -> US -> FR -> GB -> NG` | 3.5% | 3 |
| `CG -> ZA -> PT -> GB -> NG` | 2.4% | 2 |
| `CG -> IN -> GB -> NG` | 2.4% | 2 |
| `CG -> ZA -> NL -> GB -> NG` | 1.2% | 1 |
| `CG -> US -> DE -> CZ -> NL -> GB -> NG` | 1.2% | 1 |
| `CG -> ZA -> MU -> KE` | 1.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → ZA | 77.6% | 66 |
| ZA → GB | 72.9% | 62 |
| GB → NG | 67.1% | 57 |
| GB → NL | 22.4% | 19 |
| NL → NG | 22.4% | 19 |
| CG → AO | 12.9% | 11 |
| AO → NG | 9.4% | 8 |
| CG → GB | 5.9% | 5 |
| AO → US | 3.5% | 3 |
| US → FR | 3.5% | 3 |
| FR → GB | 3.5% | 3 |
| ZA → PT | 2.4% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 84 | 3 | GB (68%) | -- |
| GB | 76 | 6 | ZA (82%) **gated** | -- |
| ZA | 66 | 1 | CG (100%) *(first hop)* | -- |
| NL | 21 | 3 | GB (90%) **gated** | -- |
| AO | 11 | 1 | CG (100%) *(first hop)* | -- |
| US | 4 | 2 | AO (75%) | -- |
| FR | 3 | 1 | US (100%) **gated** | AO, US |
| PT | 2 | 1 | ZA (100%) **gated** | ZA |
| IN | 2 | 1 | CG (100%) *(first hop)* | -- |
| DE | 1 | 1 | US (100%) **gated** | US |
| CZ | 1 | 1 | DE (100%) **gated** | DE, US |
| MU | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **GB** behind **ZA** (82%), **NL** behind **GB** (90%), **FR** behind **US** (100%), **PT** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

33 of 33 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> GB -> NG` | 81.8% | 27 |
| `CG -> AO -> NG` | 12.1% | 4 |
| `CG -> AO -> US -> GB -> NG` | 3.0% | 1 |
| `CG -> PT -> ZA -> FR -> GB -> NG` | 3.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GB → NG | 87.9% | 29 |
| CG → ZA | 81.8% | 27 |
| ZA → GB | 81.8% | 27 |
| CG → AO | 15.2% | 5 |
| AO → NG | 12.1% | 4 |
| AO → US | 3.0% | 1 |
| US → GB | 3.0% | 1 |
| CG → PT | 3.0% | 1 |
| PT → ZA | 3.0% | 1 |
| ZA → FR | 3.0% | 1 |
| FR → GB | 3.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 33 | 2 | GB (88%) **gated** | -- |
| GB | 29 | 3 | ZA (93%) **gated** | -- |
| ZA | 28 | 2 | CG (96%) *(first hop)* | -- |
| AO | 5 | 1 | CG (100%) *(first hop)* | -- |
| US | 1 | 1 | AO (100%) **gated** | AO |
| PT | 1 | 1 | CG (100%) *(first hop)* | -- |
| FR | 1 | 1 | ZA (100%) **gated** | PT, ZA |

Gated relationships found: **NG** behind **GB** (88%), **GB** behind **ZA** (93%), **US** behind **AO** (100%), **FR** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

4 of 4 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> AO -> NG` | 50.0% | 2 |
| `CG -> ZA -> GB -> NG` | 50.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → AO | 50.0% | 2 |
| AO → NG | 50.0% | 2 |
| CG → ZA | 50.0% | 2 |
| ZA → GB | 50.0% | 2 |
| GB → NG | 50.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 4 | 2 | AO (50%) | -- |
| AO | 2 | 1 | CG (100%) *(first hop)* | -- |
| ZA | 2 | 1 | CG (100%) *(first hop)* | -- |
| GB | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **GB** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

5 of 5 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> GB -> NG` | 100.0% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → ZA | 100.0% | 5 |
| ZA → GB | 100.0% | 5 |
| GB → NG | 100.0% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 5 | 1 | CG (100%) *(first hop)* | -- |
| GB | 5 | 1 | ZA (100%) **gated** | ZA |
| NG | 5 | 1 | GB (100%) **gated** | GB, ZA |

Gated relationships found: **GB** behind **ZA** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

15 of 15 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> NG` | 73.3% | 11 |
| `CG -> NG` | 20.0% | 3 |
| `CG -> ZA -> NL -> KE` | 6.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → ZA | 80.0% | 12 |
| ZA → NG | 73.3% | 11 |
| CG → NG | 20.0% | 3 |
| ZA → NL | 6.7% | 1 |
| NL → KE | 6.7% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 14 | 2 | ZA (79%) | -- |
| ZA | 12 | 1 | CG (100%) *(first hop)* | -- |
| NL | 1 | 1 | ZA (100%) **gated** | ZA |
| KE | 1 | 1 | NL (100%) **gated** | NL, ZA |

Gated relationships found: **NL** behind **ZA** (100%), **KE** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

3 of 3 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> NG` | 66.7% | 2 |
| `CG -> ZA -> KE` | 33.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → NG | 66.7% | 2 |
| CG → ZA | 33.3% | 1 |
| ZA → KE | 33.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 2 | 1 | CG (100%) *(first hop)* | -- |
| ZA | 1 | 1 | CG (100%) *(first hop)* | -- |
| KE | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **KE** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

12 of 12 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> GB -> NG` | 91.7% | 11 |
| `CG -> GB -> NG` | 8.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GB → NG | 100.0% | 12 |
| CG → ZA | 91.7% | 11 |
| ZA → GB | 91.7% | 11 |
| CG → GB | 8.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| GB | 12 | 2 | ZA (92%) **gated** | -- |
| NG | 12 | 1 | GB (100%) **gated** | GB |
| ZA | 11 | 1 | CG (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **ZA** (92%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

53 of 53 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> GB -> NG` | 94.3% | 50 |
| `CG -> GB -> NG` | 3.8% | 2 |
| `CG -> ZA -> NG` | 1.9% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GB → NG | 98.1% | 52 |
| CG → ZA | 96.2% | 51 |
| ZA → GB | 94.3% | 50 |
| CG → GB | 3.8% | 2 |
| ZA → NG | 1.9% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 53 | 2 | GB (98%) **gated** | -- |
| GB | 52 | 2 | ZA (96%) **gated** | -- |
| ZA | 51 | 1 | CG (100%) *(first hop)* | -- |

Gated relationships found: **NG** behind **GB** (98%), **GB** behind **ZA** (96%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

1 of 1 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `CG -> ZA -> GB -> NG` | 100.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| CG → ZA | 100.0% | 1 |
| ZA → GB | 100.0% | 1 |
| GB → NG | 100.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1 | 1 | CG (100%) *(first hop)* | -- |
| GB | 1 | 1 | ZA (100%) **gated** | ZA |
| NG | 1 | 1 | GB (100%) **gated** | GB, ZA |

Gated relationships found: **GB** behind **ZA** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 38 | 100.0% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 30 | 78.9% |
| 3 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 21 | 55.3% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 13 | 34.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 38 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### February 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 89 | 100.0% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 66 | 74.2% |
| 3 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 54 | 60.7% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 42 | 47.2% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 3 | 3.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 89 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### March 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 79 | 100.0% |
| 2 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 73 | 92.4% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 6 | 7.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 79 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### April 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 32 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 32 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 32 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### May 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 136 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 136 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 136 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### June 2025

Chokepoint coverage: **94.4%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.895$, top operator AS16637 carries 94.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.895$, top operator AS16637 carries 94.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.895$, top operator AS16637 carries 94.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 51 | 94.4% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 51 | 94.4% |
| 3 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 3 | 5.6% |
| 4 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 3 | 5.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 54 | 0.90 | [AS16637](https://asrank.caida.org/asns/16637) (94%) |


### July 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 29 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 29 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 29 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### September 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 6 | 100.0% |
| 2 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 5 | 83.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### October 2025

Chokepoint coverage: **80.7%** of international tests traverse the single most-used transit AS (AS37468), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.510$, top operator AS329099 carries 67.5% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.510$, top operator AS329099 carries 67.5% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.510$, top operator AS329099 carries 67.5% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 67 | 80.7% |
| 2 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 62 | 74.7% |
| 3 | [AS329099](https://asrank.caida.org/asns/329099) | MANGONET INTEGRATED | NG | 56 | 67.5% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 16 | 19.3% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 13 | 15.7% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 12 | 14.5% |
| 7 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 4 | 4.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 83 | 0.51 | [AS329099](https://asrank.caida.org/asns/329099) (67%) |


### November 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS37468), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS37468 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS37468 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS37468 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 20 | 100.0% |
| 2 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 19 | 95.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 20 | 1.00 | [AS37468](https://asrank.caida.org/asns/37468) (100%) |


### December 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS37468), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.531$, top operator AS329099 carries 62.5% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.531$, top operator AS329099 carries 62.5% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.531$, top operator AS329099 carries 62.5% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 16 | 100.0% |
| 2 | [AS329099](https://asrank.caida.org/asns/329099) | MANGONET INTEGRATED | NG | 10 | 62.5% |
| 3 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 9 | 56.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 16 | 0.53 | [AS329099](https://asrank.caida.org/asns/329099) (62%) |


### January 2026

Chokepoint coverage: **89.4%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.808$, top operator AS16637 carries 89.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.808$, top operator AS16637 carries 89.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.808$, top operator AS16637 carries 89.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 76 | 89.4% |
| 2 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 62 | 72.9% |
| 3 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 36 | 42.4% |
| 4 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 21 | 24.7% |
| 5 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 10 | 11.8% |
| 6 | [AS329099](https://asrank.caida.org/asns/329099) | MANGONET INTEGRATED | NG | 8 | 9.4% |
| 7 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 8 | 9.4% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 7.1% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 4 | 4.7% |
| 10 | [AS33763](https://asrank.caida.org/asns/33763) | Paratus Africa | MU | 3 | 3.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 85 | 0.81 | [AS16637](https://asrank.caida.org/asns/16637) (89%) |


### February 2026

Chokepoint coverage: **87.9%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.781$, top operator AS16637 carries 87.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.781$, top operator AS16637 carries 87.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.781$, top operator AS16637 carries 87.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 29 | 87.9% |
| 2 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 10 | 30.3% |
| 3 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 9 | 27.3% |
| 4 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 4 | 12.1% |
| 5 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 4 | 12.1% |
| 6 | [AS329099](https://asrank.caida.org/asns/329099) | MANGONET INTEGRATED | NG | 3 | 9.1% |
| 7 | [AS33763](https://asrank.caida.org/asns/33763) | Paratus Africa | MU | 1 | 3.0% |
| 8 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 1 | 3.0% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 3.0% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 3.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 33 | 0.78 | [AS16637](https://asrank.caida.org/asns/16637) (88%) |


### March 2026

Chokepoint coverage: **50.0%** of international tests traverse the single most-used transit AS (AS37451), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.500$, top operator AS37468 carries 50.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.500$, top operator AS37468 carries 50.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.500$, top operator AS37468 carries 50.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37451](https://asrank.caida.org/asns/37451) | Congo Telecom | CG | 2 | 50.0% |
| 2 | [AS37468](https://asrank.caida.org/asns/37468) | Angola Cables | AO | 2 | 50.0% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2 | 50.0% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 2 | 50.0% |
| 5 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 1 | 25.0% |


### April 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS6939), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 5 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 5 | 100.0% |
| 3 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 4 | 80.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 5 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### July 2026

Chokepoint coverage: **6.7%** of international tests traverse the single most-used transit AS (AS36944), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36944 carries 100.0% of tests (14 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS36944 carries 100.0% of tests (14 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS36944 carries 100.0% of tests (14 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 1 | 6.7% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 1 | 6.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37463](https://asrank.caida.org/asns/37463) (MTN CONGO) | 15 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (7%) |


### August 2026

Chokepoint coverage: **33.3%** of international tests traverse the single most-used transit AS (AS30844), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS30844 carries 100.0% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS30844 carries 100.0% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS30844 carries 100.0% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 1 | 33.3% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 1 | 33.3% |


### September 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS6939), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 12 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 12 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 12 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### October 2026

Chokepoint coverage: **98.1%** of international tests traverse the single most-used transit AS (AS6939), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 52 | 98.1% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 52 | 98.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) (Airtel Congo S.A) | 52 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### November 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS6939), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 1 | 100.0% |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0530), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 25 | 10,787 | 0.0089 | 0.0530 |

### February 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0528), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 47 | 10,787 | 0.0126 | 0.0528 |

### March 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0428), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 79 | 11,398 | 0.0054 | 0.0428 |

### April 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0919), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 32 | 10,787 | 0.0616 | 0.0919 |

### May 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0560), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 136 | 10,787 | 0.0334 | 0.0560 |

### June 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1362), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3 | 3,285 | 0.1362 | 0.1362 |
| $>5{,}000$ km | 51 | 10,787 | 0.0460 | 0.0583 |

### July 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0540), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 29 | 25,180 | 0.0000 | 0.0540 |

### August 2025


### September 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0356), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 6 | 28,869 | 0.0063 | 0.0356 |

### October 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0662), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 60 | 2,975 | 0.0412 | 0.0662 |
| $>5{,}000$ km | 22 | 19,074 | 0.0090 | 0.0470 |

### November 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0620), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 20 | 2,593 | 0.0000 | 0.0620 |

### December 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0034), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 16 | 2,593 | 0.0000 | 0.0034 |

### January 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0527), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 8 | 2,593 | 0.0000 | 0.0200 |
| $>5{,}000$ km | 75 | 18,668 | 0.0095 | 0.0527 |

### February 2026


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0313), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 4 | 2,611 | 0.0165 | 0.0313 |
| $>5{,}000$ km | 29 | 19,882 | 0.0020 | 0.0312 |

### March 2026


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0000), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2 | 2,593 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 2 | 17,879 | 0.0000 | 0.0000 |

### April 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0010), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 5 | 19,392 | 0.0000 | 0.0010 |

### May 2026


### June 2026


### July 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0175), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3 | 1,793 | 0.0001 | 0.0122 |
| $>5{,}000$ km | 12 | 8,113 | 0.0047 | 0.0175 |

### August 2026


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0000), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2 | 1,794 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 1 | 7,654 | 0.0000 | 0.0000 |

### September 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0877), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 12 | 18,064 | 0.0017 | 0.0877 |

### October 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1141), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 53 | 18,064 | 0.0950 | 0.1141 |

### November 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1436), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 1 | 18,808 | 0.1436 | 0.1436 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 0.0% of schools (0 of 4) are underserved (RTT $\geq 550.9$ ms and loss $\geq 0.0372$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 550.9$ ms, loss $\geq 0.0372$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 4 | 534.9 | 2.0 | 0.0027 | 0 |

### February 2025

14.3% of schools (1 of 7) are underserved (RTT $\geq 538.2$ ms and loss $\geq 0.0571$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **1** (14.3%)
- Thresholds: RTT $\geq 538.2$ ms, loss $\geq 0.0571$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 7 | 507.1 | 0.7 | 0.0420 | 1 |

### March 2025

Only 0.0% of schools (0 of 6) are underserved (RTT $\geq 634.2$ ms and loss $\geq 0.0402$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **6**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 634.2$ ms, loss $\geq 0.0402$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 6 | 345.6 | 0.8 | 0.0162 | 0 |

### April 2025

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 708.5$ ms and loss $\geq 0.1372$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 708.5$ ms, loss $\geq 0.1372$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 3 | 522.6 | 0.3 | 0.0503 | 0 |

### May 2025

Only 0.0% of schools (0 of 8) are underserved (RTT $\geq 743.8$ ms and loss $\geq 0.0734$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **8**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 743.8$ ms, loss $\geq 0.0734$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 8 | 437.9 | 0.2 | 0.0444 | 0 |

### June 2025

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 289.8$ ms and loss $\geq 0.0842$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 289.8$ ms, loss $\geq 0.0842$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 7 | 287.1 | 7.1 | 0.0741 | 0 |

### July 2025

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 292.5$ ms and loss $\geq 0.0716$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 292.5$ ms, loss $\geq 0.0716$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 2 | 291.2 | 3.4 | 0.0477 | 0 |

### August 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### September 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### October 2025

14.3% of schools (1 of 7) are underserved (RTT $\geq 869.4$ ms and loss $\geq 0.1225$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **1** (14.3%)
- Thresholds: RTT $\geq 869.4$ ms, loss $\geq 0.1225$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 7 | 796.1 | 0.1 | 0.0731 | 1 |

### November 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 143.5$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 143.5$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 1 | 143.5 | 0.1 | 0.0000 | 1 |

### December 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### January 2026

Only 0.0% of schools (0 of 4) are underserved (RTT $\geq 346.2$ ms and loss $\geq 0.0242$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 346.2$ ms, loss $\geq 0.0242$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 4 | 330.8 | 1.8 | 0.0174 | 0 |

### February 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 643.9$ ms and loss $\geq 0.0244$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 643.9$ ms, loss $\geq 0.0244$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 3 | 440.8 | 0.2 | 0.0091 | 0 |

### March 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### April 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### May 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### June 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### July 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 192.1$ ms and loss $\geq 0.0134$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 192.1$ ms, loss $\geq 0.0134$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37463](https://asrank.caida.org/asns/37463) | 1 | 192.1 | 26.2 | 0.0134 | 1 |

### August 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### September 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### October 2026

Only 0.0% of schools (0 of 4) are underserved (RTT $\geq 385.1$ ms and loss $\geq 0.1902$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 385.1$ ms, loss $\geq 0.1902$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37550](https://asrank.caida.org/asns/37550) | 4 | 353.2 | 3.6 | 0.0818 | 0 |

### November 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **231.6 ms** between the best hour (09:00, 349.8 ms) and the worst (10:00, 581.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (12 tests); quietest: 09:00 (2)
- Median RTT: best at 09:00 (349.8 ms), worst at 10:00 (581.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6 | 349.8 | 3.7 | 0.0047 |
| Tuesday | 6 | 358.7 | 3.1 | 0.0036 |
| Wednesday | 12 | 515.9 | 2.9 | 0.0663 |
| Thursday | 8 | 582.0 | 0.2 | 0.0000 |
| Friday | 6 | 529.5 | 2.7 | 0.0053 |

- Tests/day: mean=5, min=2, max=12
- IPs/day: mean=1

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **482.8 ms** between the best hour (08:00, 297.9 ms) and the worst (11:00, 780.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (23 tests); quietest: 17:00 (2)
- Median RTT: best at 08:00 (297.9 ms), worst at 11:00 (780.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 16 | 514.2 | 7.0 | 0.0008 |
| Tuesday | 11 | 354.2 | 0.2 | 0.0259 |
| Wednesday | 25 | 709.2 | 0.2 | 0.0000 |
| Thursday | 18 | 539.0 | 0.6 | 0.0044 |
| Friday | 5 | 356.6 | 4.4 | 0.0464 |
| Saturday | 8 | 297.9 | 2.8 | 0.0532 |
| Sunday | 6 | 717.6 | 0.4 | 0.1187 |

- Tests/day: mean=5, min=1, max=12
- IPs/day: mean=1

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **452.6 ms** between the best hour (09:00, 277.3 ms) and the worst (08:00, 729.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (23 tests); quietest: 13:00 (1)
- Median RTT: best at 09:00 (277.3 ms), worst at 08:00 (729.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 15 | 369.8 | 2.1 | 0.0022 |
| Wednesday | 2 | 324.2 | 2.3 | 0.0119 |
| Thursday | 29 | 1389.2 | 0.1 | 0.0005 |
| Friday | 16 | 346.8 | 0.8 | 0.0054 |
| Saturday | 17 | 294.0 | 7.0 | 0.1683 |

- Tests/day: mean=6, min=2, max=20
- IPs/day: mean=1

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **385.0 ms** between the best hour (08:00, 291.7 ms) and the worst (10:00, 676.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (22 tests); quietest: 09:00 (2)
- Median RTT: best at 08:00 (291.7 ms), worst at 10:00 (676.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2 | 300.7 | 1.7 | 0.0012 |
| Wednesday | 6 | 349.1 | 0.1 | 0.0895 |
| Thursday | 16 | 296.2 | 4.1 | 0.1319 |
| Friday | 6 | 522.6 | 0.3 | 0.0503 |
| Saturday | 2 | 335.2 | 1.0 | 0.0642 |

- Tests/day: mean=4, min=2, max=8
- IPs/day: mean=1

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **935.7 ms** between the best hour (20:00, 278.8 ms) and the worst (08:00, 1214.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (35 tests); quietest: 20:00 (1)
- Median RTT: best at 20:00 (278.8 ms), worst at 08:00 (1214.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10 | 287.6 | 5.1 | 0.0348 |
| Tuesday | 27 | 899.4 | 0.1 | 0.0026 |
| Wednesday | 28 | 830.9 | 0.1 | 0.0022 |
| Thursday | 13 | 295.4 | 2.9 | 0.1067 |
| Friday | 27 | 632.0 | 0.0 | 0.0072 |
| Saturday | 31 | 299.4 | 0.4 | 0.0198 |

- Tests/day: mean=10, min=1, max=27
- IPs/day: mean=1

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **73.1 ms** between the best hour (13:00, 221.5 ms) and the worst (11:00, 294.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (13 tests); quietest: 13:00 (3)
- Median RTT: best at 13:00 (221.5 ms), worst at 11:00 (294.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 9 | 286.6 | 9.1 | 0.0142 |
| Tuesday | 12 | 319.9 | 1.3 | 0.0282 |
| Wednesday | 3 | 221.5 | 5.1 | 0.1362 |
| Thursday | 15 | 286.4 | 5.6 | 0.0458 |
| Friday | 9 | 286.4 | 10.2 | 0.0741 |
| Saturday | 6 | 286.9 | 10.9 | 0.0936 |

- Tests/day: mean=6, min=1, max=9
- IPs/day: mean=1

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **284.3 ms** between the best hour (05:00, 285.1 ms) and the worst (11:00, 569.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (8 tests); quietest: 11:00 (1)
- Median RTT: best at 05:00 (285.1 ms), worst at 11:00 (569.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3 | 840.6 | 0.2 | 0.0000 |
| Tuesday | 9 | 288.3 | 2.3 | 0.0000 |
| Wednesday | 9 | 326.9 | 4.8 | 0.0840 |
| Thursday | 8 | 289.1 | 4.1 | 0.0477 |

- Tests/day: mean=4, min=1, max=8
- IPs/day: mean=1

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._


### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **65.4 ms** between the best hour (12:00, 388.0 ms) and the worst (07:00, 453.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (4 tests); quietest: 07:00 (1)
- Median RTT: best at 12:00 (388.0 ms), worst at 07:00 (453.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2 | 384.9 | 1.1 | 0.0019 |
| Tuesday | 2 | 389.7 | 0.9 | 0.0945 |
| Saturday | 2 | 545.3 | 0.2 | 0.0103 |

- Tests/day: mean=2, min=2, max=2
- IPs/day: mean=1

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **4459.4 ms** between the best hour (00:00, 125.8 ms) and the worst (15:00, 4585.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **12:00** (15 tests); quietest: 00:00 (1)
- Median RTT: best at 00:00 (125.8 ms), worst at 15:00 (4585.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 547.5 | 0.1 | 0.0003 |
| Tuesday | 9 | 220.5 | 0.2 | 0.0116 |
| Wednesday | 15 | 330.6 | 0.1 | 0.0038 |
| Thursday | 14 | 672.5 | 0.1 | 0.0051 |
| Friday | 14 | 783.8 | 0.1 | 0.0715 |
| Saturday | 18 | 796.9 | 0.1 | 0.0643 |
| Sunday | 6 | 796.1 | 0.1 | 0.1285 |

- Tests/day: mean=4, min=1, max=11
- IPs/day: mean=2

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **966.9 ms** between the best hour (09:00, 156.1 ms) and the worst (10:00, 1123.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (9 tests); quietest: 08:00 (3)
- Median RTT: best at 09:00 (156.1 ms), worst at 10:00 (1123.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 1368.6 | 0.0 | 0.1379 |
| Tuesday | 9 | 870.8 | 0.0 | 0.0130 |
| Saturday | 4 | 472.0 | 0.3 | 0.0653 |
| Sunday | 3 | 130.9 | 0.7 | 0.0000 |

- Tests/day: mean=3, min=2, max=5
- IPs/day: mean=1

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **1760.3 ms** between the best hour (12:00, 249.1 ms) and the worst (11:00, 2009.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5 tests); quietest: 09:00 (1)
- Median RTT: best at 12:00 (249.1 ms), worst at 11:00 (2009.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 2026.5 | 0.0 | 0.0080 |
| Tuesday | 2 | 493.0 | 0.2 | 0.0000 |
| Thursday | 4 | 276.8 | 0.4 | 0.0000 |
| Friday | 3 | 751.4 | 0.1 | 0.0000 |
| Saturday | 3 | 215.9 | 0.1 | 0.0005 |

- Tests/day: mean=3, min=1, max=4
- IPs/day: mean=1

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **126.8 ms** between the best hour (13:00, 268.5 ms) and the worst (20:00, 395.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (18 tests); quietest: 06:00 (1)
- Median RTT: best at 13:00 (268.5 ms), worst at 20:00 (395.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 11 | 302.9 | 0.5 | 0.0000 |
| Tuesday | 11 | 345.4 | 0.2 | 0.0066 |
| Wednesday | 26 | 309.4 | 1.9 | 0.0449 |
| Thursday | 8 | 285.7 | 0.3 | 0.0000 |
| Friday | 7 | 299.4 | 0.5 | 0.0000 |
| Saturday | 3 | 364.6 | 0.1 | 0.0000 |
| Sunday | 19 | 359.4 | 5.3 | 0.0552 |

- Tests/day: mean=4, min=1, max=21
- IPs/day: mean=1

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **1247.6 ms** between the best hour (15:00, 125.3 ms) and the worst (09:00, 1373.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (7 tests); quietest: 12:00 (1)
- Median RTT: best at 15:00 (125.3 ms), worst at 09:00 (1373.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 358.4 | 0.4 | 0.0000 |
| Tuesday | 12 | 291.0 | 0.4 | 0.0271 |
| Wednesday | 3 | 843.6 | 0.2 | 0.0000 |
| Thursday | 5 | 377.9 | 0.2 | 0.0017 |
| Friday | 7 | 874.6 | 0.1 | 0.0020 |
| Saturday | 2 | 184.2 | 1.9 | 0.0462 |

- Tests/day: mean=2, min=1, max=8
- IPs/day: mean=1

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **107.6 ms** between the best hour (09:00, 120.9 ms) and the worst (07:00, 228.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (2 tests); quietest: 07:00 (2)
- Median RTT: best at 09:00 (120.9 ms), worst at 07:00 (228.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 2 | 120.9 | 11.5 | 0.0000 |
| Saturday | 2 | 228.5 | 0.0 | 0.0000 |

- Tests/day: mean=2, min=2, max=2
- IPs/day: mean=1

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **95.2 ms** between the best hour (12:00, 323.2 ms) and the worst (07:00, 418.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (4 tests); quietest: 12:00 (1)
- Median RTT: best at 12:00 (323.2 ms), worst at 07:00 (418.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 2 | 338.8 | 0.4 | 0.0026 |
| Thursday | 2 | 406.3 | 0.2 | 0.0000 |
| Friday | 1 | 552.3 | 0.1 | 0.0000 |

- Tests/day: mean=2, min=1, max=2
- IPs/day: mean=1

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._


### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._


### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **183.3 ms** between the best hour (05:00, 149.9 ms) and the worst (12:00, 333.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (4 tests); quietest: 07:00 (1)
- Median RTT: best at 05:00 (149.9 ms), worst at 12:00 (333.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3 | 159.3 | 18.0 | 0.0000 |
| Wednesday | 2 | 194.1 | 21.5 | 0.0329 |
| Thursday | 9 | 193.0 | 27.1 | 0.0066 |
| Friday | 1 | 152.3 | 69.2 | 0.0028 |

- Tests/day: mean=2, min=1, max=8
- IPs/day: mean=1

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

RTT variation across the day is modest (0.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (3 tests); quietest: 00:00 (3)
- Median RTT: best at 00:00 (169.9 ms), worst at 00:00 (169.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Thursday | 3 | 169.9 | 13.7 | 0.0000 |

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **575.6 ms** between the best hour (01:00, 332.6 ms) and the worst (10:00, 908.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (5 tests); quietest: 01:00 (1)
- Median RTT: best at 01:00 (332.6 ms), worst at 10:00 (908.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 3 | 338.6 | 1.6 | 0.4072 |
| Wednesday | 3 | 1510.1 | 0.3 | 0.0000 |
| Friday | 1 | 351.4 | 1.5 | 0.2028 |
| Saturday | 2 | 737.4 | 0.2 | 0.0000 |
| Sunday | 3 | 820.9 | 0.1 | 0.0064 |

- Tests/day: mean=2, min=1, max=3
- IPs/day: mean=1

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

There is a pronounced diurnal RTT swing of **246.8 ms** between the best hour (22:00, 331.1 ms) and the worst (18:00, 577.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (8 tests); quietest: 20:00 (1)
- Median RTT: best at 22:00 (331.1 ms), worst at 18:00 (577.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 344.6 | 5.5 | 0.1522 |
| Tuesday | 3 | 364.9 | 0.3 | 0.1400 |
| Wednesday | 9 | 352.2 | 0.3 | 0.0000 |
| Thursday | 11 | 345.3 | 1.3 | 0.1342 |
| Friday | 8 | 460.0 | 1.1 | 0.0886 |
| Saturday | 6 | 350.2 | 3.8 | 0.1322 |
| Sunday | 12 | 344.6 | 6.2 | 0.0880 |

- Tests/day: mean=3, min=1, max=6
- IPs/day: mean=1

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Brazzaville)._

RTT variation across the day is modest (0.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **18:00** (1 tests); quietest: 18:00 (1)
- Median RTT: best at 18:00 (347.3 ms), worst at 18:00 (347.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Saturday | 1 | 347.3 | 6.8 | 0.1436 |

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 38 |

The median detour ratio $\rho = 7.22$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 12.13$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.13, median=7.22
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 12.13 | 7.22 | 38 |

Path stability is low: only 33.3% of flows consistently use the same AS path, averaging 1.67 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.67
- Flows with a single stable path: 33.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 38 measurements have a reverse traceroute (0.0%)

### February 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 89 |

The median detour ratio $\rho = 12.78$ is substantially above 1.0, indicating that typical school traffic travels roughly 12.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.54, median=12.78
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 13.54 | 12.78 | 89 |

Path stability is moderate: 50.0% of flows use a single AS path, with an average of 1.67 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 12
- Mean distinct AS paths per flow: 1.67
- Flows with a single stable path: 50.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 89 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 79 |

The median detour ratio $\rho = 7.22$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.60, median=7.22
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 7.60 | 7.22 | 79 |

Path stability is high: 80.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.20. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 10
- Mean distinct AS paths per flow: 1.20
- Flows with a single stable path: 80.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 79 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 32 |

The median detour ratio $\rho = 7.12$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.15, median=7.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 7.15 | 7.12 | 32 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 32 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 136 |

The median detour ratio $\rho = 7.12$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.14, median=7.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 7.14 | 7.12 | 136 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 14
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 136 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 54 |

The median detour ratio $\rho = 7.12$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.23, median=7.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 10.23 | 7.12 | 54 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 54 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 29 |

The median detour ratio $\rho = 16.61$ is substantially above 1.0, indicating that typical school traffic travels roughly 16.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.59, median=16.61
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 15.59 | 16.61 | 29 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 29 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 6 |

The median detour ratio $\rho = 18.28$ is substantially above 1.0, indicating that typical school traffic travels roughly 18.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=18.14, median=18.28
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 18.14 | 18.28 | 6 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 6 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 83 |

The median detour ratio $\rho = 1.88$ indicates moderate routing inefficiency. Typical paths are about 88\% longer than the geographic optimum.

The mean is $\rho = 4.13$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.13, median=1.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 4.13 | 1.88 | 83 |

Path stability is moderate: 76.9% of flows use a single AS path, with an average of 1.23 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 13
- Mean distinct AS paths per flow: 1.23
- Flows with a single stable path: 76.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 83 measurements have a reverse traceroute (0.0%)

### November 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 20 |

The median detour ratio $\rho = 1.45$ indicates moderate routing inefficiency. Typical paths are about 45\% longer than the geographic optimum.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.70, median=1.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 1.70 | 1.45 | 20 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 20 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 16 |

The median detour ratio $\rho = 1.45$ indicates moderate routing inefficiency. Typical paths are about 45\% longer than the geographic optimum.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.45, median=1.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 1.45 | 1.45 | 16 |

Path stability is low: only 0.0% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 0.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 16 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 84 |
| nbo01 | 0.0% | 1 |

The median detour ratio $\rho = 10.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.48, median=10.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 9.55 | 10.41 | 84 |
| nbo01 | 3.72 | 3.72 | 1 |

Path stability is low: only 12.5% of flows consistently use the same AS path, averaging 2.25 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 2.25
- Flows with a single stable path: 12.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 85 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 33 |

The median detour ratio $\rho = 11.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 11.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.97, median=11.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 9.97 | 11.09 | 33 |

Path stability is moderate: 60.0% of flows use a single AS path, with an average of 1.60 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.60
- Flows with a single stable path: 60.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 33 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 4 |

The median detour ratio $\rho = 5.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.71, median=5.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 5.71 | 5.45 | 4 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 5 |

The median detour ratio $\rho = 13.01$ is substantially above 1.0, indicating that typical school traffic travels roughly 13.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.00, median=13.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 13.00 | 13.01 | 5 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 5 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### June 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### July 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 14 |
| nbo01 | 0.0% | 1 |

The median detour ratio $\rho = 4.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.00, median=4.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 3.77 | 4.52 | 14 |
| nbo01 | 7.30 | 7.30 | 1 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 15 measurements have a reverse traceroute (0.0%)

### August 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 2 |
| nbo01 | 0.0% | 1 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.72$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.72, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 1.00 | 1.00 | 2 |
| nbo01 | 3.16 | 3.16 | 1 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3 measurements have a reverse traceroute (0.0%)

### September 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 12 |

The median detour ratio $\rho = 11.44$ is substantially above 1.0, indicating that typical school traffic travels roughly 11.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.91, median=11.44
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 10.91 | 11.44 | 12 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 12 measurements have a reverse traceroute (0.0%)

### October 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 53 |

The median detour ratio $\rho = 10.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.15, median=10.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 10.15 | 10.07 | 53 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 53 measurements have a reverse traceroute (0.0%)

### November 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 1 |

The median detour ratio $\rho = 10.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.49, median=10.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 10.49 | 10.49 | 1 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1 measurements have a reverse traceroute (0.0%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS29465**, adding a mean of **4.6 ms** per traceroute (0.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 4.6 | 1.6 | 0.8% | 38 |
| [AS16637](https://asrank.caida.org/asns/16637) | 29.7 | 0.4 | 5.7% | 38 |
| [AS6453](https://asrank.caida.org/asns/6453) | 4.1 | 0.6 | 0.7% | 30 |
| [AS9498](https://asrank.caida.org/asns/9498) | 197.2 | 180.9 | 43.9% | 21 |
| [AS2914](https://asrank.caida.org/asns/2914) | 267.9 | 266.9 | 48.7% | 13 |

By country, **GB** contributes the most to RTT with a mean of 23.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 23.3 | 0.1 | 232 |
| NG | 3.1 | 1.1 | 57 |
| uk | 118.4 | 77.0 | 26 |
| sg | 8.7 | 0.0 | 25 |
| us | 61.7 | 71.3 | 3 |

### February 2025

The single largest RTT contributor is **AS16637**, adding a mean of **91.0 ms** per traceroute (19.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS16637](https://asrank.caida.org/asns/16637) | 91.0 | 3.1 | 19.2% | 86 |
| [AS29465](https://asrank.caida.org/asns/29465) | 13.1 | 1.6 | 2.6% | 86 |
| [AS6453](https://asrank.caida.org/asns/6453) | 1.8 | 0.2 | 0.3% | 63 |
| [AS9498](https://asrank.caida.org/asns/9498) | 183.9 | 180.8 | 36.6% | 54 |
| [AS2914](https://asrank.caida.org/asns/2914) | 343.0 | 274.3 | 57.9% | 42 |
| [AS6939](https://asrank.caida.org/asns/6939) | 222.9 | 236.1 | 65.0% | 3 |

By country, **GB** contributes the most to RTT with a mean of 36.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 36.2 | 0.0 | 539 |
| NG | 9.0 | 1.3 | 126 |
| uk | 136.5 | 168.7 | 91 |
| sg | 11.8 | 0.0 | 83 |
| HK | 95.1 | 95.1 | 8 |
| MY | 0.6 | 0.6 | 6 |
| ZA | 42.3 | 34.9 | 6 |
| my | 0.0 | 0.0 | 3 |

### March 2025

The single largest RTT contributor is **AS29465**, adding a mean of **2.8 ms** per traceroute (0.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 2.8 | 1.5 | 0.7% | 75 |
| [AS16637](https://asrank.caida.org/asns/16637) | 62.3 | 12.8 | 18.6% | 75 |
| [AS9498](https://asrank.caida.org/asns/9498) | 191.1 | 178.6 | 40.5% | 69 |
| [AS6939](https://asrank.caida.org/asns/6939) | 216.3 | 216.3 | 64.7% | 6 |

By country, **GB** contributes the most to RTT with a mean of 37.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 37.0 | 0.1 | 497 |
| NG | 1.9 | 0.9 | 108 |
| ZA | 38.9 | 34.9 | 12 |
| PT | 112.7 | 112.7 | 3 |

### April 2025

The single largest RTT contributor is **AS9498**, adding a mean of **185.2 ms** per traceroute (43.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 185.2 | 175.6 | 43.7% | 31 |
| [AS16637](https://asrank.caida.org/asns/16637) | 30.2 | 9.6 | 5.2% | 31 |
| [AS29465](https://asrank.caida.org/asns/29465) | 1.6 | 1.5 | 0.4% | 31 |

By country, **GB** contributes the most to RTT with a mean of 30.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 30.4 | 0.0 | 220 |
| NG | 1.1 | 0.9 | 47 |

### May 2025

The single largest RTT contributor is **AS9498**, adding a mean of **172.7 ms** per traceroute (38.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 172.7 | 170.2 | 38.7% | 130 |
| [AS16637](https://asrank.caida.org/asns/16637) | 46.1 | 0.4 | 6.7% | 130 |
| [AS29465](https://asrank.caida.org/asns/29465) | 4.8 | 1.5 | 1.1% | 130 |

By country, **GB** contributes the most to RTT with a mean of 31.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 31.2 | 0.0 | 913 |
| NG | 3.4 | 1.0 | 185 |

### June 2025

The single largest RTT contributor is **AS29465**, adding a mean of **9.3 ms** per traceroute (3.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 9.3 | 1.5 | 3.7% | 54 |
| [AS9498](https://asrank.caida.org/asns/9498) | 170.8 | 176.0 | 57.1% | 51 |
| [AS16637](https://asrank.caida.org/asns/16637) | 23.2 | 0.6 | 7.7% | 51 |
| [AS37451](https://asrank.caida.org/asns/37451) | 0.5 | 0.5 | 0.2% | 3 |
| [AS37468](https://asrank.caida.org/asns/37468) | 88.3 | 88.3 | 39.8% | 3 |

By country, **GB** contributes the most to RTT with a mean of 29.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 29.4 | 0.0 | 337 |
| NG | 6.9 | 0.9 | 90 |
| IN | 0.0 | 0.0 | 20 |
| AO | 24.2 | 24.2 | 6 |
| CG | 0.5 | 0.5 | 3 |

### July 2025

The single largest RTT contributor is **AS9498**, adding a mean of **171.8 ms** per traceroute (54.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 171.8 | 176.1 | 54.4% | 29 |
| [AS16637](https://asrank.caida.org/asns/16637) | 18.5 | 12.7 | 6.2% | 29 |
| [AS29465](https://asrank.caida.org/asns/29465) | 1.4 | 0.9 | 0.4% | 29 |

By country, **GB** contributes the most to RTT with a mean of 33.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 33.9 | 0.2 | 163 |
| NG | 1.2 | 0.9 | 34 |
| IN | 32.3 | 0.0 | 31 |

### September 2025

The single largest RTT contributor is **AS16637**, adding a mean of **62.5 ms** per traceroute (14.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS16637](https://asrank.caida.org/asns/16637) | 62.5 | 34.0 | 14.2% | 6 |
| [AS29465](https://asrank.caida.org/asns/29465) | 7.8 | 1.8 | 1.5% | 6 |
| [AS5511](https://asrank.caida.org/asns/5511) | 210.8 | 219.4 | 51.0% | 5 |

By country, **FR** contributes the most to RTT with a mean of 103.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| FR | 103.0 | 87.9 | 12 |
| GB | 8.5 | 7.6 | 12 |
| NG | 5.8 | 0.9 | 8 |
| ZA | 15.3 | 15.8 | 6 |

### October 2025

The single largest RTT contributor is **AS29465**, adding a mean of **94.7 ms** per traceroute (17.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 94.7 | 115.6 | 17.4% | 79 |
| [AS37468](https://asrank.caida.org/asns/37468) | 62.7 | 62.2 | 11.7% | 63 |
| [AS37451](https://asrank.caida.org/asns/37451) | 2.2 | 0.0 | 0.5% | 58 |
| [AS329099](https://asrank.caida.org/asns/329099) | 35.4 | 27.1 | 5.7% | 52 |
| [AS16637](https://asrank.caida.org/asns/16637) | 86.9 | 27.2 | 9.8% | 16 |
| [AS37662](https://asrank.caida.org/asns/37662) | 141.9 | 91.7 | 24.8% | 13 |
| [AS6939](https://asrank.caida.org/asns/6939) | 165.5 | 170.2 | 30.1% | 12 |
| [AS5511](https://asrank.caida.org/asns/5511) | 183.1 | 176.2 | 39.1% | 4 |

By country, **NG** contributes the most to RTT with a mean of 41.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 41.6 | 19.2 | 233 |
| AO | 25.9 | 28.0 | 135 |
| CG | 2.2 | 0.0 | 58 |
| GB | 37.6 | 8.0 | 44 |
| ZA | 51.4 | 14.3 | 37 |
| KE | 3.5 | 0.0 | 26 |
| PT | 69.0 | 64.9 | 24 |
| FR | 105.5 | 146.4 | 7 |

### November 2025

The single largest RTT contributor is **AS29465**, adding a mean of **109.3 ms** per traceroute (26.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 109.3 | 104.1 | 26.4% | 17 |
| [AS37468](https://asrank.caida.org/asns/37468) | 70.4 | 60.6 | 17.0% | 17 |
| [AS37451](https://asrank.caida.org/asns/37451) | 2.5 | 2.3 | 0.7% | 16 |

By country, **NG** contributes the most to RTT with a mean of 47.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 47.8 | 50.6 | 57 |
| AO | 9.4 | 0.0 | 35 |
| CG | 2.5 | 2.3 | 16 |

### December 2025

The single largest RTT contributor is **AS29465**, adding a mean of **117.6 ms** per traceroute (29.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 117.6 | 116.4 | 29.9% | 16 |
| [AS37468](https://asrank.caida.org/asns/37468) | 39.5 | 37.8 | 10.0% | 16 |
| [AS329099](https://asrank.caida.org/asns/329099) | 13.2 | 0.6 | 6.2% | 10 |
| [AS37451](https://asrank.caida.org/asns/37451) | 2.2 | 2.0 | 0.5% | 9 |

By country, **NG** contributes the most to RTT with a mean of 39.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 39.5 | 2.1 | 54 |
| AO | 15.0 | 8.2 | 34 |
| CG | 2.2 | 2.0 | 9 |

### January 2026

The single largest RTT contributor is **AS29465**, adding a mean of **16.3 ms** per traceroute (7.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 16.3 | 1.0 | 7.7% | 81 |
| [AS16637](https://asrank.caida.org/asns/16637) | 97.1 | 12.7 | 29.3% | 74 |
| [AS6939](https://asrank.caida.org/asns/6939) | 162.0 | 177.8 | 50.9% | 61 |
| [AS327708](https://asrank.caida.org/asns/327708) | 116.5 | 89.7 | 34.7% | 35 |
| [AS37100](https://asrank.caida.org/asns/37100) | 40.2 | 6.0 | 10.7% | 21 |
| [AS37451](https://asrank.caida.org/asns/37451) | 2.4 | 2.4 | 1.4% | 9 |
| [AS37468](https://asrank.caida.org/asns/37468) | 22.8 | 22.0 | 12.1% | 7 |
| [AS329099](https://asrank.caida.org/asns/329099) | 34.5 | 38.3 | 22.6% | 7 |
| [AS174](https://asrank.caida.org/asns/174) | 59.5 | 63.1 | 10.4% | 5 |
| [AS2914](https://asrank.caida.org/asns/2914) | 297.1 | 386.2 | 46.0% | 4 |

By country, **GB** contributes the most to RTT with a mean of 47.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 47.7 | 6.9 | 280 |
| NG | 12.9 | 1.0 | 121 |
| ZA | 50.8 | 15.9 | 107 |
| NL | 82.7 | 11.8 | 39 |
| US | 20.8 | 0.6 | 22 |
| AO | 23.7 | 2.4 | 21 |
| us | 67.8 | 109.1 | 11 |
| CG | 2.4 | 2.4 | 9 |

### February 2026

The single largest RTT contributor is **AS29465**, adding a mean of **18.7 ms** per traceroute (8.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 18.7 | 1.0 | 8.8% | 33 |
| [AS16637](https://asrank.caida.org/asns/16637) | 158.0 | 163.9 | 40.1% | 29 |
| [AS6939](https://asrank.caida.org/asns/6939) | 150.9 | 182.0 | 25.8% | 10 |
| [AS327708](https://asrank.caida.org/asns/327708) | 64.4 | 66.2 | 11.3% | 9 |
| [AS37451](https://asrank.caida.org/asns/37451) | 6.0 | 4.7 | 3.6% | 4 |
| [AS37468](https://asrank.caida.org/asns/37468) | 22.5 | 16.7 | 10.4% | 4 |
| [AS329099](https://asrank.caida.org/asns/329099) | 0.0 | 0.0 | 0.0% | 3 |
| [AS3356](https://asrank.caida.org/asns/3356) | 180.4 | 180.4 | 21.4% | 1 |
| [AS174](https://asrank.caida.org/asns/174) | 17.4 | 17.4 | 2.1% | 1 |
| [AS37100](https://asrank.caida.org/asns/37100) | 120.9 | 120.9 | 14.3% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 23.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 23.5 | 0.8 | 100 |
| NG | 22.0 | 1.0 | 74 |
| GB | 48.1 | 6.8 | 72 |
| AO | 21.9 | 7.4 | 6 |
| FR | 41.6 | 5.1 | 4 |
| CG | 6.0 | 4.7 | 4 |
| US | 74.1 | 74.1 | 2 |
| PT | 17.4 | 17.4 | 1 |

### March 2026

The single largest RTT contributor is **AS29465**, adding a mean of **80.3 ms** per traceroute (66.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 80.3 | 116.5 | 66.4% | 3 |
| [AS37468](https://asrank.caida.org/asns/37468) | 37.9 | 37.9 | 31.7% | 2 |
| [AS37451](https://asrank.caida.org/asns/37451) | 0.8 | 0.8 | 0.6% | 2 |
| [AS6939](https://asrank.caida.org/asns/6939) | 219.6 | 219.6 | 48.1% | 1 |
| [AS16637](https://asrank.caida.org/asns/16637) | 12.6 | 12.6 | 2.8% | 1 |

By country, **NG** contributes the most to RTT with a mean of 34.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 34.9 | 1.0 | 8 |
| AO | 9.4 | 7.6 | 4 |
| GB | 54.3 | 12.6 | 3 |
| ZA | 23.1 | 4.2 | 3 |
| CG | 0.8 | 0.8 | 2 |

### April 2026

The single largest RTT contributor is **AS6939**, adding a mean of **186.2 ms** per traceroute (47.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6939](https://asrank.caida.org/asns/6939) | 186.2 | 181.9 | 47.6% | 5 |
| [AS16637](https://asrank.caida.org/asns/16637) | 77.4 | 8.2 | 23.3% | 5 |
| [AS29465](https://asrank.caida.org/asns/29465) | 74.8 | 119.0 | 19.9% | 5 |
| [AS327708](https://asrank.caida.org/asns/327708) | 88.8 | 87.2 | 24.6% | 4 |

By country, **GB** contributes the most to RTT with a mean of 74.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 74.4 | 8.2 | 15 |
| ZA | 39.7 | 38.3 | 14 |
| NG | 46.7 | 1.4 | 8 |

### July 2026

The single largest RTT contributor is **AS29465**, adding a mean of **18.8 ms** per traceroute (12.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 18.8 | 0.9 | 12.0% | 14 |
| [AS16637](https://asrank.caida.org/asns/16637) | 130.3 | 130.3 | 39.1% | 1 |
| [AS36914](https://asrank.caida.org/asns/36914) | 175.1 | 175.1 | 52.5% | 1 |
| [AS36944](https://asrank.caida.org/asns/36944) | 119.8 | 119.8 | 35.9% | 1 |

By country, **NG** contributes the most to RTT with a mean of 14.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 14.6 | 0.9 | 18 |
| ZA | 17.2 | 0.6 | 16 |
| KE | 68.0 | 68.0 | 2 |
| NL | 39.1 | 39.1 | 1 |

### August 2026

The single largest RTT contributor is **AS16637**, adding a mean of **140.8 ms** per traceroute (64.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS16637](https://asrank.caida.org/asns/16637) | 140.8 | 140.8 | 64.3% | 1 |
| [AS30844](https://asrank.caida.org/asns/30844) | 149.5 | 149.5 | 68.3% | 1 |
| [AS36914](https://asrank.caida.org/asns/36914) | 16.6 | 16.6 | 7.6% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 36.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 36.9 | 15.9 | 6 |
| KE | 17.1 | 0.2 | 5 |

### September 2026

The single largest RTT contributor is **AS6939**, adding a mean of **173.4 ms** per traceroute (27.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6939](https://asrank.caida.org/asns/6939) | 173.4 | 162.8 | 27.3% | 11 |
| [AS16637](https://asrank.caida.org/asns/16637) | 28.1 | 13.3 | 2.4% | 11 |
| [AS29465](https://asrank.caida.org/asns/29465) | 4.3 | 0.9 | 0.4% | 10 |

By country, **GB** contributes the most to RTT with a mean of 53.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 53.3 | 13.1 | 34 |
| NG | 3.3 | 0.8 | 13 |
| ZA | 36.7 | 18.7 | 11 |

### October 2026

The single largest RTT contributor is **AS6939**, adding a mean of **163.7 ms** per traceroute (41.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6939](https://asrank.caida.org/asns/6939) | 163.7 | 162.1 | 41.5% | 52 |
| [AS16637](https://asrank.caida.org/asns/16637) | 24.7 | 12.8 | 5.5% | 52 |
| [AS29465](https://asrank.caida.org/asns/29465) | 5.7 | 0.9 | 1.6% | 50 |

By country, **GB** contributes the most to RTT with a mean of 49.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 49.9 | 12.7 | 157 |
| NG | 8.2 | 0.8 | 75 |
| ZA | 28.6 | 18.6 | 57 |

### November 2026

The single largest RTT contributor is **AS6939**, adding a mean of **178.0 ms** per traceroute (51.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6939](https://asrank.caida.org/asns/6939) | 178.0 | 178.0 | 51.3% | 1 |
| [AS16637](https://asrank.caida.org/asns/16637) | 105.0 | 105.0 | 30.2% | 1 |

By country, **GB** contributes the most to RTT with a mean of 9.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 9.5 | 9.5 | 2 |
| ZA | 79.5 | 79.5 | 2 |
| NG | 105.0 | 105.0 | 1 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| los02 | 100.0% | 100.0% | 0.0pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 13.5 | 14.5 | +1.0 |
| **AS Path Length** (mean) | 3.7 | 3.9 | +0.2 |
| **Geo Distance** (mean) | 18762.2 km | 21804.6 km | +3042.4 km |
| **Countries Traversed** (mean) | 3.1 | 3.6 | +0.6 |

### IXP Crossing

- **January 2025:** 21.1% (8 / 38)
- **February 2025:** 22.5% (20 / 89)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| LINX_LON1:_Main | 8 | 20 | GB |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 38 | 89 |
| Unique transit ASNs | 4 | 5 |
| HHI | 0.284 | 0.263 |
| Top-1 share | 100.0% | 100.0% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $>5{,}000$ km | 0.0089 | 0.0126 | 25 | 47 |
