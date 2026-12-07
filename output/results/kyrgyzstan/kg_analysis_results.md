# Kyrgyzstan School Traceroute Analysis Results

**Country:** Kyrgyzstan (KG)  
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
| School measurements | 0 | 0 | 0 | 107 | 215 | 133 | 23 | 25 | 65 | 52 | 29 | 51 | 28 | 65 | 42 | 23 | 42 | 22 | 8 | 11 | 30 | 26 | 35 |
| …with a usable traceroute | 0 | 0 | 0 | 107 (100.0%) | 215 (100.0%) | 133 (100.0%) | 23 (100.0%) | 25 (100.0%) | 65 (100.0%) | 52 (100.0%) | 29 (100.0%) | 51 (100.0%) | 28 (100.0%) | 65 (100.0%) | 42 (100.0%) | 23 (100.0%) | 42 (100.0%) | 22 (100.0%) | 8 (100.0%) | 11 (100.0%) | 30 (100.0%) | 26 (100.0%) | 35 (100.0%) |
| Total rows | 0 | 0 | 0 | 107 | 215 | 133 | 23 | 25 | 65 | 52 | 29 | 51 | 28 | 65 | 42 | 23 | 42 | 22 | 8 | 11 | 30 | 26 | 35 |
| Unique school IPs | 0 | 0 | 0 | 29 | 40 | 26 | 11 | 14 | 36 | 21 | 12 | 21 | 14 | 13 | 12 | 10 | 15 | 12 | 6 | 6 | 21 | 20 | 19 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 107 | 215 | 133 | 23 | 25 | 65 | 52 | 11 | 4 | 1 | 0 | 14 | 9 | 1 | 1 | 1 | 0 | 3 | 0 | 4 |
| Date range | nan to nan | nan to nan | nan to nan | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-29 | 2025-06-03 to 2025-06-29 | 2025-07-03 to 2025-07-31 | 2025-08-09 to 2025-08-29 | 2025-09-03 to 2025-09-30 | 2025-10-01 to 2025-10-14 | 2025-11-24 to 2025-11-28 | 2025-12-01 to 2025-12-31 | 2026-01-13 to 2026-01-30 | 2026-02-02 to 2026-02-25 | 2026-03-02 to 2026-03-26 | 2026-04-02 to 2026-04-30 | 2026-05-11 to 2026-05-29 | 2026-06-01 to 2026-06-16 | 2026-07-01 to 2026-07-21 | 2026-08-10 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-29 | 2026-11-04 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2025-04. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2025-04. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2025-04. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| del02 | -- | -- | -- | 1 | -- | -- | -- | -- | 32 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.9% | 0.0% | 0.0% | 0.0% | 0.0% | 49.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| del04 | -- | -- | -- | -- | 15 | -- | -- | -- | 23 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 7.0% | 0.0% | 0.0% | 0.0% | 35.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhe152605 | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 52 | 29 | 51 | 28 | 65 | 42 | 23 | 42 | 22 | 8 | 9 | 3 | 2 | 4 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 15.4% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 81.8% | 10.0% | 7.7% | 11.4% |
| sxr138800 | -- | -- | -- | 106 | 200 | 133 | 23 | 25 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 27 | 24 | 31 | -- | -- | -- | 99.1% | 93.0% | 100.0% | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 18.2% | 90.0% | 92.3% | 88.6% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | -- | -- | -- | -- | -- | -- | 104 | 27 | 208 | 37 | 129 | 25 | 19 | 10 | 25 | 14 | 52 | 27 | 44 | 15 | 29 | 12 | 49 | 20 | 28 | 14 | 65 | 13 | 34 | 7 | 17 | 7 | 35 | 13 | 22 | 12 | -- | -- | 9 | 4 | 16 | 12 | 16 | 12 | 23 | 11 |
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 8 | 6 | 1 | 1 | 13 | 8 | -- | -- | 8 | 5 |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | -- | -- | -- | -- | -- | -- | 2 | 1 | 7 | 3 | 4 | 1 | 4 | 1 | -- | -- | 8 | 6 | 8 | 6 | -- | -- | 2 | 1 | -- | -- | -- | -- | 3 | 2 | 6 | 3 | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | 5 | 5 | 4 | 3 |
| [AS47237](https://asrank.caida.org/asns/47237) | NUR Telecom LLC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 3 | -- | -- | 7 | 2 | -- | -- | -- | -- | -- | -- | 1 | 1 | 5 | 3 | -- | -- |
| [AS29061](https://asrank.caida.org/asns/29061) | Saimanet Telecomunications | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS50251](https://asrank.caida.org/asns/50251) | Seven Mobile Ltd. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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

The AS-level graph for this period contains 11 autonomous systems connected by 11 observed edges, built from 107 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 31 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 11 | 107 |
| AS-city | 31 | 39 | 107 |
- IXP nodes in AS-city graph: **1**

### May 2025

The AS-level graph for this period contains 16 autonomous systems connected by 20 observed edges, built from 215 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 46 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 20 | 215 |
| AS-city | 46 | 69 | 215 |
- IXP nodes in AS-city graph: **1**

### June 2025

The AS-level graph for this period contains 8 autonomous systems connected by 7 observed edges, built from 133 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 21 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 7 | 133 |
| AS-city | 21 | 25 | 133 |
- IXP nodes in AS-city graph: **1**

### July 2025

The AS-level graph for this period contains 8 autonomous systems connected by 7 observed edges, built from 23 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 24 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 7 | 23 |
| AS-city | 24 | 33 | 23 |
- IXP nodes in AS-city graph: **2**

### August 2025

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 25 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 15 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 25 |
| AS-city | 15 | 20 | 25 |
- IXP nodes in AS-city graph: **1**

### September 2025

The AS-level graph for this period contains 18 autonomous systems connected by 25 observed edges, built from 65 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 46 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 25 | 65 |
| AS-city | 46 | 63 | 65 |
- IXP nodes in AS-city graph: **3**

### October 2025

The AS-level graph for this period contains 9 autonomous systems connected by 9 observed edges, built from 52 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 19 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 9 | 52 |
| AS-city | 19 | 23 | 52 |
- IXP nodes in AS-city graph: **2**

### November 2025

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 29 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 29 |
| AS-city | 21 | 30 | 29 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 51 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 16 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 51 |
| AS-city | 16 | 18 | 51 |
- IXP nodes in AS-city graph: **1**

### January 2026

The AS-level graph for this period contains 6 autonomous systems connected by 5 observed edges, built from 28 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 5 | 28 |
| AS-city | 18 | 21 | 28 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 65 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 65 |
| AS-city | 18 | 23 | 65 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 10 autonomous systems connected by 10 observed edges, built from 42 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 10 | 42 |
| AS-city | 31 | 38 | 42 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 8 autonomous systems connected by 8 observed edges, built from 23 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 8 | 23 |
| AS-city | 15 | 17 | 23 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 42 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 42 |
| AS-city | 15 | 18 | 42 |
- IXP nodes in AS-city graph: **0**

### June 2026

The AS-level graph for this period contains 6 autonomous systems connected by 5 observed edges, built from 22 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 5 | 22 |
| AS-city | 10 | 10 | 22 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 6 autonomous systems connected by 5 observed edges, built from 8 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 12 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 5 | 8 |
| AS-city | 12 | 12 | 8 |
- IXP nodes in AS-city graph: **1**

### August 2026

The AS-level graph for this period contains 13 autonomous systems connected by 13 observed edges, built from 11 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 28 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 13 | 11 |
| AS-city | 28 | 30 | 11 |
- IXP nodes in AS-city graph: **1**

### September 2026

The AS-level graph for this period contains 12 autonomous systems connected by 12 observed edges, built from 30 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 30 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 12 | 30 |
| AS-city | 30 | 39 | 30 |
- IXP nodes in AS-city graph: **1**

### October 2026

The AS-level graph for this period contains 17 autonomous systems connected by 18 observed edges, built from 26 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 43 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 18 | 26 |
| AS-city | 43 | 55 | 26 |
- IXP nodes in AS-city graph: **2**

### November 2026

The AS-level graph for this period contains 15 autonomous systems connected by 16 observed edges, built from 35 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 42 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 16 | 35 |
| AS-city | 42 | 56 | 35 |
- IXP nodes in AS-city graph: **2**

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

Across all destinations this period, traceroutes traverse a mean of **11.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 12,685 km (median 12,688 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.0 / 11.0 | 11.0 / 11.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 12685.1 / 12687.6 | 12685.1 / 12687.6 |
| **Countries Traversed** | 5.7 / 6.0 | 5.7 / 6.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **11.0 IP hops** and cross **5.2 autonomous systems** on average. The mean geographic path distance is 12,821 km (median 12,974 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.0 / 11.0 | 11.0 / 11.0 |
| **AS Path Length** | 5.2 / 5.0 | 5.2 / 5.0 |
| **Geographic Distance (km)** | 12821.4 / 12974.5 | 12821.4 / 12974.5 |
| **Countries Traversed** | 5.5 / 6.0 | 5.5 / 6.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **11.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 12,556 km (median 12,583 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.0 / 11.0 | 11.0 / 11.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 12556.0 / 12582.6 | 12556.0 / 12582.6 |
| **Countries Traversed** | 6.0 / 6.0 | 6.0 / 6.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **4.8 autonomous systems** on average. The mean geographic path distance is 14,412 km (median 12,821 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 11.0 | 10.9 / 11.0 |
| **AS Path Length** | 4.8 / 5.0 | 4.8 / 5.0 |
| **Geographic Distance (km)** | 14411.6 / 12820.9 | 14411.6 / 12820.9 |
| **Countries Traversed** | 5.7 / 6.0 | 5.7 / 6.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **11.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 12,803 km (median 12,401 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.0 / 11.0 | 11.0 / 11.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 12803.3 / 12400.7 | 12803.3 / 12400.7 |
| **Countries Traversed** | 5.9 / 6.0 | 5.9 / 6.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **10.4 IP hops** and cross **3.9 autonomous systems** on average. The mean geographic path distance is 12,268 km (median 13,386 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.4 / 11.0 | 10.4 / 11.0 |
| **AS Path Length** | 3.9 / 4.0 | 3.9 / 4.0 |
| **Geographic Distance (km)** | 12268.3 / 13385.7 | 12268.3 / 13385.7 |
| **Countries Traversed** | 4.3 / 5.0 | 4.3 / 5.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **13.8 IP hops** and cross **4.9 autonomous systems** on average. The mean geographic path distance is 14,017 km (median 15,025 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.8 / 14.0 | 13.8 / 14.0 |
| **AS Path Length** | 4.9 / 5.0 | 4.9 / 5.0 |
| **Geographic Distance (km)** | 14016.8 / 15024.5 | 14016.8 / 15024.5 |
| **Countries Traversed** | 5.6 / 6.0 | 5.6 / 6.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **14.6 IP hops** and cross **5.8 autonomous systems** on average. The mean geographic path distance is 9,695 km (median 10,550 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.6 / 15.0 | 14.6 / 15.0 |
| **AS Path Length** | 5.8 / 6.0 | 5.8 / 6.0 |
| **Geographic Distance (km)** | 9695.1 / 10550.2 | 9695.1 / 10550.2 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **15.9 IP hops** and cross **5.9 autonomous systems** on average. The mean geographic path distance is 8,742 km (median 8,525 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.9 / 16.0 | 15.9 / 16.0 |
| **AS Path Length** | 5.9 / 6.0 | 5.9 / 6.0 |
| **Geographic Distance (km)** | 8741.7 / 8525.3 | 8741.7 / 8525.3 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **16.0 IP hops** and cross **6.0 autonomous systems** on average. The mean geographic path distance is 8,692 km (median 8,525 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.0 / 16.0 | 16.0 / 16.0 |
| **AS Path Length** | 6.0 / 6.0 | 6.0 / 6.0 |
| **Geographic Distance (km)** | 8692.4 / 8525.3 | 8692.4 / 8525.3 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **16.0 IP hops** and cross **6.0 autonomous systems** on average. The mean geographic path distance is 8,619 km (median 8,525 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.0 / 16.0 | 16.0 / 16.0 |
| **AS Path Length** | 6.0 / 6.0 | 6.0 / 6.0 |
| **Geographic Distance (km)** | 8618.9 / 8525.3 | 8618.9 / 8525.3 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **15.3 IP hops** and cross **5.7 autonomous systems** on average. The mean geographic path distance is 7,756 km (median 8,525 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.3 / 16.0 | 15.3 / 16.0 |
| **AS Path Length** | 5.7 / 6.0 | 5.7 / 6.0 |
| **Geographic Distance (km)** | 7755.9 / 8525.3 | 7755.9 / 8525.3 |
| **Countries Traversed** | 3.7 / 4.0 | 3.7 / 4.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **15.0 IP hops** and cross **5.4 autonomous systems** on average. The mean geographic path distance is 8,217 km (median 8,525 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.0 / 16.0 | 15.0 / 16.0 |
| **AS Path Length** | 5.4 / 6.0 | 5.4 / 6.0 |
| **Geographic Distance (km)** | 8216.7 / 8525.3 | 8216.7 / 8525.3 |
| **Countries Traversed** | 3.7 / 4.0 | 3.7 / 4.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **15.4 IP hops** and cross **5.8 autonomous systems** on average. The mean geographic path distance is 7,840 km (median 8,525 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.4 / 16.0 | 15.4 / 16.0 |
| **AS Path Length** | 5.8 / 6.0 | 5.8 / 6.0 |
| **Geographic Distance (km)** | 7840.2 / 8525.3 | 7840.2 / 8525.3 |
| **Countries Traversed** | 3.7 / 4.0 | 3.7 / 4.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **16.0 IP hops** and cross **6.0 autonomous systems** on average. The mean geographic path distance is 9,404 km (median 9,606 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.0 / 16.0 | 16.0 / 16.0 |
| **AS Path Length** | 6.0 / 6.0 | 6.0 / 6.0 |
| **Geographic Distance (km)** | 9403.8 / 9605.9 | 9403.8 / 9605.9 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **12.9 IP hops** and cross **5.9 autonomous systems** on average. The mean geographic path distance is 8,658 km (median 8,225 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.9 / 13.0 | 12.9 / 13.0 |
| **AS Path Length** | 5.9 / 6.0 | 5.9 / 6.0 |
| **Geographic Distance (km)** | 8657.7 / 8225.5 | 8657.7 / 8225.5 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **15.6 IP hops** and cross **5.8 autonomous systems** on average. The mean geographic path distance is 7,155 km (median 7,229 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.6 / 17.0 | 15.6 / 17.0 |
| **AS Path Length** | 5.8 / 6.0 | 5.8 / 6.0 |
| **Geographic Distance (km)** | 7155.2 / 7228.7 | 7155.2 / 7228.7 |
| **Countries Traversed** | 4.2 / 4.0 | 4.2 / 4.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **12.5 IP hops** and cross **6.0 autonomous systems** on average. The mean geographic path distance is 12,169 km (median 12,328 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.5 / 13.0 | 12.5 / 13.0 |
| **AS Path Length** | 6.0 / 6.0 | 6.0 / 6.0 |
| **Geographic Distance (km)** | 12168.8 / 12327.9 | 12168.8 / 12327.9 |
| **Countries Traversed** | 5.3 / 5.0 | 5.3 / 5.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **14.2 IP hops** and cross **5.7 autonomous systems** on average. The mean geographic path distance is 14,438 km (median 14,135 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.2 / 13.0 | 14.2 / 13.0 |
| **AS Path Length** | 5.7 / 6.0 | 5.7 / 6.0 |
| **Geographic Distance (km)** | 14438.3 / 14134.8 | 14438.3 / 14134.8 |
| **Countries Traversed** | 5.5 / 6.0 | 5.5 / 6.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **15.8 IP hops** and cross **5.7 autonomous systems** on average. The mean geographic path distance is 12,792 km (median 12,930 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.8 / 18.0 | 15.8 / 18.0 |
| **AS Path Length** | 5.7 / 6.0 | 5.7 / 6.0 |
| **Geographic Distance (km)** | 12792.3 / 12929.9 | 12792.3 / 12929.9 |
| **Countries Traversed** | 5.3 / 5.0 | 5.3 / 5.0 |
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

A crossing rate this high ($f_{\text{IXP}} = 106 / 107 = 99.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.1% of tests cross at least one IXP (106 / 107)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 100.0% | 1.00 | 1 |
| sxr138800 | 99.1% | 0.99 | 106 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **100.0%** | 104 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | **100.0%** | 2 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS29061](https://asrank.caida.org/asns/29061) | Saimanet Telecomunications | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 106 | DE | del02, sxr138800 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 135 / 215 = 62.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 62.8% of tests cross at least one IXP (135 / 215)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del04 | 0.0% | 0.00 | 15 |
| sxr138800 | 67.5% | 0.68 | 200 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | **100.0%** | 7 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **61.5%** | 208 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (61.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 135 | DE | sxr138800 |

### June 2025

A crossing rate this high ($f_{\text{IXP}} = 133 / 133 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (133 / 133)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| sxr138800 | 100.0% | 1.00 | 133 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **100.0%** | 129 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | **100.0%** | 4 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 133 | DE | sxr138800 |

### July 2025

A crossing rate this high ($f_{\text{IXP}} = 23 / 23 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (23 / 23)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| sxr138800 | 100.0% | 1.00 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **100.0%** | 19 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (63.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (36.8%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | **100.0%** | 4 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 12 | DE | sxr138800 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 11 | DE | sxr138800 |

### August 2025

A crossing rate this high ($f_{\text{IXP}} = 25 / 25 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (25 / 25)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| sxr138800 | 100.0% | 1.00 | 25 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **100.0%** | 25 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 25 | DE | sxr138800 |

### September 2025

A crossing rate this high ($f_{\text{IXP}} = 51 / 65 = 78.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 78.5% of tests cross at least one IXP (51 / 65)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 90.6% | 0.91 | 32 |
| del04 | 56.5% | 0.57 | 23 |
| lhe152605 | 90.0% | 0.90 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **84.6%** | 52 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (26.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (23.1%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | **75.0%** | 8 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (75.0%) |
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | 25.0% | 4 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (25.0%) |
| [AS50251](https://asrank.caida.org/asns/50251) | Seven Mobile Ltd. | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 20 | DE | del02, lhe152605 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 18 | SG | del02, lhe152605 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 13 | DE | del04 |

### October 2025

A crossing rate this high ($f_{\text{IXP}} = 47 / 52 = 90.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 90.4% of tests cross at least one IXP (47 / 52)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 90.4% | 0.90 | 52 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **100.0%** | 44 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (100.0%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 37.5% | 8 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (37.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 44 | SG | lhe152605 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 3 | DE | lhe152605 |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 29 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 29)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 29 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 29 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 3 / 51 = 5.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 5.9% of tests cross at least one IXP (3 / 51)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 5.9% | 0.06 | 51 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 6.1% | 49 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (6.1%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 3 | DE | lhe152605 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 28 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 28)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 28 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 28 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 65 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 65)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 65 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 65 | -- |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 42 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 42)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 42 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 34 | -- |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 0.0% | 3 | -- |
| [AS47237](https://asrank.caida.org/asns/47237) | NUR Telecom LLC | 0.0% | 5 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 23 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 23)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 17 | -- |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 0.0% | 6 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 42 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 42)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 42 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 35 | -- |
| [AS47237](https://asrank.caida.org/asns/47237) | NUR Telecom LLC | 0.0% | 7 | -- |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 22 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 22)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 22 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 22 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 8 = 12.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 12.5% of tests cross at least one IXP (1 / 8)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 12.5% | 0.12 | 8 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | 12.5% | 8 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (12.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | lhe152605 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 11 = 9.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 9.1% of tests cross at least one IXP (1 / 11)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 9 |
| sxr138800 | 50.0% | 0.50 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | **100.0%** | 1 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | 0.0% | 9 | -- |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | sxr138800 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 26 / 30 = 86.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 86.7% of tests cross at least one IXP (26 / 30)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 33.3% | 0.33 | 3 |
| sxr138800 | 92.6% | 0.93 | 27 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS47237](https://asrank.caida.org/asns/47237) | NUR Telecom LLC | **100.0%** | 1 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | **92.3%** | 13 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (92.3%) |
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **81.2%** | 16 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (81.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 26 | DE | lhe152605, sxr138800 |

### October 2026

With a crossing rate of $f_{\text{IXP}} = 17 / 26 = 65.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 65.4% of tests cross at least one IXP (17 / 26)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 2 |
| sxr138800 | 70.8% | 0.71 | 24 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **87.5%** | 16 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (62.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (25.0%) |
| [AS47237](https://asrank.caida.org/asns/47237) | NUR Telecom LLC | **60.0%** | 5 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (60.0%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 0.0% | 5 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 10 | NL | sxr138800 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 7 | DE | sxr138800 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 27 / 35 = 77.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 77.1% of tests cross at least one IXP (27 / 35)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lhe152605 | 0.0% | 0.00 | 4 |
| sxr138800 | 87.1% | 0.87 | 31 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | OJSC Kyrgyztelecom | **100.0%** | 23 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (82.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (17.4%) |
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | 50.0% | 8 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (50.0%) |
| [AS41329](https://asrank.caida.org/asns/41329) | SkyMobile LTD | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 19 | NL | sxr138800 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 8 | DE | sxr138800 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025


### February 2025


### March 2025


### April 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 107 |
| DE | 99.1% **DOMINANT** | 106 |
| KZ | 99.1% **DOMINANT** | 106 |
| FR | 43.9% | 47 |
| IT | 18.7% | 20 |
| AT | 14.0% | 15 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 107 |
| RU | 99.1% **DOMINANT** | 106 |
| GB | 0.9% | 1 |

### May 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 94.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 94.9% **DOMINANT** | 204 |
| FR | 72.6% **DOMINANT** | 156 |
| KZ | 70.7% **DOMINANT** | 152 |
| DE | 66.0% **DOMINANT** | 142 |
| GB | 26.0% | 56 |
| IT | 12.1% | 26 |
| SE | 4.2% | 9 |
| AT | 3.7% | 8 |
| SG | 1.4% | 3 |
| FI | 0.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 96.3% **DOMINANT** | 207 |
| RU | 69.3% **DOMINANT** | 149 |
| GB | 29.3% | 63 |
| SG | 7.0% | 15 |
| US | 4.2% | 9 |

### June 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 133 |
| DE | 100.0% **DOMINANT** | 133 |
| KZ | 100.0% **DOMINANT** | 133 |
| FR | 93.2% **DOMINANT** | 124 |
| SE | 1.5% | 2 |
| CH | 1.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 133 |
| KZ | 100.0% **DOMINANT** | 133 |

### July 2025

By IP geolocation, **DE** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DE | 100.0% **DOMINANT** | 23 |
| RU | 100.0% **DOMINANT** | 23 |
| KZ | 100.0% **DOMINANT** | 23 |
| FR | 69.6% **DOMINANT** | 16 |
| PL | 8.7% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 23 |
| KZ | 100.0% **DOMINANT** | 23 |

### August 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 25 |
| DE | 100.0% **DOMINANT** | 25 |
| KZ | 100.0% **DOMINANT** | 25 |
| FR | 92.0% **DOMINANT** | 23 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 25 |
| KZ | 100.0% **DOMINANT** | 25 |

### September 2025

By IP geolocation, **KZ** is the dominant transit country, appearing in 81.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 81.5% **DOMINANT** | 53 |
| RU | 52.3% **DOMINANT** | 34 |
| DE | 50.8% **DOMINANT** | 33 |
| SG | 29.2% | 19 |
| HK | 27.7% | 18 |
| CN | 6.2% | 4 |
| GB | 4.6% | 3 |
| FR | 4.6% | 3 |
| PL | 3.1% | 2 |
| SE | 1.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 81.5% **DOMINANT** | 53 |
| RU | 53.8% **DOMINANT** | 35 |
| SG | 35.4% | 23 |
| HK | 27.7% | 18 |
| GB | 4.6% | 3 |

### October 2025

By IP geolocation, **KZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 52 |
| HK | 84.6% **DOMINANT** | 44 |
| SG | 84.6% **DOMINANT** | 44 |
| CN | 78.8% **DOMINANT** | 41 |
| RU | 15.4% | 8 |
| DE | 5.8% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 52 |
| HK | 84.6% **DOMINANT** | 44 |
| RU | 15.4% | 8 |

### November 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 29 |
| KZ | 100.0% **DOMINANT** | 29 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 29 |
| KZ | 100.0% **DOMINANT** | 29 |

### December 2025

By IP geolocation, **KZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 51 |
| RU | 98.0% **DOMINANT** | 50 |
| DE | 5.9% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 51 |
| RU | 98.0% **DOMINANT** | 50 |

### January 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 28 |
| KZ | 100.0% **DOMINANT** | 28 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 28 |
| KZ | 100.0% **DOMINANT** | 28 |

### February 2026

By IP geolocation, **KZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 65 |
| RU | 98.5% **DOMINANT** | 64 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 65 |
| RU | 98.5% **DOMINANT** | 64 |

### March 2026

By IP geolocation, **KZ** is the dominant transit country, appearing in 88.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 88.1% **DOMINANT** | 37 |
| RU | 85.7% **DOMINANT** | 36 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 97.6% **DOMINANT** | 41 |
| KZ | 88.1% **DOMINANT** | 37 |

### April 2026

By IP geolocation, **KZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 23 |
| RU | 95.7% **DOMINANT** | 22 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 23 |
| RU | 95.7% **DOMINANT** | 22 |

### May 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 83.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 83.3% **DOMINANT** | 35 |
| KZ | 83.3% **DOMINANT** | 35 |
| UZ | 2.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 97.6% **DOMINANT** | 41 |
| KZ | 83.3% **DOMINANT** | 35 |
| UZ | 2.4% | 1 |

### June 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 22 |
| KZ | 100.0% **DOMINANT** | 22 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 22 |
| KZ | 100.0% **DOMINANT** | 22 |

### July 2026

By IP geolocation, **KZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 8 |
| RU | 87.5% **DOMINANT** | 7 |
| DE | 12.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 8 |
| KZ | 100.0% **DOMINANT** | 8 |

### August 2026

By IP geolocation, **KZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 11 |
| RU | 90.9% **DOMINANT** | 10 |
| FR | 18.2% | 2 |
| DE | 9.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 11 |
| RU | 90.9% **DOMINANT** | 10 |
| GB | 9.1% | 1 |

### September 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 30 |
| KZ | 100.0% **DOMINANT** | 30 |
| DE | 86.7% **DOMINANT** | 26 |
| FR | 46.7% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KZ | 100.0% **DOMINANT** | 30 |
| RU | 93.3% **DOMINANT** | 28 |
| GB | 6.7% | 2 |

### October 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 100.0% **DOMINANT** | 26 |
| FR | 76.9% **DOMINANT** | 20 |
| KZ | 61.5% **DOMINANT** | 16 |
| UZ | 38.5% | 10 |
| NL | 38.5% | 10 |
| DE | 26.9% | 7 |
| GB | 7.7% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 73.1% **DOMINANT** | 19 |
| KZ | 61.5% **DOMINANT** | 16 |
| UZ | 38.5% | 10 |
| GB | 26.9% | 7 |

### November 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 82.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 82.9% **DOMINANT** | 29 |
| FR | 57.1% **DOMINANT** | 20 |
| UZ | 54.3% **DOMINANT** | 19 |
| NL | 54.3% **DOMINANT** | 19 |
| KZ | 45.7% | 16 |
| DE | 37.1% | 13 |
| PL | 11.4% | 4 |
| IT | 2.9% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 82.9% **DOMINANT** | 29 |
| UZ | 54.3% **DOMINANT** | 19 |
| KZ | 45.7% | 16 |
| GB | 11.4% | 4 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from KG is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### April 2025

107 of 107 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> FR -> IN` | 43.0% | 46 |
| `KG -> KZ -> RU -> DE -> IN` | 24.3% | 26 |
| `KG -> KZ -> RU -> DE -> IT -> IN` | 17.8% | 19 |
| `KG -> KZ -> RU -> DE -> AT -> IN` | 14.0% | 15 |
| `KG -> RU -> FR -> IT -> IN` | 0.9% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 99.1% | 106 |
| KZ → RU | 99.1% | 106 |
| RU → DE | 99.1% | 106 |
| DE → FR | 43.0% | 46 |
| FR → IN | 43.0% | 46 |
| DE → IN | 24.3% | 26 |
| IT → IN | 18.7% | 20 |
| DE → IT | 17.8% | 19 |
| DE → AT | 14.0% | 15 |
| AT → IN | 14.0% | 15 |
| KG → RU | 0.9% | 1 |
| RU → FR | 0.9% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 107 | 2 | KZ (99%) **gated** | -- |
| IN | 107 | 4 | FR (43%) | RU |
| KZ | 106 | 1 | KG (100%) *(first hop)* | -- |
| DE | 106 | 1 | RU (100%) **gated** | KZ, RU |
| FR | 47 | 2 | DE (98%) **gated** | RU |
| IT | 20 | 2 | DE (95%) **gated** | RU |
| AT | 15 | 1 | DE (100%) **gated** | DE, KZ, RU |

Gated relationships found: **RU** behind **KZ** (99%), **DE** behind **RU** (100%), **FR** behind **DE** (98%), **IT** behind **DE** (95%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

215 of 215 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> FR -> IN` | 40.9% | 88 |
| `KG -> RU -> GB -> FR -> IN` | 19.5% | 42 |
| `KG -> KZ -> RU -> DE -> IN` | 14.0% | 30 |
| `KG -> KZ -> RU -> DE -> IT -> IN` | 6.0% | 13 |
| `KG -> RU -> GB -> FR -> IT -> IN` | 6.0% | 13 |
| `KG -> KZ -> RU -> SE -> FR -> IN` | 4.2% | 9 |
| `KG -> KZ -> RU -> DE -> AT -> IN` | 3.7% | 8 |
| `KG -> IN` | 2.3% | 5 |
| `KG -> SG -> IN` | 1.4% | 3 |
| `KG -> KZ -> DE -> FR -> IN` | 0.9% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 70.7% | 152 |
| KZ → RU | 69.3% | 149 |
| FR → IN | 66.5% | 143 |
| RU → DE | 64.7% | 139 |
| DE → FR | 42.3% | 91 |
| GB → FR | 26.0% | 56 |
| KG → RU | 25.6% | 55 |
| RU → GB | 25.6% | 55 |
| DE → IN | 14.0% | 30 |
| IT → IN | 12.1% | 26 |
| DE → IT | 6.0% | 13 |
| FR → IT | 6.0% | 13 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 215 | 6 | FR (67%) | -- |
| RU | 204 | 2 | KZ (73%) | -- |
| FR | 156 | 3 | DE (58%) | -- |
| KZ | 152 | 1 | KG (100%) *(first hop)* | -- |
| DE | 142 | 3 | RU (98%) **gated** | KZ |
| GB | 56 | 2 | RU (98%) **gated** | -- |
| IT | 26 | 2 | DE (50%) | RU |
| SE | 9 | 1 | RU (100%) **gated** | KZ, RU |
| AT | 8 | 1 | DE (100%) **gated** | DE, KZ, RU |
| SG | 3 | 1 | KG (100%) *(first hop)* | -- |
| FI | 1 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **DE** behind **RU** (98%), **GB** behind **RU** (98%), **SE** behind **RU** (100%), **AT** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

133 of 133 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **DE**, **IN**, **KZ**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> FR -> IN` | 91.7% | 122 |
| `KG -> KZ -> RU -> DE -> IN` | 6.8% | 9 |
| `KG -> KZ -> RU -> CH -> SE -> DE -> FR -> IN` | 1.5% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 133 |
| KZ → RU | 100.0% | 133 |
| RU → DE | 98.5% | 131 |
| DE → FR | 93.2% | 124 |
| FR → IN | 93.2% | 124 |
| DE → IN | 6.8% | 9 |
| RU → CH | 1.5% | 2 |
| CH → SE | 1.5% | 2 |
| SE → DE | 1.5% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 133 | 1 | KG (100%) *(first hop)* | -- |
| RU | 133 | 1 | KZ (100%) **gated** | KZ |
| DE | 133 | 2 | RU (98%) **gated** | KZ, RU |
| IN | 133 | 2 | FR (93%) **gated** | DE, KZ, RU |
| FR | 124 | 1 | DE (100%) **gated** | DE, KZ, RU |
| CH | 2 | 1 | RU (100%) **gated** | KZ, RU |
| SE | 2 | 1 | CH (100%) **gated** | CH, KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **DE** behind **RU** (98%), **IN** behind **FR** (93%), **FR** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

23 of 23 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **DE**, **IN**, **KZ**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> FR -> IN` | 60.9% | 14 |
| `KG -> KZ -> RU -> DE -> IN` | 30.4% | 7 |
| `KG -> KZ -> RU -> PL -> DE -> FR -> IN` | 8.7% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 23 |
| KZ → RU | 100.0% | 23 |
| RU → DE | 91.3% | 21 |
| DE → FR | 69.6% | 16 |
| FR → IN | 69.6% | 16 |
| DE → IN | 30.4% | 7 |
| RU → PL | 8.7% | 2 |
| PL → DE | 8.7% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 23 | 1 | KG (100%) *(first hop)* | -- |
| RU | 23 | 1 | KZ (100%) **gated** | KZ |
| DE | 23 | 2 | RU (91%) **gated** | KZ, RU |
| IN | 23 | 2 | FR (70%) | DE, KZ, RU |
| FR | 16 | 1 | DE (100%) **gated** | DE, KZ, RU |
| PL | 2 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **DE** behind **RU** (91%), **FR** behind **DE** (100%), **PL** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

25 of 25 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **DE**, **IN**, **KZ**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> FR -> IN` | 92.0% | 23 |
| `KG -> KZ -> RU -> DE -> IN` | 8.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 25 |
| KZ → RU | 100.0% | 25 |
| RU → DE | 100.0% | 25 |
| DE → FR | 92.0% | 23 |
| FR → IN | 92.0% | 23 |
| DE → IN | 8.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 25 | 1 | KG (100%) *(first hop)* | -- |
| RU | 25 | 1 | KZ (100%) **gated** | KZ |
| DE | 25 | 1 | RU (100%) **gated** | KZ, RU |
| IN | 25 | 2 | FR (92%) **gated** | DE, KZ, RU |
| FR | 23 | 1 | DE (100%) **gated** | DE, KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **DE** behind **RU** (100%), **IN** behind **FR** (92%), **FR** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

65 of 65 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> IN` | 40.0% | 26 |
| `KG -> KZ -> HK -> SG -> IN` | 20.0% | 13 |
| `KG -> IN` | 13.8% | 9 |
| `KG -> KZ -> CN -> HK -> SG -> PK` | 6.2% | 4 |
| `KG -> KZ -> RU -> DE -> PK` | 6.2% | 4 |
| `KG -> KZ -> RU -> GB -> FR -> IN` | 3.1% | 2 |
| `KG -> KZ -> RU -> DE -> SG -> IN` | 1.5% | 1 |
| `KG -> KZ -> HK -> SG -> PK` | 1.5% | 1 |
| `KG -> PK` | 1.5% | 1 |
| `KG -> SE -> IN` | 1.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 81.5% | 53 |
| KZ → RU | 52.3% | 34 |
| RU → DE | 47.7% | 31 |
| DE → IN | 43.1% | 28 |
| HK → SG | 27.7% | 18 |
| KZ → HK | 21.5% | 14 |
| SG → IN | 21.5% | 14 |
| KG → IN | 13.8% | 9 |
| SG → PK | 7.7% | 5 |
| KZ → CN | 6.2% | 4 |
| CN → HK | 6.2% | 4 |
| DE → PK | 6.2% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 55 | 5 | DE (51%) | -- |
| KZ | 53 | 1 | KG (100%) *(first hop)* | -- |
| RU | 34 | 1 | KZ (100%) **gated** | KZ |
| DE | 33 | 2 | RU (94%) **gated** | -- |
| SG | 19 | 2 | HK (95%) **gated** | KZ |
| HK | 18 | 2 | KZ (78%) | KZ |
| PK | 10 | 3 | SG (50%) | -- |
| CN | 4 | 1 | KZ (100%) **gated** | KZ |
| GB | 3 | 2 | RU (67%) | KZ |
| FR | 3 | 1 | GB (100%) **gated** | GB, KZ |
| PL | 2 | 2 | RU (50%) | -- |
| SE | 1 | 1 | KG (100%) *(first hop)* | -- |

Gated relationships found: **RU** behind **KZ** (100%), **DE** behind **RU** (94%), **SG** behind **HK** (95%), **CN** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

52 of 52 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> CN -> HK -> SG -> PK` | 78.8% | 41 |
| `KG -> KZ -> RU -> PK` | 9.6% | 5 |
| `KG -> KZ -> RU -> DE -> PK` | 5.8% | 3 |
| `KG -> KZ -> HK -> SG -> PK` | 5.8% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 52 |
| HK → SG | 84.6% | 44 |
| SG → PK | 84.6% | 44 |
| KZ → CN | 78.8% | 41 |
| CN → HK | 78.8% | 41 |
| KZ → RU | 15.4% | 8 |
| RU → PK | 9.6% | 5 |
| RU → DE | 5.8% | 3 |
| DE → PK | 5.8% | 3 |
| KZ → HK | 5.8% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 52 | 1 | KG (100%) *(first hop)* | -- |
| PK | 52 | 3 | SG (85%) **gated** | KZ |
| HK | 44 | 2 | CN (93%) **gated** | KZ |
| SG | 44 | 1 | HK (100%) **gated** | HK, KZ |
| CN | 41 | 1 | KZ (100%) **gated** | KZ |
| RU | 8 | 1 | KZ (100%) **gated** | KZ |
| DE | 3 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **PK** behind **SG** (85%), **HK** behind **CN** (93%), **SG** behind **HK** (100%), **CN** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

29 of 29 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 100.0% | 29 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 29 |
| KZ → RU | 100.0% | 29 |
| RU → PK | 100.0% | 29 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 29 | 1 | KG (100%) *(first hop)* | -- |
| RU | 29 | 1 | KZ (100%) **gated** | KZ |
| PK | 29 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **PK** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

51 of 51 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 92.2% | 47 |
| `KG -> KZ -> RU -> DE -> PK` | 5.9% | 3 |
| `KG -> KZ -> PK` | 2.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 51 |
| KZ → RU | 98.0% | 50 |
| RU → PK | 92.2% | 47 |
| RU → DE | 5.9% | 3 |
| DE → PK | 5.9% | 3 |
| KZ → PK | 2.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 51 | 1 | KG (100%) *(first hop)* | -- |
| PK | 51 | 3 | RU (92%) **gated** | KZ |
| RU | 50 | 1 | KZ (100%) **gated** | KZ |
| DE | 3 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **PK** behind **RU** (92%), **RU** behind **KZ** (100%), **DE** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

28 of 28 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 100.0% | 28 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 28 |
| KZ → RU | 100.0% | 28 |
| RU → PK | 100.0% | 28 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 28 | 1 | KG (100%) *(first hop)* | -- |
| RU | 28 | 1 | KZ (100%) **gated** | KZ |
| PK | 28 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **PK** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

65 of 65 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 98.5% | 64 |
| `KG -> KZ -> PK` | 1.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 65 |
| KZ → RU | 98.5% | 64 |
| RU → PK | 98.5% | 64 |
| KZ → PK | 1.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 65 | 1 | KG (100%) *(first hop)* | -- |
| PK | 65 | 2 | RU (98%) **gated** | KZ |
| RU | 64 | 1 | KZ (100%) **gated** | KZ |

Gated relationships found: **PK** behind **RU** (98%), **RU** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

42 of 42 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 85.7% | 36 |
| `KG -> PK` | 11.9% | 5 |
| `KG -> KZ -> PK` | 2.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 88.1% | 37 |
| KZ → RU | 85.7% | 36 |
| RU → PK | 85.7% | 36 |
| KG → PK | 11.9% | 5 |
| KZ → PK | 2.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| PK | 42 | 3 | RU (86%) **gated** | -- |
| KZ | 37 | 1 | KG (100%) *(first hop)* | -- |
| RU | 36 | 1 | KZ (100%) **gated** | KZ |

Gated relationships found: **PK** behind **RU** (86%), **RU** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

23 of 23 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 95.7% | 22 |
| `KG -> KZ -> PK` | 4.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 23 |
| KZ → RU | 95.7% | 22 |
| RU → PK | 95.7% | 22 |
| KZ → PK | 4.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 23 | 1 | KG (100%) *(first hop)* | -- |
| PK | 23 | 2 | RU (96%) **gated** | KZ |
| RU | 22 | 1 | KZ (100%) **gated** | KZ |

Gated relationships found: **PK** behind **RU** (96%), **RU** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

42 of 42 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 81.0% | 34 |
| `KG -> PK` | 14.3% | 6 |
| `KG -> KZ -> PK` | 2.4% | 1 |
| `KG -> UZ -> RU -> PK` | 2.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 83.3% | 35 |
| RU → PK | 83.3% | 35 |
| KZ → RU | 81.0% | 34 |
| KG → PK | 14.3% | 6 |
| KZ → PK | 2.4% | 1 |
| KG → UZ | 2.4% | 1 |
| UZ → RU | 2.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| PK | 42 | 3 | RU (83%) **gated** | -- |
| KZ | 35 | 1 | KG (100%) *(first hop)* | -- |
| RU | 35 | 2 | KZ (97%) **gated** | -- |
| UZ | 1 | 1 | KG (100%) *(first hop)* | -- |

Gated relationships found: **PK** behind **RU** (83%), **RU** behind **KZ** (97%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

22 of 22 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 100.0% | 22 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 22 |
| KZ → RU | 100.0% | 22 |
| RU → PK | 100.0% | 22 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 22 | 1 | KG (100%) *(first hop)* | -- |
| RU | 22 | 1 | KZ (100%) **gated** | KZ |
| PK | 22 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **PK** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

8 of 8 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **PK**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 87.5% | 7 |
| `KG -> KZ -> DE -> PK` | 12.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 8 |
| KZ → RU | 87.5% | 7 |
| RU → PK | 87.5% | 7 |
| KZ → DE | 12.5% | 1 |
| DE → PK | 12.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 8 | 1 | KG (100%) *(first hop)* | -- |
| PK | 8 | 2 | RU (88%) **gated** | KZ |
| RU | 7 | 1 | KZ (100%) **gated** | KZ |
| DE | 1 | 1 | KZ (100%) **gated** | KZ |

Gated relationships found: **PK** behind **RU** (88%), **RU** behind **KZ** (100%), **DE** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

11 of 11 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> PK` | 72.7% | 8 |
| `KG -> KZ -> RU -> DE -> FR -> IN` | 9.1% | 1 |
| `KG -> KZ -> PK` | 9.1% | 1 |
| `KG -> KZ -> RU -> FR -> IN` | 9.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 11 |
| KZ → RU | 90.9% | 10 |
| RU → PK | 72.7% | 8 |
| FR → IN | 18.2% | 2 |
| RU → DE | 9.1% | 1 |
| DE → FR | 9.1% | 1 |
| KZ → PK | 9.1% | 1 |
| RU → FR | 9.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 11 | 1 | KG (100%) *(first hop)* | -- |
| RU | 10 | 1 | KZ (100%) **gated** | KZ |
| PK | 9 | 2 | RU (89%) **gated** | KZ |
| FR | 2 | 2 | DE (50%) | KZ, RU |
| IN | 2 | 1 | FR (100%) **gated** | FR, KZ, RU |
| DE | 1 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **PK** behind **RU** (89%), **IN** behind **FR** (100%), **DE** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

30 of 30 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KZ**, **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> KZ -> RU -> DE -> IN` | 43.3% | 13 |
| `KG -> KZ -> RU -> DE -> FR -> IN` | 40.0% | 12 |
| `KG -> KZ -> RU -> PK` | 6.7% | 2 |
| `KG -> KZ -> RU -> FR -> IN` | 6.7% | 2 |
| `KG -> KZ -> RU -> DE -> PK` | 3.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KG → KZ | 100.0% | 30 |
| KZ → RU | 100.0% | 30 |
| RU → DE | 86.7% | 26 |
| FR → IN | 46.7% | 14 |
| DE → IN | 43.3% | 13 |
| DE → FR | 40.0% | 12 |
| RU → PK | 6.7% | 2 |
| RU → FR | 6.7% | 2 |
| DE → PK | 3.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KZ | 30 | 1 | KG (100%) *(first hop)* | -- |
| RU | 30 | 1 | KZ (100%) **gated** | KZ |
| IN | 27 | 2 | FR (52%) | KZ, RU |
| DE | 26 | 1 | RU (100%) **gated** | KZ, RU |
| FR | 14 | 2 | DE (86%) **gated** | KZ, RU |
| PK | 3 | 2 | RU (67%) | KZ, RU |

Gated relationships found: **RU** behind **KZ** (100%), **DE** behind **RU** (100%), **FR** behind **DE** (86%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

26 of 26 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **RU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> UZ -> RU -> NL -> FR -> IN` | 30.8% | 8 |
| `KG -> KZ -> RU -> DE -> FR -> IN` | 19.2% | 5 |
| `KG -> KZ -> RU -> FR -> IN` | 19.2% | 5 |
| `KG -> KZ -> GB -> RU -> FR -> IN` | 7.7% | 2 |
| `KG -> UZ -> RU -> NL -> IN` | 7.7% | 2 |
| `KG -> KZ -> RU -> DE -> IN` | 7.7% | 2 |
| `KG -> KZ -> RU -> PK` | 7.7% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FR → IN | 76.9% | 20 |
| KG → KZ | 61.5% | 16 |
| KZ → RU | 53.8% | 14 |
| KG → UZ | 38.5% | 10 |
| UZ → RU | 38.5% | 10 |
| RU → NL | 38.5% | 10 |
| NL → FR | 30.8% | 8 |
| RU → DE | 26.9% | 7 |
| RU → FR | 26.9% | 7 |
| DE → FR | 19.2% | 5 |
| KZ → GB | 7.7% | 2 |
| GB → RU | 7.7% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 26 | 3 | KZ (54%) | -- |
| IN | 24 | 3 | FR (83%) **gated** | RU |
| FR | 20 | 3 | NL (40%) | RU |
| KZ | 16 | 1 | KG (100%) *(first hop)* | -- |
| UZ | 10 | 1 | KG (100%) *(first hop)* | -- |
| NL | 10 | 1 | RU (100%) **gated** | RU, UZ |
| DE | 7 | 1 | RU (100%) **gated** | KZ, RU |
| GB | 2 | 1 | KZ (100%) **gated** | KZ |
| PK | 2 | 1 | RU (100%) **gated** | KZ, RU |

Gated relationships found: **IN** behind **FR** (83%), **NL** behind **RU** (100%), **DE** behind **RU** (100%), **GB** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

35 of 35 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KG -> UZ -> RU -> NL -> FR -> IN` | 31.4% | 11 |
| `KG -> KZ -> RU -> DE -> IN` | 22.9% | 8 |
| `KG -> UZ -> RU -> DE -> NL -> FR -> IN` | 14.3% | 5 |
| `KG -> KZ -> PL -> FR -> IN` | 11.4% | 4 |
| `KG -> KZ -> RU -> PK` | 5.7% | 2 |
| `KG -> UZ -> RU -> NL -> IN` | 5.7% | 2 |
| `KG -> KZ -> PK` | 5.7% | 2 |
| `KG -> UZ -> RU -> NL -> IT -> IN` | 2.9% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FR → IN | 57.1% | 20 |
| KG → UZ | 54.3% | 19 |
| UZ → RU | 54.3% | 19 |
| NL → FR | 45.7% | 16 |
| KG → KZ | 45.7% | 16 |
| RU → NL | 40.0% | 14 |
| RU → DE | 37.1% | 13 |
| KZ → RU | 28.6% | 10 |
| DE → IN | 22.9% | 8 |
| DE → NL | 14.3% | 5 |
| KZ → PL | 11.4% | 4 |
| PL → FR | 11.4% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 31 | 4 | FR (65%) | -- |
| RU | 29 | 2 | UZ (66%) | -- |
| FR | 20 | 2 | NL (80%) **gated** | -- |
| UZ | 19 | 1 | KG (100%) *(first hop)* | -- |
| NL | 19 | 2 | RU (74%) | RU, UZ |
| KZ | 16 | 1 | KG (100%) *(first hop)* | -- |
| DE | 13 | 1 | RU (100%) **gated** | RU |
| PL | 4 | 1 | KZ (100%) **gated** | KZ |
| PK | 4 | 2 | RU (50%) | KZ |
| IT | 1 | 1 | NL (100%) **gated** | NL, RU, UZ |

Gated relationships found: **FR** behind **NL** (80%), **DE** behind **RU** (100%), **PL** behind **KZ** (100%), **IT** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### April 2025

Chokepoint coverage: **99.1%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.981$, top operator AS9498 carries 99.1% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.981$, top operator AS9498 carries 99.1% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.981$, top operator AS9498 carries 99.1% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 106 | 99.1% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 105 | 98.1% |
| 3 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 104 | 97.2% |
| 4 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 2 | 1.9% |
| 5 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 2 | 1.9% |
| 6 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 1 | 0.9% |
| 7 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 104 | 0.98 | [AS9498](https://asrank.caida.org/asns/9498) (99%) |


### May 2025

Chokepoint coverage: **93.0%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.870$, top operator AS9498 carries 93.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.870$, top operator AS9498 carries 93.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.870$, top operator AS9498 carries 93.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 200 | 93.0% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 144 | 67.0% |
| 3 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 134 | 62.3% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 56 | 26.0% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 56 | 26.0% |
| 6 | [AS41798](https://asrank.caida.org/asns/41798) | Transtelecom Kazakhstan | KZ | 56 | 26.0% |
| 7 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 15 | 7.0% |
| 8 | [AS43727](https://asrank.caida.org/asns/43727) | KVANT-TELECOM | RU | 14 | 6.5% |
| 9 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 9 | 4.2% |
| 10 | [AS41095](https://asrank.caida.org/asns/41095) | IPTP Networks | GB | 7 | 3.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 208 | 0.87 | [AS9498](https://asrank.caida.org/asns/9498) (93%) |
| [AS41329](https://asrank.caida.org/asns/41329) (SkyMobile LTD) | 7 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### June 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 133 | 100.0% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 129 | 97.0% |
| 3 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 129 | 97.0% |
| 4 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 4 | 3.0% |
| 5 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 4 | 3.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 129 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### July 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 23 | 100.0% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 19 | 82.6% |
| 3 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 19 | 82.6% |
| 4 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 4 | 17.4% |
| 5 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 4 | 17.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 19 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### August 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS35168), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS9498 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 25 | 100.0% |
| 2 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 25 | 100.0% |
| 3 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 25 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 25 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### September 2025

Chokepoint coverage: **72.3%** of international tests traverse the single most-used transit AS (AS35168), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.238$, top operator AS64049 carries 35.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.238$, top operator AS64049 carries 35.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.238$, top operator AS64049 carries 35.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 47 | 72.3% |
| 2 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 27 | 41.5% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 23 | 35.4% |
| 4 | [AS23764](https://asrank.caida.org/asns/23764) | CTGNet | HK | 18 | 27.7% |
| 5 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 10 | 15.4% |
| 6 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 7 | 10.8% |
| 7 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 6 | 9.2% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 3 | 4.6% |
| 9 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1 | 1.5% |
| 10 | [AS61010](https://asrank.caida.org/asns/61010) | IPNET | KG | 1 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 52 | 0.29 | [AS64049](https://asrank.caida.org/asns/64049) (38%) |
| [AS41329](https://asrank.caida.org/asns/41329) (SkyMobile LTD) | 8 | 0.34 | [AS38193](https://asrank.caida.org/asns/38193) (50%) |


### October 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS38193), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 52 | 100.0% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 44 | 84.6% |
| 3 | [AS23764](https://asrank.caida.org/asns/23764) | CTGNet | HK | 44 | 84.6% |
| 4 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 8 | 15.4% |
| 5 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 5 | 9.6% |
| 6 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 3 | 5.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 44 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS41329](https://asrank.caida.org/asns/41329) (SkyMobile LTD) | 8 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### November 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3216), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 29 | 100.0% |
| 2 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 29 | 100.0% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 29 | 100.0% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 23 | 79.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 29 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### December 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS38193), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 51 | 100.0% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 49 | 96.1% |
| 3 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 49 | 96.1% |
| 4 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 47 | 92.2% |
| 5 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 3 | 5.9% |
| 6 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 2 | 3.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 49 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### January 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3216), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 28 | 100.0% |
| 2 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 28 | 100.0% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 28 | 100.0% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 28 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 28 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### February 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS38193), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 65 | 100.0% |
| 2 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 65 | 100.0% |
| 3 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 65 | 100.0% |
| 4 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 64 | 98.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 65 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### March 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS38193), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 42 | 100.0% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 41 | 97.6% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 34 | 81.0% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 34 | 81.0% |
| 5 | [AS61010](https://asrank.caida.org/asns/61010) | IPNET | KG | 5 | 11.9% |
| 6 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 3 | 7.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 34 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS47237](https://asrank.caida.org/asns/47237) (NUR Telecom LLC) | 5 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### April 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS38193), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 23 | 100.0% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 22 | 95.7% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 17 | 73.9% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 17 | 73.9% |
| 5 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 6 | 26.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 17 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS41329](https://asrank.caida.org/asns/41329) (SkyMobile LTD) | 6 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### May 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS38193), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 42 | 100.0% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 41 | 97.6% |
| 3 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 36 | 85.7% |
| 4 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 35 | 83.3% |
| 5 | [AS61010](https://asrank.caida.org/asns/61010) | IPNET | KG | 6 | 14.3% |
| 6 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 1 | 2.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 35 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS47237](https://asrank.caida.org/asns/47237) (NUR Telecom LLC) | 7 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### June 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3216), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 22 | 100.0% |
| 2 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 22 | 100.0% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 22 | 100.0% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 22 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 22 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### July 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3216), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS38193 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 8 | 100.0% |
| 2 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 8 | 100.0% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 8 | 100.0% |
| 4 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 8 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS50223](https://asrank.caida.org/asns/50223) (Alfa Telecom CJSC) | 8 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### August 2026

Chokepoint coverage: **90.9%** of international tests traverse the single most-used transit AS (AS35168), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.702$, top operator AS38193 carries 81.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.702$, top operator AS38193 carries 81.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.702$, top operator AS38193 carries 81.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 10 | 90.9% |
| 2 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 10 | 90.9% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 9 | 81.8% |
| 4 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 9 | 81.8% |
| 5 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 2 | 18.2% |
| 6 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 1 | 9.1% |
| 7 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 1 | 9.1% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1 | 9.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 9 | 0.80 | [AS38193](https://asrank.caida.org/asns/38193) (89%) |


### September 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS35168), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.820$, top operator AS9498 carries 90.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.820$, top operator AS9498 carries 90.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.820$, top operator AS9498 carries 90.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 30 | 100.0% |
| 2 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 30 | 100.0% |
| 3 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 27 | 90.0% |
| 4 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 25 | 83.3% |
| 5 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 3 | 10.0% |
| 6 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 3 | 10.0% |
| 7 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 2 | 6.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 16 | 0.88 | [AS9498](https://asrank.caida.org/asns/9498) (94%) |
| [AS50223](https://asrank.caida.org/asns/50223) (Alfa Telecom CJSC) | 13 | 0.86 | [AS9498](https://asrank.caida.org/asns/9498) (92%) |


### October 2026

Chokepoint coverage: **92.3%** of international tests traverse the single most-used transit AS (AS9498), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.858$, top operator AS9498 carries 92.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.858$, top operator AS9498 carries 92.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.858$, top operator AS9498 carries 92.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 24 | 92.3% |
| 2 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 16 | 61.5% |
| 3 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 10 | 38.5% |
| 4 | [AS8359](https://asrank.caida.org/asns/8359) | Mobile TeleSystems PJSC | RU | 10 | 38.5% |
| 5 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 9 | 34.6% |
| 6 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 7 | 26.9% |
| 7 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 7 | 26.9% |
| 8 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 5 | 19.2% |
| 9 | [AS61010](https://asrank.caida.org/asns/61010) | IPNET | KG | 2 | 7.7% |
| 10 | [AS41798](https://asrank.caida.org/asns/41798) | Transtelecom Kazakhstan | KZ | 2 | 7.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 16 | 0.78 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS41329](https://asrank.caida.org/asns/41329) (SkyMobile LTD) | 5 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS47237](https://asrank.caida.org/asns/47237) (NUR Telecom LLC) | 5 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### November 2026

Chokepoint coverage: **88.6%** of international tests traverse the single most-used transit AS (AS8449), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.798$, top operator AS9498 carries 88.6% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.621$, top operator AS9498 carries 77.1% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.798$, top operator AS9498 carries 88.6% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS8449](https://asrank.caida.org/asns/8449) | ElCat AS8449 | KG | 31 | 88.6% |
| 2 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 31 | 88.6% |
| 3 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 19 | 54.3% |
| 4 | [AS8359](https://asrank.caida.org/asns/8359) | Mobile TeleSystems PJSC | RU | 19 | 54.3% |
| 5 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 12 | 34.3% |
| 6 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 8 | 22.9% |
| 7 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 4 | 11.4% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 4 | 11.4% |
| 9 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 4 | 11.4% |
| 10 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 2 | 5.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) (OJSC Kyrgyztelecom) | 23 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS50223](https://asrank.caida.org/asns/50223) (Alfa Telecom CJSC) | 8 | 0.50 | [AS38193](https://asrank.caida.org/asns/38193) (50%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


### February 2025


### March 2025


### April 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1925), and lowest for **6 AS hops** (mean loss 0.0142). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 1 | 0.1640 | 0.1640 | [0.1640, 0.1640] |
| 5 | 105 | 0.2457 | 0.1925 | [0.0105, 0.3131] |
| 6 | 1 | 0.0142 | 0.0142 | [0.0142, 0.0142] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1906), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 107 | 12,688 | 0.2441 | 0.1906 |

### May 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1463), and lowest for **6 AS hops** (mean loss 0.0695). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 130 | 0.1645 | 0.1463 | [0.0006, 0.2124] |
| 6 | 62 | 0.0042 | 0.0695 | [0.0000, 0.1314] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1907), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3 | 3,554 | 0.1907 | 0.1907 |
| $>5{,}000$ km | 204 | 12,974 | 0.1314 | 0.1193 |

### June 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1024), and lowest for **5 AS hops** (mean loss 0.1024). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 133 | 0.1111 | 0.1024 | [0.0000, 0.1751] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1024), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 133 | 12,583 | 0.1111 | 0.1024 |

### July 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0309), and lowest for **5 AS hops** (mean loss 0.0309). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 19 | 0.0000 | 0.0309 | [0.0000, 0.0074] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0256), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 23 | 12,821 | 0.0000 | 0.0256 |

### August 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0809), and lowest for **5 AS hops** (mean loss 0.0809). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 25 | 0.0012 | 0.0809 | [0.0000, 0.1483] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0809), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 25 | 12,401 | 0.0012 | 0.0809 |

### September 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1872), and lowest for **4 AS hops** (mean loss 0.1263). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 27 | 0.1344 | 0.1263 | [0.0797, 0.1836] |
| 5 | 17 | 0.1576 | 0.1872 | [0.0972, 0.2745] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1586), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 10 | 4,192 | 0.1910 | 0.1586 |
| $>5{,}000$ km | 55 | 13,663 | 0.1241 | 0.1329 |

### October 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1019), and lowest for **5 AS hops** (mean loss 0.1019). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 48 | 0.0723 | 0.1019 | [0.0000, 0.1435] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1033), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 52 | 15,025 | 0.0723 | 0.1033 |

### November 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1188), and lowest for **5 AS hops** (mean loss 0.1009). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 6 | 0.1023 | 0.1009 | [0.0237, 0.1589] |
| 6 | 23 | 0.0871 | 0.1188 | [0.0466, 0.1759] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1151), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 29 | 10,550 | 0.0873 | 0.1151 |

### December 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1889), and lowest for **6 AS hops** (mean loss 0.1254). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 1 | 0.1889 | 0.1889 | [0.1889, 0.1889] |
| 6 | 48 | 0.1031 | 0.1254 | [0.0661, 0.1638] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1889), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 3,499 | 0.1889 | 0.1889 |
| $>5{,}000$ km | 50 | 8,525 | 0.1002 | 0.1234 |

### January 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1156), and lowest for **6 AS hops** (mean loss 0.1156). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 6 | 28 | 0.1078 | 0.1156 | [0.0692, 0.1415] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1156), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 28 | 8,525 | 0.1078 | 0.1156 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2223), and lowest for **6 AS hops** (mean loss 0.1354). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 1 | 0.2223 | 0.2223 | [0.2223, 0.2223] |
| 6 | 52 | 0.1072 | 0.1354 | [0.0803, 0.1742] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.2223), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 3,753 | 0.2223 | 0.2223 |
| $>5{,}000$ km | 52 | 8,525 | 0.1072 | 0.1354 |

### March 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1170), and lowest for **5 AS hops** (mean loss 0.0218). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 6 | 0.0003 | 0.0218 | [0.0001, 0.0216] |
| 6 | 33 | 0.1057 | 0.1170 | [0.0827, 0.1411] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1229), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 6 | 3,156 | 0.0003 | 0.0218 |
| $>5{,}000$ km | 36 | 8,560 | 0.1065 | 0.1229 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1118), and lowest for **6 AS hops** (mean loss 0.0983). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 1 | 0.1118 | 0.1118 | [0.1118, 0.1118] |
| 6 | 13 | 0.0985 | 0.0983 | [0.0866, 0.1120] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1118), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 4,579 | 0.1118 | 0.1118 |
| $>5{,}000$ km | 19 | 8,525 | 0.0866 | 0.0770 |

### May 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1081), and lowest for **5 AS hops** (mean loss 0.0155). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 7 | 0.0000 | 0.0155 | [0.0000, 0.0005] |
| 6 | 35 | 0.1105 | 0.1081 | [0.0805, 0.1327] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1081), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 7 | 3,156 | 0.0000 | 0.0155 |
| $>5{,}000$ km | 35 | 8,525 | 0.1105 | 0.1081 |

### June 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1028), and lowest for **6 AS hops** (mean loss 0.1028). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 6 | 22 | 0.0855 | 0.1028 | [0.0682, 0.1196] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1028), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 22 | 9,606 | 0.0855 | 0.1028 |

### July 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0320), and lowest for **6 AS hops** (mean loss 0.0320). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 6 | 7 | 0.0000 | 0.0320 | [0.0000, 0.0217] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0409), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 8 | 8,225 | 0.0012 | 0.0409 |

### August 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0992), and lowest for **6 AS hops** (mean loss 0.0992). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 6 | 10 | 0.1131 | 0.0992 | [0.0590, 0.1334] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0955), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3 | 4,774 | 0.0945 | 0.0786 |
| $>5{,}000$ km | 8 | 7,529 | 0.0988 | 0.0955 |

### September 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1077), and lowest for **6 AS hops** (mean loss 0.1077). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 6 | 30 | 0.0827 | 0.1077 | [0.0022, 0.1287] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1114), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 4,516 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 29 | 12,328 | 0.0838 | 0.1114 |

### October 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1312), and lowest for **5 AS hops** (mean loss 0.1036). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 8 | 0.0396 | 0.1036 | [0.0041, 0.1938] |
| 6 | 18 | 0.1514 | 0.1312 | [0.1034, 0.1729] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1227), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 26 | 14,135 | 0.1450 | 0.1227 |

### November 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1220), and lowest for **5 AS hops** (mean loss 0.0254). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 5 | 2 | 0.0254 | 0.0254 | [0.0171, 0.0338] |
| 6 | 29 | 0.1064 | 0.1220 | [0.0656, 0.1705] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1117), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2 | 1,305 | 0.0254 | 0.0254 |
| $>5{,}000$ km | 33 | 12,930 | 0.1029 | 0.1117 |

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

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 261.3$ ms and loss $\geq 0.2785$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 261.3$ ms, loss $\geq 0.2785$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 7 | 256.9 | 11.2 | 0.2338 | 0 |

### May 2025

Only 0.0% of schools (0 of 15) are underserved (RTT $\geq 261.3$ ms and loss $\geq 0.1970$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 261.3$ ms, loss $\geq 0.1970$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 15 | 258.4 | 17.4 | 0.1351 | 0 |

### June 2025

10.0% of schools (1 of 10) are underserved (RTT $\geq 259.6$ ms and loss $\geq 0.2006$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **10**
- Underserved (top quartile RTT + loss): **1** (10.0%)
- Thresholds: RTT $\geq 259.6$ ms, loss $\geq 0.2006$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 10 | 253.6 | 27.4 | 0.1695 | 1 |

### July 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 270.3$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 270.3$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 1 | 270.3 | 6.3 | 0.0000 | 1 |

### August 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 259.2$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 259.2$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 1 | 259.2 | 6.5 | 0.0000 | 1 |

### September 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 251.1$ ms and loss $\geq 0.1625$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 251.1$ ms, loss $\geq 0.1625$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 1 | 251.1 | 24.6 | 0.1625 | 1 |

### October 2025

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 228.8$ ms and loss $\geq 0.2237$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 228.8$ ms, loss $\geq 0.2237$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 3 | 228.4 | 25.2 | 0.2211 | 0 |

### November 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### December 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### January 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### February 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 159.4$ ms and loss $\geq 0.1591$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 159.4$ ms, loss $\geq 0.1591$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 3 | 159.1 | 0.1 | 0.1590 | 0 |

### March 2026

20.0% of schools (1 of 5) are underserved (RTT $\geq 201.9$ ms and loss $\geq 0.1226$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **5**
- Underserved (top quartile RTT + loss): **1** (20.0%)
- Thresholds: RTT $\geq 201.9$ ms, loss $\geq 0.1226$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 5 | 161.7 | 50.0 | 0.1015 | 1 |

### April 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 156.3$ ms and loss $\geq 0.0870$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 156.3$ ms, loss $\geq 0.0870$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 1 | 156.3 | 50.6 | 0.0870 | 1 |

### May 2026

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 259.8$ ms and loss $\geq 0.0858$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 259.8$ ms, loss $\geq 0.0858$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 1 | 231.3 | 49.6 | 0.1144 | 0 |
| [AS47237](https://asrank.caida.org/asns/47237) | 1 | 269.3 | 2.4 | 0.0000 | 0 |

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

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 306.6$ ms and loss $\geq 0.1548$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 306.6$ ms, loss $\geq 0.1548$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 2 | 298.4 | 21.8 | 0.1260 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 31 of 35 traceroutes (88.6%) were attributed to a school, covering 2 of 2 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 19 client IPs carry 2 schools: counting IPs overstates the school count by $9.50\times$. 0 IPs (0.0%) serve more than one school (up to 1), and 2 schools (100.0%) appear on more than one IP (up to 14). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 2 schools with at least 5 attributed tests, median RTT across schools is 300 ms and 1 (50.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 66.3% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Which exchanges.** School traffic crossed 2 distinct IXPs; 23 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 19 | 61.3% | 1 | OJSC Kyrgyztelecom ([AS12997](https://asrank.caida.org/asns/12997)) |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 4 | 12.9% | 1 | Alfa Telecom CJSC ([AS50223](https://asrank.caida.org/asns/50223)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `28f49780` | OJSC Kyrgyztelecom ([AS12997](https://asrank.caida.org/asns/12997)) | Osh-Osh-KG | 23 | 301 | 28.3 | 0.110 | 83% | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 6 | yes |
| `bab600ab` | Alfa Telecom CJSC ([AS50223](https://asrank.caida.org/asns/50223)) | Bishkek-Bishkek-KG | 8 | 299 | 0.7 | 0.067 | 50% | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 6 |  |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 11 of 31 attributed tests (35.5%) reported a Wi-Fi link, across 2 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **27% of Wi-Fi tests (3, across 1 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._


### February 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._


### March 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._


### April 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **21.4 ms** between the best hour (14:00, 243.7 ms) and the worst (19:00, 265.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (20 tests); quietest: 22:00 (1)
- Median RTT: best at 14:00 (243.7 ms), worst at 19:00 (265.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 12 | 250.8 | 8.5 | 0.3607 |
| Tuesday | 18 | 253.5 | 10.3 | 0.1183 |
| Wednesday | 39 | 256.4 | 13.2 | 0.0967 |
| Thursday | 20 | 258.7 | 14.5 | 0.2903 |
| Friday | 13 | 260.9 | 13.3 | 0.2522 |
| Saturday | 5 | 254.4 | 16.7 | 0.2441 |

- Tests/day: mean=8, min=1, max=16
- IPs/day: mean=2

### May 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **28.1 ms** between the best hour (03:00, 236.0 ms) and the worst (18:00, 264.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (58 tests); quietest: 17:00 (1)
- Median RTT: best at 03:00 (236.0 ms), worst at 18:00 (264.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 25 | 256.1 | 12.6 | 0.1291 |
| Tuesday | 41 | 258.5 | 6.8 | 0.1482 |
| Wednesday | 45 | 255.1 | 27.6 | 0.1314 |
| Thursday | 48 | 252.6 | 6.6 | 0.0016 |
| Friday | 37 | 254.9 | 17.4 | 0.1645 |
| Saturday | 15 | 257.8 | 6.4 | 0.0000 |
| Sunday | 4 | 257.7 | 0.1 | 0.2924 |

- Tests/day: mean=10, min=1, max=36
- IPs/day: mean=2

### June 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **24.1 ms** between the best hour (22:00, 249.7 ms) and the worst (14:00, 273.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (41 tests); quietest: 19:00 (1)
- Median RTT: best at 22:00 (249.7 ms), worst at 14:00 (273.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 35 | 259.5 | 27.1 | 0.1474 |
| Tuesday | 13 | 258.3 | 12.9 | 0.0617 |
| Wednesday | 32 | 255.9 | 14.0 | 0.1122 |
| Thursday | 32 | 267.0 | 21.0 | 0.0829 |
| Friday | 12 | 255.2 | 6.9 | 0.0080 |
| Saturday | 9 | 259.5 | 6.7 | 0.0000 |

- Tests/day: mean=7, min=2, max=15
- IPs/day: mean=2

### July 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **20.9 ms** between the best hour (14:00, 249.5 ms) and the worst (15:00, 270.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **15:00** (6 tests); quietest: 12:00 (1)
- Median RTT: best at 14:00 (249.5 ms), worst at 15:00 (270.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8 | 259.1 | 29.6 | 0.0004 |
| Tuesday | 2 | 252.7 | 12.8 | 0.1008 |
| Wednesday | 2 | 250.6 | 6.3 | 0.0029 |
| Thursday | 5 | 260.2 | 6.6 | 0.0000 |
| Friday | 6 | 270.4 | 6.3 | 0.0000 |

- Tests/day: mean=2, min=1, max=6
- IPs/day: mean=1

### August 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

RTT variation across the day is modest (16.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (10 tests); quietest: 12:00 (1)
- Median RTT: best at 13:00 (245.2 ms), worst at 17:00 (261.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 9 | 248.9 | 15.6 | 0.0801 |
| Tuesday | 4 | 251.9 | 6.9 | 0.0000 |
| Wednesday | 2 | 259.1 | 12.5 | 0.1626 |
| Thursday | 5 | 245.1 | 7.2 | 0.0000 |
| Friday | 5 | 252.6 | 6.9 | 0.0012 |

- Tests/day: mean=2, min=1, max=6
- IPs/day: mean=2

### September 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **79.9 ms** between the best hour (18:00, 224.8 ms) and the worst (16:00, 304.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (14 tests); quietest: 15:00 (2)
- Median RTT: best at 18:00 (224.8 ms), worst at 16:00 (304.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 9 | 247.4 | 24.9 | 0.1625 |
| Tuesday | 10 | 238.3 | 18.8 | 0.1020 |
| Wednesday | 15 | 239.8 | 24.6 | 0.1202 |
| Thursday | 13 | 240.3 | 23.1 | 0.1859 |
| Friday | 17 | 243.4 | 24.7 | 0.0868 |
| Saturday | 1 | 219.0 | 8.2 | 0.0000 |

- Tests/day: mean=4, min=1, max=7
- IPs/day: mean=2

### October 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **99.8 ms** between the best hour (12:00, 149.1 ms) and the worst (07:00, 248.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (13 tests); quietest: 07:00 (1)
- Median RTT: best at 12:00 (149.1 ms), worst at 07:00 (248.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8 | 235.1 | 23.1 | 0.1679 |
| Tuesday | 4 | 233.8 | 47.3 | 0.1259 |
| Wednesday | 13 | 230.5 | 25.2 | 0.1074 |
| Thursday | 6 | 151.9 | 67.6 | 0.0627 |
| Friday | 11 | 149.1 | 41.2 | 0.0694 |
| Saturday | 6 | 188.8 | 12.8 | 0.0000 |
| Sunday | 4 | 229.8 | 7.7 | 0.0000 |

- Tests/day: mean=4, min=1, max=9
- IPs/day: mean=2

### November 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

RTT variation across the day is modest (13.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (6 tests); quietest: 12:00 (1)
- Median RTT: best at 09:00 (236.7 ms), worst at 13:00 (250.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 238.0 | 16.8 | 0.1159 |
| Tuesday | 6 | 238.0 | 37.0 | 0.0986 |
| Wednesday | 7 | 243.9 | 4.1 | 0.0558 |
| Thursday | 2 | 251.7 | 28.2 | 0.2690 |
| Friday | 5 | 255.1 | 7.6 | 0.0000 |
| Saturday | 2 | 254.5 | 20.1 | 0.1426 |

- Tests/day: mean=4, min=1, max=7
- IPs/day: mean=2

### December 2025

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **82.6 ms** between the best hour (12:00, 159.9 ms) and the worst (14:00, 242.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (12 tests); quietest: 13:00 (1)
- Median RTT: best at 12:00 (159.9 ms), worst at 14:00 (242.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 12 | 235.5 | 12.2 | 0.0775 |
| Tuesday | 15 | 165.2 | 40.8 | 0.1041 |
| Wednesday | 8 | 159.4 | 49.7 | 0.1164 |
| Thursday | 11 | 165.2 | 27.5 | 0.1041 |
| Friday | 5 | 235.3 | 52.3 | 0.1022 |

- Tests/day: mean=3, min=1, max=5
- IPs/day: mean=1

### January 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

RTT variation across the day is modest (8.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **15:00** (7 tests); quietest: 12:00 (1)
- Median RTT: best at 11:00 (160.4 ms), worst at 12:00 (169.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5 | 159.7 | 63.4 | 0.1335 |
| Tuesday | 5 | 160.2 | 44.7 | 0.1181 |
| Wednesday | 6 | 162.4 | 49.3 | 0.0634 |
| Thursday | 8 | 162.8 | 47.6 | 0.1256 |
| Friday | 4 | 166.4 | 59.6 | 0.0842 |

- Tests/day: mean=2, min=1, max=4
- IPs/day: mean=1

### February 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

RTT variation across the day is modest (4.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **14:00** (18 tests); quietest: 09:00 (1)
- Median RTT: best at 11:00 (157.5 ms), worst at 13:00 (162.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 28 | 159.0 | 35.0 | 0.1148 |
| Tuesday | 17 | 159.9 | 34.5 | 0.1436 |
| Wednesday | 12 | 158.7 | 0.1 | 0.0922 |
| Thursday | 5 | 158.8 | 52.9 | 0.0916 |
| Friday | 3 | 156.6 | 52.0 | 0.0916 |

- Tests/day: mean=5, min=2, max=20
- IPs/day: mean=1

### March 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **109.2 ms** between the best hour (14:00, 158.3 ms) and the worst (13:00, 267.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (10 tests); quietest: 08:00 (3)
- Median RTT: best at 14:00 (158.3 ms), worst at 13:00 (267.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 161.6 | 61.8 | 0.1000 |
| Tuesday | 18 | 161.4 | 15.9 | 0.1128 |
| Wednesday | 8 | 165.1 | 38.6 | 0.0995 |
| Thursday | 4 | 246.8 | 31.8 | 0.0887 |
| Friday | 3 | 242.5 | 50.0 | 0.1015 |
| Saturday | 2 | 247.9 | 5.5 | 0.1135 |

- Tests/day: mean=4, min=1, max=8
- IPs/day: mean=1

### April 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **921.0 ms** between the best hour (08:00, 152.8 ms) and the worst (00:00, 1073.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **12:00** (6 tests); quietest: 08:00 (1)
- Median RTT: best at 08:00 (152.8 ms), worst at 00:00 (1073.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2 | 155.4 | 69.2 | 0.1083 |
| Tuesday | 5 | 257.3 | 25.7 | 0.0342 |
| Wednesday | 3 | 260.4 | 32.9 | 0.0000 |
| Thursday | 10 | 225.0 | 42.5 | 0.1032 |
| Friday | 2 | 157.9 | 63.0 | 0.1233 |
| Sunday | 1 | 252.1 | 2.9 | 0.0845 |

- Tests/day: mean=3, min=1, max=7
- IPs/day: mean=1

### May 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **28.7 ms** between the best hour (15:00, 226.4 ms) and the worst (11:00, 255.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (11 tests); quietest: 14:00 (1)
- Median RTT: best at 15:00 (226.4 ms), worst at 11:00 (255.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 14 | 242.9 | 39.6 | 0.0790 |
| Tuesday | 6 | 234.0 | 43.6 | 0.0963 |
| Wednesday | 5 | 233.2 | 45.0 | 0.1390 |
| Thursday | 10 | 235.3 | 46.7 | 0.0929 |
| Friday | 7 | 235.7 | 49.6 | 0.0919 |

- Tests/day: mean=3, min=1, max=9
- IPs/day: mean=1

### June 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **22.8 ms** between the best hour (21:00, 221.0 ms) and the worst (10:00, 243.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (6 tests); quietest: 07:00 (1)
- Median RTT: best at 21:00 (221.0 ms), worst at 10:00 (243.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3 | 235.0 | 52.3 | 0.1204 |
| Tuesday | 9 | 238.5 | 47.5 | 0.0800 |
| Wednesday | 2 | 239.3 | 54.0 | 0.0907 |
| Thursday | 4 | 230.8 | 48.5 | 0.1027 |
| Friday | 4 | 231.8 | 58.4 | 0.0636 |

- Tests/day: mean=2, min=1, max=4
- IPs/day: mean=1

### July 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **100.9 ms** between the best hour (09:00, 223.9 ms) and the worst (01:00, 324.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **01:00** (2 tests); quietest: 09:00 (1)
- Median RTT: best at 09:00 (223.9 ms), worst at 01:00 (324.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1 | 246.9 | 2.6 | 0.0000 |
| Tuesday | 1 | 223.9 | 78.6 | 0.0000 |
| Wednesday | 1 | 253.2 | 2.6 | 0.1803 |
| Thursday | 1 | 275.2 | 23.5 | 0.0410 |
| Friday | 3 | 258.3 | 21.7 | 0.0000 |
| Saturday | 1 | 249.0 | 19.9 | 0.0025 |

- Tests/day: mean=1, min=1, max=2
- IPs/day: mean=1

### August 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **69.7 ms** between the best hour (09:00, 233.5 ms) and the worst (17:00, 303.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (5 tests); quietest: 17:00 (1)
- Median RTT: best at 09:00 (233.5 ms), worst at 17:00 (303.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2 | 281.6 | 8.7 | 0.0101 |
| Tuesday | 2 | 231.1 | 48.4 | 0.0949 |
| Wednesday | 2 | 229.0 | 50.7 | 0.0934 |
| Thursday | 4 | 241.6 | 32.4 | 0.1140 |
| Friday | 1 | 286.4 | 37.8 | 0.1564 |

- Tests/day: mean=2, min=1, max=4
- IPs/day: mean=1

### September 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **47.0 ms** between the best hour (18:00, 256.8 ms) and the worst (07:00, 303.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (6 tests); quietest: 07:00 (1)
- Median RTT: best at 18:00 (256.8 ms), worst at 07:00 (303.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5 | 273.6 | 46.7 | 0.0858 |
| Tuesday | 10 | 275.2 | 29.5 | 0.0558 |
| Wednesday | 2 | 271.5 | 33.9 | 0.0415 |
| Thursday | 2 | 293.9 | 1.6 | 0.0092 |
| Friday | 8 | 294.2 | 15.9 | 0.1190 |
| Saturday | 1 | 288.8 | 44.1 | 0.0921 |
| Sunday | 2 | 309.6 | 17.4 | 0.2766 |

- Tests/day: mean=2, min=1, max=7
- IPs/day: mean=2

### October 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **63.4 ms** between the best hour (10:00, 244.9 ms) and the worst (12:00, 308.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (6 tests); quietest: 12:00 (1)
- Median RTT: best at 10:00 (244.9 ms), worst at 12:00 (308.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6 | 274.9 | 35.3 | 0.1450 |
| Tuesday | 4 | 299.1 | 14.9 | 0.0802 |
| Wednesday | 2 | 303.2 | 16.0 | 0.1319 |
| Thursday | 8 | 287.4 | 34.7 | 0.1098 |
| Friday | 4 | 305.0 | 32.3 | 0.1706 |
| Saturday | 2 | 307.8 | 4.5 | 0.1560 |

- Tests/day: mean=1, min=1, max=3
- IPs/day: mean=1

### November 2026

_Day-of-week and hour-of-day are in local time (Asia/Bishkek)._

There is a pronounced diurnal RTT swing of **59.2 ms** between the best hour (12:00, 258.0 ms) and the worst (20:00, 317.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (6 tests); quietest: 12:00 (2)
- Median RTT: best at 12:00 (258.0 ms), worst at 20:00 (317.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 9 | 281.8 | 28.3 | 0.1152 |
| Tuesday | 3 | 305.6 | 2.8 | 0.0000 |
| Wednesday | 4 | 303.5 | 25.7 | 0.1895 |
| Thursday | 8 | 304.4 | 27.2 | 0.1117 |
| Friday | 6 | 314.9 | 10.2 | 0.0651 |
| Saturday | 3 | 352.6 | 0.8 | 0.0909 |
| Sunday | 2 | 258.0 | 3.5 | 0.0254 |

- Tests/day: mean=2, min=1, max=4
- IPs/day: mean=1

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

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 100.0% | 1 |
| sxr138800 | 100.0% | 106 |

The median detour ratio $\rho = 16.86$ is substantially above 1.0, indicating that typical school traffic travels roughly 16.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.72, median=16.86
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 9.12 | 9.12 | 1 |
| sxr138800 | 16.79 | 16.86 | 106 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 18
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 107 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability stands at 93.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del04 | 46.7% | 15 |
| sxr138800 | 96.5% | 200 |

The median detour ratio $\rho = 17.23$ is substantially above 1.0, indicating that typical school traffic travels roughly 17.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.43, median=17.23
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del04 | 7.63 | 7.53 | 15 |
| sxr138800 | 17.08 | 17.23 | 200 |

Path stability is high: 92.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 26
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 215 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| sxr138800 | 100.0% | 133 |

The median detour ratio $\rho = 16.70$ is substantially above 1.0, indicating that typical school traffic travels roughly 16.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.18, median=16.70
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| sxr138800 | 15.18 | 16.70 | 133 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 18
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 133 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability stands at 82.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 82.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| sxr138800 | 82.6% | 23 |

The median detour ratio $\rho = 16.55$ is substantially above 1.0, indicating that typical school traffic travels roughly 16.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.55, median=16.55
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| sxr138800 | 16.55 | 16.55 | 23 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 23 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| sxr138800 | 100.0% | 25 |

The median detour ratio $\rho = 16.58$ is substantially above 1.0, indicating that typical school traffic travels roughly 16.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=17.11, median=16.58
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| sxr138800 | 17.11 | 16.58 | 25 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 25 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 67.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 67.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 84.4% | 32 |
| del04 | 52.2% | 23 |
| lhe152605 | 50.0% | 10 |

The median detour ratio $\rho = 9.63$ is substantially above 1.0, indicating that typical school traffic travels roughly 9.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.01, median=9.63
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 9.52 | 9.68 | 32 |
| del04 | 7.31 | 9.50 | 23 |
| lhe152605 | 11.30 | 11.79 | 10 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 65 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability stands at 92.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 92.3% | 52 |

The median detour ratio $\rho = 14.84$ is substantially above 1.0, indicating that typical school traffic travels roughly 14.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.58, median=14.84
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 13.58 | 14.84 | 52 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 52 measurements have a reverse traceroute (0.0%)

### November 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 29 |

The median detour ratio $\rho = 10.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.53, median=10.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 9.53 | 10.42 | 29 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 29 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is high at 96.1%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 96.1% | 51 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.55, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 8.55 | 8.42 | 51 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 51 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 28 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.57, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 8.57 | 8.42 | 28 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 28 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 65 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.47, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 8.47 | 8.42 | 65 |

Path stability is high: 88.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 9
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 88.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 65 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability stands at 92.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 92.9% | 42 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.50, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 7.50 | 8.42 | 42 |

Path stability is high: 83.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 42 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 73.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 73.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 73.9% | 23 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.77, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 7.77 | 8.42 | 23 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 23 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 42 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.59, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 7.59 | 8.42 | 42 |

Path stability is high: 85.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.29. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 1.29
- Flows with a single stable path: 85.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 42 measurements have a reverse traceroute (0.0%)

### June 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 22 |

The median detour ratio $\rho = 9.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 9.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.24, median=9.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 9.24 | 9.49 | 22 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 22 measurements have a reverse traceroute (0.0%)

### July 2026

Reachability stands at 87.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 87.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 87.5% | 8 |

The median detour ratio $\rho = 6.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.86, median=6.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 6.86 | 6.52 | 8 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 8 measurements have a reverse traceroute (0.0%)

### August 2026

Reachability stands at 90.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 90.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 88.9% | 9 |
| sxr138800 | 100.0% | 2 |

The median detour ratio $\rho = 7.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.46, median=7.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 5.81 | 5.31 | 9 |
| sxr138800 | 14.84 | 14.84 | 2 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 11 measurements have a reverse traceroute (0.0%)

### September 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 3 |
| sxr138800 | 100.0% | 27 |

The median detour ratio $\rho = 15.11$ is substantially above 1.0, indicating that typical school traffic travels roughly 15.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.37, median=15.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 6.91 | 7.14 | 3 |
| sxr138800 | 15.20 | 16.48 | 27 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 30 measurements have a reverse traceroute (0.0%)

### October 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 2 |
| sxr138800 | 100.0% | 24 |

The median detour ratio $\rho = 18.90$ is substantially above 1.0, indicating that typical school traffic travels roughly 18.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=18.20, median=18.90
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 8.43 | 8.43 | 2 |
| sxr138800 | 19.01 | 19.76 | 24 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 26 measurements have a reverse traceroute (0.0%)

### November 2026

Reachability stands at 88.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 88.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lhe152605 | 100.0% | 4 |
| sxr138800 | 87.1% | 31 |

The median detour ratio $\rho = 17.29$ is substantially above 1.0, indicating that typical school traffic travels roughly 17.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.90, median=17.29
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lhe152605 | 4.10 | 3.26 | 4 |
| sxr138800 | 17.42 | 17.29 | 31 |

Path stability is moderate: 50.0% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 50.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 35 measurements have a reverse traceroute (0.0%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### April 2025

The single largest RTT contributor is **AS9498**, adding a mean of **132.0 ms** per traceroute (51.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 132.0 | 132.9 | 51.6% | 107 |
| [AS35168](https://asrank.caida.org/asns/35168) | 28.2 | 27.8 | 11.0% | 105 |
| [AS20485](https://asrank.caida.org/asns/20485) | 80.8 | 77.6 | 31.7% | 104 |
| [AS12997](https://asrank.caida.org/asns/12997) | 18.3 | 20.2 | 7.1% | 104 |
| [AS21299](https://asrank.caida.org/asns/21299) | 22.2 | 22.2 | 8.5% | 2 |
| [AS31133](https://asrank.caida.org/asns/31133) | 82.9 | 82.9 | 31.8% | 2 |
| [AS41329](https://asrank.caida.org/asns/41329) | 8.9 | 8.9 | 3.4% | 2 |
| [AS8449](https://asrank.caida.org/asns/8449) | 0.0 | 0.0 | 0.0% | 1 |
| [AS9002](https://asrank.caida.org/asns/9002) | 83.7 | 83.7 | 31.9% | 1 |
| [AS29061](https://asrank.caida.org/asns/29061) | 15.7 | 15.7 | 6.0% | 1 |

By country, **KG** contributes the most to RTT with a mean of 6.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 6.2 | 5.8 | 318 |
| RU | 31.9 | 18.7 | 213 |
| KZ | 20.5 | 20.1 | 145 |
| IN | 32.4 | 7.3 | 133 |
| DE | 17.3 | 16.8 | 108 |
| FR | 124.5 | 124.7 | 47 |
| IT | 121.1 | 125.6 | 20 |
| AT | 136.8 | 134.9 | 15 |

### May 2025

The single largest RTT contributor is **AS12997**, adding a mean of **13.9 ms** per traceroute (5.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS12997](https://asrank.caida.org/asns/12997) | 13.9 | 12.9 | 5.3% | 200 |
| [AS9498](https://asrank.caida.org/asns/9498) | 130.1 | 133.1 | 48.9% | 200 |
| [AS35168](https://asrank.caida.org/asns/35168) | 32.8 | 34.0 | 12.8% | 144 |
| [AS20485](https://asrank.caida.org/asns/20485) | 79.8 | 76.3 | 31.0% | 134 |
| [AS9002](https://asrank.caida.org/asns/9002) | 90.2 | 90.6 | 30.2% | 56 |
| [AS8449](https://asrank.caida.org/asns/8449) | 2.7 | 0.7 | 0.7% | 56 |
| [AS41798](https://asrank.caida.org/asns/41798) | 18.8 | 20.2 | 6.6% | 56 |
| [AS55836](https://asrank.caida.org/asns/55836) | 27.8 | 27.1 | 11.1% | 15 |
| [AS64049](https://asrank.caida.org/asns/64049) | 122.0 | 113.3 | 49.0% | 15 |
| [AS43727](https://asrank.caida.org/asns/43727) | 10.1 | 1.6 | 4.1% | 14 |

By country, **KG** contributes the most to RTT with a mean of 5.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 5.7 | 0.7 | 704 |
| RU | 29.6 | 24.7 | 348 |
| KZ | 17.4 | 17.8 | 283 |
| IN | 26.9 | 6.8 | 272 |
| FR | 87.6 | 125.4 | 205 |
| DE | 18.4 | 16.8 | 144 |
| GB | 58.4 | 58.4 | 57 |
| IT | 126.1 | 125.8 | 26 |

### June 2025

The single largest RTT contributor is **AS9498**, adding a mean of **131.9 ms** per traceroute (50.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 131.9 | 133.0 | 50.8% | 133 |
| [AS12997](https://asrank.caida.org/asns/12997) | 15.4 | 15.1 | 5.9% | 129 |
| [AS20485](https://asrank.caida.org/asns/20485) | 79.7 | 76.6 | 30.8% | 129 |
| [AS35168](https://asrank.caida.org/asns/35168) | 37.5 | 39.1 | 14.4% | 129 |
| [AS21299](https://asrank.caida.org/asns/21299) | 26.0 | 26.0 | 10.1% | 4 |
| [AS31133](https://asrank.caida.org/asns/31133) | 76.3 | 76.3 | 29.6% | 4 |
| [AS41329](https://asrank.caida.org/asns/41329) | 7.9 | 7.9 | 3.0% | 4 |

By country, **KG** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 5.2 | 1.0 | 391 |
| RU | 32.1 | 45.4 | 262 |
| KZ | 23.2 | 20.9 | 213 |
| IN | 17.3 | 7.7 | 142 |
| DE | 15.4 | 17.0 | 135 |
| FR | 129.2 | 126.2 | 124 |
| CH | 1.2 | 1.2 | 2 |
| SE | 49.0 | 49.0 | 2 |

### July 2025

The single largest RTT contributor is **AS9498**, adding a mean of **141.9 ms** per traceroute (54.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 141.9 | 137.8 | 54.6% | 23 |
| [AS12997](https://asrank.caida.org/asns/12997) | 21.1 | 18.2 | 8.2% | 19 |
| [AS20485](https://asrank.caida.org/asns/20485) | 80.9 | 79.7 | 31.4% | 19 |
| [AS35168](https://asrank.caida.org/asns/35168) | 31.1 | 22.6 | 12.0% | 19 |
| [AS21299](https://asrank.caida.org/asns/21299) | 32.7 | 32.7 | 12.2% | 4 |
| [AS31133](https://asrank.caida.org/asns/31133) | 68.3 | 68.3 | 25.5% | 4 |

By country, **KG** contributes the most to RTT with a mean of 7.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 7.0 | 4.5 | 57 |
| RU | 27.7 | 9.0 | 45 |
| IN | 40.4 | 17.2 | 30 |
| KZ | 27.8 | 22.6 | 26 |
| DE | 22.6 | 17.5 | 23 |
| FR | 128.3 | 127.7 | 16 |
| PL | 14.8 | 0.2 | 3 |

### August 2025

The single largest RTT contributor is **AS9498**, adding a mean of **133.6 ms** per traceroute (53.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 133.6 | 134.2 | 53.0% | 25 |
| [AS12997](https://asrank.caida.org/asns/12997) | 10.2 | 9.1 | 4.0% | 25 |
| [AS20485](https://asrank.caida.org/asns/20485) | 96.1 | 93.5 | 38.2% | 25 |
| [AS35168](https://asrank.caida.org/asns/35168) | 22.2 | 24.3 | 8.8% | 25 |

By country, **KG** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 3.4 | 2.1 | 75 |
| RU | 16.8 | 3.2 | 50 |
| KZ | 19.8 | 22.8 | 28 |
| IN | 18.3 | 5.3 | 27 |
| DE | 62.6 | 56.0 | 25 |
| FR | 129.2 | 127.8 | 23 |

### September 2025

The single largest RTT contributor is **AS35168**, adding a mean of **7.8 ms** per traceroute (3.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS35168](https://asrank.caida.org/asns/35168) | 7.8 | 0.5 | 3.2% | 47 |
| [AS12997](https://asrank.caida.org/asns/12997) | 16.5 | 11.7 | 6.5% | 44 |
| [AS9498](https://asrank.caida.org/asns/9498) | 115.6 | 129.1 | 46.4% | 32 |
| [AS20485](https://asrank.caida.org/asns/20485) | 90.4 | 81.7 | 37.9% | 27 |
| [AS55836](https://asrank.caida.org/asns/55836) | 31.0 | 25.6 | 12.1% | 23 |
| [AS64049](https://asrank.caida.org/asns/64049) | 122.3 | 116.7 | 49.5% | 23 |
| [AS23764](https://asrank.caida.org/asns/23764) | 21.4 | 1.0 | 9.1% | 18 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.6 | 0.6 | 0.3% | 10 |
| [AS31133](https://asrank.caida.org/asns/31133) | 79.4 | 107.1 | 31.3% | 7 |
| [AS21299](https://asrank.caida.org/asns/21299) | 16.0 | 17.3 | 6.3% | 6 |

By country, **IN** contributes the most to RTT with a mean of 57.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 57.8 | 27.8 | 126 |
| KG | 8.5 | 3.6 | 98 |
| RU | 10.8 | 1.8 | 77 |
| KZ | 7.7 | 1.2 | 60 |
| HK | 60.6 | 33.5 | 56 |
| PK | 17.5 | 0.6 | 45 |
| DE | 65.8 | 62.2 | 33 |
| SG | 17.2 | 1.1 | 24 |

### October 2025

The single largest RTT contributor is **AS38193**, adding a mean of **1.2 ms** per traceroute (0.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 1.2 | 0.6 | 0.6% | 52 |
| [AS12997](https://asrank.caida.org/asns/12997) | 7.3 | 7.7 | 3.9% | 44 |
| [AS35168](https://asrank.caida.org/asns/35168) | 13.1 | 9.0 | 5.7% | 44 |
| [AS23764](https://asrank.caida.org/asns/23764) | 76.3 | 75.3 | 40.3% | 44 |
| [AS21299](https://asrank.caida.org/asns/21299) | 12.9 | 11.7 | 5.1% | 8 |
| [AS3216](https://asrank.caida.org/asns/3216) | 96.3 | 93.4 | 36.5% | 5 |
| [AS41329](https://asrank.caida.org/asns/41329) | 9.3 | 9.6 | 3.7% | 4 |
| [AS31133](https://asrank.caida.org/asns/31133) | 99.3 | 106.7 | 40.3% | 3 |

By country, **PK** contributes the most to RTT with a mean of 8.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 8.8 | 0.6 | 216 |
| KG | 2.6 | 0.3 | 138 |
| HK | 13.8 | 1.2 | 122 |
| KZ | 11.8 | 9.0 | 58 |
| SG | 76.3 | 75.3 | 44 |
| CN | 84.8 | 87.3 | 41 |
| RU | 60.3 | 54.2 | 11 |
| DE | 38.8 | 56.2 | 3 |

### November 2025

The single largest RTT contributor is **AS3216**, adding a mean of **75.6 ms** per traceroute (30.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3216](https://asrank.caida.org/asns/3216) | 75.6 | 71.3 | 30.8% | 29 |
| [AS12997](https://asrank.caida.org/asns/12997) | 11.8 | 11.0 | 4.8% | 29 |
| [AS35168](https://asrank.caida.org/asns/35168) | 19.4 | 21.9 | 8.0% | 29 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.9 | 0.7 | 0.4% | 29 |
| [AS8449](https://asrank.caida.org/asns/8449) | 2.5 | 1.2 | 1.0% | 23 |

By country, **PK** contributes the most to RTT with a mean of 27.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 27.3 | 1.0 | 145 |
| KG | 3.6 | 1.7 | 110 |
| KZ | 11.5 | 8.4 | 49 |
| RU | 75.6 | 71.3 | 29 |

### December 2025

The single largest RTT contributor is **AS38193**, adding a mean of **0.9 ms** per traceroute (0.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 0.9 | 0.6 | 0.5% | 51 |
| [AS12997](https://asrank.caida.org/asns/12997) | 10.4 | 8.1 | 5.2% | 49 |
| [AS8449](https://asrank.caida.org/asns/8449) | 3.1 | 1.8 | 1.4% | 49 |
| [AS35168](https://asrank.caida.org/asns/35168) | 14.4 | 19.9 | 6.5% | 49 |
| [AS3216](https://asrank.caida.org/asns/3216) | 61.9 | 60.8 | 31.9% | 47 |
| [AS31133](https://asrank.caida.org/asns/31133) | 107.5 | 107.9 | 65.5% | 3 |
| [AS21299](https://asrank.caida.org/asns/21299) | 27.5 | 27.5 | 10.9% | 2 |

By country, **PK** contributes the most to RTT with a mean of 27.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 27.9 | 1.1 | 254 |
| KG | 2.7 | 0.4 | 245 |
| KZ | 10.9 | 2.8 | 70 |
| RU | 58.2 | 59.3 | 50 |
| DE | 53.7 | 53.9 | 6 |

### January 2026

The single largest RTT contributor is **AS3216**, adding a mean of **62.7 ms** per traceroute (38.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3216](https://asrank.caida.org/asns/3216) | 62.7 | 66.2 | 38.2% | 28 |
| [AS8449](https://asrank.caida.org/asns/8449) | 1.4 | 0.5 | 0.8% | 28 |
| [AS12997](https://asrank.caida.org/asns/12997) | 10.1 | 9.7 | 6.1% | 28 |
| [AS35168](https://asrank.caida.org/asns/35168) | 3.9 | 0.0 | 2.3% | 28 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.7 | 0.6 | 0.4% | 28 |

By country, **PK** contributes the most to RTT with a mean of 27.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 27.5 | 0.8 | 140 |
| KG | 2.3 | 0.1 | 126 |
| KZ | 3.3 | 0.0 | 33 |
| RU | 62.7 | 66.2 | 28 |

### February 2026

The single largest RTT contributor is **AS8449**, adding a mean of **1.2 ms** per traceroute (0.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8449](https://asrank.caida.org/asns/8449) | 1.2 | 0.4 | 0.6% | 65 |
| [AS35168](https://asrank.caida.org/asns/35168) | 6.3 | 0.0 | 2.9% | 65 |
| [AS12997](https://asrank.caida.org/asns/12997) | 8.8 | 8.7 | 4.4% | 65 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.7 | 0.7 | 0.4% | 65 |
| [AS3216](https://asrank.caida.org/asns/3216) | 67.4 | 69.9 | 33.1% | 64 |

By country, **PK** contributes the most to RTT with a mean of 27.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 27.1 | 0.9 | 325 |
| KG | 1.5 | 0.3 | 145 |
| KZ | 4.6 | 0.0 | 89 |
| RU | 67.4 | 69.9 | 64 |

### March 2026

The single largest RTT contributor is **AS38193**, adding a mean of **4.5 ms** per traceroute (2.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 4.5 | 0.6 | 2.0% | 42 |
| [AS3216](https://asrank.caida.org/asns/3216) | 74.7 | 71.0 | 37.7% | 41 |
| [AS12997](https://asrank.caida.org/asns/12997) | 9.9 | 8.3 | 5.2% | 34 |
| [AS8449](https://asrank.caida.org/asns/8449) | 1.1 | 0.4 | 0.5% | 34 |
| [AS35168](https://asrank.caida.org/asns/35168) | 19.2 | 12.7 | 9.4% | 34 |
| [AS47237](https://asrank.caida.org/asns/47237) | 4.6 | 5.2 | 1.8% | 5 |
| [AS61010](https://asrank.caida.org/asns/61010) | 12.1 | 13.1 | 4.6% | 5 |
| [AS21299](https://asrank.caida.org/asns/21299) | 3.7 | 4.3 | 1.4% | 3 |

By country, **PK** contributes the most to RTT with a mean of 26.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 26.8 | 1.0 | 218 |
| KG | 6.6 | 0.3 | 110 |
| KZ | 12.8 | 12.2 | 52 |
| RU | 72.0 | 70.8 | 36 |

### April 2026

The single largest RTT contributor is **AS38193**, adding a mean of **3.7 ms** per traceroute (0.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 3.7 | 1.0 | 0.9% | 23 |
| [AS3216](https://asrank.caida.org/asns/3216) | 76.3 | 72.9 | 32.9% | 22 |
| [AS8449](https://asrank.caida.org/asns/8449) | 4.7 | 1.2 | 2.0% | 17 |
| [AS12997](https://asrank.caida.org/asns/12997) | 9.8 | 9.4 | 4.0% | 17 |
| [AS35168](https://asrank.caida.org/asns/35168) | 14.2 | 17.5 | 4.6% | 17 |
| [AS21299](https://asrank.caida.org/asns/21299) | 1.5 | 1.0 | 0.6% | 6 |

By country, **PK** contributes the most to RTT with a mean of 24.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 24.8 | 10.5 | 127 |
| KG | 2.9 | 0.7 | 85 |
| KZ | 9.7 | 1.9 | 26 |
| RU | 76.3 | 72.9 | 22 |

### May 2026

The single largest RTT contributor is **AS38193**, adding a mean of **1.4 ms** per traceroute (0.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 1.4 | 0.8 | 0.6% | 42 |
| [AS3216](https://asrank.caida.org/asns/3216) | 74.5 | 72.2 | 30.9% | 41 |
| [AS8449](https://asrank.caida.org/asns/8449) | 7.8 | 6.0 | 3.3% | 36 |
| [AS12997](https://asrank.caida.org/asns/12997) | 13.1 | 13.4 | 5.6% | 35 |
| [AS35168](https://asrank.caida.org/asns/35168) | 20.7 | 18.0 | 8.8% | 35 |
| [AS47237](https://asrank.caida.org/asns/47237) | 9.4 | 9.4 | 3.5% | 7 |
| [AS61010](https://asrank.caida.org/asns/61010) | 7.0 | 7.0 | 2.6% | 6 |
| [AS28910](https://asrank.caida.org/asns/28910) | 18.4 | 18.4 | 7.8% | 1 |

By country, **PK** contributes the most to RTT with a mean of 26.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 26.9 | 15.2 | 210 |
| KG | 7.3 | 0.9 | 202 |
| KZ | 15.4 | 15.0 | 47 |
| RU | 69.4 | 71.9 | 35 |
| UZ | 6.1 | 7.4 | 3 |

### June 2026

The single largest RTT contributor is **AS3216**, adding a mean of **68.5 ms** per traceroute (29.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3216](https://asrank.caida.org/asns/3216) | 68.5 | 69.1 | 29.2% | 22 |
| [AS8449](https://asrank.caida.org/asns/8449) | 2.9 | 1.6 | 1.2% | 22 |
| [AS12997](https://asrank.caida.org/asns/12997) | 11.1 | 11.2 | 4.7% | 22 |
| [AS35168](https://asrank.caida.org/asns/35168) | 17.5 | 16.5 | 7.4% | 22 |
| [AS38193](https://asrank.caida.org/asns/38193) | 3.4 | 1.0 | 1.4% | 22 |

By country, **KG** contributes the most to RTT with a mean of 2.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 2.8 | 0.7 | 110 |
| PK | 27.0 | 15.3 | 110 |
| KZ | 13.8 | 15.2 | 28 |
| RU | 68.5 | 69.1 | 22 |

### July 2026

The single largest RTT contributor is **AS3216**, adding a mean of **53.1 ms** per traceroute (21.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3216](https://asrank.caida.org/asns/3216) | 53.1 | 58.6 | 21.2% | 8 |
| [AS8449](https://asrank.caida.org/asns/8449) | 3.9 | 1.0 | 1.3% | 8 |
| [AS35168](https://asrank.caida.org/asns/35168) | 31.3 | 21.1 | 10.9% | 8 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.7 | 0.8 | 0.3% | 8 |
| [AS50223](https://asrank.caida.org/asns/50223) | 11.8 | 7.4 | 4.7% | 7 |

By country, **PK** contributes the most to RTT with a mean of 30.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| PK | 30.7 | 15.4 | 39 |
| KG | 7.6 | 4.6 | 15 |
| KZ | 22.8 | 17.1 | 11 |
| RU | 60.7 | 59.4 | 7 |
| DE | 0.0 | 0.0 | 1 |

### August 2026

The single largest RTT contributor is **AS8449**, adding a mean of **1.5 ms** per traceroute (0.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8449](https://asrank.caida.org/asns/8449) | 1.5 | 0.0 | 0.5% | 10 |
| [AS35168](https://asrank.caida.org/asns/35168) | 22.0 | 23.0 | 9.0% | 10 |
| [AS12997](https://asrank.caida.org/asns/12997) | 11.2 | 12.5 | 4.6% | 9 |
| [AS3216](https://asrank.caida.org/asns/3216) | 64.2 | 64.2 | 26.8% | 9 |
| [AS152605](https://asrank.caida.org/asns/152605) | 2.9 | 0.7 | 1.2% | 9 |
| [AS38193](https://asrank.caida.org/asns/38193) | 0.2 | 0.0 | 0.1% | 9 |
| [AS138800](https://asrank.caida.org/asns/138800) | 0.3 | 0.3 | 0.1% | 2 |
| [AS9498](https://asrank.caida.org/asns/9498) | 80.2 | 80.2 | 26.5% | 2 |
| [AS9002](https://asrank.caida.org/asns/9002) | 80.9 | 80.9 | 28.2% | 1 |
| [AS20485](https://asrank.caida.org/asns/20485) | 94.8 | 94.8 | 31.3% | 1 |

By country, **KG** contributes the most to RTT with a mean of 4.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 4.4 | 0.1 | 48 |
| PK | 1.6 | 0.4 | 18 |
| RU | 48.2 | 56.2 | 12 |
| KZ | 20.7 | 22.1 | 11 |
| IN | 2.7 | 2.7 | 4 |
| FR | 90.1 | 90.1 | 2 |
| DE | 55.9 | 55.9 | 1 |

### September 2026

The single largest RTT contributor is **AS8449**, adding a mean of **6.5 ms** per traceroute (2.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8449](https://asrank.caida.org/asns/8449) | 6.5 | 4.1 | 2.3% | 30 |
| [AS35168](https://asrank.caida.org/asns/35168) | 31.8 | 29.7 | 11.2% | 30 |
| [AS9498](https://asrank.caida.org/asns/9498) | 122.8 | 171.9 | 41.9% | 27 |
| [AS20485](https://asrank.caida.org/asns/20485) | 82.9 | 83.3 | 28.6% | 25 |
| [AS12997](https://asrank.caida.org/asns/12997) | 21.4 | 19.3 | 7.7% | 16 |
| [AS138800](https://asrank.caida.org/asns/138800) | 0.4 | 0.3 | 0.1% | 15 |
| [AS50223](https://asrank.caida.org/asns/50223) | 7.0 | 7.4 | 2.4% | 13 |
| [AS3216](https://asrank.caida.org/asns/3216) | 61.4 | 59.5 | 24.3% | 3 |
| [AS38193](https://asrank.caida.org/asns/38193) | 2.8 | 0.9 | 1.1% | 3 |
| [AS9002](https://asrank.caida.org/asns/9002) | 78.6 | 78.6 | 29.6% | 2 |

By country, **KG** contributes the most to RTT with a mean of 5.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 5.8 | 0.6 | 109 |
| RU | 35.1 | 29.6 | 53 |
| IN | 38.1 | 5.2 | 51 |
| KZ | 24.5 | 24.4 | 39 |
| DE | 21.0 | 22.8 | 26 |
| FR | 152.0 | 173.5 | 16 |
| PK | 17.1 | 0.9 | 9 |

### October 2026

The single largest RTT contributor is **AS9498**, adding a mean of **98.0 ms** per traceroute (33.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 98.0 | 132.8 | 33.3% | 24 |
| [AS12997](https://asrank.caida.org/asns/12997) | 19.4 | 18.5 | 6.8% | 16 |
| [AS8449](https://asrank.caida.org/asns/8449) | 11.3 | 4.2 | 3.8% | 16 |
| [AS8359](https://asrank.caida.org/asns/8359) | 167.8 | 157.6 | 58.3% | 10 |
| [AS28910](https://asrank.caida.org/asns/28910) | 9.1 | 5.8 | 3.2% | 10 |
| [AS35168](https://asrank.caida.org/asns/35168) | 26.2 | 26.7 | 9.4% | 9 |
| [AS9002](https://asrank.caida.org/asns/9002) | 77.5 | 74.5 | 26.1% | 7 |
| [AS20485](https://asrank.caida.org/asns/20485) | 90.1 | 89.9 | 30.4% | 7 |
| [AS47237](https://asrank.caida.org/asns/47237) | 48.8 | 24.7 | 17.1% | 5 |
| [AS21299](https://asrank.caida.org/asns/21299) | 2839.9 | 55.8 | 927.4% | 5 |

By country, **KG** contributes the most to RTT with a mean of 8.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 8.1 | 0.0 | 99 |
| RU | 33.1 | 21.3 | 58 |
| UZ | 14.7 | 2.0 | 40 |
| IN | 53.0 | 6.4 | 34 |
| KZ | 536.6 | 13.7 | 27 |
| FR | 100.7 | 127.7 | 21 |
| NL | 35.1 | 24.8 | 13 |
| PK | 27.1 | 15.5 | 10 |

### November 2026

The single largest RTT contributor is **AS9498**, adding a mean of **79.9 ms** per traceroute (27.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 79.9 | 134.0 | 27.4% | 31 |
| [AS8449](https://asrank.caida.org/asns/8449) | 7.4 | 3.1 | 2.5% | 31 |
| [AS138800](https://asrank.caida.org/asns/138800) | 0.4 | 0.4 | 0.1% | 31 |
| [AS12997](https://asrank.caida.org/asns/12997) | 13.5 | 13.4 | 4.6% | 23 |
| [AS28910](https://asrank.caida.org/asns/28910) | 14.1 | 12.5 | 4.8% | 19 |
| [AS8359](https://asrank.caida.org/asns/8359) | 157.3 | 160.1 | 54.6% | 19 |
| [AS35168](https://asrank.caida.org/asns/35168) | 42.8 | 42.3 | 14.2% | 12 |
| [AS20485](https://asrank.caida.org/asns/20485) | 64.8 | 63.6 | 19.5% | 8 |
| [AS50223](https://asrank.caida.org/asns/50223) | 19.7 | 23.6 | 6.3% | 8 |
| [AS9002](https://asrank.caida.org/asns/9002) | 78.6 | 77.5 | 22.9% | 4 |

By country, **KG** contributes the most to RTT with a mean of 5.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KG | 5.3 | 1.4 | 131 |
| UZ | 14.0 | 4.4 | 76 |
| RU | 22.7 | 5.9 | 70 |
| IN | 3.8 | 0.4 | 58 |
| NL | 30.4 | 25.8 | 24 |
| KZ | 1122.8 | 40.9 | 21 |
| FR | 109.6 | 131.7 | 20 |
| DE | 39.2 | 34.3 | 13 |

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

