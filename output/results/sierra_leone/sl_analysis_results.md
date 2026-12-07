# Sierra Leone School Traceroute Analysis Results

**Country:** Sierra Leone (SL)  
**Analysis date:** 2026-12-04  
**Periods:** February 2025, March 2025, April 2025, May 2025, June 2025, July 2025, August 2025, September 2025, October 2025, November 2025, December 2025, January 2026, February 2026, March 2026, April 2026, May 2026, June 2026, July 2026, August 2026, September 2026, October 2026, November 2026
---

## How to Read This Report

- **Direction.** Every path is a traceroute from an M-Lab server towards the school. Routing is often asymmetric, so these findings need not hold for traffic leaving the school.
- **Source ASN.** The AS announcing the school's IP — in practice the ISP holding the connectivity contract.
- **Loss is not reachability.** Loss is end-to-end from the NDT transfer; reachability is whether traceroute probes arrived. A transfer can show zero loss while its traceroute stops short.
- **Thresholds are relative.** "Underserved", "high" and "low" are cut from this country's own distribution, so they do not compare across countries.

---

## Dataset Overview

Coverage of the measurement dataset: school IPs that contributed tests, M-Lab destination servers selected by NDT clients, and source ASNs. These figures set the context for downstream analyses. Interpret a period with very few tests or schools cautiously.

| Metric | February 2025 | March 2025 | April 2025 | May 2025 | June 2025 | July 2025 | August 2025 | September 2025 | October 2025 | November 2025 | December 2025 | January 2026 | February 2026 | March 2026 | April 2026 | May 2026 | June 2026 | July 2026 | August 2026 | September 2026 | October 2026 | November 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| School measurements | 65 | 516 | 272 | 57 | 46 | 7 | 4 | 24 | 0 | 0 | 0 | 14 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …with a usable traceroute | 65 (100.0%) | 516 (100.0%) | 272 (100.0%) | 57 (100.0%) | 46 (100.0%) | 7 (100.0%) | 4 (100.0%) | 24 (100.0%) | 0 | 0 | 0 | 14 (100.0%) | 3 (100.0%) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total rows | 65 | 516 | 272 | 57 | 46 | 7 | 4 | 24 | 0 | 0 | 0 | 14 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Unique school IPs | 2 | 14 | 22 | 8 | 4 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …from schools geolocated abroad | 0 | 10 | 86 | 29 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 65 | 516 | 272 | 57 | 46 | 7 | 4 | 24 | 0 | 0 | 0 | 14 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Date range | 2025-02-07 to 2025-02-28 | 2025-03-01 to 2025-03-30 | 2025-04-01 to 2025-04-29 | 2025-05-02 to 2025-05-30 | 2025-06-01 to 2025-06-27 | 2025-07-21 to 2025-07-31 | 2025-08-10 to 2025-08-24 | 2025-09-12 to 2025-09-25 | nan to nan | nan to nan | nan to nan | 2026-01-24 to 2026-01-26 | 2026-02-11 to 2026-02-21 | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **October 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-10, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **November 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-11, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **December 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-12, so this period is filtered with the IPs listed through 2025-09. Schools that changed address since then are not counted.

> **March 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-03, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **April 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-04, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **May 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-05, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **June 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-06, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **July 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-07, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **August 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-08, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **September 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-09, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **October 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-10, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **November 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-11, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

### Destination Servers

| Server | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lis03 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | -- | -- | 0.0% | 0.0% | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| los02 | 65 | 514 | 272 | 48 | 46 | 7 | 4 | 24 | -- | -- | -- | 14 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 100.0% | 99.6% | 100.0% | 84.2% | 100.0% | 100.0% | 100.0% | 100.0% | -- | -- | -- | 100.0% | 100.0% | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| nbo01 | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 3.5% | 0.0% | 0.0% | 0.0% | 0.0% | -- | -- | -- | 0.0% | 0.0% | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| nbo328977 | -- | -- | -- | 7 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 12.3% | 0.0% | 0.0% | 0.0% | 0.0% | -- | -- | -- | 0.0% | 0.0% | -- | -- | -- | -- | -- | -- | -- | -- | -- |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | -- | -- | 240 | 1 | 79 | 1 | 6 | 1 | -- | -- | 7 | 1 | 4 | 1 | 24 | 1 | -- | -- | -- | -- | -- | -- | 14 | 1 | 3 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS209049](https://asrank.caida.org/asns/209049) | MICHCOM LIMITED | 63 | 1 | 194 | 1 | 60 | 1 | 16 | 1 | 31 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | 10 | 2 | 92 | 10 | 24 | 4 | 8 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS37164](https://asrank.caida.org/asns/37164) | Orange (SL) Limited | 2 | 1 | 66 | 9 | 41 | 10 | 6 | 1 | 7 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs(SL) Limited | -- | -- | 6 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Limited | -- | -- | -- | -- | -- | -- | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### February 2025

The AS-level graph for this period contains 6 autonomous systems connected by 5 observed edges, built from 65 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 5 | 65 |
| AS-city | 10 | 9 | 65 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 9 autonomous systems connected by 8 observed edges, built from 516 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 21 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 8 | 516 |
| AS-city | 21 | 20 | 516 |
- IXP nodes in AS-city graph: **1**

### April 2025

The AS-level graph for this period contains 8 autonomous systems connected by 7 observed edges, built from 272 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 18 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 7 | 272 |
| AS-city | 18 | 17 | 272 |
- IXP nodes in AS-city graph: **1**

### May 2025

The AS-level graph for this period contains 12 autonomous systems connected by 10 observed edges, built from 55 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 31 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 10 | 55 |
| AS-city | 31 | 30 | 55 |
- IXP nodes in AS-city graph: **2**

### June 2025

The AS-level graph for this period contains 7 autonomous systems connected by 6 observed edges, built from 46 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 14 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 6 | 46 |
| AS-city | 14 | 14 | 46 |
- IXP nodes in AS-city graph: **1**

### July 2025

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 7 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 7 |
| AS-city | 8 | 7 | 7 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 4 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 4 |
| AS-city | 8 | 7 | 4 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 24 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 24 |
| AS-city | 9 | 8 | 24 |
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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 14 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 14 |
| AS-city | 12 | 12 | 14 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 3 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 3 |
| AS-city | 13 | 16 | 3 |
- IXP nodes in AS-city graph: **0**

### March 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### April 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### August 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### September 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### October 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### November 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### February 2025

Across all destinations this period, traceroutes traverse a mean of **16.9 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 10,149 km (median 10,149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.9 / 17.0 | 16.9 / 17.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 10149.1 / 10149.1 | 10149.1 / 10149.1 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **16.5 IP hops** and cross **4.8 autonomous systems** on average. The mean geographic path distance is 10,090 km (median 10,149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.5 / 17.0 | 16.5 / 17.0 |
| **AS Path Length** | 4.8 / 5.0 | 4.8 / 5.0 |
| **Geographic Distance (km)** | 10090.2 / 10149.1 | 10090.2 / 10149.1 |
| **Countries Traversed** | 3.9 / 4.0 | 3.9 / 4.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **13.3 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 9,217 km (median 10,149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.3 / 17.0 | 13.3 / 17.0 |
| **AS Path Length** | 3.8 / 5.0 | 3.8 / 5.0 |
| **Geographic Distance (km)** | 9217.3 / 10149.1 | 9217.3 / 10149.1 |
| **Countries Traversed** | 3.0 / 4.0 | 3.0 / 4.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **11.8 IP hops** and cross **3.4 autonomous systems** on average. The mean geographic path distance is 7,854 km (median 7,777 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.8 / 11.0 | 11.8 / 11.0 |
| **AS Path Length** | 3.4 / 3.0 | 3.4 / 3.0 |
| **Geographic Distance (km)** | 7853.6 / 7777.5 | 7853.6 / 7777.5 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **15.0 IP hops** and cross **4.3 autonomous systems** on average. The mean geographic path distance is 9,737 km (median 10,149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.0 / 17.0 | 15.0 / 17.0 |
| **AS Path Length** | 4.3 / 5.0 | 4.3 / 5.0 |
| **Geographic Distance (km)** | 9736.7 / 10149.1 | 9736.7 / 10149.1 |
| **Countries Traversed** | 3.5 / 4.0 | 3.5 / 4.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **17.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 10,149 km (median 10,149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 17.0 / 17.0 | 17.0 / 17.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 10149.1 / 10149.1 | 10149.1 / 10149.1 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **17.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 10,150 km (median 10,150 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 17.0 / 17.0 | 17.0 / 17.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 10149.8 / 10149.8 | 10149.8 / 10149.8 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **17.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 10,149 km (median 10,149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 17.0 / 17.0 | 17.0 / 17.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 10148.8 / 10148.8 | 10148.8 / 10148.8 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **18.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 19,272 km (median 21,912 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 18.0 / 18.0 | 18.0 / 18.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 19272.4 / 21912.5 | 19272.4 / 21912.5 |
| **Countries Traversed** | 6.0 / 6.0 | 6.0 / 6.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **17.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 17,948 km (median 21,849 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 17.0 / 17.0 | 17.0 / 17.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 17948.4 / 21849.2 | 17948.4 / 21849.2 |
| **Countries Traversed** | 4.7 / 5.0 | 4.7 / 5.0 |
*(mean / median)*

### March 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### April 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### August 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### September 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### October 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### November 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 65 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 65)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 65 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37164](https://asrank.caida.org/asns/37164) | Orange (SL) Limited | 0.0% | 2 | -- |
| [AS209049](https://asrank.caida.org/asns/209049) | MICHCOM LIMITED | 0.0% | 63 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 10 / 516 = 1.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.9% of tests cross at least one IXP (10 / 516)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis03 | 0.0% | 0.00 | 2 |
| los02 | 1.9% | 0.02 | 514 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 10 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (100.0%) |
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 240 | -- |
| [AS37164](https://asrank.caida.org/asns/37164) | Orange (SL) Limited | 0.0% | 66 | -- |
| [AS209049](https://asrank.caida.org/asns/209049) | MICHCOM LIMITED | 0.0% | 194 | -- |
| [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs(SL) Limited | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 10 | NG | los02 |

### April 2025

With a crossing rate of $f_{\text{IXP}} = 92 / 272 = 33.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 33.8% of tests cross at least one IXP (92 / 272)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 33.8% | 0.34 | 272 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 92 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (100.0%) |
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 79 | -- |
| [AS37164](https://asrank.caida.org/asns/37164) | Orange (SL) Limited | 0.0% | 41 | -- |
| [AS209049](https://asrank.caida.org/asns/209049) | MICHCOM LIMITED | 0.0% | 60 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 92 | NG | los02 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 22 / 57 = 38.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 38.6% of tests cross at least one IXP (22 / 57)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 41.7% | 0.42 | 48 |
| nbo01 | 100.0% | 1.00 | 2 |
| nbo328977 | 0.0% | 0.00 | 7 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **91.7%** | 24 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (83.3%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (8.3%) |
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 6 | -- |
| [AS37006](https://asrank.caida.org/asns/37006) | Liquid Telecommunication Rwanda Li. | 0.0% | 5 | -- |
| [AS37164](https://asrank.caida.org/asns/37164) | Orange (SL) Limited | 0.0% | 6 | -- |
| [AS209049](https://asrank.caida.org/asns/209049) | MICHCOM LIMITED | 0.0% | 16 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 20 | NG | los02 |
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 2 | KE | nbo01 |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 4 / 46 = 8.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.7% of tests cross at least one IXP (4 / 46)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 8.7% | 0.09 | 46 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 50.0% | 8 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (50.0%) |
| [AS37164](https://asrank.caida.org/asns/37164) | Orange (SL) Limited | 0.0% | 7 | -- |
| [AS209049](https://asrank.caida.org/asns/209049) | MICHCOM LIMITED | 0.0% | 31 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 4 | NG | los02 |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 7 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 7)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 7 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 7 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 4 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 4)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 4 | -- |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 24 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 24)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 24 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 24 | -- |

### October 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### November 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### December 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 14 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 14)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 14 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 3 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 3)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | Africell Sierra Leone Limited | 0.0% | 3 | -- |

### March 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### April 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### May 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### June 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### July 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### August 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### September 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### October 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### November 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### February 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 65 |
| FR | 100.0% **DOMINANT** | 65 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 65 |
| ZA | 100.0% **DOMINANT** | 65 |

### March 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 98.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 98.1% **DOMINANT** | 506 |
| FR | 98.1% **DOMINANT** | 506 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 516 |
| ZA | 97.7% **DOMINANT** | 504 |

### April 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 66.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 66.2% **DOMINANT** | 180 |
| FR | 66.2% **DOMINANT** | 180 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 272 |
| ZA | 66.2% **DOMINANT** | 180 |

### May 2025

By IP geolocation, **GB** is the most common transit country (49.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 49.1% | 28 |
| FR | 49.1% | 28 |
| UG | 8.8% | 5 |
| RW | 8.8% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 87.7% **DOMINANT** | 50 |
| ZA | 49.1% | 28 |
| GB | 8.8% | 5 |
| RW | 8.8% | 5 |

### June 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 82.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 82.6% **DOMINANT** | 38 |
| FR | 82.6% **DOMINANT** | 38 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 46 |
| ZA | 82.6% **DOMINANT** | 38 |

### July 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 7 |
| FR | 100.0% **DOMINANT** | 7 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 7 |
| ZA | 100.0% **DOMINANT** | 7 |

### August 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 4 |
| FR | 100.0% **DOMINANT** | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 4 |
| ZA | 100.0% **DOMINANT** | 4 |

### September 2025

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 24 |
| FR | 100.0% **DOMINANT** | 24 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 24 |
| ZA | 100.0% **DOMINANT** | 24 |

### October 2025


### November 2025


### December 2025


### January 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 14 |
| FR | 100.0% **DOMINANT** | 14 |
| US | 71.4% **DOMINANT** | 10 |
| ES | 28.6% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 14 |
| ZA | 100.0% **DOMINANT** | 14 |

### February 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 3 |
| FR | 100.0% **DOMINANT** | 3 |
| US | 66.7% **DOMINANT** | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 3 |
| ZA | 100.0% **DOMINANT** | 3 |

### March 2026


### April 2026


### May 2026


### June 2026


### July 2026


### August 2026


### September 2026


### October 2026


### November 2026


---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from SL is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### February 2025

65 of 65 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 100.0% | 65 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 100.0% | 65 |
| FR → GB | 100.0% | 65 |
| GB → NG | 100.0% | 65 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 65 | 1 | SL (100%) *(first hop)* | -- |
| GB | 65 | 1 | FR (100%) **gated** | FR |
| NG | 65 | 1 | GB (100%) **gated** | FR, GB |

Gated relationships found: **GB** behind **FR** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

516 of 516 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 97.7% | 504 |
| `SL -> NG` | 1.9% | 10 |
| `SL -> FR -> GB -> PT` | 0.4% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 98.1% | 506 |
| FR → GB | 98.1% | 506 |
| GB → NG | 97.7% | 504 |
| SL → NG | 1.9% | 10 |
| GB → PT | 0.4% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 514 | 2 | GB (98%) **gated** | -- |
| FR | 506 | 1 | SL (100%) *(first hop)* | -- |
| GB | 506 | 1 | FR (100%) **gated** | FR |
| PT | 2 | 1 | GB (100%) **gated** | FR, GB |

Gated relationships found: **NG** behind **GB** (98%), **GB** behind **FR** (100%), **PT** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

272 of 272 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 66.2% | 180 |
| `SL -> NG` | 33.8% | 92 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 66.2% | 180 |
| FR → GB | 66.2% | 180 |
| GB → NG | 66.2% | 180 |
| SL → NG | 33.8% | 92 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 272 | 2 | GB (66%) | -- |
| FR | 180 | 1 | SL (100%) *(first hop)* | -- |
| GB | 180 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

57 of 57 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 49.1% | 28 |
| `SL -> NG` | 35.1% | 20 |
| `SL -> RW -> UG -> KE` | 8.8% | 5 |
| `SL -> KE` | 7.0% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 49.1% | 28 |
| FR → GB | 49.1% | 28 |
| GB → NG | 49.1% | 28 |
| SL → NG | 35.1% | 20 |
| SL → RW | 8.8% | 5 |
| RW → UG | 8.8% | 5 |
| UG → KE | 8.8% | 5 |
| SL → KE | 7.0% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 48 | 2 | GB (58%) | -- |
| FR | 28 | 1 | SL (100%) *(first hop)* | -- |
| GB | 28 | 1 | FR (100%) **gated** | FR |
| KE | 9 | 2 | UG (56%) | -- |
| RW | 5 | 1 | SL (100%) *(first hop)* | -- |
| UG | 5 | 1 | RW (100%) **gated** | RW |

Gated relationships found: **GB** behind **FR** (100%), **UG** behind **RW** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

46 of 46 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 82.6% | 38 |
| `SL -> NG` | 17.4% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 82.6% | 38 |
| FR → GB | 82.6% | 38 |
| GB → NG | 82.6% | 38 |
| SL → NG | 17.4% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 46 | 2 | GB (83%) **gated** | -- |
| FR | 38 | 1 | SL (100%) *(first hop)* | -- |
| GB | 38 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **NG** behind **GB** (83%), **GB** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

7 of 7 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 100.0% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 100.0% | 7 |
| FR → GB | 100.0% | 7 |
| GB → NG | 100.0% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 7 | 1 | SL (100%) *(first hop)* | -- |
| GB | 7 | 1 | FR (100%) **gated** | FR |
| NG | 7 | 1 | GB (100%) **gated** | FR, GB |

Gated relationships found: **GB** behind **FR** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

4 of 4 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 100.0% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 100.0% | 4 |
| FR → GB | 100.0% | 4 |
| GB → NG | 100.0% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 4 | 1 | SL (100%) *(first hop)* | -- |
| GB | 4 | 1 | FR (100%) **gated** | FR |
| NG | 4 | 1 | GB (100%) **gated** | FR, GB |

Gated relationships found: **GB** behind **FR** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

24 of 24 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> NG` | 100.0% | 24 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 100.0% | 24 |
| FR → GB | 100.0% | 24 |
| GB → NG | 100.0% | 24 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 24 | 1 | SL (100%) *(first hop)* | -- |
| GB | 24 | 1 | FR (100%) **gated** | FR |
| NG | 24 | 1 | GB (100%) **gated** | FR, GB |

Gated relationships found: **GB** behind **FR** (100%), **NG** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

14 of 14 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> GB -> US -> NG` | 71.4% | 10 |
| `SL -> FR -> ES -> GB -> NG` | 28.6% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 100.0% | 14 |
| FR → GB | 71.4% | 10 |
| GB → US | 71.4% | 10 |
| US → NG | 71.4% | 10 |
| FR → ES | 28.6% | 4 |
| ES → GB | 28.6% | 4 |
| GB → NG | 28.6% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 14 | 1 | SL (100%) *(first hop)* | -- |
| GB | 14 | 2 | FR (71%) | FR |
| NG | 14 | 2 | US (71%) | FR, GB |
| US | 10 | 1 | GB (100%) **gated** | FR, GB |
| ES | 4 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **US** behind **GB** (100%), **ES** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

3 of 3 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SL -> FR -> US -> GB -> NG` | 66.7% | 2 |
| `SL -> FR -> GB -> NG` | 33.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SL → FR | 100.0% | 3 |
| GB → NG | 100.0% | 3 |
| FR → US | 66.7% | 2 |
| US → GB | 66.7% | 2 |
| FR → GB | 33.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 3 | 1 | SL (100%) *(first hop)* | -- |
| GB | 3 | 2 | US (67%) | FR |
| NG | 3 | 1 | GB (100%) **gated** | FR, GB |
| US | 2 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **NG** behind **GB** (100%), **US** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### February 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 65 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 65 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 65 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS209049](https://asrank.caida.org/asns/209049) (Michcom Limited) | 63 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### March 2025

Chokepoint coverage: **98.1%** of international tests traverse the single most-used transit AS (AS174), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.992$, top operator AS16637 carries 99.6% of tests (10 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.992$, top operator AS16637 carries 99.6% of tests (10 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.992$, top operator AS16637 carries 99.6% of tests (10 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 506 | 98.1% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 504 | 97.7% |
| 3 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 500 | 96.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 10 | 0.00 | direct |
| [AS36988](https://asrank.caida.org/asns/36988) (Africell Sierra Leone Li.) | 240 | 0.99 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37164](https://asrank.caida.org/asns/37164) (Orange (SL) Limited) | 66 | 0.97 | [AS16637](https://asrank.caida.org/asns/16637) (98%) |
| [AS209049](https://asrank.caida.org/asns/209049) (Michcom Limited) | 194 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329109](https://asrank.caida.org/asns/329109) (Zoodlabs) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### April 2025

Chokepoint coverage: **66.2%** of international tests traverse the single most-used transit AS (AS329109), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (92 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (92 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (92 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 180 | 66.2% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 180 | 66.2% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 180 | 66.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 92 | 0.00 | direct |
| [AS36988](https://asrank.caida.org/asns/36988) (Africell Sierra Leone Li.) | 79 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37164](https://asrank.caida.org/asns/37164) (Orange (SL) Limited) | 41 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS209049](https://asrank.caida.org/asns/209049) (Michcom Limited) | 60 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### May 2025

Chokepoint coverage: **49.1%** of international tests traverse the single most-used transit AS (AS329109), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.743$, top operator AS16637 carries 84.8% of tests (24 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.743$, top operator AS16637 carries 84.8% of tests (24 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.743$, top operator AS16637 carries 84.8% of tests (24 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 28 | 49.1% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 28 | 49.1% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 28 | 49.1% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 5 | 8.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 24 | 0.00 | direct |
| [AS36988](https://asrank.caida.org/asns/36988) (Africell Sierra Leone Li.) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37006](https://asrank.caida.org/asns/37006) (Liquid Telecommunication.) | 5 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS37164](https://asrank.caida.org/asns/37164) (Orange (SL) Limited) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS209049](https://asrank.caida.org/asns/209049) (Michcom Limited) | 16 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### June 2025

Chokepoint coverage: **82.6%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (8 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (8 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (8 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 38 | 82.6% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 38 | 82.6% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 38 | 82.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 8 | 0.00 | direct |
| [AS37164](https://asrank.caida.org/asns/37164) (Orange (SL) Limited) | 7 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS209049](https://asrank.caida.org/asns/209049) (Michcom Limited) | 31 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### July 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 7 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 7 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 7 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) (Africell Sierra Leone Li.) | 7 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### August 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 4 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 4 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 100.0% |


### September 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 24 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 24 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 24 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) (Africell Sierra Leone Li.) | 24 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### January 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 14 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 14 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 14 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) (Africell Sierra Leone Li.) | 14 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### February 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS329109), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS329109](https://asrank.caida.org/asns/329109) | Zoodlabs | SL | 3 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 3 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 100.0% |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### February 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1168), and lowest for **5 AS hops** (mean loss 0.1168). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 63 | 0.1028 | 0.1168 | [0.0327, 0.1756] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1201), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 65 | 10,149 | 0.1097 | 0.1201 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2165), and lowest for **5 AS hops** (mean loss 0.0779). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 10 | 0.1225 | 0.1244 | [0.1139, 0.1501] |
| 4 | 7 | 0.2646 | 0.2165 | [0.1554, 0.2998] |
| 5 | 433 | 0.0058 | 0.0779 | [0.0000, 0.1214] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1081), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 516 | 10,149 | 0.0256 | 0.1081 |

### April 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0963), and lowest for **5 AS hops** (mean loss 0.0743). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 92 | 0.0542 | 0.0963 | [0.0152, 0.1421] |
| 5 | 139 | 0.0069 | 0.0743 | [0.0000, 0.1137] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1141), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 6 | 1,897 | 0.1062 | 0.1098 |
| $>5{,}000$ km | 266 | 10,149 | 0.0375 | 0.1141 |

### May 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2502), and lowest for **2 AS hops** (mean loss 0.1534). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 22 | 0.1232 | 0.1534 | [0.0075, 0.2350] |
| 3 | 4 | 0.2309 | 0.2502 | [0.1467, 0.3344] |
| 5 | 22 | 0.2330 | 0.1973 | [0.0517, 0.2616] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1760), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 8 | 877 | 0.1044 | 0.1470 |
| $>5{,}000$ km | 48 | 10,149 | 0.1850 | 0.1760 |

### June 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1294), and lowest for **2 AS hops** (mean loss 0.0481). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 8 | 0.0588 | 0.0481 | [0.0348, 0.0721] |
| 5 | 31 | 0.1236 | 0.1294 | [0.0327, 0.2102] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1234), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 46 | 10,149 | 0.1213 | 0.1234 |

### July 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0041), and lowest for **5 AS hops** (mean loss 0.0041). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 7 | 0.0000 | 0.0041 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0041), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 7 | 10,149 | 0.0000 | 0.0041 |

### August 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0041), and lowest for **5 AS hops** (mean loss 0.0041). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 4 | 0.0001 | 0.0041 | [0.0000, 0.0042] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0041), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 4 | 10,150 | 0.0001 | 0.0041 |

### September 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0081), and lowest for **5 AS hops** (mean loss 0.0081). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 24 | 0.0005 | 0.0081 | [0.0000, 0.0044] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0081), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 24 | 10,149 | 0.0005 | 0.0081 |

### October 2025


### November 2025


### December 2025


### January 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0028), and lowest for **5 AS hops** (mean loss 0.0028). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 14 | 0.0000 | 0.0028 | [0.0000, 0.0018] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0028), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 14 | 21,912 | 0.0000 | 0.0028 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0001), and lowest for **5 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 3 | 0.0001 | 0.0001 | [0.0000, 0.0002] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0001), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 3 | 21,849 | 0.0001 | 0.0001 |

### March 2026


### April 2026


### May 2026


### June 2026


### July 2026


### August 2026


### September 2026


### October 2026


### November 2026


---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### February 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 216.2$ ms and loss $\geq 0.1028$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 216.2$ ms, loss $\geq 0.1028$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS209049](https://asrank.caida.org/asns/209049) | 1 | 216.2 | 8.1 | 0.1028 | 1 |

### March 2025

16.7% of schools (2 of 12) are underserved (RTT $\geq 224.5$ ms and loss $\geq 0.3415$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **2** (16.7%)
- Thresholds: RTT $\geq 224.5$ ms, loss $\geq 0.3415$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37164](https://asrank.caida.org/asns/37164) | 8 | 222.5 | 2.3 | 0.3369 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 137.7 | 30.6 | 0.1409 | 0 |
| [AS36988](https://asrank.caida.org/asns/36988) | 1 | 205.3 | 65.9 | 0.0001 | 0 |
| [AS209049](https://asrank.caida.org/asns/209049) | 1 | 207.3 | 9.5 | 0.1471 | 0 |
| [AS329109](https://asrank.caida.org/asns/329109) | 1 | 214.8 | 20.3 | 0.2646 | 0 |

### April 2025

21.4% of schools (3 of 14) are underserved (RTT $\geq 208.4$ ms and loss $\geq 0.1863$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **3** (21.4%)
- Thresholds: RTT $\geq 208.4$ ms, loss $\geq 0.1863$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 8 | 144.4 | 36.5 | 0.1241 | 0 |
| [AS37164](https://asrank.caida.org/asns/37164) | 4 | 219.9 | 1.0 | 0.2640 | 2 |
| [AS36988](https://asrank.caida.org/asns/36988) | 1 | 203.6 | 71.4 | 0.0000 | 0 |
| [AS209049](https://asrank.caida.org/asns/209049) | 1 | 208.5 | 7.0 | 0.1873 | 1 |

### May 2025

16.7% of schools (1 of 6) are underserved (RTT $\geq 194.6$ ms and loss $\geq 0.2057$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **6**
- Underserved (top quartile RTT + loss): **1** (16.7%)
- Thresholds: RTT $\geq 194.6$ ms, loss $\geq 0.2057$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 147.4 | 23.1 | 0.0661 | 0 |
| [AS36988](https://asrank.caida.org/asns/36988) | 1 | 203.1 | 8.8 | 0.0000 | 0 |
| [AS37006](https://asrank.caida.org/asns/37006) | 1 | 21.9 | 2.5 | 0.2309 | 0 |
| [AS37164](https://asrank.caida.org/asns/37164) | 1 | 0.0 | 0.0 | 0.0000 | 0 |
| [AS209049](https://asrank.caida.org/asns/209049) | 1 | 206.6 | 11.5 | 0.2601 | 1 |

### June 2025

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 251.3$ ms and loss $\geq 0.1511$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 251.3$ ms, loss $\geq 0.1511$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 138.9 | 32.0 | 0.0712 | 0 |
| [AS37164](https://asrank.caida.org/asns/37164) | 1 | 231.3 | 2.5 | 0.1786 | 0 |
| [AS209049](https://asrank.caida.org/asns/209049) | 1 | 271.4 | 1.8 | 0.1236 | 0 |

### July 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 285.4$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 285.4$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | 1 | 285.4 | 1.4 | 0.0000 | 1 |

### August 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### September 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 232.7$ ms and loss $\geq 0.0005$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 232.7$ ms, loss $\geq 0.0005$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | 1 | 232.7 | 8.2 | 0.0005 | 1 |

### October 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### November 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### December 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### January 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 203.5$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 203.5$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36988](https://asrank.caida.org/asns/36988) | 1 | 203.5 | 12.7 | 0.0000 | 1 |

### February 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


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

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### August 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### September 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### October 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### November 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **28.6 ms** between the best hour (15:00, 204.4 ms) and the worst (11:00, 233.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **13:00** (17 tests); quietest: 11:00 (1)
- Median RTT: best at 15:00 (204.4 ms), worst at 11:00 (233.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10 | 204.5 | 8.1 | 0.0292 |
| Tuesday | 6 | 205.7 | 13.6 | 0.0352 |
| Wednesday | 18 | 217.3 | 5.0 | 0.1028 |
| Thursday | 15 | 214.6 | 9.4 | 0.1756 |
| Friday | 12 | 216.2 | 10.4 | 0.0640 |
| Sunday | 4 | 222.5 | 6.0 | 0.1272 |

- Tests/day: mean=6, min=1, max=12
- IPs/day: mean=1

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **26.3 ms** between the best hour (00:00, 191.6 ms) and the worst (20:00, 217.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (56 tests); quietest: 20:00 (1)
- Median RTT: best at 00:00 (191.6 ms), worst at 20:00 (217.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 68 | 212.0 | 12.0 | 0.1382 |
| Tuesday | 73 | 206.2 | 10.4 | 0.0976 |
| Wednesday | 107 | 213.6 | 26.5 | 0.0034 |
| Thursday | 73 | 208.0 | 16.0 | 0.0066 |
| Friday | 93 | 205.5 | 10.6 | 0.0577 |
| Saturday | 51 | 213.7 | 31.3 | 0.0034 |
| Sunday | 51 | 207.0 | 3.5 | 0.1823 |

- Tests/day: mean=17, min=3, max=67
- IPs/day: mean=2

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **97.5 ms** between the best hour (18:00, 132.0 ms) and the worst (19:00, 229.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (49 tests); quietest: 01:00 (2)
- Median RTT: best at 18:00 (132.0 ms), worst at 19:00 (229.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 26 | 215.7 | 44.9 | 0.1421 |
| Tuesday | 62 | 206.4 | 10.5 | 0.1091 |
| Wednesday | 59 | 203.4 | 22.5 | 0.0386 |
| Thursday | 38 | 213.9 | 5.6 | 0.1041 |
| Friday | 57 | 204.5 | 12.2 | 0.0369 |
| Saturday | 26 | 200.5 | 69.7 | 0.0016 |
| Sunday | 4 | 170.4 | 15.4 | 0.0089 |

- Tests/day: mean=10, min=1, max=36
- IPs/day: mean=2

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **219.5 ms** between the best hour (08:00, 0.0 ms) and the worst (17:00, 219.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **14:00** (12 tests); quietest: 05:00 (1)
- Median RTT: best at 08:00 (0.0 ms), worst at 17:00 (219.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3 | 26.7 | 2.5 | 0.3564 |
| Tuesday | 19 | 169.1 | 5.7 | 0.1300 |
| Wednesday | 5 | 194.2 | 14.6 | 0.1563 |
| Thursday | 12 | 206.3 | 13.6 | 0.2330 |
| Friday | 10 | 206.6 | 0.4 | 0.2370 |
| Sunday | 8 | 129.3 | 39.8 | 0.0042 |

- Tests/day: mean=5, min=1, max=12
- IPs/day: mean=1

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **145.4 ms** between the best hour (15:00, 139.4 ms) and the worst (11:00, 284.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (11 tests); quietest: 23:00 (1)
- Median RTT: best at 15:00 (139.4 ms), worst at 11:00 (284.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8 | 284.7 | 3.9 | 0.0429 |
| Tuesday | 6 | 218.0 | 0.3 | 0.0624 |
| Wednesday | 17 | 231.3 | 0.6 | 0.2102 |
| Thursday | 6 | 139.4 | 32.7 | 0.0747 |
| Sunday | 9 | 271.0 | 10.2 | 0.1316 |

- Tests/day: mean=7, min=2, max=12
- IPs/day: mean=2

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **61.4 ms** between the best hour (12:00, 272.2 ms) and the worst (14:00, 333.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **15:00** (4 tests); quietest: 11:00 (1)
- Median RTT: best at 12:00 (272.2 ms), worst at 14:00 (333.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 285.4 | 1.4 | 0.0000 |
| Thursday | 3 | 281.7 | 0.3 | 0.0000 |

- Tests/day: mean=4, min=3, max=4
- IPs/day: mean=1

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **141.8 ms** between the best hour (09:00, 200.4 ms) and the worst (16:00, 342.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (1 tests); quietest: 00:00 (1)
- Median RTT: best at 09:00 (200.4 ms), worst at 16:00 (342.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 1 | 342.2 | 0.1 | 0.0163 |
| Thursday | 1 | 200.4 | 17.2 | 0.0000 |
| Sunday | 2 | 208.4 | 16.8 | 0.0001 |

- Tests/day: mean=1, min=1, max=1
- IPs/day: mean=1

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **74.9 ms** between the best hour (06:00, 220.5 ms) and the worst (08:00, 295.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **06:00** (5 tests); quietest: 01:00 (1)
- Median RTT: best at 06:00 (220.5 ms), worst at 08:00 (295.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Thursday | 1 | 230.9 | 18.0 | 0.0000 |
| Friday | 11 | 232.9 | 7.6 | 0.0001 |
| Saturday | 7 | 235.3 | 4.4 | 0.0029 |
| Sunday | 5 | 232.2 | 18.1 | 0.0001 |

- Tests/day: mean=6, min=1, max=11
- IPs/day: mean=1

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **32.2 ms** between the best hour (18:00, 191.6 ms) and the worst (13:00, 223.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **14:00** (4 tests); quietest: 11:00 (1)
- Median RTT: best at 18:00 (191.6 ms), worst at 13:00 (223.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 203.7 | 9.2 | 0.0011 |
| Saturday | 5 | 201.8 | 19.9 | 0.0000 |
| Sunday | 5 | 203.7 | 16.9 | 0.0006 |

- Tests/day: mean=5, min=4, max=5
- IPs/day: mean=1

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._

There is a pronounced diurnal RTT swing of **37.6 ms** between the best hour (17:00, 208.4 ms) and the worst (20:00, 246.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **17:00** (1 tests); quietest: 17:00 (1)
- Median RTT: best at 17:00 (208.4 ms), worst at 20:00 (246.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Wednesday | 2 | 209.4 | 29.2 | 0.0002 |
| Saturday | 1 | 246.1 | 0.3 | 0.0000 |

- Tests/day: mean=2, min=1, max=2
- IPs/day: mean=1

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Freetown)._


---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### February 2025

Reachability is high at 96.9%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 96.9% | 65 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.52, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 5.52 | 5.52 | 65 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 65 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability stands at 87.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 87.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis03 | 50.0% | 2 |
| los02 | 87.4% | 514 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.42, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis03 | 2.00 | 2.00 | 2 |
| los02 | 5.44 | 5.52 | 514 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 14
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 516 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability stands at 84.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 84.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 84.9% | 272 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.00, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 4.00 | 5.52 | 272 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 20
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 22 / 272 measurements have a reverse traceroute (8.1%)

### May 2025

Reachability stands at 86.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 86.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 87.5% | 48 |
| nbo01 | 100.0% | 2 |
| nbo328977 | 71.4% | 7 |

The median detour ratio $\rho = 1.19$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.24$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.24, median=1.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 3.64 | 5.52 | 48 |
| nbo01 | 1.03 | 1.03 | 2 |
| nbo328977 | 1.13 | 1.19 | 7 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 10 / 57 measurements have a reverse traceroute (17.5%)

### June 2025

Reachability stands at 84.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 84.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 84.8% | 46 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.74, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 4.74 | 5.52 | 46 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 10 / 46 measurements have a reverse traceroute (21.7%)

### July 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 7 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.52, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 5.52 | 5.52 | 7 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5 / 7 measurements have a reverse traceroute (71.4%)

### August 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 4 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.52, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 5.52 | 5.52 | 4 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 24 |

The median detour ratio $\rho = 5.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.52, median=5.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 5.52 | 5.52 | 24 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5 / 24 measurements have a reverse traceroute (20.8%)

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

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 14 |

The median detour ratio $\rho = 11.93$ is substantially above 1.0, indicating that typical school traffic travels roughly 11.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.49, median=11.93
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 10.49 | 11.93 | 14 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 14 measurements have a reverse traceroute (7.1%)

### February 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 3 |

The median detour ratio $\rho = 11.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 11.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.77, median=11.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 9.77 | 11.89 | 3 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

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


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### August 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### September 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### October 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### November 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### February 2025

The single largest RTT contributor is **AS174**, adding a mean of **110.9 ms** per traceroute (52.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 110.9 | 108.5 | 52.3% | 65 |
| [AS16637](https://asrank.caida.org/asns/16637) | 101.7 | 0.3 | 48.8% | 65 |
| [AS29465](https://asrank.caida.org/asns/29465) | 4.3 | 1.6 | 2.0% | 65 |
| [AS329109](https://asrank.caida.org/asns/329109) | 8.7 | 11.4 | 4.1% | 65 |
| [AS209049](https://asrank.caida.org/asns/209049) | 0.0 | 0.0 | 0.0% | 63 |

By country, **FR** contributes the most to RTT with a mean of 25.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| FR | 25.9 | 0.4 | 260 |
| GB | 27.3 | 0.2 | 260 |
| SL | 2.9 | 0.0 | 193 |
| NG | 2.9 | 0.9 | 96 |

### March 2025

The single largest RTT contributor is **AS29465**, adding a mean of **5.0 ms** per traceroute (2.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 5.0 | 1.6 | 2.8% | 514 |
| [AS174](https://asrank.caida.org/asns/174) | 113.5 | 114.3 | 54.2% | 506 |
| [AS329109](https://asrank.caida.org/asns/329109) | 5.4 | 0.8 | 2.6% | 506 |
| [AS16637](https://asrank.caida.org/asns/16637) | 84.7 | 0.4 | 40.0% | 504 |
| [AS36988](https://asrank.caida.org/asns/36988) | 1467.8 | 10.4 | 709.9% | 240 |
| [AS209049](https://asrank.caida.org/asns/209049) | 0.0 | 0.0 | 0.0% | 194 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3.9 | 3.8 | 2.9% | 10 |
| [AS6453](https://asrank.caida.org/asns/6453) | 28.6 | 28.6 | 19.4% | 2 |

By country, **FR** contributes the most to RTT with a mean of 26.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| FR | 26.3 | 0.4 | 2,024 |
| GB | 23.9 | 0.2 | 2,024 |
| SL | 202.3 | 0.0 | 1,755 |
| NG | 3.3 | 1.0 | 792 |
| PT | 13.8 | 13.8 | 4 |

### April 2025

The single largest RTT contributor is **AS29465**, adding a mean of **38.7 ms** per traceroute (24.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 38.7 | 1.6 | 24.6% | 264 |
| [AS16637](https://asrank.caida.org/asns/16637) | 82.8 | 0.4 | 40.1% | 180 |
| [AS174](https://asrank.caida.org/asns/174) | 112.2 | 110.1 | 53.5% | 180 |
| [AS329109](https://asrank.caida.org/asns/329109) | 5.2 | 0.2 | 2.5% | 180 |
| [AS14593](https://asrank.caida.org/asns/14593) | 76.3 | 2.1 | 52.8% | 84 |
| [AS36988](https://asrank.caida.org/asns/36988) | 1636.4 | 10.4 | 787.0% | 79 |
| [AS209049](https://asrank.caida.org/asns/209049) | 0.0 | 0.0 | 0.0% | 60 |

By country, **FR** contributes the most to RTT with a mean of 26.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| FR | 26.3 | 0.5 | 720 |
| GB | 23.1 | 0.2 | 720 |
| NG | 25.4 | 1.0 | 656 |
| SL | 218.1 | 0.0 | 597 |

### May 2025

The single largest RTT contributor is **AS29465**, adding a mean of **44.9 ms** per traceroute (30.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 44.9 | 13.7 | 30.4% | 44 |
| [AS16637](https://asrank.caida.org/asns/16637) | 157.5 | 0.6 | 75.0% | 24 |
| [AS174](https://asrank.caida.org/asns/174) | 104.0 | 98.6 | 50.2% | 24 |
| [AS329109](https://asrank.caida.org/asns/329109) | 7.6 | 11.3 | 3.7% | 24 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13551.8 | 52.2 | 9314.1% | 22 |
| [AS209049](https://asrank.caida.org/asns/209049) | 0.0 | 0.0 | 0.0% | 16 |
| [AS328977](https://asrank.caida.org/asns/328977) | 1.8 | 1.9 | 5.9% | 7 |
| [AS36988](https://asrank.caida.org/asns/36988) | 2648.5 | 3972.6 | 1304.0% | 6 |
| [AS30844](https://asrank.caida.org/asns/30844) | 27.1 | 30.5 | 95.7% | 5 |
| [AS37006](https://asrank.caida.org/asns/37006) | 17.9 | 23.3 | 56.8% | 5 |

By country, **NG** contributes the most to RTT with a mean of 2344.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 2344.7 | 1.1 | 128 |
| GB | 41.2 | 0.2 | 96 |
| FR | 24.2 | 4.3 | 96 |
| SL | 200.9 | 0.0 | 80 |
| RW | 3.8 | 0.1 | 26 |
| KE | 5.6 | 1.5 | 25 |
| UG | 0.3 | 0.0 | 7 |

### June 2025

The single largest RTT contributor is **AS29465**, adding a mean of **21.5 ms** per traceroute (14.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 21.5 | 1.9 | 14.9% | 46 |
| [AS174](https://asrank.caida.org/asns/174) | 162.9 | 175.0 | 65.0% | 38 |
| [AS329109](https://asrank.caida.org/asns/329109) | 24.1 | 11.3 | 9.3% | 38 |
| [AS16637](https://asrank.caida.org/asns/16637) | 112.7 | 0.4 | 49.1% | 38 |
| [AS209049](https://asrank.caida.org/asns/209049) | 0.0 | 0.0 | 0.0% | 31 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.2 | 0.2% | 8 |

By country, **FR** contributes the most to RTT with a mean of 38.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| FR | 38.9 | 0.4 | 152 |
| GB | 30.6 | 0.2 | 152 |
| SL | 8.8 | 0.0 | 104 |
| NG | 12.0 | 1.4 | 83 |

### July 2025

The single largest RTT contributor is **AS174**, adding a mean of **182.4 ms** per traceroute (63.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 182.4 | 186.7 | 63.2% | 7 |
| [AS16637](https://asrank.caida.org/asns/16637) | 31.3 | 0.2 | 11.5% | 7 |
| [AS29465](https://asrank.caida.org/asns/29465) | 0.8 | 0.8 | 0.3% | 7 |
| [AS36988](https://asrank.caida.org/asns/36988) | 70.8 | 67.3 | 24.5% | 7 |
| [AS329109](https://asrank.caida.org/asns/329109) | 5.0 | 0.0 | 1.7% | 7 |

By country, **FR** contributes the most to RTT with a mean of 43.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| FR | 43.9 | 31.5 | 28 |
| GB | 9.5 | 0.1 | 28 |
| SL | 18.9 | 0.0 | 28 |
| NG | 0.5 | 0.8 | 12 |

### August 2025

The single largest RTT contributor is **AS174**, adding a mean of **142.1 ms** per traceroute (63.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 142.1 | 134.9 | 63.1% | 4 |
| [AS16637](https://asrank.caida.org/asns/16637) | 10.5 | 9.8 | 4.0% | 4 |
| [AS29465](https://asrank.caida.org/asns/29465) | 0.8 | 0.8 | 0.4% | 4 |
| [AS36988](https://asrank.caida.org/asns/36988) | 926.0 | 5.9 | 448.7% | 4 |
| [AS329109](https://asrank.caida.org/asns/329109) | 4.1 | 2.3 | 1.4% | 4 |

By country, **SL** contributes the most to RTT with a mean of 218.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| SL | 218.8 | 0.0 | 17 |
| FR | 33.5 | 9.5 | 16 |
| GB | 4.7 | 0.2 | 16 |
| NG | 0.4 | 0.4 | 8 |

### September 2025

The single largest RTT contributor is **AS174**, adding a mean of **130.0 ms** per traceroute (52.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 130.0 | 121.5 | 52.7% | 24 |
| [AS16637](https://asrank.caida.org/asns/16637) | 117.7 | 19.5 | 50.9% | 24 |
| [AS29465](https://asrank.caida.org/asns/29465) | 2.4 | 0.8 | 0.9% | 24 |
| [AS36988](https://asrank.caida.org/asns/36988) | 1515.5 | 10.0 | 591.2% | 24 |
| [AS329109](https://asrank.caida.org/asns/329109) | 3.9 | 4.6 | 1.5% | 24 |

By country, **SL** contributes the most to RTT with a mean of 281.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| SL | 281.0 | 0.0 | 130 |
| GB | 30.5 | 0.3 | 96 |
| FR | 41.1 | 5.5 | 72 |
| NG | 1.6 | 0.8 | 36 |

### January 2026

The single largest RTT contributor is **AS174**, adding a mean of **129.6 ms** per traceroute (63.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 129.6 | 120.8 | 63.0% | 14 |
| [AS16637](https://asrank.caida.org/asns/16637) | 12.7 | 12.9 | 6.1% | 14 |
| [AS29465](https://asrank.caida.org/asns/29465) | 17.1 | 1.1 | 8.2% | 14 |
| [AS36988](https://asrank.caida.org/asns/36988) | 11.3 | 13.1 | 5.5% | 14 |
| [AS329109](https://asrank.caida.org/asns/329109) | 7.9 | 10.0 | 3.9% | 14 |

By country, **SL** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| SL | 3.4 | 0.0 | 84 |
| GB | 4.9 | 1.9 | 52 |
| FR | 35.9 | 0.1 | 46 |
| NG | 11.4 | 0.9 | 21 |
| US | 12.3 | 5.4 | 10 |
| ES | 0.0 | 0.0 | 4 |

### February 2026

The single largest RTT contributor is **AS174**, adding a mean of **118.7 ms** per traceroute (53.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 118.7 | 118.2 | 53.6% | 3 |
| [AS16637](https://asrank.caida.org/asns/16637) | 8.9 | 6.9 | 4.1% | 3 |
| [AS29465](https://asrank.caida.org/asns/29465) | 1.0 | 1.0 | 0.5% | 3 |
| [AS36988](https://asrank.caida.org/asns/36988) | 7.3 | 10.5 | 3.2% | 3 |
| [AS329109](https://asrank.caida.org/asns/329109) | 7.5 | 3.2 | 3.5% | 3 |

By country, **SL** contributes the most to RTT with a mean of 2.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| SL | 2.6 | 0.0 | 17 |
| GB | 5.0 | 0.7 | 11 |
| FR | 44.5 | 0.4 | 8 |
| NG | 1.0 | 1.0 | 3 |
| US | 0.0 | 0.0 | 2 |

---

## Comparative Analysis

### Server Selection

| Server | February 2025 % | March 2025 % | Change |
|---|---|---|---|
| lis03 | 0.0% | 0.4% | +0.4pp |
| los02 | 100.0% | 99.6% | -0.4pp |

### Path Metrics (Overall)

| Metric | February 2025 | March 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 16.9 | 16.5 | -0.4 |
| **AS Path Length** (mean) | 5.0 | 4.8 | -0.2 |
| **Geo Distance** (mean) | 10149.1 km | 10090.2 km | -58.9 km |
| **Countries Traversed** (mean) | 4.0 | 3.9 | -0.1 |

### IXP Crossing

- **February 2025:** 0.0% (0 / 65)
- **March 2025:** 1.9% (10 / 516)

| IXP | February 2025 Hops | March 2025 Hops | Countries |
|---|---|---|---|
| IXPN_Lagos | -- | 10 | NG |

### Transit Concentration

| Metric | February 2025 | March 2025 |
|---|---|---|
| International tests | 65 | 516 |
| Unique transit ASNs | 3 | 3 |
| HHI | 0.333 | 0.333 |
| Top-1 share | 100.0% | 98.1% |

### Loss Rate by Distance

| Distance | February 2025 Median Loss | March 2025 Median Loss | February 2025 n | March 2025 n |
|---|---|---|---|---|
| $>5{,}000$ km | 0.1097 | 0.0256 | 65 | 516 |
