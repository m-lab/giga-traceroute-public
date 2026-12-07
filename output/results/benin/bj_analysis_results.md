# Benin School Traceroute Analysis Results

**Country:** Benin (BJ)  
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
| School measurements | 59 | 41 | 684 | 203 | 38 | 0 | 6 | 3 | 2 | 61 | 91 | 0 | 28 | 154 | 146 | 30 | 126 | 0 | 47 | 33 | 40 | 130 | 122 |
| …with a usable traceroute | 59 (100.0%) | 41 (100.0%) | 684 (100.0%) | 203 (100.0%) | 38 (100.0%) | 0 | 6 (100.0%) | 3 (100.0%) | 2 (100.0%) | 61 (100.0%) | 91 (100.0%) | 0 | 28 (100.0%) | 154 (100.0%) | 146 (100.0%) | 30 (100.0%) | 126 (100.0%) | 0 | 47 (100.0%) | 33 (100.0%) | 40 (100.0%) | 130 (100.0%) | 122 (100.0%) |
| Total rows | 59 | 41 | 953 | 255 | 104 | 8 | 17 | 5 | 16 | 78 | 106 | 0 | 52 | 164 | 149 | 30 | 132 | 0 | 47 | 33 | 40 | 130 | 122 |
| Unique school IPs | 7 | 6 | 24 | 23 | 7 | 0 | 3 | 2 | 1 | 32 | 38 | 0 | 13 | 55 | 57 | 16 | 56 | 0 | 21 | 13 | 15 | 54 | 51 |
| …not run by the Giga Meter app | 59 | 41 | 684 | 203 | 38 | 0 | 6 | 3 | 2 | 61 | 91 | 0 | 28 | 91 | 84 | 15 | 74 | 0 | 42 | 33 | 29 | 37 | 52 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-05 to 2025-02-28 | 2025-03-01 to 2025-03-30 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-30 | 2025-06-24 to 2025-06-29 | 2025-07-01 to 2025-07-31 | 2025-08-25 to 2025-08-29 | 2025-09-01 to 2025-09-25 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | nan to nan | 2026-01-21 to 2026-01-31 | 2026-02-01 to 2026-02-27 | 2026-03-01 to 2026-03-30 | 2026-04-03 to 2026-04-30 | 2026-05-05 to 2026-05-31 | nan to nan | 2026-07-01 to 2026-07-30 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-02 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **June 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-06, so this period is filtered with the IPs listed through 2025-05. Schools that changed address since then are not counted.

> **December 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-12, so this period is filtered with the IPs listed through 2025-11. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lis01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% |
| lis02 | -- | 3 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 0.0% | 7.3% | 0.4% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 1.9% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.8% | 0.8% |
| lis03 | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | 1 | 2 | -- | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 2.5% | 1.5% | 0.0% |
| los02 | 59 | 36 | 669 | 203 | 38 | -- | 6 | 3 | 2 | 60 | 91 | -- | 28 | 150 | 145 | 30 | 126 | -- | 43 | 33 | 39 | 125 | 116 | 100.0% | 87.8% | 97.8% | 100.0% | 100.0% | -- | 100.0% | 100.0% | 100.0% | 98.4% | 100.0% | -- | 100.0% | 97.4% | 99.3% | 100.0% | 100.0% | -- | 91.5% | 100.0% | 97.5% | 96.2% | 95.1% |
| tun01 | -- | 2 | 9 | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | 1 | -- | -- | -- | -- | 4 | -- | -- | 2 | 4 | 0.0% | 4.9% | 1.3% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 1.6% | 0.0% | -- | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | -- | 8.5% | 0.0% | 0.0% | 1.5% | 3.3% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 59 | 7 | 41 | 6 | 657 | 23 | 181 | 21 | 3 | 1 | -- | -- | -- | -- | 2 | 1 | -- | -- | 59 | 30 | 91 | 38 | -- | -- | 28 | 13 | 150 | 53 | 146 | 57 | 30 | 16 | 126 | 56 | -- | -- | 30 | 14 | 11 | 3 | 40 | 15 | 121 | 50 | 122 | 51 |
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | -- | -- | -- | -- | -- | -- | 22 | 2 | 35 | 6 | -- | -- | 6 | 3 | 1 | 1 | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 12 | 5 | 14 | 8 | -- | -- | 2 | 2 | -- | -- |
| [AS328228](https://asrank.caida.org/asns/328228) | BENIN TELECOMS SERVICES SA | -- | -- | -- | -- | 27 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 2 | 8 | 2 | -- | -- | 1 | 1 | -- | -- |
| [AS211612](https://asrank.caida.org/asns/211612) | Datacamp Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 1 | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 3 autonomous systems connected by 2 observed edges, built from 59 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 3 | 2 | 59 |
| AS-city | 8 | 7 | 59 |
- IXP nodes in AS-city graph: **0**

### February 2025

The AS-level graph for this period contains 8 autonomous systems connected by 8 observed edges, built from 41 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 24 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 8 | 41 |
| AS-city | 24 | 29 | 41 |
- IXP nodes in AS-city graph: **1**

### March 2025

The AS-level graph for this period contains 13 autonomous systems connected by 16 observed edges, built from 684 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 37 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 16 | 684 |
| AS-city | 37 | 49 | 684 |
- IXP nodes in AS-city graph: **1**

### April 2025

The AS-level graph for this period contains 7 autonomous systems connected by 8 observed edges, built from 203 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 8 | 203 |
| AS-city | 16 | 16 | 203 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 7 autonomous systems connected by 9 observed edges, built from 38 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 9 | 38 |
| AS-city | 20 | 23 | 38 |
- IXP nodes in AS-city graph: **0**

### June 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 6 autonomous systems connected by 8 observed edges, built from 6 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 8 | 6 |
| AS-city | 18 | 18 | 6 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 6 autonomous systems connected by 5 observed edges, built from 3 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 5 | 3 |
| AS-city | 15 | 14 | 3 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 2 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 2 |
| AS-city | 10 | 9 | 2 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 8 autonomous systems connected by 9 observed edges, built from 61 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 20 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 9 | 61 |
| AS-city | 20 | 21 | 61 |
- IXP nodes in AS-city graph: **1**

### November 2025

The AS-level graph for this period contains 2 autonomous systems connected by 1 observed edges, built from 91 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 2 | 1 | 91 |
| AS-city | 4 | 3 | 91 |
- IXP nodes in AS-city graph: **0**

### December 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 2 autonomous systems connected by 1 observed edges, built from 27 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 2 | 1 | 27 |
| AS-city | 4 | 3 | 27 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 154 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 28 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 154 |
| AS-city | 28 | 30 | 154 |
- IXP nodes in AS-city graph: **1**

### March 2026

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 146 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 146 |
| AS-city | 16 | 17 | 146 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 2 autonomous systems connected by 1 observed edges, built from 30 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 2 | 1 | 30 |
| AS-city | 4 | 3 | 30 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 2 autonomous systems connected by 1 observed edges, built from 126 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 2 | 1 | 126 |
| AS-city | 5 | 4 | 126 |
- IXP nodes in AS-city graph: **0**

### June 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 12 autonomous systems connected by 18 observed edges, built from 47 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 38 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 18 | 47 |
| AS-city | 38 | 47 | 47 |
- IXP nodes in AS-city graph: **1**

### August 2026

The AS-level graph for this period contains 7 autonomous systems connected by 8 observed edges, built from 33 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 8 | 33 |
| AS-city | 16 | 17 | 33 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 5 autonomous systems connected by 5 observed edges, built from 40 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 5 | 40 |
| AS-city | 14 | 15 | 40 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 15 autonomous systems connected by 19 observed edges, built from 130 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 38 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 19 | 130 |
| AS-city | 38 | 48 | 130 |
- IXP nodes in AS-city graph: **1**

### November 2026

The AS-level graph for this period contains 9 autonomous systems connected by 12 observed edges, built from 115 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 33 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 12 | 115 |
| AS-city | 33 | 37 | 115 |
- IXP nodes in AS-city graph: **1**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 9,636 km (median 9,633 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 8.0 | 8.0 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 9635.9 / 9632.6 | 9635.9 / 9632.6 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **8.7 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 10,681 km (median 9,644 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.7 / 8.0 | 8.7 / 8.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 10680.5 / 9644.1 | 10680.5 / 9644.1 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **7.9 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 6,767 km (median 3,049 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.9 / 7.0 | 7.9 / 7.0 |
| **AS Path Length** | 2.6 / 2.0 | 2.6 / 2.0 |
| **Geographic Distance (km)** | 6766.8 / 3049.3 | 6766.8 / 3049.3 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 5,643 km (median 3,049 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 7.0 | 7.6 / 7.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 5643.2 / 3049.3 | 5643.2 / 3049.3 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **12.7 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 24,919 km (median 27,443 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.7 / 14.0 | 12.7 / 14.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 24918.8 / 27442.8 | 24918.8 / 27442.8 |
| **Countries Traversed** | 5.1 / 5.0 | 5.1 / 5.0 |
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

Across all destinations this period, traceroutes traverse a mean of **10.5 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 22,669 km (median 19,662 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.5 / 9.0 | 10.5 / 9.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 22668.7 / 19662.2 | 22668.7 / 19662.2 |
| **Countries Traversed** | 4.7 / 4.0 | 4.7 / 4.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 16,467 km (median 9,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 7.0 | 10.0 / 7.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 16466.7 / 9587.8 | 16466.7 / 9587.8 |
| **Countries Traversed** | 5.0 / 3.0 | 5.0 / 3.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **13.0 IP hops** and cross **4.0 autonomous systems** on average. The mean geographic path distance is 29,223 km (median 29,223 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.0 / 13.0 | 13.0 / 13.0 |
| **AS Path Length** | 4.0 / 4.0 | 4.0 / 4.0 |
| **Geographic Distance (km)** | 29223.5 / 29223.5 | 29223.5 / 29223.5 |
| **Countries Traversed** | 6.0 / 6.0 | 6.0 / 6.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 10,098 km (median 9,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 7.0 | 8.1 / 7.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 10098.2 / 9588.2 | 10098.2 / 9588.2 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 9,588 km (median 9,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 7.0 | 8.5 / 7.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 9588.2 / 9588.2 | 9588.2 / 9588.2 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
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

Across all destinations this period, traceroutes traverse a mean of **6.9 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 9,250 km (median 9,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.9 / 7.0 | 6.9 / 7.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 9250.2 / 9588.2 | 9250.2 / 9588.2 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **9.7 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 10,076 km (median 9,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.7 / 10.0 | 9.7 / 10.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 10076.1 / 9588.2 | 10076.1 / 9588.2 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **9.9 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 9,577 km (median 9,588 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.9 / 10.0 | 9.9 / 10.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 9576.9 / 9588.2 | 9576.9 / 9588.2 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 9,589 km (median 9,589 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 10.0 | 10.0 / 10.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 9589.4 / 9589.4 | 9589.4 / 9589.4 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 9,589 km (median 9,589 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 10.0 | 10.0 / 10.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 9589.4 / 9589.4 | 9589.4 / 9589.4 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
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

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 11,096 km (median 9,589 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 10.0 | 10.0 / 10.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 11095.8 / 9589.4 | 11095.8 / 9589.4 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **11.3 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 7,232 km (median 10,490 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.3 / 11.0 | 11.3 / 11.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 7232.1 / 10490.4 | 7232.1 / 10490.4 |
| **Countries Traversed** | 3.3 / 4.0 | 3.3 / 4.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **10.4 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 7,193 km (median 9,589 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.4 / 10.0 | 10.4 / 10.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 7192.7 / 9589.0 | 7192.7 / 9589.0 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **10.2 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 9,555 km (median 9,589 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.2 / 10.0 | 10.2 / 10.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 9555.4 / 9589.0 | 9555.4 / 9589.0 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 591 km (median 124 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 11.0 | 10.6 / 11.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 591.2 / 124.3 | 591.2 / 124.3 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 59 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 59)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 59 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 59 | -- |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 2 / 41 = 4.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 4.9% of tests cross at least one IXP (2 / 41)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis02 | 0.0% | 0.00 | 3 |
| los02 | 0.0% | 0.00 | 36 |
| tun01 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 4.9% | 41 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (4.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 2 | TN | tun01 |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 9 / 684 = 1.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.3% of tests cross at least one IXP (9 / 684)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis02 | 0.0% | 0.00 | 3 |
| lis03 | 0.0% | 0.00 | 3 |
| los02 | 0.0% | 0.00 | 669 |
| tun01 | 100.0% | 1.00 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 1.4% | 657 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (1.4%) |
| [AS328228](https://asrank.caida.org/asns/328228) | BENIN TELECOMS SERVICES SA | 0.0% | 27 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 9 | TN | tun01 |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 203 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 203)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 203 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 22 | -- |
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 181 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 38 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 38)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 38 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 35 | -- |
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 3 | -- |

### June 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 6 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 6)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 6 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 3 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 3)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 1 | -- |
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 2 | -- |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 2 | -- |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 1 / 61 = 1.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.6% of tests cross at least one IXP (1 / 61)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 60 |
| tun01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 1.7% | 59 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (1.7%) |
| [AS328228](https://asrank.caida.org/asns/328228) | BENIN TELECOMS SERVICES SA | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 1 | TN | tun01 |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 91 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 91)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 91 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 91 | -- |

### December 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 28 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 28)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 28 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 28 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 154 = 0.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.6% of tests cross at least one IXP (1 / 154)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis02 | 0.0% | 0.00 | 3 |
| los02 | 0.0% | 0.00 | 150 |
| tun01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.7% | 150 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (0.7%) |
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 1 | TN | tun01 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 146 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 146)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis03 | 0.0% | 0.00 | 1 |
| los02 | 0.0% | 0.00 | 145 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 146 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 30 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 30)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 30 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 30 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 126 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 126)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 126 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 126 | -- |

### June 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### July 2026

The low crossing rate ($f_{\text{IXP}} = 4 / 47 = 8.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.5% of tests cross at least one IXP (4 / 47)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 43 |
| tun01 | 100.0% | 1.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328228](https://asrank.caida.org/asns/328228) | BENIN TELECOMS SERVICES SA | 20.0% | 5 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (20.0%) |
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 10.0% | 30 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (10.0%) |
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 12 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 4 | TN | tun01 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 33 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 33)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| los02 | 0.0% | 0.00 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 14 | -- |
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 11 | -- |
| [AS328228](https://asrank.caida.org/asns/328228) | BENIN TELECOMS SERVICES SA | 0.0% | 8 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 40 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 40)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis03 | 0.0% | 0.00 | 1 |
| los02 | 0.0% | 0.00 | 39 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 0.0% | 40 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 2 / 130 = 1.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.5% of tests cross at least one IXP (2 / 130)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis02 | 0.0% | 0.00 | 1 |
| lis03 | 0.0% | 0.00 | 2 |
| los02 | 0.0% | 0.00 | 125 |
| tun01 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 1.7% | 121 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (1.7%) |
| [AS37136](https://asrank.caida.org/asns/37136) | ETISALAT BENIN | 0.0% | 2 | -- |
| [AS211612](https://asrank.caida.org/asns/211612) | Datacamp Limited | 0.0% | 6 | -- |
| [AS328228](https://asrank.caida.org/asns/328228) | BENIN TELECOMS SERVICES SA | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 2 | TN | tun01 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 4 / 122 = 3.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 3.3% of tests cross at least one IXP (4 / 122)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis01 | 0.0% | 0.00 | 1 |
| lis02 | 0.0% | 0.00 | 1 |
| los02 | 0.0% | 0.00 | 116 |
| tun01 | 100.0% | 1.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | SPACETEL BENIN SA | 3.3% | 122 | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) (3.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 4 | TN | tun01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 59 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 59 |

### February 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 87.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 87.8% **DOMINANT** | 36 |
| GB | 17.1% | 7 |
| FR | 12.2% | 5 |
| ES | 7.3% | 3 |
| NL | 7.3% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 95.1% **DOMINANT** | 39 |
| EU | 7.3% | 3 |
| US | 7.3% | 3 |
| FR | 4.9% | 2 |

### March 2025

By IP geolocation, **LR** is the dominant transit country, appearing in 52.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| LR | 52.6% **DOMINANT** | 360 |
| ZA | 46.5% | 318 |
| ES | 4.8% | 33 |
| GB | 4.8% | 33 |
| PT | 3.9% | 27 |
| FR | 3.4% | 23 |
| IT | 0.9% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 47.4% | 324 |
| US | 4.8% | 33 |
| TG | 3.9% | 27 |
| FR | 0.9% | 6 |
| IT | 0.9% | 6 |
| EU | 0.4% | 3 |

### April 2025

By IP geolocation, **LR** is the dominant transit country, appearing in 89.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| LR | 89.2% **DOMINANT** | 181 |
| ZA | 10.8% | 22 |
| GB | 10.8% | 22 |
| MA | 8.9% | 18 |
| ES | 8.9% | 18 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 10.8% | 22 |
| MA | 8.9% | 18 |
| US | 8.9% | 18 |
| RW | 2.0% | 4 |

### May 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 92.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 92.1% **DOMINANT** | 35 |
| GB | 92.1% **DOMINANT** | 35 |
| ES | 81.6% **DOMINANT** | 31 |
| PT | 55.3% **DOMINANT** | 21 |
| FR | 31.6% | 12 |
| MA | 26.3% | 10 |
| LR | 7.9% | 3 |
| IT | 7.9% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 92.1% **DOMINANT** | 35 |
| US | 81.6% **DOMINANT** | 31 |
| MA | 26.3% | 10 |
| RW | 10.5% | 4 |

### June 2025


### July 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 6 |
| GB | 100.0% **DOMINANT** | 6 |
| ES | 33.3% | 2 |
| IT | 33.3% | 2 |
| PT | 16.7% | 1 |
| MA | 16.7% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 6 |
| RW | 66.7% **DOMINANT** | 4 |
| US | 33.3% | 2 |
| MA | 16.7% | 1 |

### August 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 3 |
| MA | 33.3% | 1 |
| ES | 33.3% | 1 |
| GB | 33.3% | 1 |
| IT | 33.3% | 1 |
| FR | 33.3% | 1 |
| PT | 33.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 33.3% | 1 |
| MA | 33.3% | 1 |
| US | 33.3% | 1 |

### September 2025

By IP geolocation, **MA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MA | 100.0% **DOMINANT** | 2 |
| ZA | 100.0% **DOMINANT** | 2 |
| ES | 100.0% **DOMINANT** | 2 |
| GB | 100.0% **DOMINANT** | 2 |
| FR | 100.0% **DOMINANT** | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 2 |
| MA | 100.0% **DOMINANT** | 2 |
| US | 100.0% **DOMINANT** | 2 |

### October 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 98.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.4% **DOMINANT** | 60 |
| GB | 4.9% | 3 |
| FR | 1.6% | 1 |
| NL | 1.6% | 1 |
| PT | 1.6% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 4.9% | 3 |
| US | 3.3% | 2 |
| FR | 1.6% | 1 |

### November 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 91 |

### December 2025


### January 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 96.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 96.4% **DOMINANT** | 27 |

### February 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 154 |
| GB | 5.2% | 8 |
| FR | 2.6% | 4 |
| NL | 1.3% | 2 |
| IT | 0.6% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 5.2% | 8 |
| IT | 2.6% | 4 |
| RW | 2.6% | 4 |
| EU | 1.9% | 3 |

### March 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 99.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 99.3% **DOMINANT** | 145 |
| MA | 0.7% | 1 |
| ES | 0.7% | 1 |
| GB | 0.7% | 1 |
| FR | 0.7% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 0.7% | 1 |
| SE | 0.7% | 1 |
| US | 0.7% | 1 |

### April 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 30 |

### May 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 126 |

### June 2026


### July 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 74.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 74.5% **DOMINANT** | 35 |
| GB | 34.0% | 16 |
| PT | 12.8% | 6 |
| FR | 8.5% | 4 |
| IT | 2.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 36.2% | 17 |
| US | 17.0% | 8 |
| IT | 6.4% | 3 |
| MA | 2.1% | 1 |
| FR | 2.1% | 1 |

### August 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 66.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 66.7% **DOMINANT** | 22 |
| PT | 57.6% **DOMINANT** | 19 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 66.7% **DOMINANT** | 22 |
| US | 57.6% **DOMINANT** | 19 |
| MA | 9.1% | 3 |

### September 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 72.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 72.5% **DOMINANT** | 29 |
| ES | 2.5% | 1 |
| NL | 2.5% | 1 |
| GB | 2.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 17.5% | 7 |
| SE | 2.5% | 1 |
| US | 2.5% | 1 |

### October 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 86.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 86.2% **DOMINANT** | 112 |
| GB | 8.5% | 11 |
| PT | 6.9% | 9 |
| MA | 4.6% | 6 |
| FR | 2.3% | 3 |
| ES | 2.3% | 3 |
| IT | 0.8% | 1 |
| SG | 0.8% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 24.6% | 32 |
| US | 9.2% | 12 |
| MA | 4.6% | 6 |
| IT | 1.5% | 2 |
| EU | 0.8% | 1 |
| SE | 0.8% | 1 |

### November 2026

By IP geolocation, **FR** is the most common transit country (4.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 4.1% | 5 |
| GB | 2.5% | 3 |
| IT | 2.5% | 3 |
| ES | 1.6% | 2 |
| ZA | 1.6% | 2 |
| NL | 0.8% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 31.1% | 38 |
| US | 2.5% | 3 |
| IT | 2.5% | 3 |
| EU | 0.8% | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from BJ is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

59 of 59 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 100.0% | 59 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 100.0% | 59 |
| ZA → NG | 100.0% | 59 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 59 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 59 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **NG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

41 of 41 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 78.0% | 32 |
| `BJ -> ZA -> GB -> NG` | 9.8% | 4 |
| `BJ -> GB -> NL -> FR -> ES -> PT` | 7.3% | 3 |
| `BJ -> FR -> TN` | 4.9% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 87.8% | 36 |
| ZA → NG | 78.0% | 32 |
| ZA → GB | 9.8% | 4 |
| GB → NG | 9.8% | 4 |
| BJ → GB | 7.3% | 3 |
| GB → NL | 7.3% | 3 |
| NL → FR | 7.3% | 3 |
| FR → ES | 7.3% | 3 |
| ES → PT | 7.3% | 3 |
| BJ → FR | 4.9% | 2 |
| FR → TN | 4.9% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 36 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 36 | 2 | ZA (89%) **gated** | ZA |
| GB | 7 | 2 | ZA (57%) | -- |
| FR | 5 | 2 | NL (60%) | -- |
| NL | 3 | 1 | GB (100%) **gated** | GB |
| ES | 3 | 1 | FR (100%) **gated** | FR, GB, NL |
| PT | 3 | 1 | ES (100%) **gated** | ES, FR, GB, NL |
| TN | 2 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **NG** behind **ZA** (89%), **NL** behind **GB** (100%), **ES** behind **FR** (100%), **PT** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

684 of 684 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> LR -> NG` | 52.6% | 360 |
| `BJ -> ZA -> NG` | 41.2% | 282 |
| `BJ -> PT -> ES -> ZA -> GB -> NG` | 2.8% | 19 |
| `BJ -> PT -> ES -> FR -> ZA -> GB -> NG` | 1.2% | 8 |
| `BJ -> ZA -> FR -> ES -> PT` | 0.9% | 6 |
| `BJ -> GB -> FR -> IT -> TN` | 0.9% | 6 |
| `BJ -> ZA -> FR -> TN` | 0.4% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → LR | 52.6% | 360 |
| LR → NG | 52.6% | 360 |
| BJ → ZA | 42.5% | 291 |
| ZA → NG | 41.2% | 282 |
| BJ → PT | 3.9% | 27 |
| PT → ES | 3.9% | 27 |
| ZA → GB | 3.9% | 27 |
| GB → NG | 3.9% | 27 |
| ES → ZA | 2.8% | 19 |
| ZA → FR | 1.3% | 9 |
| ES → FR | 1.2% | 8 |
| FR → ZA | 1.2% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 669 | 3 | LR (54%) | -- |
| LR | 360 | 1 | BJ (100%) *(first hop)* | -- |
| ZA | 318 | 3 | BJ (92%) *(first hop)* | -- |
| ES | 33 | 2 | PT (82%) **gated** | -- |
| PT | 33 | 2 | BJ (82%) *(first hop)* | -- |
| GB | 33 | 2 | ZA (82%) **gated** | -- |
| FR | 23 | 3 | ZA (39%) | -- |
| TN | 9 | 2 | IT (67%) | FR |
| IT | 6 | 1 | FR (100%) **gated** | FR, GB |

Gated relationships found: **ES** behind **PT** (82%), **GB** behind **ZA** (82%), **IT** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

203 of 203 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> LR -> NG` | 89.2% | 181 |
| `BJ -> MA -> ES -> ZA -> GB -> NG` | 8.9% | 18 |
| `BJ -> ZA -> GB -> NG` | 2.0% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → LR | 89.2% | 181 |
| LR → NG | 89.2% | 181 |
| ZA → GB | 10.8% | 22 |
| GB → NG | 10.8% | 22 |
| BJ → MA | 8.9% | 18 |
| MA → ES | 8.9% | 18 |
| ES → ZA | 8.9% | 18 |
| BJ → ZA | 2.0% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 203 | 2 | LR (89%) **gated** | -- |
| LR | 181 | 1 | BJ (100%) *(first hop)* | -- |
| ZA | 22 | 2 | ES (82%) **gated** | -- |
| GB | 22 | 1 | ZA (100%) **gated** | ZA |
| MA | 18 | 1 | BJ (100%) *(first hop)* | -- |
| ES | 18 | 1 | MA (100%) **gated** | MA |

Gated relationships found: **NG** behind **LR** (89%), **ZA** behind **ES** (82%), **GB** behind **ZA** (100%), **ES** behind **MA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

38 of 38 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> PT -> ES -> FR -> ZA -> GB -> NG` | 31.6% | 12 |
| `BJ -> MA -> ES -> ZA -> GB -> NG` | 26.3% | 10 |
| `BJ -> PT -> ES -> ZA -> GB -> NG` | 15.8% | 6 |
| `BJ -> ZA -> GB -> NG` | 10.5% | 4 |
| `BJ -> LR -> NG` | 7.9% | 3 |
| `BJ -> PT -> ES -> IT -> ZA -> GB -> NG` | 7.9% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → GB | 92.1% | 35 |
| GB → NG | 92.1% | 35 |
| BJ → PT | 55.3% | 21 |
| PT → ES | 55.3% | 21 |
| ES → ZA | 42.1% | 16 |
| ES → FR | 31.6% | 12 |
| FR → ZA | 31.6% | 12 |
| BJ → MA | 26.3% | 10 |
| MA → ES | 26.3% | 10 |
| BJ → ZA | 10.5% | 4 |
| BJ → LR | 7.9% | 3 |
| LR → NG | 7.9% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 38 | 2 | GB (92%) **gated** | -- |
| ZA | 35 | 4 | ES (46%) | -- |
| GB | 35 | 1 | ZA (100%) **gated** | ZA |
| ES | 31 | 2 | PT (68%) | -- |
| PT | 21 | 1 | BJ (100%) *(first hop)* | -- |
| FR | 12 | 1 | ES (100%) **gated** | ES, PT |
| MA | 10 | 1 | BJ (100%) *(first hop)* | -- |
| LR | 3 | 1 | BJ (100%) *(first hop)* | -- |
| IT | 3 | 1 | ES (100%) **gated** | ES, PT |

Gated relationships found: **NG** behind **GB** (92%), **GB** behind **ZA** (100%), **FR** behind **ES** (100%), **IT** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

6 of 6 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **GB**, **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> GB -> NG` | 66.7% | 4 |
| `BJ -> PT -> ES -> IT -> ZA -> GB -> NG` | 16.7% | 1 |
| `BJ -> MA -> ES -> IT -> ZA -> GB -> NG` | 16.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → GB | 100.0% | 6 |
| GB → NG | 100.0% | 6 |
| BJ → ZA | 66.7% | 4 |
| ES → IT | 33.3% | 2 |
| IT → ZA | 33.3% | 2 |
| BJ → PT | 16.7% | 1 |
| PT → ES | 16.7% | 1 |
| BJ → MA | 16.7% | 1 |
| MA → ES | 16.7% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 6 | 2 | BJ (67%) *(first hop)* | -- |
| GB | 6 | 1 | ZA (100%) **gated** | ZA |
| NG | 6 | 1 | GB (100%) **gated** | GB, ZA |
| ES | 2 | 2 | PT (50%) | -- |
| IT | 2 | 1 | ES (100%) **gated** | ES |
| PT | 1 | 1 | BJ (100%) *(first hop)* | -- |
| MA | 1 | 1 | BJ (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **ZA** (100%), **NG** behind **GB** (100%), **IT** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

3 of 3 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 66.7% | 2 |
| `BJ -> MA -> ES -> PT -> FR -> IT -> ZA -> GB -> NG` | 33.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 66.7% | 2 |
| ZA → NG | 66.7% | 2 |
| BJ → MA | 33.3% | 1 |
| MA → ES | 33.3% | 1 |
| ES → PT | 33.3% | 1 |
| PT → FR | 33.3% | 1 |
| FR → IT | 33.3% | 1 |
| IT → ZA | 33.3% | 1 |
| ZA → GB | 33.3% | 1 |
| GB → NG | 33.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3 | 2 | BJ (67%) *(first hop)* | -- |
| NG | 3 | 2 | ZA (67%) | ZA |
| MA | 1 | 1 | BJ (100%) *(first hop)* | -- |
| ES | 1 | 1 | MA (100%) **gated** | MA |
| PT | 1 | 1 | ES (100%) **gated** | ES, MA |
| FR | 1 | 1 | PT (100%) **gated** | ES, MA, PT |
| IT | 1 | 1 | FR (100%) **gated** | ES, FR, MA, PT |
| GB | 1 | 1 | ZA (100%) **gated** | ES, FR, IT, MA, PT, ZA |

Gated relationships found: **ES** behind **MA** (100%), **PT** behind **ES** (100%), **FR** behind **PT** (100%), **IT** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

2 of 2 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ES**, **FR**, **GB**, **MA**, **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> MA -> ES -> FR -> ZA -> GB -> NG` | 100.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → MA | 100.0% | 2 |
| MA → ES | 100.0% | 2 |
| ES → FR | 100.0% | 2 |
| FR → ZA | 100.0% | 2 |
| ZA → GB | 100.0% | 2 |
| GB → NG | 100.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MA | 2 | 1 | BJ (100%) *(first hop)* | -- |
| ES | 2 | 1 | MA (100%) **gated** | MA |
| FR | 2 | 1 | ES (100%) **gated** | ES, MA |
| ZA | 2 | 1 | FR (100%) **gated** | ES, FR, MA |
| GB | 2 | 1 | ZA (100%) **gated** | ES, FR, MA, ZA |
| NG | 2 | 1 | GB (100%) **gated** | ES, FR, GB, MA, ZA |

Gated relationships found: **ES** behind **MA** (100%), **FR** behind **ES** (100%), **ZA** behind **FR** (100%), **GB** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

61 of 61 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 95.1% | 58 |
| `BJ -> GB -> NL -> FR -> TN` | 1.6% | 1 |
| `BJ -> ZA -> GB -> NG` | 1.6% | 1 |
| `BJ -> PT -> ZA -> GB -> NG` | 1.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 96.7% | 59 |
| ZA → NG | 95.1% | 58 |
| ZA → GB | 3.3% | 2 |
| GB → NG | 3.3% | 2 |
| BJ → GB | 1.6% | 1 |
| GB → NL | 1.6% | 1 |
| NL → FR | 1.6% | 1 |
| FR → TN | 1.6% | 1 |
| BJ → PT | 1.6% | 1 |
| PT → ZA | 1.6% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 60 | 2 | BJ (98%) *(first hop)* | -- |
| NG | 60 | 2 | ZA (97%) **gated** | ZA |
| GB | 3 | 2 | ZA (67%) | -- |
| NL | 1 | 1 | GB (100%) **gated** | GB |
| FR | 1 | 1 | NL (100%) **gated** | GB, NL |
| TN | 1 | 1 | FR (100%) **gated** | FR, GB, NL |
| PT | 1 | 1 | BJ (100%) *(first hop)* | -- |

Gated relationships found: **NG** behind **ZA** (97%), **NL** behind **GB** (100%), **FR** behind **NL** (100%), **TN** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

91 of 91 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 100.0% | 91 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 100.0% | 91 |
| ZA → NG | 100.0% | 91 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 91 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 91 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **NG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

28 of 28 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 96.4% | 27 |
| `BJ -> NG` | 3.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 96.4% | 27 |
| ZA → NG | 96.4% | 27 |
| BJ → NG | 3.6% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 28 | 2 | ZA (96%) **gated** | -- |
| ZA | 27 | 1 | BJ (100%) *(first hop)* | -- |

Gated relationships found: **NG** behind **ZA** (96%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

154 of 154 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 94.8% | 146 |
| `BJ -> ZA -> GB -> NG` | 2.6% | 4 |
| `BJ -> ZA -> FR -> GB -> PT` | 1.3% | 2 |
| `BJ -> ZA -> GB -> NL -> FR -> PT` | 0.6% | 1 |
| `BJ -> ZA -> GB -> NL -> FR -> IT -> TN` | 0.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 100.0% | 154 |
| ZA → NG | 94.8% | 146 |
| ZA → GB | 3.9% | 6 |
| GB → NG | 2.6% | 4 |
| GB → NL | 1.3% | 2 |
| NL → FR | 1.3% | 2 |
| ZA → FR | 1.3% | 2 |
| FR → GB | 1.3% | 2 |
| GB → PT | 1.3% | 2 |
| FR → PT | 0.6% | 1 |
| FR → IT | 0.6% | 1 |
| IT → TN | 0.6% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 154 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 150 | 2 | ZA (97%) **gated** | ZA |
| GB | 8 | 2 | ZA (75%) | ZA |
| FR | 4 | 2 | NL (50%) | ZA |
| PT | 3 | 2 | GB (67%) | FR, GB, ZA |
| NL | 2 | 1 | GB (100%) **gated** | GB, ZA |
| IT | 1 | 1 | FR (100%) **gated** | FR, GB, NL, ZA |
| TN | 1 | 1 | IT (100%) **gated** | FR, GB, IT, NL, ZA |

Gated relationships found: **NG** behind **ZA** (97%), **NL** behind **GB** (100%), **IT** behind **FR** (100%), **TN** behind **IT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

146 of 146 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 99.3% | 145 |
| `BJ -> GB -> FR -> ES -> MA -> PT` | 0.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 99.3% | 145 |
| ZA → NG | 99.3% | 145 |
| BJ → GB | 0.7% | 1 |
| GB → FR | 0.7% | 1 |
| FR → ES | 0.7% | 1 |
| ES → MA | 0.7% | 1 |
| MA → PT | 0.7% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 145 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 145 | 1 | ZA (100%) **gated** | ZA |
| GB | 1 | 1 | BJ (100%) *(first hop)* | -- |
| FR | 1 | 1 | GB (100%) **gated** | GB |
| ES | 1 | 1 | FR (100%) **gated** | FR, GB |
| MA | 1 | 1 | ES (100%) **gated** | ES, FR, GB |
| PT | 1 | 1 | MA (100%) **gated** | ES, FR, GB, MA |

Gated relationships found: **NG** behind **ZA** (100%), **FR** behind **GB** (100%), **ES** behind **FR** (100%), **MA** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

30 of 30 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 100.0% | 30 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 100.0% | 30 |
| ZA → NG | 100.0% | 30 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 30 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 30 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **NG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

126 of 126 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 100.0% | 126 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 100.0% | 126 |
| ZA → NG | 100.0% | 126 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 126 | 1 | BJ (100%) *(first hop)* | -- |
| NG | 126 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **NG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

47 of 47 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 57.4% | 27 |
| `BJ -> ZA -> GB -> NG` | 14.9% | 7 |
| `BJ -> PT -> GB -> NG` | 12.8% | 6 |
| `BJ -> GB -> NG` | 6.4% | 3 |
| `BJ -> FR -> TN` | 4.3% | 2 |
| `BJ -> FR -> IT -> TN` | 2.1% | 1 |
| `BJ -> ZA -> FR -> TN` | 2.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 74.5% | 35 |
| ZA → NG | 57.4% | 27 |
| GB → NG | 34.0% | 16 |
| ZA → GB | 14.9% | 7 |
| BJ → PT | 12.8% | 6 |
| PT → GB | 12.8% | 6 |
| BJ → GB | 6.4% | 3 |
| BJ → FR | 6.4% | 3 |
| FR → TN | 6.4% | 3 |
| FR → IT | 2.1% | 1 |
| IT → TN | 2.1% | 1 |
| ZA → FR | 2.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 43 | 2 | ZA (63%) | -- |
| ZA | 35 | 1 | BJ (100%) *(first hop)* | -- |
| GB | 16 | 3 | ZA (44%) | -- |
| PT | 6 | 1 | BJ (100%) *(first hop)* | -- |
| FR | 4 | 2 | BJ (75%) *(first hop)* | -- |
| TN | 4 | 2 | FR (75%) | FR |
| IT | 1 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **IT** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

33 of 33 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **NG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> PT -> GB -> NG` | 57.6% | 19 |
| `BJ -> NG` | 33.3% | 11 |
| `BJ -> GB -> NG` | 9.1% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GB → NG | 66.7% | 22 |
| BJ → PT | 57.6% | 19 |
| PT → GB | 57.6% | 19 |
| BJ → NG | 33.3% | 11 |
| BJ → GB | 9.1% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 33 | 2 | GB (67%) | -- |
| GB | 22 | 2 | PT (86%) **gated** | -- |
| PT | 19 | 1 | BJ (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **PT** (86%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

40 of 40 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 72.5% | 29 |
| `BJ -> NG` | 25.0% | 10 |
| `BJ -> GB -> NL -> ES -> PT` | 2.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 72.5% | 29 |
| ZA → NG | 72.5% | 29 |
| BJ → NG | 25.0% | 10 |
| BJ → GB | 2.5% | 1 |
| GB → NL | 2.5% | 1 |
| NL → ES | 2.5% | 1 |
| ES → PT | 2.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 39 | 2 | ZA (74%) | -- |
| ZA | 29 | 1 | BJ (100%) *(first hop)* | -- |
| GB | 1 | 1 | BJ (100%) *(first hop)* | -- |
| NL | 1 | 1 | GB (100%) **gated** | GB |
| ES | 1 | 1 | NL (100%) **gated** | GB, NL |
| PT | 1 | 1 | ES (100%) **gated** | ES, GB, NL |

Gated relationships found: **NL** behind **GB** (100%), **ES** behind **NL** (100%), **PT** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

130 of 130 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> ZA -> NG` | 85.4% | 111 |
| `BJ -> MA -> PT -> GB -> NG` | 4.6% | 6 |
| `BJ -> NG` | 3.8% | 5 |
| `BJ -> PT -> GB -> NG` | 2.3% | 3 |
| `BJ -> ZA -> FR -> IT -> TN` | 0.8% | 1 |
| `BJ -> GB -> TN` | 0.8% | 1 |
| `BJ -> FR -> ES -> PT` | 0.8% | 1 |
| `BJ -> SG -> ES -> PT` | 0.8% | 1 |
| `BJ -> GB -> FR -> ES -> PT` | 0.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → ZA | 86.2% | 112 |
| ZA → NG | 85.4% | 111 |
| PT → GB | 6.9% | 9 |
| GB → NG | 6.9% | 9 |
| BJ → MA | 4.6% | 6 |
| MA → PT | 4.6% | 6 |
| BJ → NG | 3.8% | 5 |
| BJ → PT | 2.3% | 3 |
| ES → PT | 2.3% | 3 |
| BJ → GB | 1.5% | 2 |
| FR → ES | 1.5% | 2 |
| ZA → FR | 0.8% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 125 | 3 | ZA (89%) **gated** | -- |
| ZA | 112 | 1 | BJ (100%) *(first hop)* | -- |
| PT | 12 | 3 | MA (50%) | -- |
| GB | 11 | 2 | PT (82%) **gated** | -- |
| MA | 6 | 1 | BJ (100%) *(first hop)* | -- |
| FR | 3 | 3 | ZA (33%) | -- |
| ES | 3 | 2 | FR (67%) | -- |
| TN | 2 | 2 | IT (50%) | -- |
| IT | 1 | 1 | FR (100%) **gated** | FR, ZA |
| SG | 1 | 1 | BJ (100%) *(first hop)* | -- |

Gated relationships found: **NG** behind **ZA** (89%), **GB** behind **PT** (82%), **IT** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

122 of 122 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BJ -> NG` | 95.1% | 116 |
| `BJ -> GB -> NL -> FR -> ES -> PT` | 0.8% | 1 |
| `BJ -> IT -> FR -> TN` | 0.8% | 1 |
| `BJ -> ZA -> FR -> IT -> TN` | 0.8% | 1 |
| `BJ -> GB -> FR -> TN` | 0.8% | 1 |
| `BJ -> ZA -> IT -> FR -> TN` | 0.8% | 1 |
| `BJ -> GB -> ES -> PT` | 0.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BJ → NG | 95.1% | 116 |
| BJ → GB | 2.5% | 3 |
| FR → TN | 2.5% | 3 |
| ES → PT | 1.6% | 2 |
| IT → FR | 1.6% | 2 |
| BJ → ZA | 1.6% | 2 |
| GB → NL | 0.8% | 1 |
| NL → FR | 0.8% | 1 |
| FR → ES | 0.8% | 1 |
| BJ → IT | 0.8% | 1 |
| ZA → FR | 0.8% | 1 |
| FR → IT | 0.8% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 116 | 1 | BJ (100%) *(first hop)* | -- |
| FR | 5 | 4 | IT (40%) | -- |
| TN | 4 | 2 | FR (75%) | FR |
| GB | 3 | 1 | BJ (100%) *(first hop)* | -- |
| IT | 3 | 3 | BJ (33%) *(first hop)* | -- |
| ES | 2 | 2 | FR (50%) | GB |
| PT | 2 | 1 | ES (100%) **gated** | ES, GB |
| ZA | 2 | 1 | BJ (100%) *(first hop)* | -- |
| NL | 1 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **PT** behind **ES** (100%), **NL** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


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
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 59 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 59 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### February 2025

Chokepoint coverage: **95.1%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.779$, top operator AS16637 carries 87.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.779$, top operator AS16637 carries 87.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.779$, top operator AS16637 carries 87.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 39 | 95.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 7.3% |
| 3 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 2 | 4.9% |
| 4 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 2 | 4.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 41 | 0.78 | [AS16637](https://asrank.caida.org/asns/16637) (88%) |


### March 2025

Chokepoint coverage: **47.4%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.910$, top operator AS16637 carries 95.4% of tests (360 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.910$, top operator AS16637 carries 95.4% of tests (360 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.910$, top operator AS16637 carries 95.4% of tests (360 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 324 | 47.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 30 | 4.4% |
| 3 | [AS28683](https://asrank.caida.org/asns/28683) | SBIN | BJ | 27 | 3.9% |
| 4 | [AS24691](https://asrank.caida.org/asns/24691) | Togocom | TG | 27 | 3.9% |
| 5 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 9 | 1.3% |
| 6 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 6 | 0.9% |
| 7 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 6 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 657 | 0.90 | [AS16637](https://asrank.caida.org/asns/16637) (43%) |
| [AS328228](https://asrank.caida.org/asns/328228) (BENIN TELECOMS SERVICES .) | 27 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### April 2025

Chokepoint coverage: **10.8%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (181 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (181 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (181 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 22 | 10.8% |
| 2 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 18 | 8.9% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 18 | 8.9% |
| 4 | [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | RW | 4 | 2.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) (ETISALAT BENIN) | 22 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 181 | 0.00 | direct |


### May 2025

Chokepoint coverage: **92.1%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 35 | 92.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 31 | 81.6% |
| 3 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 10 | 26.3% |
| 4 | [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | RW | 4 | 10.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) (ETISALAT BENIN) | 35 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### July 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 6 | 100.0% |
| 2 | [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | RW | 4 | 66.7% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 33.3% |
| 4 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 1 | 16.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) (ETISALAT BENIN) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### August 2025

Chokepoint coverage: **33.3%** of international tests traverse the single most-used transit AS (AS6713), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 1 | 33.3% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 1 | 33.3% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 33.3% |


### September 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS6713), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 2 | 100.0% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 2 | 100.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 100.0% |


### October 2025

Chokepoint coverage: **4.9%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.556$, top operator AS16637 carries 66.7% of tests (58 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.556$, top operator AS16637 carries 66.7% of tests (58 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.556$, top operator AS16637 carries 66.7% of tests (58 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 3 | 4.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 3.3% |
| 3 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 1 | 1.6% |
| 4 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 1 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 59 | 1.00 | [AS5438](https://asrank.caida.org/asns/5438) (2%) |


### November 2025

Chokepoint coverage: **0.0%** of international tests traverse the single most-used transit AS (ASNone), indicating limited dependence.

- Egress, first observed transit: no qualifying transit ($\mathrm{HHI}$ undefined; 91 tests)
- Egress, first out-of-country: no qualifying transit ($\mathrm{HHI}$ undefined; 91 tests)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 91 tests)


**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 91 | 0.00 | direct |


### January 2026

Chokepoint coverage: **0.0%** of international tests traverse the single most-used transit AS (ASNone), indicating limited dependence.

- Egress, first observed transit: no qualifying transit ($\mathrm{HHI}$ undefined; 28 tests)
- Egress, first out-of-country: no qualifying transit ($\mathrm{HHI}$ undefined; 28 tests)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 28 tests)


**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 28 | 0.00 | direct |


### February 2026

Chokepoint coverage: **5.2%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.406$, top operator AS16637 carries 50.0% of tests (146 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.406$, top operator AS16637 carries 50.0% of tests (146 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.406$, top operator AS16637 carries 50.0% of tests (146 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 8 | 5.2% |
| 2 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 4 | 2.6% |
| 3 | [AS36890](https://asrank.caida.org/asns/36890) | MTN Rwandacell | RW | 4 | 2.6% |
| 4 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 1 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 150 | 0.62 | [AS6762](https://asrank.caida.org/asns/6762) (2%) |


### March 2026

Chokepoint coverage: **0.7%** of international tests traverse the single most-used transit AS (AS1299), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (145 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (145 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (145 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.7% |
| 2 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 1 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 146 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (1%) |


### April 2026

Chokepoint coverage: **0.0%** of international tests traverse the single most-used transit AS (ASNone), indicating limited dependence.

- Egress, first observed transit: no qualifying transit ($\mathrm{HHI}$ undefined; 30 tests)
- Egress, first out-of-country: no qualifying transit ($\mathrm{HHI}$ undefined; 30 tests)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 30 tests)


**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 30 | 0.00 | direct |


### May 2026

Chokepoint coverage: **0.0%** of international tests traverse the single most-used transit AS (ASNone), indicating limited dependence.

- Egress, first observed transit: no qualifying transit ($\mathrm{HHI}$ undefined; 126 tests)
- Egress, first out-of-country: no qualifying transit ($\mathrm{HHI}$ undefined; 126 tests)
- Egress, first foreign-registered: no qualifying transit ($\mathrm{HHI}$ undefined; 126 tests)


**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 126 | 0.00 | direct |


### July 2026

Chokepoint coverage: **36.2%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.680$, top operator AS16637 carries 80.0% of tests (27 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.680$, top operator AS16637 carries 80.0% of tests (27 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.680$, top operator AS16637 carries 80.0% of tests (27 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 17 | 36.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 12.8% |
| 3 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 4 | 8.5% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 3 | 6.4% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2 | 4.3% |
| 6 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 1 | 2.1% |
| 7 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 1 | 2.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) (ETISALAT BENIN) | 12 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 30 | 1.00 | [AS5438](https://asrank.caida.org/asns/5438) (10%) |
| [AS328228](https://asrank.caida.org/asns/328228) (BENIN TELECOMS SERVICES .) | 5 | 0.68 | [AS16637](https://asrank.caida.org/asns/16637) (80%) |


### August 2026

Chokepoint coverage: **66.7%** of international tests traverse the single most-used transit AS (AS16637), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (11 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (11 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS16637 carries 100.0% of tests (11 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 22 | 66.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 19 | 57.6% |
| 3 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 3 | 9.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) (ETISALAT BENIN) | 14 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 11 | 0.00 | direct |
| [AS328228](https://asrank.caida.org/asns/328228) (BENIN TELECOMS SERVICES .) | 8 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### September 2026

Chokepoint coverage: **17.5%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.755$, top operator AS16637 carries 85.7% of tests (33 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.755$, top operator AS16637 carries 85.7% of tests (33 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.755$, top operator AS16637 carries 85.7% of tests (33 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 7 | 17.5% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 2.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 40 | 0.76 | [AS16637](https://asrank.caida.org/asns/16637) (15%) |


### October 2026

Chokepoint coverage: **24.6%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.778$, top operator AS16637 carries 87.9% of tests (97 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.778$, top operator AS16637 carries 87.9% of tests (97 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.778$, top operator AS16637 carries 87.9% of tests (97 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 32 | 24.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 9 | 6.9% |
| 3 | [AS6713](https://asrank.caida.org/asns/6713) | MAROC TELECOM | MA | 6 | 4.6% |
| 4 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 2 | 1.5% |
| 5 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 2 | 1.5% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 0.8% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 121 | 0.70 | [AS16637](https://asrank.caida.org/asns/16637) (17%) |
| [AS211612](https://asrank.caida.org/asns/211612) (Datacamp Limited) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |


### November 2026

Chokepoint coverage: **31.1%** of international tests traverse the single most-used transit AS (AS16637), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.771$, top operator AS16637 carries 87.2% of tests (83 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.771$, top operator AS16637 carries 87.2% of tests (83 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.771$, top operator AS16637 carries 87.2% of tests (83 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 38 | 31.1% |
| 2 | [AS5438](https://asrank.caida.org/asns/5438) | Agence Tunisienne d'Internet | TN | 4 | 3.3% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 3 | 2.5% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 0.8% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) (SPACETEL BENIN SA) | 122 | 0.77 | [AS16637](https://asrank.caida.org/asns/16637) (28%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0463), and lowest for **3 AS hops** (mean loss 0.0463). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 59 | 0.0004 | 0.0463 | [0.0002, 0.0034] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0463), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 59 | 9,633 | 0.0004 | 0.0463 |

### February 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2949), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 34 | 0.0051 | 0.0789 | [0.0000, 0.1592] |
| 4 | 3 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 5 | 2 | 0.2949 | 0.2949 | [0.2949, 0.2949] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0798), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 41 | 9,644 | 0.0039 | 0.0798 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1579), and lowest for **3 AS hops** (mean loss 0.0419). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 360 | 0.1384 | 0.1294 | [0.0000, 0.2232] |
| 3 | 282 | 0.0017 | 0.0419 | [0.0003, 0.0338] |
| 4 | 6 | 0.1579 | 0.1579 | [0.0010, 0.3149] |
| 6 | 9 | 0.0387 | 0.0799 | [0.0000, 0.0387] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1294), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 360 | 3,049 | 0.1384 | 0.1294 |
| $>5{,}000$ km | 324 | 9,117 | 0.0017 | 0.0474 |

### April 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1743), and lowest for **2 AS hops** (mean loss 0.1743). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 181 | 0.1658 | 0.1743 | [0.0001, 0.2971] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1743), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 181 | 3,049 | 0.1658 | 0.1743 |
| $>5{,}000$ km | 22 | 28,650 | 0.0060 | 0.0199 |

### May 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0000), and lowest for **2 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0363), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 3 | 3,049 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 35 | 27,443 | 0.0000 | 0.0363 |

### June 2025


### July 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0000), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 6 | 19,662 | 0.0000 | 0.0000 |

### August 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0001), and lowest for **2 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2 | 0.0001 | 0.0001 | [0.0001, 0.0001] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0001), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 2 | 9,588 | 0.0001 | 0.0001 |

### September 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0001), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 2 | 29,223 | 0.0001 | 0.0001 |

### October 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0010), and lowest for **6 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 58 | 0.0000 | 0.0010 | [0.0000, 0.0003] |
| 6 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0097), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 61 | 9,588 | 0.0000 | 0.0097 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0022), and lowest for **2 AS hops** (mean loss 0.0022). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 91 | 0.0000 | 0.0022 | [0.0000, 0.0001] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0022), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 91 | 9,588 | 0.0000 | 0.0022 |

### December 2025


### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0000), and lowest for **2 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 27 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0000), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1 | 125 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 27 | 9,588 | 0.0000 | 0.0000 |

### February 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0712), and lowest for **4 AS hops** (mean loss 0.0004). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 146 | 0.0000 | 0.0324 | [0.0000, 0.0054] |
| 4 | 3 | 0.0005 | 0.0004 | [0.0002, 0.0006] |
| 6 | 1 | 0.0712 | 0.0712 | [0.0712, 0.0712] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0337), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 154 | 9,588 | 0.0000 | 0.0337 |

### March 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0090), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 145 | 0.0000 | 0.0090 | [0.0000, 0.0002] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0090), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 146 | 9,588 | 0.0000 | 0.0090 |

### April 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0248), and lowest for **2 AS hops** (mean loss 0.0248). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 30 | 0.0000 | 0.0248 | [0.0000, 0.0003] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0248), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 30 | 9,589 | 0.0000 | 0.0248 |

### May 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0359), and lowest for **2 AS hops** (mean loss 0.0359). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 126 | 0.0001 | 0.0359 | [0.0000, 0.0113] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0359), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 126 | 9,589 | 0.0001 | 0.0359 |

### June 2026


### July 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0722), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 27 | 0.0175 | 0.0722 | [0.0002, 0.1355] |
| 5 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 6 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1051), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 4,958 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 46 | 9,589 | 0.0628 | 0.1051 |

### August 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0527), and lowest for **2 AS hops** (mean loss 0.0527). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 11 | 0.0000 | 0.0527 | [0.0000, 0.0014] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1029), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 11 | 132 | 0.0000 | 0.0527 |
| $>5{,}000$ km | 22 | 10,490 | 0.0265 | 0.1029 |

### September 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0347), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 33 | 0.0001 | 0.0347 | [0.0000, 0.0126] |
| 3 | 6 | 0.0031 | 0.0254 | [0.0011, 0.0542] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0389), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 10 | 137 | 0.0031 | 0.0389 |
| $>5{,}000$ km | 30 | 9,589 | 0.0000 | 0.0302 |

### October 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0649), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 97 | 0.0003 | 0.0590 | [0.0000, 0.1057] |
| 3 | 21 | 0.0065 | 0.0649 | [0.0000, 0.0684] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 6 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0661), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 5 | 124 | 0.0002 | 0.0336 |
| $>5{,}000$ km | 125 | 9,589 | 0.0005 | 0.0661 |

### November 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0377), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 76 | 0.0001 | 0.0377 | [0.0000, 0.0043] |
| 3 | 34 | 0.0000 | 0.0237 | [0.0000, 0.0007] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 5 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 6 | 3 | 0.0002 | 0.0042 | [0.0001, 0.0063] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0359), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 116 | 124 | 0.0000 | 0.0359 |
| $>5{,}000$ km | 6 | 7,246 | 0.0000 | 0.0021 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 29.1$ ms and loss $\geq 0.2044$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 29.1$ ms, loss $\geq 0.2044$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 2 | 28.8 | 10.2 | 0.1364 | 1 |

### February 2025

A notable 33.3% of schools (1 of 3) fall into the underserved category (RTT $\geq 25.9$ ms and loss $\geq 0.0571$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **1** (33.3%)
- Thresholds: RTT $\geq 25.9$ ms, loss $\geq 0.0571$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 3 | 13.7 | 2.0 | 0.0039 | 1 |

### March 2025

Only 4.5% of schools (1 of 22) are underserved (RTT $\geq 41.3$ ms and loss $\geq 0.1130$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **1** (4.5%)
- Thresholds: RTT $\geq 41.3$ ms, loss $\geq 0.1130$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 21 | 35.7 | 21.9 | 0.0010 | 1 |
| [AS328228](https://asrank.caida.org/asns/328228) | 1 | 225.5 | 2.6 | 0.0000 | 0 |

### April 2025

Only 5.9% of schools (1 of 17) are underserved (RTT $\geq 39.6$ ms and loss $\geq 0.2802$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **17**
- Underserved (top quartile RTT + loss): **1** (5.9%)
- Thresholds: RTT $\geq 39.6$ ms, loss $\geq 0.2802$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 16 | 36.5 | 0.6 | 0.2220 | 1 |
| [AS37136](https://asrank.caida.org/asns/37136) | 1 | 140.1 | 2.1 | 0.0073 | 0 |

### May 2025

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 147.9$ ms and loss $\geq 0.0020$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 147.9$ ms, loss $\geq 0.0020$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37136](https://asrank.caida.org/asns/37136) | 3 | 146.9 | 62.3 | 0.0000 | 0 |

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

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 11.7$ ms and loss $\geq 0.0004$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 11.7$ ms, loss $\geq 0.0004$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 2 | 11.6 | 13.6 | 0.0003 | 1 |

### November 2025

25.0% of schools (1 of 4) are underserved (RTT $\geq 11.9$ ms and loss $\geq 0.0000$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **1** (25.0%)
- Thresholds: RTT $\geq 11.9$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 4 | 11.7 | 4.4 | 0.0000 | 1 |

### December 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### January 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 11.7$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 11.7$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 1 | 11.7 | 29.7 | 0.0000 | 1 |

### February 2026

12.5% of schools (1 of 8) are underserved (RTT $\geq 18.7$ ms and loss $\geq 0.0004$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **8**
- Underserved (top quartile RTT + loss): **1** (12.5%)
- Thresholds: RTT $\geq 18.7$ ms, loss $\geq 0.0004$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 8 | 12.7 | 11.5 | 0.0002 | 1 |

### March 2026

A notable 33.3% of schools (2 of 6) fall into the underserved category (RTT $\geq 12.5$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **6**
- Underserved (top quartile RTT + loss): **2** (33.3%)
- Thresholds: RTT $\geq 12.5$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 6 | 12.0 | 13.9 | 0.0000 | 2 |

### April 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### May 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 18.6$ ms and loss $\geq 0.0244$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 18.6$ ms, loss $\geq 0.0244$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 3 | 12.7 | 1.6 | 0.0109 | 0 |

### June 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### July 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### August 2026

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 191.1$ ms and loss $\geq 0.0273$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 191.1$ ms, loss $\geq 0.0273$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 1 | 11.9 | 4.2 | 0.0000 | 0 |
| [AS328228](https://asrank.caida.org/asns/328228) | 1 | 250.9 | 0.4 | 0.0364 | 1 |

### September 2026

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 12.0$ ms and loss $\geq 0.0000$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 12.0$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 2 | 11.5 | 21.3 | 0.0000 | 0 |

### October 2026

A notable 40.0% of schools (2 of 5) fall into the underserved category (RTT $\geq 28.6$ ms and loss $\geq 0.1412$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **5**
- Underserved (top quartile RTT + loss): **2** (40.0%)
- Thresholds: RTT $\geq 28.6$ ms, loss $\geq 0.1412$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 4 | 24.4 | 6.2 | 0.0108 | 1 |
| [AS211612](https://asrank.caida.org/asns/211612) | 1 | 143.6 | 1.0 | 0.1412 | 1 |

### November 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 295.3$ ms and loss $\geq 0.0816$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 295.3$ ms, loss $\geq 0.0816$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 3 | 27.7 | 2.5 | 0.0002 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 94 of 122 traceroutes (77.0%) were attributed to a school, covering 11 of 11 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 48 client IPs carry 11 schools: counting IPs overstates the school count by $4.36\times$. 3 IPs (6.2%) serve more than one school (up to 2), and 8 schools (72.7%) appear on more than one IP (up to 11). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 7 schools with at least 5 attributed tests, median RTT across schools is 24 ms and 2 (28.6%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 4.3% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Which exchanges.** School traffic crossed 1 distinct IXPs; 4 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 4 | 4.3% | 3 | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `2b584299` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 6 | 28 | 2.5 | 0.223 | 0% | — | 2 | yes |
| `501f05ab` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 6 | 26 | 5.7 | 0.080 | 0% | — | 2 | yes |
| `5909d878` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 10 | 25 | 7.8 | 0.000 | 10% | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 2 |  |
| `92531fa3` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 11 | 24 | 15.9 | 0.000 | 0% | — | 2 |  |
| `bb22e833` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 17 | 13 | 12.7 | 0.000 | 12% | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 3 |  |
| `4cc98633` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 12 | 12 | 6.9 | 0.000 | 8% | [TunIXP](https://www.peeringdb.com/search?q=TunIXP) | 2 |  |
| `40aa726f` | SPACETEL BENIN SA ([AS37424](https://asrank.caida.org/asns/37424)) | Cotonou-Ouémé-BJ | 23 | 12 | 9.6 | 0.000 | 0% | — | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| SPACETEL BENIN SA | [AS37424](https://asrank.caida.org/asns/37424) | 7 | 24 | 13 | 4% ± 5% | 2 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **27.1 ms** between the best hour (07:00, 25.7 ms) and the worst (14:00, 52.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **12:00** (28 tests); quietest: 07:00 (2)
- Median RTT: best at 07:00 (25.7 ms), worst at 14:00 (52.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 32 | 27.6 | 24.3 | 0.0004 |
| Tuesday | 6 | 43.6 | 2.1 | 0.0015 |
| Wednesday | 8 | 41.4 | 0.5 | 0.1436 |
| Thursday | 10 | 42.6 | 3.8 | 0.1562 |
| Friday | 3 | 39.0 | 18.6 | 0.0002 |

- Tests/day: mean=8, min=2, max=32
- IPs/day: mean=2

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **261.9 ms** between the best hour (18:00, 12.8 ms) and the worst (16:00, 274.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (10 tests); quietest: 10:00 (2)
- Median RTT: best at 18:00 (12.8 ms), worst at 16:00 (274.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 13.7 | 1.2 | 0.0064 |
| Tuesday | 3 | 38.6 | 19.4 | 0.0001 |
| Wednesday | 6 | 24.3 | 3.8 | 0.1751 |
| Thursday | 13 | 31.4 | 2.0 | 0.0039 |
| Friday | 7 | 267.6 | 13.6 | 0.0001 |
| Saturday | 8 | 38.1 | 1.9 | 0.1429 |

- Tests/day: mean=4, min=2, max=9
- IPs/day: mean=1

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **200.1 ms** between the best hour (01:00, 24.8 ms) and the worst (16:00, 224.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **17:00** (113 tests); quietest: 20:00 (3)
- Median RTT: best at 01:00 (24.8 ms), worst at 16:00 (224.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 77 | 41.0 | 2.2 | 0.0061 |
| Tuesday | 125 | 29.0 | 31.2 | 0.0007 |
| Wednesday | 94 | 36.2 | 2.2 | 0.1531 |
| Thursday | 126 | 34.1 | 2.9 | 0.0079 |
| Friday | 188 | 29.4 | 11.5 | 0.0077 |
| Saturday | 28 | 38.8 | 36.1 | 0.0023 |
| Sunday | 46 | 37.0 | 15.2 | 0.0077 |

- Tests/day: mean=27, min=1, max=92
- IPs/day: mean=2

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **22.3 ms** between the best hour (05:00, 27.9 ms) and the worst (13:00, 50.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (51 tests); quietest: 05:00 (2)
- Median RTT: best at 05:00 (27.9 ms), worst at 13:00 (50.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 26 | 33.4 | 1.0 | 0.0808 |
| Tuesday | 60 | 39.2 | 0.4 | 0.1937 |
| Wednesday | 48 | 33.4 | 1.0 | 0.0005 |
| Thursday | 29 | 37.8 | 0.7 | 0.2383 |
| Friday | 20 | 32.2 | 1.6 | 0.0839 |
| Saturday | 20 | 137.0 | 1.8 | 0.0234 |

- Tests/day: mean=13, min=1, max=42
- IPs/day: mean=2

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **77.5 ms** between the best hour (21:00, 71.4 ms) and the worst (15:00, 148.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **18:00** (8 tests); quietest: 07:00 (4)
- Median RTT: best at 21:00 (71.4 ms), worst at 15:00 (148.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6 | 148.9 | 80.4 | 0.0000 |
| Wednesday | 23 | 145.3 | 62.3 | 0.0000 |
| Thursday | 6 | 146.1 | 49.4 | 0.0000 |
| Friday | 3 | 131.8 | 0.1 | 0.4170 |

- Tests/day: mean=6, min=3, max=12
- IPs/day: mean=1

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._


### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (19.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **16:00** (5 tests); quietest: 12:00 (1)
- Median RTT: best at 16:00 (126.6 ms), worst at 12:00 (146.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 4 | 126.2 | 84.7 | 0.0000 |
| Wednesday | 1 | 144.0 | 54.0 | 0.0000 |
| Thursday | 1 | 146.1 | 61.3 | 0.0001 |

- Tests/day: mean=2, min=1, max=4
- IPs/day: mean=1

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **141.0 ms** between the best hour (10:00, 11.5 ms) and the worst (16:00, 152.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (2 tests); quietest: 16:00 (1)
- Median RTT: best at 10:00 (11.5 ms), worst at 16:00 (152.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1 | 152.5 | 0.1 | 0.4541 |
| Tuesday | 2 | 11.5 | 8.3 | 0.0001 |

- Tests/day: mean=2, min=1, max=2
- IPs/day: mean=1

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (12.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **14:00** (1 tests); quietest: 14:00 (1)
- Median RTT: best at 14:00 (153.3 ms), worst at 15:00 (165.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2 | 159.5 | 59.3 | 0.0001 |

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **119.0 ms** between the best hour (15:00, 11.2 ms) and the worst (10:00, 130.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (14 tests); quietest: 07:00 (1)
- Median RTT: best at 15:00 (11.2 ms), worst at 10:00 (130.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 21 | 11.6 | 9.9 | 0.0000 |
| Tuesday | 13 | 11.8 | 9.7 | 0.0000 |
| Wednesday | 9 | 12.0 | 9.7 | 0.0002 |
| Thursday | 12 | 12.7 | 7.3 | 0.0000 |
| Friday | 6 | 13.1 | 8.2 | 0.0000 |

- Tests/day: mean=4, min=1, max=9
- IPs/day: mean=2

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (13.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (25 tests); quietest: 07:00 (1)
- Median RTT: best at 18:00 (11.4 ms), worst at 14:00 (24.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 18 | 11.9 | 6.7 | 0.0000 |
| Tuesday | 14 | 11.3 | 7.4 | 0.0000 |
| Wednesday | 12 | 12.2 | 7.4 | 0.0000 |
| Thursday | 23 | 12.4 | 8.3 | 0.0000 |
| Friday | 18 | 11.8 | 10.6 | 0.0000 |
| Saturday | 4 | 12.2 | 24.9 | 0.0001 |
| Sunday | 2 | 12.1 | 32.4 | 0.0000 |

- Tests/day: mean=5, min=1, max=11
- IPs/day: mean=2

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._


### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (8.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (6 tests); quietest: 11:00 (1)
- Median RTT: best at 14:00 (11.2 ms), worst at 08:00 (19.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8 | 12.0 | 21.2 | 0.0000 |
| Thursday | 11 | 12.7 | 27.8 | 0.0000 |
| Friday | 6 | 11.5 | 29.9 | 0.0000 |
| Saturday | 3 | 30.1 | 32.0 | 0.0000 |

- Tests/day: mean=6, min=3, max=8
- IPs/day: mean=3

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **322.7 ms** between the best hour (18:00, 11.9 ms) and the worst (16:00, 334.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (33 tests); quietest: 00:00 (1)
- Median RTT: best at 18:00 (11.9 ms), worst at 16:00 (334.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 35 | 113.9 | 4.8 | 0.0002 |
| Tuesday | 26 | 22.1 | 14.6 | 0.0005 |
| Wednesday | 29 | 13.1 | 10.1 | 0.0000 |
| Thursday | 34 | 13.3 | 8.4 | 0.0000 |
| Friday | 20 | 57.6 | 11.7 | 0.0004 |
| Saturday | 3 | 117.3 | 4.6 | 0.0000 |
| Sunday | 7 | 112.9 | 10.1 | 0.0000 |

- Tests/day: mean=6, min=1, max=13
- IPs/day: mean=3

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (15.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (20 tests); quietest: 02:00 (1)
- Median RTT: best at 02:00 (11.4 ms), worst at 14:00 (27.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 59 | 12.1 | 13.0 | 0.0000 |
| Tuesday | 26 | 12.3 | 11.4 | 0.0000 |
| Wednesday | 24 | 13.2 | 12.7 | 0.0000 |
| Thursday | 23 | 12.3 | 16.1 | 0.0000 |
| Friday | 9 | 12.6 | 9.3 | 0.0000 |
| Saturday | 2 | 19.2 | 3.1 | 0.0687 |
| Sunday | 3 | 11.5 | 16.7 | 0.0000 |

- Tests/day: mean=7, min=1, max=23
- IPs/day: mean=3

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **102.1 ms** between the best hour (12:00, 11.4 ms) and the worst (02:00, 113.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (7 tests); quietest: 02:00 (1)
- Median RTT: best at 12:00 (11.4 ms), worst at 02:00 (113.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 25.1 | 12.8 | 0.0001 |
| Tuesday | 5 | 11.4 | 16.8 | 0.0000 |
| Wednesday | 4 | 12.1 | 10.0 | 0.0000 |
| Thursday | 13 | 31.0 | 16.8 | 0.0000 |
| Friday | 1 | 11.4 | 8.0 | 0.0010 |

- Tests/day: mean=4, min=1, max=9
- IPs/day: mean=2

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (14.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (32 tests); quietest: 00:00 (1)
- Median RTT: best at 23:00 (10.5 ms), worst at 09:00 (25.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 36 | 12.7 | 8.5 | 0.0024 |
| Tuesday | 25 | 12.6 | 7.3 | 0.0000 |
| Wednesday | 18 | 13.1 | 2.5 | 0.0001 |
| Thursday | 25 | 12.2 | 5.9 | 0.0000 |
| Friday | 19 | 12.6 | 18.6 | 0.0000 |
| Saturday | 2 | 26.2 | 2.5 | 0.2396 |
| Sunday | 1 | 11.5 | 26.6 | 0.0000 |

- Tests/day: mean=7, min=1, max=18
- IPs/day: mean=4

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._


### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **355.4 ms** between the best hour (13:00, 11.6 ms) and the worst (12:00, 367.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (8 tests); quietest: 11:00 (1)
- Median RTT: best at 13:00 (11.6 ms), worst at 12:00 (367.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 25.5 | 4.7 | 0.0003 |
| Tuesday | 6 | 24.3 | 9.3 | 0.0979 |
| Wednesday | 8 | 427.6 | 0.5 | 0.0088 |
| Thursday | 11 | 148.3 | 0.8 | 0.2330 |
| Friday | 6 | 24.9 | 7.9 | 0.1181 |
| Saturday | 1 | 28.3 | 2.0 | 0.0070 |
| Sunday | 8 | 24.4 | 6.6 | 0.0000 |

- Tests/day: mean=3, min=1, max=8
- IPs/day: mean=2

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **141.4 ms** between the best hour (11:00, 116.9 ms) and the worst (16:00, 258.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (11 tests); quietest: 13:00 (1)
- Median RTT: best at 11:00 (116.9 ms), worst at 16:00 (258.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 217.6 | 0.2 | 0.0269 |
| Tuesday | 10 | 149.6 | 3.2 | 0.0213 |
| Wednesday | 4 | 193.4 | 0.6 | 0.1962 |
| Thursday | 3 | 138.4 | 8.1 | 0.0047 |
| Friday | 6 | 11.9 | 4.3 | 0.0000 |
| Saturday | 3 | 25.8 | 19.9 | 0.0000 |

- Tests/day: mean=3, min=1, max=8
- IPs/day: mean=1

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

RTT variation across the day is modest (19.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **13:00** (8 tests); quietest: 00:00 (1)
- Median RTT: best at 12:00 (10.4 ms), worst at 11:00 (29.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 12.6 | 22.3 | 0.0000 |
| Tuesday | 10 | 12.5 | 21.0 | 0.0009 |
| Wednesday | 9 | 23.6 | 11.5 | 0.0000 |
| Thursday | 5 | 13.1 | 10.1 | 0.0003 |
| Friday | 6 | 27.7 | 8.1 | 0.1214 |
| Sunday | 3 | 11.8 | 7.6 | 0.0000 |

- Tests/day: mean=3, min=1, max=7
- IPs/day: mean=1

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **228.9 ms** between the best hour (20:00, 10.4 ms) and the worst (19:00, 239.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (24 tests); quietest: 00:00 (1)
- Median RTT: best at 20:00 (10.4 ms), worst at 19:00 (239.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 22 | 26.1 | 3.0 | 0.0168 |
| Tuesday | 35 | 27.2 | 2.2 | 0.0031 |
| Wednesday | 21 | 28.3 | 8.1 | 0.0003 |
| Thursday | 29 | 23.6 | 6.1 | 0.0005 |
| Friday | 20 | 12.2 | 11.0 | 0.0002 |
| Saturday | 3 | 11.3 | 5.6 | 0.0000 |

- Tests/day: mean=5, min=1, max=14
- IPs/day: mean=3

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Porto-Novo)._

There is a pronounced diurnal RTT swing of **122.4 ms** between the best hour (20:00, 10.0 ms) and the worst (02:00, 132.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (22 tests); quietest: 00:00 (1)
- Median RTT: best at 20:00 (10.0 ms), worst at 02:00 (132.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 26 | 23.2 | 9.4 | 0.0000 |
| Tuesday | 27 | 23.5 | 4.9 | 0.0001 |
| Wednesday | 21 | 11.7 | 5.7 | 0.0000 |
| Thursday | 29 | 12.7 | 17.1 | 0.0000 |
| Friday | 15 | 12.7 | 14.9 | 0.0001 |
| Saturday | 2 | 11.3 | 5.2 | 0.0021 |
| Sunday | 2 | 17.3 | 1.3 | 0.0942 |

- Tests/day: mean=5, min=1, max=17
- IPs/day: mean=3

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 59 |

The median detour ratio $\rho = 89.50$ is substantially above 1.0, indicating that typical school traffic travels roughly 89.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=90.82, median=89.50
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 90.82 | 89.50 | 59 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 59 measurements have a reverse traceroute (0.0%)

### February 2025

Reachability is high at 95.1%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 95.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis02 | 100.0% | 3 |
| los02 | 94.4% | 36 |
| tun01 | 100.0% | 2 |

The median detour ratio $\rho = 94.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 94.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=94.77, median=94.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis02 | 1.95 | 1.95 | 3 |
| los02 | 107.67 | 94.09 | 36 |
| tun01 | 1.80 | 1.80 | 2 |

Path stability is high: 83.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 41 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability is high at 96.1%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis02 | 100.0% | 3 |
| lis03 | 100.0% | 3 |
| los02 | 96.0% | 669 |
| tun01 | 100.0% | 9 |

The median detour ratio $\rho = 29.75$ is substantially above 1.0, indicating that typical school traffic travels roughly 29.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 63.39$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=63.39, median=29.75
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis02 | 3.73 | 3.73 | 3 |
| lis03 | 4.16 | 4.16 | 3 |
| los02 | 64.74 | 29.75 | 669 |
| tun01 | 2.83 | 2.25 | 9 |

Path stability is moderate: 53.6% of flows use a single AS path, with an average of 1.46 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 28
- Mean distinct AS paths per flow: 1.46
- Flows with a single stable path: 53.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 684 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability stands at 89.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 89.2% | 203 |

The median detour ratio $\rho = 29.75$ is substantially above 1.0, indicating that typical school traffic travels roughly 29.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 54.72$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=54.72, median=29.75
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 54.72 | 29.75 | 203 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 22
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 203 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability is low at 7.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 7.9% | 38 |

The median detour ratio $\rho = 267.74$ is substantially above 1.0, indicating that typical school traffic travels roughly 267.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=243.11, median=267.74
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 243.11 | 267.74 | 38 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 38 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 6 |

The median detour ratio $\rho = 191.83$ is substantially above 1.0, indicating that typical school traffic travels roughly 191.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=218.87, median=191.83
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 218.87 | 191.83 | 6 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 6 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 66.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 66.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 66.7% | 3 |

The median detour ratio $\rho = 93.54$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 160.36$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=160.36, median=93.54
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 160.36 | 93.54 | 3 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 0.0% | 2 |

The median detour ratio $\rho = 284.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 284.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=284.26, median=284.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 284.26 | 284.26 | 2 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is high at 96.7%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 96.7% | 60 |
| tun01 | 100.0% | 1 |

The median detour ratio $\rho = 93.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=93.85, median=93.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 95.38 | 93.26 | 60 |
| tun01 | 2.08 | 2.08 | 1 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 61 measurements have a reverse traceroute (4.9%)

### November 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 91 |

The median detour ratio $\rho = 93.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=93.26, median=93.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 93.26 | 93.26 | 91 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 12
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 91 measurements have a reverse traceroute (6.6%)

### December 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is high at 96.4%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 96.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 96.4% | 28 |

The median detour ratio $\rho = 93.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=89.98, median=93.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 89.98 | 93.26 | 28 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 28 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is high at 97.4%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 97.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis02 | 100.0% | 3 |
| los02 | 97.3% | 150 |
| tun01 | 100.0% | 1 |

The median detour ratio $\rho = 93.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=93.51, median=93.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis02 | 4.95 | 4.74 | 3 |
| los02 | 95.87 | 93.26 | 150 |
| tun01 | 4.90 | 4.90 | 1 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 24
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 154 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis03 | 100.0% | 1 |
| los02 | 100.0% | 145 |

The median detour ratio $\rho = 93.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=92.67, median=93.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis03 | 2.10 | 2.10 | 1 |
| los02 | 93.30 | 93.26 | 145 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 17
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 146 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 30 |

The median detour ratio $\rho = 93.28$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=93.28, median=93.28
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 93.28 | 93.28 | 30 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 9 / 30 measurements have a reverse traceroute (30.0%)

### May 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 100.0% | 126 |

The median detour ratio $\rho = 93.28$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=93.28, median=93.28
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 93.28 | 93.28 | 126 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 19
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 35 / 126 measurements have a reverse traceroute (27.8%)

### June 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### July 2026

Reachability is low at 63.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 63.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 62.8% | 43 |
| tun01 | 75.0% | 4 |

The median detour ratio $\rho = 93.28$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=98.58, median=93.28
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 107.54 | 93.28 | 43 |
| tun01 | 2.22 | 1.66 | 4 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7 / 47 measurements have a reverse traceroute (14.9%)

### August 2026

Reachability is low at 33.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 33.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| los02 | 33.3% | 33 |

The median detour ratio $\rho = 102.35$ is substantially above 1.0, indicating that typical school traffic travels roughly 102.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=70.56, median=102.35
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| los02 | 70.56 | 102.35 | 33 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 33 measurements have a reverse traceroute (18.2%)

### September 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis03 | 100.0% | 1 |
| los02 | 100.0% | 39 |

The median detour ratio $\rho = 93.55$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=68.22, median=93.55
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis03 | 2.17 | 2.17 | 1 |
| los02 | 69.92 | 93.55 | 39 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 19 / 40 measurements have a reverse traceroute (47.5%)

### October 2026

Reachability stands at 93.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis02 | 100.0% | 1 |
| lis03 | 100.0% | 2 |
| los02 | 92.8% | 125 |
| tun01 | 100.0% | 2 |

The median detour ratio $\rho = 93.55$ is substantially above 1.0, indicating that typical school traffic travels roughly 93.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=88.95, median=93.55
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis02 | 1.60 | 1.60 | 1 |
| lis03 | 3.99 | 3.99 | 2 |
| los02 | 92.38 | 93.55 | 125 |
| tun01 | 3.13 | 3.13 | 2 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 14
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 69 / 130 measurements have a reverse traceroute (53.1%)

### November 2026

Reachability stands at 94.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 94.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis01 | 100.0% | 1 |
| lis02 | 100.0% | 1 |
| los02 | 94.0% | 116 |
| tun01 | 100.0% | 4 |

The median detour ratio $\rho = 1.21$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.35, median=1.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis01 | 1.83 | 1.83 | 1 |
| lis02 | 1.97 | 1.97 | 1 |
| los02 | 1.28 | 1.21 | 116 |
| tun01 | 3.07 | 3.12 | 4 |

Path stability is moderate: 70.6% of flows use a single AS path, with an average of 1.29 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 17
- Mean distinct AS paths per flow: 1.29
- Flows with a single stable path: 70.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 69 / 122 measurements have a reverse traceroute (56.6%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS16637**, adding a mean of **12.5 ms** per traceroute (38.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS16637](https://asrank.caida.org/asns/16637) | 12.5 | 11.1 | 38.0% | 59 |
| [AS29465](https://asrank.caida.org/asns/29465) | 3.8 | 1.5 | 11.1% | 59 |
| [AS37424](https://asrank.caida.org/asns/37424) | 2.3 | 1.8 | 7.2% | 59 |

By country, **NG** contributes the most to RTT with a mean of 4.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 4.1 | 1.1 | 229 |
| BJ | 2.3 | 1.8 | 59 |
| ZA | 0.4 | 0.0 | 59 |

### February 2025

The single largest RTT contributor is **AS37424**, adding a mean of **2.1 ms** per traceroute (4.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 2.1 | 0.7 | 4.2% | 39 |
| [AS16637](https://asrank.caida.org/asns/16637) | 31.2 | 11.8 | 64.6% | 39 |
| [AS29465](https://asrank.caida.org/asns/29465) | 3.2 | 1.5 | 20.2% | 36 |
| [AS174](https://asrank.caida.org/asns/174) | 22.2 | 22.2 | 20.1% | 3 |
| [AS1273](https://asrank.caida.org/asns/1273) | 15.7 | 15.7 | 14.2% | 3 |
| [AS2609](https://asrank.caida.org/asns/2609) | 14.2 | 14.2 | 9.1% | 2 |
| [AS5438](https://asrank.caida.org/asns/5438) | 0.6 | 0.6 | 0.4% | 2 |
| [AS5511](https://asrank.caida.org/asns/5511) | 118.0 | 118.0 | 75.6% | 2 |

By country, **NG** contributes the most to RTT with a mean of 4.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 4.4 | 1.0 | 119 |
| ZA | 10.2 | 0.0 | 46 |
| BJ | 2.1 | 0.7 | 39 |
| NL | 0.8 | 0.8 | 12 |
| GB | 33.4 | 23.1 | 10 |
| FR | 28.9 | 8.1 | 9 |
| PT | 9.2 | 9.2 | 6 |
| TN | 7.4 | 7.4 | 4 |

### March 2025

The single largest RTT contributor is **AS29465**, adding a mean of **3.7 ms** per traceroute (10.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 3.7 | 1.6 | 10.1% | 654 |
| [AS37424](https://asrank.caida.org/asns/37424) | 1.5 | 0.9 | 4.3% | 645 |
| [AS16637](https://asrank.caida.org/asns/16637) | 16.9 | 12.3 | 37.6% | 314 |
| [AS174](https://asrank.caida.org/asns/174) | 110.7 | 88.5 | 48.9% | 27 |
| [AS24691](https://asrank.caida.org/asns/24691) | 2.8 | 4.1 | 1.3% | 24 |
| [AS28683](https://asrank.caida.org/asns/28683) | 0.0 | 0.0 | 0.0% | 24 |
| [AS2609](https://asrank.caida.org/asns/2609) | 21.1 | 21.3 | 12.0% | 9 |
| [AS5438](https://asrank.caida.org/asns/5438) | 0.4 | 0.4 | 0.2% | 9 |
| [AS6762](https://asrank.caida.org/asns/6762) | 2.5 | 3.1 | 1.6% | 6 |
| [AS5511](https://asrank.caida.org/asns/5511) | 77.7 | 77.7 | 30.8% | 6 |

By country, **NG** contributes the most to RTT with a mean of 3.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 3.8 | 1.3 | 1,521 |
| BJ | 1.5 | 0.9 | 693 |
| LR | 0.2 | 0.0 | 355 |
| ZA | 0.4 | 0.0 | 332 |
| PT | 28.4 | 4.6 | 94 |
| GB | 14.3 | 0.1 | 72 |
| FR | 26.0 | 6.5 | 44 |
| ES | 13.9 | 12.7 | 33 |

### April 2025

The single largest RTT contributor is **AS29465**, adding a mean of **8.7 ms** per traceroute (27.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 8.7 | 1.5 | 27.1% | 197 |
| [AS37424](https://asrank.caida.org/asns/37424) | 1.2 | 0.5 | 3.1% | 178 |
| [AS16637](https://asrank.caida.org/asns/16637) | 44.6 | 30.1 | 31.5% | 19 |
| [AS174](https://asrank.caida.org/asns/174) | 16.7 | 16.2 | 10.5% | 15 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.1 | 0.1 | 0.1% | 15 |
| [AS36890](https://asrank.caida.org/asns/36890) | 1.6 | 0.0 | 1.3% | 4 |

By country, **NG** contributes the most to RTT with a mean of 5.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 5.7 | 1.0 | 300 |
| LR | 0.3 | 0.1 | 178 |
| BJ | 1.2 | 0.5 | 178 |
| ES | 5.6 | 2.4 | 45 |
| GB | 16.6 | 0.0 | 42 |
| ZA | 4.5 | 0.8 | 34 |
| MA | 0.1 | 0.1 | 15 |

### May 2025

The single largest RTT contributor is **AS29465**, adding a mean of **13.0 ms** per traceroute (84.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 13.0 | 1.4 | 84.2% | 38 |
| [AS16637](https://asrank.caida.org/asns/16637) | 24.5 | 25.8 | 16.9% | 35 |
| [AS174](https://asrank.caida.org/asns/174) | 21.5 | 17.7 | 14.8% | 31 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.1 | 0.0 | 0.0% | 10 |
| [AS36890](https://asrank.caida.org/asns/36890) | 6.2 | 6.2 | 5.0% | 4 |
| [AS37424](https://asrank.caida.org/asns/37424) | 1.2 | 1.2 | 11.4% | 3 |

By country, **GB** contributes the most to RTT with a mean of 9.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| GB | 9.7 | 0.2 | 74 |
| PT | 1.6 | 0.2 | 66 |
| NG | 8.2 | 1.0 | 63 |
| ZA | 2.0 | 0.6 | 63 |
| ES | 8.5 | 12.7 | 57 |
| FR | 6.1 | 5.9 | 12 |
| MA | 0.1 | 0.0 | 10 |
| BJ | 1.2 | 1.2 | 3 |

### July 2025

The single largest RTT contributor is **AS16637**, adding a mean of **13.1 ms** per traceroute (9.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS16637](https://asrank.caida.org/asns/16637) | 13.1 | 1.3 | 9.1% | 6 |
| [AS29465](https://asrank.caida.org/asns/29465) | 1.9 | 0.9 | 1.3% | 6 |
| [AS36890](https://asrank.caida.org/asns/36890) | 6.5 | 6.5 | 5.2% | 4 |
| [AS174](https://asrank.caida.org/asns/174) | 19.7 | 19.7 | 13.6% | 2 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.0 | 0.0 | 0.0% | 1 |

By country, **NG** contributes the most to RTT with a mean of 2.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 2.2 | 0.8 | 18 |
| GB | 3.8 | 0.6 | 12 |
| ZA | 0.1 | 0.2 | 6 |
| PT | 2.0 | 1.5 | 4 |
| ES | 7.8 | 8.9 | 4 |
| IT | 15.0 | 15.0 | 2 |
| MA | 0.0 | 0.0 | 1 |

### August 2025

The single largest RTT contributor is **AS29465**, adding a mean of **1.4 ms** per traceroute (9.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 1.4 | 1.0 | 9.9% | 3 |
| [AS37424](https://asrank.caida.org/asns/37424) | 1.1 | 1.1 | 9.1% | 2 |
| [AS174](https://asrank.caida.org/asns/174) | 55.0 | 55.0 | 36.1% | 1 |
| [AS16637](https://asrank.caida.org/asns/16637) | 19.5 | 19.5 | 12.8% | 1 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.2 | 0.2 | 0.1% | 1 |

By country, **NG** contributes the most to RTT with a mean of 0.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 0.7 | 0.9 | 6 |
| ZA | 4.4 | 0.9 | 3 |
| ES | 8.8 | 0.0 | 3 |
| BJ | 1.1 | 1.1 | 2 |
| GB | 3.7 | 3.7 | 2 |
| PT | 8.5 | 8.5 | 2 |
| FR | 11.7 | 11.7 | 1 |
| IT | 0.0 | 0.0 | 1 |

### September 2025

The single largest RTT contributor is **AS174**, adding a mean of **25.7 ms** per traceroute (15.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 25.7 | 25.7 | 15.8% | 2 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.1 | 0.1 | 0.0% | 2 |
| [AS16637](https://asrank.caida.org/asns/16637) | 24.4 | 24.4 | 15.5% | 2 |
| [AS29465](https://asrank.caida.org/asns/29465) | 2.9 | 2.9 | 1.8% | 2 |

By country, **ES** contributes the most to RTT with a mean of 8.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ES | 8.6 | 6.8 | 6 |
| GB | 0.1 | 0.0 | 4 |
| NG | 1.9 | 0.8 | 3 |
| FR | 8.6 | 8.6 | 2 |
| MA | 0.1 | 0.1 | 2 |
| ZA | 15.6 | 15.6 | 2 |

### October 2025

The single largest RTT contributor is **AS29465**, adding a mean of **7.6 ms** per traceroute (60.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 7.6 | 0.9 | 60.6% | 60 |
| [AS37424](https://asrank.caida.org/asns/37424) | 2.3 | 1.4 | 17.1% | 59 |
| [AS16637](https://asrank.caida.org/asns/16637) | 84.6 | 116.8 | 48.1% | 3 |
| [AS174](https://asrank.caida.org/asns/174) | 35.5 | 35.5 | 14.6% | 2 |
| [AS2609](https://asrank.caida.org/asns/2609) | 14.5 | 14.5 | 11.1% | 1 |
| [AS5438](https://asrank.caida.org/asns/5438) | 0.5 | 0.5 | 0.4% | 1 |
| [AS5511](https://asrank.caida.org/asns/5511) | 0.5 | 0.5 | 0.4% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 1.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 1.2 | 0.5 | 114 |
| NG | 5.1 | 0.8 | 89 |
| ZA | 1.5 | 0.1 | 60 |
| GB | 16.7 | 2.6 | 9 |
| FR | 5.8 | 0.3 | 4 |
| TN | 7.5 | 7.5 | 2 |
| PT | 71.0 | 71.0 | 1 |
| NL | 0.0 | 0.0 | 1 |

### November 2025

The single largest RTT contributor is **AS29465**, adding a mean of **2.6 ms** per traceroute (17.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 2.6 | 0.9 | 17.4% | 83 |
| [AS37424](https://asrank.caida.org/asns/37424) | 1.4 | 1.1 | 11.0% | 83 |

By country, **BJ** contributes the most to RTT with a mean of 0.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 0.6 | 0.3 | 198 |
| NG | 1.8 | 0.8 | 120 |
| ZA | 0.2 | 0.1 | 83 |

### January 2026

The single largest RTT contributor is **AS29465**, adding a mean of **2.8 ms** per traceroute (18.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 2.8 | 1.0 | 18.9% | 28 |
| [AS37424](https://asrank.caida.org/asns/37424) | 2.2 | 1.4 | 17.4% | 27 |

By country, **NG** contributes the most to RTT with a mean of 2.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 2.4 | 0.9 | 33 |
| BJ | 2.2 | 1.4 | 27 |
| ZA | 0.2 | 0.0 | 27 |

### February 2026

The single largest RTT contributor is **AS37424**, adding a mean of **7.4 ms** per traceroute (14.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 7.4 | 2.1 | 14.7% | 149 |
| [AS29465](https://asrank.caida.org/asns/29465) | 2.2 | 1.0 | 6.7% | 149 |
| [AS16637](https://asrank.caida.org/asns/16637) | 32.1 | 1.1 | 16.4% | 8 |
| [AS6762](https://asrank.caida.org/asns/6762) | 80.2 | 82.1 | 56.6% | 4 |
| [AS36890](https://asrank.caida.org/asns/36890) | 7.0 | 6.9 | 3.6% | 4 |
| [AS1273](https://asrank.caida.org/asns/1273) | 1.1 | 1.1 | 0.8% | 3 |
| [AS5438](https://asrank.caida.org/asns/5438) | 0.5 | 0.5 | 0.2% | 1 |
| [AS2609](https://asrank.caida.org/asns/2609) | 9.1 | 9.1 | 3.0% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 2.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 2.3 | 0.2 | 481 |
| NG | 1.6 | 0.9 | 218 |
| ZA | 3.2 | 0.4 | 153 |
| GB | 13.6 | 0.0 | 15 |
| FR | 26.4 | 3.8 | 10 |
| PT | 23.3 | 23.3 | 3 |
| NL | 0.0 | 0.0 | 2 |
| TN | 4.8 | 4.8 | 2 |

### March 2026

The single largest RTT contributor is **AS37424**, adding a mean of **2.5 ms** per traceroute (15.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 2.5 | 1.7 | 15.8% | 145 |
| [AS29465](https://asrank.caida.org/asns/29465) | 3.0 | 1.0 | 18.0% | 144 |
| [AS1299](https://asrank.caida.org/asns/1299) | 333.5 | 333.5 | 243.3% | 1 |
| [AS16637](https://asrank.caida.org/asns/16637) | 100.6 | 100.6 | 73.4% | 1 |
| [AS6453](https://asrank.caida.org/asns/6453) | 36.3 | 36.3 | 26.5% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 0.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 0.7 | 0.2 | 500 |
| NG | 2.3 | 0.9 | 192 |
| ZA | 0.5 | 0.1 | 144 |
| GB | 108.5 | 50.3 | 4 |
| FR | 0.0 | 0.0 | 1 |
| ES | 24.7 | 24.7 | 1 |
| MA | 0.0 | 0.0 | 1 |
| PT | 11.6 | 11.6 | 1 |

### April 2026

The single largest RTT contributor is **AS29465**, adding a mean of **18.7 ms** per traceroute (116.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 18.7 | 5.8 | 116.8% | 30 |
| [AS37424](https://asrank.caida.org/asns/37424) | 5.4 | 3.0 | 17.0% | 30 |

By country, **BJ** contributes the most to RTT with a mean of 1.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 1.5 | 0.2 | 107 |
| NG | 10.2 | 0.9 | 55 |
| ZA | 0.3 | 0.1 | 30 |

### May 2026

The single largest RTT contributor is **AS29465**, adding a mean of **9.7 ms** per traceroute (59.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 9.7 | 10.8 | 59.6% | 113 |
| [AS37424](https://asrank.caida.org/asns/37424) | 3.1 | 2.6 | 16.7% | 113 |

By country, **BJ** contributes the most to RTT with a mean of 0.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 0.9 | 0.2 | 412 |
| NG | 5.7 | 1.1 | 191 |
| ZA | 0.6 | 0.1 | 113 |

### July 2026

The single largest RTT contributor is **AS29465**, adding a mean of **22.5 ms** per traceroute (41.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 22.5 | 1.2 | 41.5% | 43 |
| [AS37424](https://asrank.caida.org/asns/37424) | 3.7 | 2.1 | 15.0% | 30 |
| [AS16637](https://asrank.caida.org/asns/16637) | 36.2 | 13.9 | 18.1% | 17 |
| [AS174](https://asrank.caida.org/asns/174) | 0.1 | 0.1 | 0.0% | 6 |
| [AS2609](https://asrank.caida.org/asns/2609) | 7.4 | 5.1 | 4.8% | 4 |
| [AS5438](https://asrank.caida.org/asns/5438) | 0.5 | 0.5 | 0.3% | 4 |
| [AS6762](https://asrank.caida.org/asns/6762) | 135.3 | 136.1 | 85.7% | 3 |
| [AS6939](https://asrank.caida.org/asns/6939) | 111.3 | 111.3 | 47.6% | 2 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.3 | 0.3 | 0.2% | 1 |
| [AS5511](https://asrank.caida.org/asns/5511) | 296.8 | 296.8 | 193.0% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 1.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 1.0 | 0.3 | 115 |
| NG | 14.7 | 1.0 | 66 |
| GB | 11.0 | 0.0 | 49 |
| ZA | 2.0 | 0.8 | 35 |
| TN | 2.9 | 0.5 | 11 |
| PT | 23.7 | 8.1 | 10 |
| FR | 77.1 | 52.6 | 8 |
| IT | 26.4 | 26.4 | 1 |

### August 2026

The single largest RTT contributor is **AS16637**, adding a mean of **154.2 ms** per traceroute (82.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS16637](https://asrank.caida.org/asns/16637) | 154.2 | 159.0 | 82.0% | 22 |
| [AS174](https://asrank.caida.org/asns/174) | 33.5 | 17.5 | 13.9% | 19 |
| [AS37424](https://asrank.caida.org/asns/37424) | 3.4 | 2.4 | 14.3% | 10 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.0 | 0.0 | 0.0% | 3 |

By country, **BJ** contributes the most to RTT with a mean of 7.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 7.1 | 0.2 | 71 |
| GB | 50.8 | 51.8 | 66 |
| PT | 5.5 | 2.2 | 38 |
| NG | 0.0 | 0.0 | 3 |

### September 2026

The single largest RTT contributor is **AS37424**, adding a mean of **5.6 ms** per traceroute (23.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 5.6 | 2.1 | 23.1% | 40 |
| [AS29465](https://asrank.caida.org/asns/29465) | 6.5 | 0.9 | 58.8% | 29 |
| [AS16637](https://asrank.caida.org/asns/16637) | 16.9 | 0.9 | 25.7% | 7 |
| [AS1299](https://asrank.caida.org/asns/1299) | 4.2 | 4.2 | 3.2% | 1 |
| [AS6453](https://asrank.caida.org/asns/6453) | 62.9 | 62.9 | 47.4% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 1.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 1.4 | 0.2 | 164 |
| NG | 4.5 | 0.8 | 45 |
| ZA | 0.8 | 0.6 | 29 |
| GB | 21.0 | 0.3 | 5 |
| ES | 13.9 | 1.6 | 4 |
| PT | 5.2 | 5.2 | 2 |
| NL | 0.0 | 0.0 | 1 |

### October 2026

The single largest RTT contributor is **AS37424**, adding a mean of **3.6 ms** per traceroute (16.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 3.6 | 2.8 | 16.1% | 120 |
| [AS29465](https://asrank.caida.org/asns/29465) | 5.1 | 1.0 | 18.8% | 118 |
| [AS16637](https://asrank.caida.org/asns/16637) | 40.2 | 10.0 | 49.9% | 32 |
| [AS174](https://asrank.caida.org/asns/174) | 9.7 | 0.0 | 2.9% | 9 |
| [AS6713](https://asrank.caida.org/asns/6713) | 0.9 | 0.9 | 0.6% | 6 |
| [AS5438](https://asrank.caida.org/asns/5438) | 0.5 | 0.5 | 0.2% | 2 |
| [AS2609](https://asrank.caida.org/asns/2609) | 22.8 | 22.8 | 6.4% | 2 |
| [AS6453](https://asrank.caida.org/asns/6453) | 160.6 | 160.6 | 71.6% | 2 |
| [AS6762](https://asrank.caida.org/asns/6762) | 132.6 | 132.6 | 85.9% | 2 |
| [AS1273](https://asrank.caida.org/asns/1273) | 0.8 | 0.8 | 0.6% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 1.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 1.0 | 0.1 | 460 |
| NG | 5.2 | 0.9 | 199 |
| ZA | 1.4 | 0.4 | 111 |
| GB | 21.2 | 0.0 | 35 |
| PT | 20.4 | 6.6 | 18 |
| MA | 0.5 | 0.2 | 12 |
| TN | 7.7 | 2.8 | 6 |
| FR | 43.9 | 4.8 | 5 |

### November 2026

The single largest RTT contributor is **AS37424**, adding a mean of **8.3 ms** per traceroute (31.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37424](https://asrank.caida.org/asns/37424) | 8.3 | 4.3 | 31.4% | 115 |
| [AS16637](https://asrank.caida.org/asns/16637) | 12.8 | 6.7 | 34.2% | 38 |
| [AS2609](https://asrank.caida.org/asns/2609) | 0.6 | 0.6 | 0.4% | 4 |
| [AS6762](https://asrank.caida.org/asns/6762) | 34.7 | 35.0 | 17.4% | 3 |
| [AS3356](https://asrank.caida.org/asns/3356) | 34.0 | 34.0 | 19.7% | 2 |
| [AS174](https://asrank.caida.org/asns/174) | 34.9 | 34.9 | 26.4% | 1 |

By country, **BJ** contributes the most to RTT with a mean of 1.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BJ | 1.9 | 0.2 | 565 |
| NG | 1.2 | 1.2 | 33 |
| GB | 6.6 | 1.5 | 8 |
| FR | 17.4 | 22.1 | 6 |
| TN | 0.5 | 0.5 | 5 |
| IT | 7.0 | 7.7 | 5 |
| NL | 4.2 | 5.1 | 3 |
| ZA | 106.7 | 106.7 | 2 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| lis02 | 0.0% | 7.3% | +7.3pp |
| los02 | 100.0% | 87.8% | -12.2pp |
| tun01 | 0.0% | 4.9% | +4.9pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 8.0 | 8.7 | +0.7 |
| **AS Path Length** (mean) | 3.0 | 3.1 | +0.1 |
| **Geo Distance** (mean) | 9635.9 km | 10680.5 km | +1044.6 km |
| **Countries Traversed** (mean) | 3.0 | 3.3 | +0.3 |

### IXP Crossing

- **January 2025:** 0.0% (0 / 59)
- **February 2025:** 4.9% (2 / 41)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| TunIXP | -- | 2 | TN |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 59 | 41 |
| Unique transit ASNs | 1 | 4 |
| HHI | 1.000 | 0.727 |
| Top-1 share | 100.0% | 95.1% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $>5{,}000$ km | 0.0004 | 0.0039 | 59 | 41 |
