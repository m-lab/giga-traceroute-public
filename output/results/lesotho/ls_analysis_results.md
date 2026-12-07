# Lesotho School Traceroute Analysis Results

**Country:** Lesotho (LS)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 210 | 181 | 258 | 186 | 185 | 219 | 198 | 324 | 309 | 224 | 275 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 (100.0%) | 210 (100.0%) | 181 (100.0%) | 258 (100.0%) | 186 (100.0%) | 185 (100.0%) | 219 (100.0%) | 198 (100.0%) | 324 (100.0%) | 309 (100.0%) | 224 (100.0%) | 275 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 210 | 181 | 258 | 186 | 185 | 219 | 198 | 324 | 309 | 224 | 275 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 35 | 33 | 49 | 50 | 48 | 64 | 61 | 118 | 96 | 78 | 98 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 55 | 47 | 120 | 74 | 40 | 86 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 7 | 0 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2025-12-11 to 2025-12-19 | 2026-01-03 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-05 to 2026-05-29 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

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
| cpt01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.8% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% |
| jnb01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 30 | 181 | 158 | 251 | 182 | 151 | 186 | 162 | 276 | 250 | 190 | 228 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 90.9% | 86.2% | 87.3% | 97.3% | 97.8% | 81.6% | 84.9% | 81.8% | 85.2% | 80.9% | 84.8% | 82.9% |
| jnb02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 26 | 23 | 6 | 4 | 34 | 25 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9.1% | 12.4% | 12.7% | 2.3% | 2.2% | 18.4% | 11.4% | 1.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 28 | 39 | 46 | 29 | 36 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 14.1% | 12.0% | 14.9% | 12.9% | 13.1% |
| mpm02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 1 | -- | -- | 8 | 6 | 9 | 13 | 5 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 1.4% | 0.0% | 0.4% | 0.0% | 0.0% | 3.7% | 3.0% | 2.8% | 4.2% | 2.2% | 0.7% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 33 | 10 | 210 | 35 | 181 | 33 | 226 | 46 | 163 | 45 | 139 | 42 | 102 | 33 | 94 | 32 | 104 | 27 | 21 | 7 | 6 | 1 | -- | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 55 | 18 | 47 | 19 | 123 | 67 | 75 | 48 | 44 | 31 | 86 | 48 |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 32 | 3 | 23 | 5 | 46 | 6 | 62 | 13 | 57 | 10 | 97 | 24 | 103 | 25 | 112 | 27 | 84 | 23 |
| [AS33767](https://asrank.caida.org/asns/33767) | Econet Telecom Lesotho (PTY) LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 110 | 17 | 62 | 20 | 99 | 25 |
| [AS37642](https://asrank.caida.org/asns/37642) | Comnet Pty Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 2 |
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

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 32 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 10 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 32 |
| AS-city | 10 | 10 | 32 |
- IXP nodes in AS-city graph: **1**

### January 2026

The AS-level graph for this period contains 8 autonomous systems connected by 9 observed edges, built from 207 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 22 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 9 | 207 |
| AS-city | 22 | 26 | 207 |
- IXP nodes in AS-city graph: **2**

### February 2026

The AS-level graph for this period contains 7 autonomous systems connected by 9 observed edges, built from 176 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 18 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 9 | 176 |
| AS-city | 18 | 22 | 176 |
- IXP nodes in AS-city graph: **1**

### March 2026

The AS-level graph for this period contains 10 autonomous systems connected by 12 observed edges, built from 229 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 28 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 12 | 229 |
| AS-city | 28 | 37 | 258 |
- IXP nodes in AS-city graph: **1**

### April 2026

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 163 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 13 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 163 |
| AS-city | 13 | 14 | 186 |
- IXP nodes in AS-city graph: **1**

### May 2026

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 145 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 16 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 145 |
| AS-city | 16 | 21 | 182 |
- IXP nodes in AS-city graph: **1**

### June 2026

The AS-level graph for this period contains 14 autonomous systems connected by 22 observed edges, built from 161 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 31 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 22 | 161 |
| AS-city | 31 | 44 | 214 |
- IXP nodes in AS-city graph: **3**

### July 2026

The AS-level graph for this period contains 14 autonomous systems connected by 23 observed edges, built from 136 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 47 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 23 | 136 |
| AS-city | 47 | 75 | 190 |
- IXP nodes in AS-city graph: **3**

### August 2026

The AS-level graph for this period contains 15 autonomous systems connected by 23 observed edges, built from 324 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 44 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 23 | 324 |
| AS-city | 44 | 61 | 324 |
- IXP nodes in AS-city graph: **4**

### September 2026

The AS-level graph for this period contains 16 autonomous systems connected by 28 observed edges, built from 244 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 51 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 28 | 244 |
| AS-city | 51 | 89 | 299 |
- IXP nodes in AS-city graph: **3**

### October 2026

The AS-level graph for this period contains 14 autonomous systems connected by 23 observed edges, built from 112 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 45 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 23 | 112 |
| AS-city | 45 | 68 | 216 |
- IXP nodes in AS-city graph: **3**

### November 2026

The AS-level graph for this period contains 20 autonomous systems connected by 30 observed edges, built from 275 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 30 | 275 |
| AS-city | 69 | 93 | 275 |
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

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 370 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 7.0 | 6.8 / 7.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 370.2 / 372.1 | 370.2 / 372.1 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 376 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 9.0 | 8.0 / 9.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 376.3 / 372.2 | 376.3 / 372.2 |
| **Countries Traversed** | 1.7 / 2.0 | 1.7 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **8.6 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 369 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.6 / 9.0 | 8.6 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 369.4 / 372.2 | 369.4 / 372.2 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 457 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 9.0 | 8.2 / 9.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 457.5 / 372.2 | 457.5 / 372.2 |
| **Countries Traversed** | 1.8 / 2.0 | 1.8 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 595 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 9.0 | 8.1 / 9.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 595.0 / 372.2 | 595.0 / 372.2 |
| **Countries Traversed** | 1.7 / 2.0 | 1.7 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 603 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 7.0 | 7.1 / 7.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 602.9 / 372.2 | 602.9 / 372.2 |
| **Countries Traversed** | 1.6 / 2.0 | 1.6 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **6.9 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 8,559 km (median 677 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.9 / 7.0 | 6.9 / 7.0 |
| **AS Path Length** | 2.6 / 2.0 | 2.6 / 2.0 |
| **Geographic Distance (km)** | 8558.9 / 676.8 | 8558.9 / 676.8 |
| **Countries Traversed** | 1.8 / 2.0 | 1.8 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 8,125 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 7.0 | 6.8 / 7.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 8124.8 / 372.2 | 8124.8 / 372.2 |
| **Countries Traversed** | 1.7 / 2.0 | 1.7 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 624 km (median 372 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 623.9 / 372.0 | 623.9 / 372.0 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 2,909 km (median 404 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 7.0 | 6.8 / 7.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 2908.8 / 404.0 | 2908.8 / 404.0 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 6,611 km (median 464 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 5.0 | 5.9 / 5.0 |
| **AS Path Length** | 2.1 / 1.5 | 2.1 / 1.5 |
| **Geographic Distance (km)** | 6610.8 / 464.0 | 6610.8 / 464.0 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 1,105 km (median 404 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 8.0 | 7.6 / 8.0 |
| **AS Path Length** | 3.0 / 2.0 | 3.0 / 2.0 |
| **Geographic Distance (km)** | 1105.0 / 404.0 | 1105.0 / 404.0 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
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

A crossing rate this high ($f_{\text{IXP}} = 30 / 33 = 90.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 90.9% of tests cross at least one IXP (30 / 33)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 30 |
| jnb02 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **90.9%** | 33 | [JINX](https://www.peeringdb.com/search?q=JINX) (90.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 30 | ZA | jnb01 |

### January 2026

A crossing rate this high ($f_{\text{IXP}} = 184 / 210 = 87.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 87.6% of tests cross at least one IXP (184 / 210)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 181 |
| jnb02 | 0.0% | 0.00 | 26 |
| mpm02 | 100.0% | 1.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **87.6%** | 210 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (54.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (32.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 115 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 69 | ZA | jnb01 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 158 / 181 = 87.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 87.3% of tests cross at least one IXP (158 / 181)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 158 |
| jnb02 | 0.0% | 0.00 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **87.3%** | 181 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 158 | ZA | jnb01 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 223 / 258 = 86.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 86.4% of tests cross at least one IXP (223 / 258)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 88.4% | 0.88 | 251 |
| jnb02 | 0.0% | 0.00 | 6 |
| mpm02 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **97.3%** | 226 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.3%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | 9.4% | 32 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 223 | ZA | jnb01, mpm02 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 159 / 186 = 85.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 85.5% of tests cross at least one IXP (159 / 186)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 87.4% | 0.87 | 182 |
| jnb02 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **97.5%** | 163 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.5%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | 0.0% | 23 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 159 | ZA | jnb01 |

### May 2026

With a crossing rate of $f_{\text{IXP}} = 114 / 185 = 61.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 61.6% of tests cross at least one IXP (114 / 185)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 75.5% | 0.75 | 151 |
| jnb02 | 0.0% | 0.00 | 34 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **82.0%** | 139 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.0%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | 0.0% | 46 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 114 | ZA | jnb01 |

### June 2026

With a crossing rate of $f_{\text{IXP}} = 135 / 219 = 61.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 61.6% of tests cross at least one IXP (135 / 219)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 72.0% | 0.72 | 186 |
| jnb02 | 0.0% | 0.00 | 25 |
| mpm02 | 12.5% | 0.12 | 8 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **85.5%** | 55 | [JINX](https://www.peeringdb.com/search?q=JINX) (83.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.8%) |
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **84.3%** | 102 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.3%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | 3.2% | 62 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 88 | ZA | jnb01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 46 | ZA | jnb01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | mpm02 |

### July 2026

With a crossing rate of $f_{\text{IXP}} = 112 / 198 = 56.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 56.6% of tests cross at least one IXP (112 / 198)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 66.7% | 0.67 | 162 |
| jnb02 | 0.0% | 0.00 | 2 |
| jnb03 | 0.0% | 0.00 | 28 |
| mpm02 | 66.7% | 0.67 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.2%** | 47 | [JINX](https://www.peeringdb.com/search?q=JINX) (83.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.3%) |
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **73.4%** | 94 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (73.4%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | 3.5% | 57 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 71 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 39 | ZA | jnb01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | mpm02 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 286 / 324 = 88.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 88.3% of tests cross at least one IXP (286 / 324)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 276 |
| jnb03 | 10.3% | 0.10 | 39 |
| mpm02 | 66.7% | 0.67 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | **91.8%** | 97 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (82.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (9.3%) |
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **91.3%** | 104 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (91.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **82.9%** | 123 | [JINX](https://www.peeringdb.com/search?q=JINX) (68.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (12.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 190 | ZA | jnb01, jnb03, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 84 | ZA | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 9 | ZA | jnb01, jnb03, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 3 | DE | mpm02 |

### September 2026

With a crossing rate of $f_{\text{IXP}} = 208 / 309 = 67.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 67.3% of tests cross at least one IXP (208 / 309)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 78.0% | 0.78 | 250 |
| jnb03 | 6.5% | 0.07 | 46 |
| mpm02 | 76.9% | 0.77 | 13 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **85.7%** | 21 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **80.0%** | 75 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (77.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.7%) |
| [AS33767](https://asrank.caida.org/asns/33767) | Econet Telecom Lesotho (PTY) LTD | **63.6%** | 110 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (63.6%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | **58.3%** | 103 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (49.5%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 197 | ZA | jnb01, jnb03, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 9 | ZA | jnb01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | mpm02 |

### October 2026

With a crossing rate of $f_{\text{IXP}} = 90 / 224 = 40.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 40.2% of tests cross at least one IXP (90 / 224)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 45.3% | 0.45 | 190 |
| jnb03 | 3.4% | 0.03 | 29 |
| mpm02 | 60.0% | 0.60 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **93.2%** | 44 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.3%) |
| [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho (PTY) LTD | **66.7%** | 6 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (66.7%) |
| [AS33767](https://asrank.caida.org/asns/33767) | Econet Telecom Lesotho (PTY) LTD | **59.7%** | 62 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (59.7%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | 7.1% | 112 | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (5.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 83 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6 | ZA | jnb01, jnb03 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | mpm02 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 240 / 275 = 87.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 87.3% of tests cross at least one IXP (240 / 275)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 5 |
| dfw02 | 0.0% | 0.00 | 2 |
| dfw03 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 1 |
| jnb01 | 100.0% | 1.00 | 228 |
| jnb03 | 13.9% | 0.14 | 36 |
| mpm02 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37642](https://asrank.caida.org/asns/37642) | Comnet Pty Ltd | **100.0%** | 6 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37057](https://asrank.caida.org/asns/37057) | Vodacom Lesotho (Pty) Ltd | **95.2%** | 84 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (19.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.2%** | 86 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.2%) |
| [AS33767](https://asrank.caida.org/asns/33767) | Econet Telecom Lesotho (PTY) LTD | **79.8%** | 99 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (79.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 224 | ZA | cpt01, jnb01, jnb03, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 16 | ZA | cpt01, jnb01, jnb03, mpm02 |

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


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 93.9% **DOMINANT** | 31 |
| US | 9.1% | 3 |
| MU | 3.0% | 1 |

### January 2026

By IP geolocation, **ZA** is the most common transit country (1.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 1.4% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 64.3% **DOMINANT** | 135 |
| GB | 34.3% | 72 |
| US | 12.4% | 26 |
| ZA | 1.4% | 3 |

### February 2026


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 92.3% **DOMINANT** | 167 |
| MW | 26.5% | 48 |
| US | 12.7% | 23 |

### March 2026

By IP geolocation, **ZA** is the most common transit country (0.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 0.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 85.3% **DOMINANT** | 220 |
| MU | 71.3% **DOMINANT** | 184 |
| US | 2.3% | 6 |
| ZA | 0.4% | 1 |

### April 2026


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 85.5% **DOMINANT** | 159 |
| US | 2.2% | 4 |

### May 2026


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 61.6% **DOMINANT** | 114 |
| MU | 25.4% | 47 |
| US | 18.4% | 34 |

### June 2026

By IP geolocation, **US** is the most common transit country (22.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 22.8% | 50 |
| ZA | 2.7% | 6 |
| FR | 0.9% | 2 |
| ES | 0.9% | 2 |
| DE | 0.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 39.3% | 86 |
| US | 32.4% | 71 |
| MU | 26.9% | 59 |
| ZA | 2.7% | 6 |
| DE | 0.5% | 1 |
| GB | 0.5% | 1 |

### July 2026

By IP geolocation, **US** is the most common transit country (21.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 21.7% | 43 |
| ZA | 3.0% | 6 |
| DE | 1.0% | 2 |
| PT | 1.0% | 2 |
| KE | 1.0% | 2 |
| FR | 0.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 35.9% | 71 |
| MW | 32.8% | 65 |
| MU | 13.6% | 27 |
| GB | 3.5% | 7 |
| ZA | 3.0% | 6 |

### August 2026

By IP geolocation, **ZA** is the most common transit country (2.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.8% | 9 |
| DE | 0.9% | 3 |
| FR | 0.9% | 3 |
| PT | 0.9% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 43.5% | 141 |
| MW | 22.8% | 74 |
| GB | 7.1% | 23 |
| ZZ | 4.6% | 15 |
| ZA | 2.8% | 9 |
| MU | 0.9% | 3 |

### September 2026

By IP geolocation, **US** is the most common transit country (6.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 6.5% | 20 |
| ZA | 4.2% | 13 |
| SG | 0.6% | 2 |
| FR | 0.6% | 2 |
| ES | 0.6% | 2 |
| DE | 0.6% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 34.3% | 106 |
| MW | 14.6% | 45 |
| MU | 13.9% | 43 |
| ZZ | 12.0% | 37 |
| ZA | 4.2% | 13 |
| GB | 1.9% | 6 |

### October 2026

By IP geolocation, **US** is the most common transit country (17.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 17.9% | 40 |
| ZA | 2.2% | 5 |
| FR | 0.9% | 2 |
| ES | 0.9% | 2 |
| DE | 0.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 31.7% | 71 |
| MU | 15.6% | 35 |
| GB | 4.5% | 10 |
| ZA | 2.2% | 5 |

### November 2026

By IP geolocation, **ZA** is the most common transit country (2.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.2% | 6 |
| GB | 1.8% | 5 |
| PT | 1.1% | 3 |
| ES | 0.4% | 1 |
| BE | 0.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 40.4% | 111 |
| MU | 29.5% | 81 |
| GB | 4.0% | 11 |
| ZA | 1.8% | 5 |
| EU | 0.7% | 2 |
| NL | 0.4% | 1 |
| SE | 0.4% | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from LS is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### December 2025

33 of 33 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 100.0% | 33 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 33 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 33 | 1 | LS (100%) *(first hop)* | -- |


### January 2026

210 of 210 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 98.6% | 207 |
| `LS -> ZA -> MZ` | 1.4% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 210 |
| ZA → MZ | 1.4% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 210 | 1 | LS (100%) *(first hop)* | -- |
| MZ | 3 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

181 of 181 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 100.0% | 181 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 181 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 181 | 1 | LS (100%) *(first hop)* | -- |


### March 2026

258 of 258 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 99.6% | 257 |
| `LS -> ZA -> MZ` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 258 |
| ZA → MZ | 0.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 258 | 1 | LS (100%) *(first hop)* | -- |
| MZ | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

186 of 186 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 100.0% | 186 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 186 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 186 | 1 | LS (100%) *(first hop)* | -- |


### May 2026

185 of 185 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 100.0% | 185 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 185 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 185 | 1 | LS (100%) *(first hop)* | -- |


### June 2026

219 of 219 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 72.6% | 159 |
| `LS -> US -> ZA` | 22.8% | 50 |
| `LS -> ZA -> MZ` | 2.7% | 6 |
| `LS -> FR -> ES -> ZA` | 0.9% | 2 |
| `LS -> DE -> MZ` | 0.5% | 1 |
| `LS -> MZ` | 0.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 75.3% | 165 |
| LS → US | 22.8% | 50 |
| US → ZA | 22.8% | 50 |
| ZA → MZ | 2.7% | 6 |
| LS → FR | 0.9% | 2 |
| FR → ES | 0.9% | 2 |
| ES → ZA | 0.9% | 2 |
| LS → DE | 0.5% | 1 |
| DE → MZ | 0.5% | 1 |
| LS → MZ | 0.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 217 | 3 | LS (76%) *(first hop)* | -- |
| US | 50 | 1 | LS (100%) *(first hop)* | -- |
| MZ | 8 | 3 | ZA (75%) | -- |
| FR | 2 | 1 | LS (100%) *(first hop)* | -- |
| ES | 2 | 1 | FR (100%) **gated** | FR |
| DE | 1 | 1 | LS (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

198 of 198 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 76.3% | 151 |
| `LS -> US -> ZA` | 20.7% | 41 |
| `LS -> ZA -> MZ` | 2.0% | 4 |
| `LS -> US -> ZA -> KE -> PT -> DE -> MZ` | 0.5% | 1 |
| `LS -> US -> ZA -> KE -> PT -> FR -> DE -> MZ` | 0.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 78.3% | 155 |
| LS → US | 21.7% | 43 |
| US → ZA | 21.7% | 43 |
| ZA → MZ | 2.0% | 4 |
| ZA → KE | 1.0% | 2 |
| KE → PT | 1.0% | 2 |
| DE → MZ | 1.0% | 2 |
| PT → DE | 0.5% | 1 |
| PT → FR | 0.5% | 1 |
| FR → DE | 0.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 198 | 2 | LS (78%) *(first hop)* | -- |
| US | 43 | 1 | LS (100%) *(first hop)* | -- |
| MZ | 6 | 2 | ZA (67%) | ZA |
| KE | 2 | 1 | ZA (100%) **gated** | US, ZA |
| PT | 2 | 1 | KE (100%) **gated** | KE, US, ZA |
| DE | 2 | 2 | PT (50%) | KE, PT, US, ZA |
| FR | 1 | 1 | PT (100%) **gated** | KE, PT, US, ZA |

Gated relationships found: **KE** behind **ZA** (100%), **PT** behind **KE** (100%), **FR** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

324 of 324 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 97.2% | 315 |
| `LS -> ZA -> MZ` | 1.9% | 6 |
| `LS -> ZA -> PT -> FR -> DE -> MZ` | 0.9% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 100.0% | 324 |
| ZA → MZ | 1.9% | 6 |
| ZA → PT | 0.9% | 3 |
| PT → FR | 0.9% | 3 |
| FR → DE | 0.9% | 3 |
| DE → MZ | 0.9% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 324 | 1 | LS (100%) *(first hop)* | -- |
| MZ | 9 | 2 | ZA (67%) | ZA |
| PT | 3 | 1 | ZA (100%) **gated** | ZA |
| FR | 3 | 1 | PT (100%) **gated** | PT, ZA |
| DE | 3 | 1 | FR (100%) **gated** | FR, PT, ZA |

Gated relationships found: **PT** behind **ZA** (100%), **FR** behind **PT** (100%), **DE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

309 of 309 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 89.3% | 276 |
| `LS -> US -> ZA` | 5.2% | 16 |
| `LS -> ZA -> MZ` | 3.6% | 11 |
| `LS -> SG -> US -> ZA` | 0.6% | 2 |
| `LS -> FR -> ES -> ZA` | 0.6% | 2 |
| `LS -> ZA -> US -> DE -> MZ` | 0.3% | 1 |
| `LS -> US -> ZA -> DE -> MZ` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 93.2% | 288 |
| US → ZA | 6.1% | 19 |
| LS → US | 5.5% | 17 |
| ZA → MZ | 3.6% | 11 |
| LS → SG | 0.6% | 2 |
| SG → US | 0.6% | 2 |
| LS → FR | 0.6% | 2 |
| FR → ES | 0.6% | 2 |
| ES → ZA | 0.6% | 2 |
| DE → MZ | 0.6% | 2 |
| ZA → US | 0.3% | 1 |
| US → DE | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 309 | 3 | LS (93%) *(first hop)* | -- |
| US | 20 | 3 | LS (85%) *(first hop)* | -- |
| MZ | 13 | 2 | ZA (85%) **gated** | ZA |
| SG | 2 | 1 | LS (100%) *(first hop)* | -- |
| FR | 2 | 1 | LS (100%) *(first hop)* | -- |
| ES | 2 | 1 | FR (100%) **gated** | FR |
| DE | 2 | 2 | US (50%) | US, ZA |

Gated relationships found: **MZ** behind **ZA** (85%), **ES** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

224 of 224 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 79.5% | 178 |
| `LS -> US -> ZA` | 17.4% | 39 |
| `LS -> ZA -> MZ` | 1.8% | 4 |
| `LS -> FR -> ES -> ZA` | 0.9% | 2 |
| `LS -> US -> ZA -> DE -> MZ` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 81.2% | 182 |
| LS → US | 17.9% | 40 |
| US → ZA | 17.9% | 40 |
| ZA → MZ | 1.8% | 4 |
| LS → FR | 0.9% | 2 |
| FR → ES | 0.9% | 2 |
| ES → ZA | 0.9% | 2 |
| ZA → DE | 0.4% | 1 |
| DE → MZ | 0.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 224 | 3 | LS (81%) *(first hop)* | -- |
| US | 40 | 1 | LS (100%) *(first hop)* | -- |
| MZ | 5 | 2 | ZA (80%) **gated** | ZA |
| FR | 2 | 1 | LS (100%) *(first hop)* | -- |
| ES | 2 | 1 | FR (100%) **gated** | FR |
| DE | 1 | 1 | ZA (100%) **gated** | US, ZA |

Gated relationships found: **MZ** behind **ZA** (80%), **ES** behind **FR** (100%), **DE** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

275 of 275 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LS -> ZA` | 96.7% | 266 |
| `LS -> GB -> ZA` | 1.1% | 3 |
| `LS -> ZA -> PT -> US` | 0.7% | 2 |
| `LS -> ZA -> MZ` | 0.7% | 2 |
| `LS -> ZA -> GB -> US` | 0.4% | 1 |
| `LS -> ZA -> GB -> PT -> ES -> BE -> US` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LS → ZA | 98.9% | 272 |
| LS → GB | 1.1% | 3 |
| GB → ZA | 1.1% | 3 |
| ZA → PT | 0.7% | 2 |
| PT → US | 0.7% | 2 |
| ZA → GB | 0.7% | 2 |
| ZA → MZ | 0.7% | 2 |
| GB → US | 0.4% | 1 |
| GB → PT | 0.4% | 1 |
| PT → ES | 0.4% | 1 |
| ES → BE | 0.4% | 1 |
| BE → US | 0.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 275 | 2 | LS (99%) *(first hop)* | -- |
| GB | 5 | 2 | LS (60%) *(first hop)* | -- |
| US | 4 | 3 | PT (50%) | ZA |
| PT | 3 | 2 | ZA (67%) | ZA |
| MZ | 2 | 1 | ZA (100%) **gated** | ZA |
| ES | 1 | 1 | PT (100%) **gated** | GB, PT, ZA |
| BE | 1 | 1 | ES (100%) **gated** | ES, GB, PT, ZA |

Gated relationships found: **MZ** behind **ZA** (100%), **ES** behind **PT** (100%), **BE** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### December 2025

Chokepoint coverage: **93.9%** of international tests traverse the single most-used transit AS (AS30844), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.939$, top operator AS30844 carries 96.9% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.939$, top operator AS30844 carries 96.9% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.939$, top operator AS30844 carries 96.9% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 31 | 93.9% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1 | 3.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 33 | 0.94 | [AS30844](https://asrank.caida.org/asns/30844) (94%) |


### January 2026

Chokepoint coverage: **64.3%** of international tests traverse the single most-used transit AS (AS37662), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.528$, top operator AS37662 carries 63.8% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.528$, top operator AS37662 carries 63.8% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.528$, top operator AS37662 carries 63.8% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 135 | 64.3% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 72 | 34.3% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 3 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 210 | 0.53 | [AS37662](https://asrank.caida.org/asns/37662) (63%) |


### February 2026

Chokepoint coverage: **92.3%** of international tests traverse the single most-used transit AS (AS37662), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.587$, top operator AS37662 carries 71.6% of tests (5 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.587$, top operator AS37662 carries 71.6% of tests (5 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.587$, top operator AS37662 carries 71.6% of tests (5 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 167 | 92.3% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 48 | 26.5% |
| 3 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 9 | 5.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 181 | 0.59 | [AS37662](https://asrank.caida.org/asns/37662) (70%) |


### March 2026

Chokepoint coverage: **85.3%** of international tests traverse the single most-used transit AS (AS37187), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.916$, top operator AS37187 carries 95.6% of tests (29 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.916$, top operator AS37187 carries 95.6% of tests (29 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.916$, top operator AS37187 carries 95.6% of tests (29 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 220 | 85.3% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 184 | 71.3% |
| 3 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 40 | 15.5% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 6 | 2.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 226 | 0.96 | [AS37187](https://asrank.caida.org/asns/37187) (97%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 32 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (16%) |


### April 2026

Chokepoint coverage: **87.1%** of international tests traverse the single most-used transit AS (AS23058), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.952$, top operator AS37187 carries 97.5% of tests (23 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.952$, top operator AS37187 carries 97.5% of tests (23 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.952$, top operator AS37187 carries 97.5% of tests (23 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 162 | 87.1% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 159 | 85.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 163 | 0.95 | [AS37187](https://asrank.caida.org/asns/37187) (98%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 23 | 0.00 | direct |


### May 2026

Chokepoint coverage: **61.6%** of international tests traverse the single most-used transit AS (AS37187), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.637$, top operator AS37187 carries 78.6% of tests (40 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.637$, top operator AS37187 carries 78.6% of tests (40 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.637$, top operator AS37187 carries 78.6% of tests (40 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 114 | 61.6% |
| 2 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 91 | 49.2% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 47 | 25.4% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 7 | 3.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 139 | 0.70 | [AS37187](https://asrank.caida.org/asns/37187) (82%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 46 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (15%) |


### June 2026

Chokepoint coverage: **39.3%** of international tests traverse the single most-used transit AS (AS37187), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.613$, top operator AS37187 carries 77.5% of tests (108 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.613$, top operator AS37187 carries 77.5% of tests (108 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.613$, top operator AS37187 carries 77.5% of tests (108 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 86 | 39.3% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 59 | 26.9% |
| 3 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 39 | 17.8% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 9 | 4.1% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 2 | 0.9% |
| 6 | [AS60380](https://asrank.caida.org/asns/60380) | Michael Rottmann trading as P. | DE | 1 | 0.5% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 1 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 55 | 0.62 | [AS36994](https://asrank.caida.org/asns/36994) (5%) |
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 102 | 0.72 | [AS37187](https://asrank.caida.org/asns/37187) (84%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 62 | 0.52 | [AS36994](https://asrank.caida.org/asns/36994) (5%) |


### July 2026

Chokepoint coverage: **32.8%** of international tests traverse the single most-used transit AS (AS37187), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.480$, top operator AS37187 carries 67.0% of tests (104 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.480$, top operator AS37187 carries 67.0% of tests (104 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.480$, top operator AS37187 carries 67.0% of tests (104 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 65 | 32.8% |
| 2 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 50 | 25.3% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 27 | 13.6% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 14 | 7.1% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 7 | 3.5% |
| 6 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 4 | 2.0% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 47 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 94 | 0.59 | [AS37187](https://asrank.caida.org/asns/37187) (67%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 57 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (16%) |


### August 2026

Chokepoint coverage: **25.0%** of international tests traverse the single most-used transit AS (AS23058), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.348$, top operator AS37187 carries 54.1% of tests (189 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.348$, top operator AS37187 carries 54.1% of tests (189 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.348$, top operator AS37187 carries 54.1% of tests (189 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 81 | 25.0% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 74 | 22.8% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 23 | 7.1% |
| 4 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 21 | 6.5% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 17 | 5.2% |
| 6 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 15 | 4.6% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 3 | 0.9% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 3 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 123 | 0.62 | [AS327999](https://asrank.caida.org/asns/327999) (12%) |
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 104 | 0.54 | [AS37187](https://asrank.caida.org/asns/37187) (70%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 97 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (11%) |


### September 2026

Chokepoint coverage: **30.1%** of international tests traverse the single most-used transit AS (AS23058), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.223$, top operator AS37187 carries 26.8% of tests (152 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.223$, top operator AS37187 carries 26.8% of tests (152 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.223$, top operator AS37187 carries 26.8% of tests (152 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 93 | 30.1% |
| 2 | [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho | LS | 73 | 23.6% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 45 | 14.6% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 43 | 13.9% |
| 5 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 37 | 12.0% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 27 | 8.7% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 6 | 1.9% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 2 | 0.6% |
| 9 | [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecom SA | ZA | 2 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 75 | 0.90 | [AS327999](https://asrank.caida.org/asns/327999) (49%) |
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 21 | 0.67 | [AS37187](https://asrank.caida.org/asns/37187) (81%) |
| [AS33767](https://asrank.caida.org/asns/33767) (Econet Telecom Lesotho (.) | 110 | 0.39 | [AS37662](https://asrank.caida.org/asns/37662) (36%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 103 | 0.83 | [AS36994](https://asrank.caida.org/asns/36994) (18%) |


### October 2026

Chokepoint coverage: **19.2%** of international tests traverse the single most-used transit AS (AS23058), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.321$, top operator AS37662 carries 49.3% of tests (157 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.329$, top operator AS37662 carries 50.7% of tests (157 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.321$, top operator AS37662 carries 49.3% of tests (157 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 43 | 19.2% |
| 2 | [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho | LS | 37 | 16.5% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 35 | 15.6% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 14 | 6.2% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 10 | 4.5% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 1.3% |
| 7 | [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecom SA | ZA | 1 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 44 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS33567](https://asrank.caida.org/asns/33567) (Econet Telecom Lesotho (.) | 6 | 0.39 | [AS37662](https://asrank.caida.org/asns/37662) (50%) |
| [AS33767](https://asrank.caida.org/asns/33767) (Econet Telecom Lesotho (.) | 62 | 0.48 | [AS37662](https://asrank.caida.org/asns/37662) (48%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 112 | 0.66 | [AS36994](https://asrank.caida.org/asns/36994) (10%) |


### November 2026

Chokepoint coverage: **34.2%** of international tests traverse the single most-used transit AS (AS23058), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.456$, top operator AS37662 carries 65.3% of tests (157 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.472$, top operator AS37662 carries 66.7% of tests (158 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.456$, top operator AS37662 carries 65.3% of tests (157 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 94 | 34.2% |
| 2 | [AS33567](https://asrank.caida.org/asns/33567) | Econet Telecom Lesotho | LS | 94 | 34.2% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 81 | 29.5% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 11 | 4.0% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 11 | 4.0% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 1.1% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2 | 0.7% |
| 8 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 2 | 0.7% |
| 9 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 2 | 0.7% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 86 | 0.00 | direct |
| [AS33767](https://asrank.caida.org/asns/33767) (Econet Telecom Lesotho (.) | 99 | 0.63 | [AS37662](https://asrank.caida.org/asns/37662) (78%) |
| [AS37057](https://asrank.caida.org/asns/37057) (Vodacom Lesotho (Pty) Ltd) | 84 | 0.62 | [AS36994](https://asrank.caida.org/asns/36994) (12%) |
| [AS37642](https://asrank.caida.org/asns/37642) (Comnet Pty Ltd) | 6 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |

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

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0698), and lowest for **3 AS hops** (mean loss 0.0698). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.0698 | 0.0698 | [0.0698, 0.0698] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0624), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 33 | 372 | 0.0765 | 0.0624 |

### January 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1267), and lowest for **4 AS hops** (mean loss 0.0825). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 132 | 0.1276 | 0.1267 | [0.0960, 0.1584] |
| 4 | 3 | 0.1205 | 0.0825 | [0.0602, 0.1237] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1194), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 210 | 372 | 0.1225 | 0.1194 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1043), and lowest for **3 AS hops** (mean loss 0.0851). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 122 | 0.0968 | 0.0851 | [0.0012, 0.1119] |
| 4 | 48 | 0.1094 | 0.1043 | [0.0828, 0.1311] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0877), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 181 | 372 | 0.0980 | 0.0877 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1091), and lowest for **5 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.1091 | 0.1091 | [0.1091, 0.1091] |
| 4 | 200 | 0.0001 | 0.0519 | [0.0000, 0.1071] |
| 5 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1999), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 244 | 372 | 0.0061 | 0.0581 |
| 1,000–5,000 km | 14 | 2,259 | 0.2111 | 0.1999 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1110), and lowest for **4 AS hops** (mean loss 0.0490). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4 | 0.1080 | 0.1110 | [0.1062, 0.1128] |
| 4 | 135 | 0.0003 | 0.0490 | [0.0000, 0.1063] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1963), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 164 | 372 | 0.0002 | 0.0438 |
| 1,000–5,000 km | 22 | 2,259 | 0.1823 | 0.1963 |

### May 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1160), and lowest for **4 AS hops** (mean loss 0.0861). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 18 | 0.1022 | 0.1160 | [0.0927, 0.1315] |
| 4 | 87 | 0.0939 | 0.0861 | [0.0778, 0.1148] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1991), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 162 | 372 | 0.0954 | 0.0957 |
| 1,000–5,000 km | 23 | 2,259 | 0.1782 | 0.1991 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0885), and lowest for **2 AS hops** (mean loss 0.0069). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 46 | 0.0029 | 0.0069 | [0.0003, 0.0092] |
| 3 | 16 | 0.1029 | 0.0885 | [0.0498, 0.1284] |
| 4 | 77 | 0.0929 | 0.0791 | [0.0400, 0.1148] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1698), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 115 | 372 | 0.0855 | 0.0735 |
| 1,000–5,000 km | 51 | 2,259 | 0.1219 | 0.1219 |
| $>5{,}000$ km | 3 | 9,200 | 0.2358 | 0.1698 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0883), and lowest for **2 AS hops** (mean loss 0.0039). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 39 | 0.0014 | 0.0039 | [0.0002, 0.0042] |
| 3 | 13 | 0.0782 | 0.0658 | [0.0038, 0.1064] |
| 4 | 63 | 0.0960 | 0.0883 | [0.0555, 0.1132] |
| 5 | 4 | 0.0389 | 0.0444 | [0.0014, 0.0819] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0647), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 125 | 372 | 0.0740 | 0.0647 |
| 1,000–5,000 km | 30 | 2,259 | 0.0000 | 0.0121 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0929), and lowest for **3 AS hops** (mean loss 0.0241). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 170 | 0.0062 | 0.0345 | [0.0005, 0.0265] |
| 3 | 44 | 0.0070 | 0.0241 | [0.0034, 0.0171] |
| 4 | 73 | 0.0941 | 0.0929 | [0.0734, 0.1180] |
| 5 | 4 | 0.0220 | 0.0375 | [0.0019, 0.0577] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0522), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 312 | 372 | 0.0177 | 0.0522 |
| 1,000–5,000 km | 9 | 2,289 | 0.0012 | 0.0018 |
| $>5{,}000$ km | 3 | 20,996 | 0.0025 | 0.0147 |

### September 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0946), and lowest for **3 AS hops** (mean loss 0.0211). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 73 | 0.0061 | 0.0540 | [0.0005, 0.0920] |
| 3 | 56 | 0.0049 | 0.0211 | [0.0017, 0.0115] |
| 4 | 18 | 0.0784 | 0.0672 | [0.0353, 0.0998] |
| 5 | 36 | 0.1018 | 0.0946 | [0.0811, 0.1221] |
| 6 | 3 | 0.0900 | 0.0646 | [0.0450, 0.0969] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1772), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 269 | 395 | 0.0598 | 0.0663 |
| 1,000–5,000 km | 18 | 2,273 | 0.0112 | 0.0451 |
| $>5{,}000$ km | 2 | 9,200 | 0.1772 | 0.1772 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0898), and lowest for **2 AS hops** (mean loss 0.0107). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 42 | 0.0039 | 0.0107 | [0.0021, 0.0079] |
| 3 | 7 | 0.0589 | 0.0663 | [0.0167, 0.1004] |
| 4 | 9 | 0.0991 | 0.0898 | [0.0838, 0.1139] |
| 5 | 31 | 0.0842 | 0.0786 | [0.0577, 0.1143] |
| 6 | 1 | 0.0493 | 0.0493 | [0.0493, 0.0493] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0721), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 157 | 372 | 0.0589 | 0.0721 |
| 1,000–5,000 km | 25 | 2,260 | 0.0000 | 0.0279 |
| $>5{,}000$ km | 6 | 27,365 | 0.0069 | 0.0501 |

### November 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0943), and lowest for **2 AS hops** (mean loss 0.0249). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 146 | 0.0051 | 0.0249 | [0.0005, 0.0142] |
| 3 | 12 | 0.0096 | 0.0371 | [0.0056, 0.0154] |
| 4 | 13 | 0.0980 | 0.0873 | [0.0594, 0.1318] |
| 5 | 77 | 0.1047 | 0.0883 | [0.0304, 0.1304] |
| 6 | 3 | 0.1130 | 0.0943 | [0.0818, 0.1161] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1128), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 242 | 404 | 0.0089 | 0.0407 |
| 1,000–5,000 km | 25 | 2,289 | 0.0951 | 0.1128 |
| $>5{,}000$ km | 8 | 14,273 | 0.0350 | 0.0543 |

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

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 9.9$ ms and loss $\geq 0.1186$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 9.9$ ms, loss $\geq 0.1186$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 2 | 9.7 | 63.3 | 0.1095 | 1 |

### January 2026

13.6% of schools (3 of 22) are underserved (RTT $\geq 18.9$ ms and loss $\geq 0.1353$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **3** (13.6%)
- Thresholds: RTT $\geq 18.9$ ms, loss $\geq 0.1353$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 22 | 12.6 | 59.4 | 0.1252 | 3 |

### February 2026

Only 5.6% of schools (1 of 18) are underserved (RTT $\geq 21.8$ ms and loss $\geq 0.1025$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **18**
- Underserved (top quartile RTT + loss): **1** (5.6%)
- Thresholds: RTT $\geq 21.8$ ms, loss $\geq 0.1025$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 18 | 13.0 | 55.3 | 0.1002 | 1 |

### March 2026

14.3% of schools (3 of 21) are underserved (RTT $\geq 20.3$ ms and loss $\geq 0.0942$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **21**
- Underserved (top quartile RTT + loss): **3** (14.3%)
- Thresholds: RTT $\geq 20.3$ ms, loss $\geq 0.0942$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 18 | 12.8 | 23.1 | 0.0520 | 0 |
| [AS37057](https://asrank.caida.org/asns/37057) | 3 | 27.3 | 2.1 | 0.1964 | 3 |

### April 2026

21.4% of schools (3 of 14) are underserved (RTT $\geq 21.1$ ms and loss $\geq 0.0715$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **3** (21.4%)
- Thresholds: RTT $\geq 21.1$ ms, loss $\geq 0.0715$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 13 | 14.2 | 36.5 | 0.0477 | 2 |
| [AS37057](https://asrank.caida.org/asns/37057) | 1 | 45.9 | 1.5 | 0.1837 | 1 |

### May 2026

15.4% of schools (2 of 13) are underserved (RTT $\geq 24.5$ ms and loss $\geq 0.1310$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **13**
- Underserved (top quartile RTT + loss): **2** (15.4%)
- Thresholds: RTT $\geq 24.5$ ms, loss $\geq 0.1310$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 10 | 12.6 | 61.3 | 0.0908 | 0 |
| [AS37057](https://asrank.caida.org/asns/37057) | 3 | 33.1 | 1.5 | 0.2060 | 2 |

### June 2026

12.5% of schools (2 of 16) are underserved (RTT $\geq 27.5$ ms and loss $\geq 0.1088$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **2** (12.5%)
- Thresholds: RTT $\geq 27.5$ ms, loss $\geq 0.1088$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 8 | 12.6 | 43.1 | 0.0943 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 20.7 | 179.1 | 0.0118 | 0 |
| [AS37057](https://asrank.caida.org/asns/37057) | 4 | 46.2 | 5.0 | 0.1032 | 2 |

### July 2026

10.0% of schools (1 of 10) are underserved (RTT $\geq 43.3$ ms and loss $\geq 0.1095$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **10**
- Underserved (top quartile RTT + loss): **1** (10.0%)
- Thresholds: RTT $\geq 43.3$ ms, loss $\geq 0.1095$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 6 | 13.0 | 40.9 | 0.1064 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 21.5 | 213.4 | 0.0011 | 0 |
| [AS37057](https://asrank.caida.org/asns/37057) | 2 | 51.9 | 7.0 | 0.0036 | 0 |

### August 2026

Only 0.0% of schools (0 of 17) are underserved (RTT $\geq 27.6$ ms and loss $\geq 0.1096$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **17**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 27.6$ ms, loss $\geq 0.1096$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 8 | 11.4 | 60.0 | 0.1068 | 0 |
| [AS37057](https://asrank.caida.org/asns/37057) | 7 | 28.9 | 2.1 | 0.0394 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 19.2 | 340.6 | 0.0051 | 0 |

### September 2026

Only 0.0% of schools (0 of 14) are underserved (RTT $\geq 27.3$ ms and loss $\geq 0.1278$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 27.3$ ms, loss $\geq 0.1278$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37057](https://asrank.caida.org/asns/37057) | 7 | 29.1 | 2.0 | 0.0542 | 0 |
| [AS33767](https://asrank.caida.org/asns/33767) | 6 | 11.9 | 56.7 | 0.1083 | 0 |
| [AS33567](https://asrank.caida.org/asns/33567) | 1 | 13.4 | 29.3 | 0.1013 | 0 |

### October 2026

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 38.3$ ms and loss $\geq 0.0968$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 38.3$ ms, loss $\geq 0.0968$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37057](https://asrank.caida.org/asns/37057) | 10 | 27.3 | 11.6 | 0.0001 | 0 |
| [AS33567](https://asrank.caida.org/asns/33567) | 1 | 18.4 | 59.5 | 0.0953 | 0 |
| [AS33767](https://asrank.caida.org/asns/33767) | 1 | 21.1 | 35.6 | 0.1014 | 0 |

### November 2026

16.7% of schools (3 of 18) are underserved (RTT $\geq 32.7$ ms and loss $\geq 0.1126$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **18**
- Underserved (top quartile RTT + loss): **3** (16.7%)
- Thresholds: RTT $\geq 32.7$ ms, loss $\geq 0.1126$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33767](https://asrank.caida.org/asns/33767) | 11 | 21.8 | 48.3 | 0.1047 | 1 |
| [AS37057](https://asrank.caida.org/asns/37057) | 5 | 47.5 | 2.2 | 0.0076 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 19.9 | 299.9 | 0.0086 | 0 |
| [AS37642](https://asrank.caida.org/asns/37642) | 1 | 11.8 | 58.1 | 0.0792 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 270 of 275 traceroutes (98.2%) were attributed to a school, covering 5 of 5 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 97 client IPs carry 5 schools: counting IPs overstates the school count by $19.40\times$. 0 IPs (0.0%) serve more than one school (up to 1), and 4 schools (80.0%) appear on more than one IP (up to 44). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 4 schools with at least 5 attributed tests, median RTT across schools is 22 ms and 1 (25.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 90.3% of their tests on average, and take a median of 6 distinct AS paths over the period.

**Which exchanges.** School traffic crossed 2 distinct IXPs; 237 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 222 | 82.2% | 4 | Econet Telecom Lesotho (PTY) LTD ([AS33767](https://asrank.caida.org/asns/33767)), Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 15 | 5.6% | 2 | Vodacom Lesotho (Pty) Ltd ([AS37057](https://asrank.caida.org/asns/37057)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee0d099` | Vodacom Lesotho (Pty) Ltd ([AS37057](https://asrank.caida.org/asns/37057)) | Maseru-Maseru-LS | 11 | 47 | 1.6 | 0.163 | 100% | [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | yes |
| `59d8401b` | Vodacom Lesotho (Pty) Ltd ([AS37057](https://asrank.caida.org/asns/37057)) | Maseru-Maseru-LS | 117 | 24 | 27.9 | 0.004 | 93% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `89eb0851` | Econet Telecom Lesotho (PTY) LTD ([AS33767](https://asrank.caida.org/asns/33767)) | Teyateyaneng-Berea-LS | 99 | 21 | 48.5 | 0.104 | 80% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 5 |  |
| `9ccfe056` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Maseru-Maseru-LS | 42 | 20 | 330.6 | 0.005 | 88% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 218 of 270 attributed tests (80.7%) reported a Wi-Fi link, across 5 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **26% of Wi-Fi tests (56, across 1 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 50.41 km from the school GIGA has registered, but 55 km at the 90th percentile and 64 km at worst, with 117 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 4 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ac | 3 | 75% |
| Generation | 802.11ax | 1 | 25% |
| Band | 2.4 GHz | 2 | 50% |
| Band | 5 GHz | 2 | 50% |
| Security | WPA2 | 3 | 75% |
| Security | Open | 1 | 25% |

1 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 573 Mb/s against a median measured 49.8 Mb/s — a ratio of 0.24. Only 11.5% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

1 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11ac | 3 | 29.0 | 92 | 24 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._


### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

RTT variation across the day is modest (14.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (6 tests); quietest: 12:00 (1)
- Median RTT: best at 11:00 (9.7 ms), worst at 00:00 (23.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3 | 24.0 | 9.3 | 0.0000 |
| Tuesday | 3 | 24.5 | 9.5 | 0.0000 |
| Wednesday | 4 | 19.2 | 9.4 | 0.0000 |
| Thursday | 11 | 11.3 | 56.7 | 0.0813 |
| Friday | 10 | 9.6 | 67.3 | 0.0913 |
| Saturday | 2 | 15.4 | 61.1 | 0.1183 |

- Tests/day: mean=4, min=2, max=8
- IPs/day: mean=2

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

RTT variation across the day is modest (10.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (28 tests); quietest: 01:00 (1)
- Median RTT: best at 09:00 (9.7 ms), worst at 01:00 (20.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 32 | 12.4 | 59.4 | 0.0964 |
| Tuesday | 29 | 12.1 | 49.5 | 0.1240 |
| Wednesday | 30 | 12.3 | 62.0 | 0.1218 |
| Thursday | 37 | 12.4 | 58.1 | 0.1267 |
| Friday | 35 | 12.2 | 58.4 | 0.1186 |
| Saturday | 28 | 10.2 | 58.8 | 0.1329 |
| Sunday | 19 | 14.5 | 56.0 | 0.1186 |

- Tests/day: mean=7, min=1, max=13
- IPs/day: mean=2

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

RTT variation across the day is modest (10.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (21 tests); quietest: 21:00 (1)
- Median RTT: best at 09:00 (11.5 ms), worst at 16:00 (21.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 41 | 14.0 | 51.7 | 0.0858 |
| Tuesday | 24 | 12.2 | 59.5 | 0.1001 |
| Wednesday | 30 | 12.1 | 60.3 | 0.0999 |
| Thursday | 40 | 14.0 | 58.9 | 0.0994 |
| Friday | 33 | 13.4 | 60.4 | 0.1016 |
| Saturday | 3 | 25.4 | 9.4 | 0.0000 |
| Sunday | 10 | 12.2 | 59.6 | 0.0897 |

- Tests/day: mean=7, min=1, max=14
- IPs/day: mean=2

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

RTT variation across the day is modest (15.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (40 tests); quietest: 20:00 (1)
- Median RTT: best at 20:00 (10.7 ms), worst at 07:00 (26.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 69 | 13.0 | 9.5 | 0.0963 |
| Tuesday | 52 | 18.4 | 9.5 | 0.0002 |
| Wednesday | 31 | 13.9 | 9.5 | 0.0000 |
| Thursday | 47 | 13.3 | 12.7 | 0.0807 |
| Friday | 36 | 13.3 | 48.5 | 0.0944 |
| Saturday | 12 | 13.7 | 9.5 | 0.0000 |
| Sunday | 11 | 13.2 | 9.5 | 0.0000 |

- Tests/day: mean=7, min=1, max=24
- IPs/day: mean=2

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

RTT variation across the day is modest (13.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (27 tests); quietest: 23:00 (1)
- Median RTT: best at 07:00 (12.0 ms), worst at 11:00 (25.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 27 | 21.7 | 9.5 | 0.0000 |
| Tuesday | 42 | 21.2 | 9.5 | 0.0987 |
| Wednesday | 47 | 21.4 | 9.5 | 0.0899 |
| Thursday | 34 | 21.9 | 13.8 | 0.0002 |
| Friday | 17 | 20.3 | 15.2 | 0.0039 |
| Saturday | 9 | 14.5 | 9.5 | 0.0005 |
| Sunday | 10 | 13.9 | 9.5 | 0.0000 |

- Tests/day: mean=7, min=2, max=18
- IPs/day: mean=2

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

There is a pronounced diurnal RTT swing of **33.8 ms** between the best hour (23:00, 9.6 ms) and the worst (15:00, 43.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (33 tests); quietest: 23:00 (1)
- Median RTT: best at 23:00 (9.6 ms), worst at 15:00 (43.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 22 | 21.8 | 56.5 | 0.1005 |
| Tuesday | 31 | 22.1 | 19.3 | 0.0789 |
| Wednesday | 46 | 24.7 | 23.6 | 0.0987 |
| Thursday | 54 | 40.7 | 2.2 | 0.1418 |
| Friday | 24 | 21.3 | 63.1 | 0.0928 |
| Saturday | 4 | 12.4 | 64.9 | 0.0883 |
| Sunday | 4 | 9.6 | 62.2 | 0.0933 |

- Tests/day: mean=8, min=2, max=34
- IPs/day: mean=3

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

There is a pronounced diurnal RTT swing of **35.2 ms** between the best hour (07:00, 10.1 ms) and the worst (09:00, 45.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **13:00** (37 tests); quietest: 01:00 (1)
- Median RTT: best at 07:00 (10.1 ms), worst at 09:00 (45.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 43 | 45.1 | 2.2 | 0.1211 |
| Tuesday | 39 | 13.6 | 35.8 | 0.0588 |
| Wednesday | 50 | 22.5 | 28.7 | 0.0979 |
| Thursday | 32 | 20.7 | 66.0 | 0.0030 |
| Friday | 42 | 19.6 | 124.1 | 0.0053 |
| Saturday | 6 | 13.9 | 49.3 | 0.0593 |
| Sunday | 7 | 21.3 | 30.7 | 0.0013 |

- Tests/day: mean=8, min=1, max=31
- IPs/day: mean=3

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

There is a pronounced diurnal RTT swing of **53.5 ms** between the best hour (00:00, 12.8 ms) and the worst (07:00, 66.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (28 tests); quietest: 07:00 (1)
- Median RTT: best at 00:00 (12.8 ms), worst at 07:00 (66.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 29 | 23.6 | 55.1 | 0.0106 |
| Tuesday | 27 | 19.9 | 32.2 | 0.0407 |
| Wednesday | 42 | 24.3 | 40.8 | 0.0054 |
| Thursday | 42 | 23.7 | 40.0 | 0.0399 |
| Friday | 27 | 18.9 | 62.5 | 0.0014 |
| Saturday | 18 | 34.8 | 17.3 | 0.0000 |
| Sunday | 13 | 25.0 | 41.9 | 0.0795 |

- Tests/day: mean=7, min=1, max=17
- IPs/day: mean=2

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

RTT variation across the day is modest (12.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (50 tests); quietest: 00:00 (2)
- Median RTT: best at 15:00 (13.5 ms), worst at 16:00 (25.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 83 | 20.1 | 58.5 | 0.0177 |
| Tuesday | 48 | 20.0 | 56.0 | 0.0112 |
| Wednesday | 52 | 20.5 | 63.3 | 0.0167 |
| Thursday | 52 | 21.9 | 45.2 | 0.0184 |
| Friday | 27 | 20.1 | 309.4 | 0.0045 |
| Saturday | 35 | 19.7 | 56.8 | 0.0226 |
| Sunday | 27 | 19.1 | 67.3 | 0.0436 |

- Tests/day: mean=10, min=1, max=26
- IPs/day: mean=4

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

There is a pronounced diurnal RTT swing of **37.4 ms** between the best hour (13:00, 11.7 ms) and the worst (19:00, 49.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (39 tests); quietest: 03:00 (1)
- Median RTT: best at 13:00 (11.7 ms), worst at 19:00 (49.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 37 | 19.4 | 39.3 | 0.0638 |
| Tuesday | 67 | 19.3 | 29.3 | 0.0259 |
| Wednesday | 48 | 20.9 | 51.8 | 0.0048 |
| Thursday | 70 | 20.5 | 52.5 | 0.0765 |
| Friday | 46 | 21.8 | 32.3 | 0.0476 |
| Saturday | 18 | 19.4 | 213.6 | 0.0053 |
| Sunday | 23 | 19.6 | 57.8 | 0.0598 |

- Tests/day: mean=10, min=1, max=25
- IPs/day: mean=4

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

There is a pronounced diurnal RTT swing of **30.1 ms** between the best hour (13:00, 17.7 ms) and the worst (06:00, 47.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (25 tests); quietest: 02:00 (1)
- Median RTT: best at 13:00 (17.7 ms), worst at 06:00 (47.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 42 | 23.3 | 40.7 | 0.0578 |
| Tuesday | 32 | 31.0 | 12.0 | 0.0093 |
| Wednesday | 34 | 23.1 | 21.8 | 0.0702 |
| Thursday | 51 | 22.5 | 36.5 | 0.0406 |
| Friday | 38 | 22.9 | 35.8 | 0.0036 |
| Saturday | 15 | 18.5 | 36.5 | 0.0030 |
| Sunday | 12 | 21.3 | 66.4 | 0.0045 |

- Tests/day: mean=8, min=1, max=18
- IPs/day: mean=4

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Maseru)._

There is a pronounced diurnal RTT swing of **36.0 ms** between the best hour (06:00, 12.3 ms) and the worst (19:00, 48.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (38 tests); quietest: 01:00 (1)
- Median RTT: best at 06:00 (12.3 ms), worst at 19:00 (48.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 69 | 21.4 | 35.6 | 0.0100 |
| Tuesday | 42 | 22.4 | 61.7 | 0.0130 |
| Wednesday | 42 | 22.9 | 48.8 | 0.0215 |
| Thursday | 39 | 22.7 | 58.1 | 0.0085 |
| Friday | 44 | 21.4 | 47.7 | 0.0053 |
| Saturday | 22 | 21.9 | 27.3 | 0.0089 |
| Sunday | 17 | 20.2 | 57.2 | 0.0148 |

- Tests/day: mean=9, min=1, max=26
- IPs/day: mean=4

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

Reachability is low at 3.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 3.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 0.0% | 30 |
| jnb02 | 33.3% | 3 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.03, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.03 | 1.03 | 30 |
| jnb02 | 1.03 | 1.03 | 3 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 12 / 33 measurements have a reverse traceroute (36.4%)

### January 2026

Reachability is low at 64.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 61.9% | 181 |
| jnb02 | 76.9% | 26 |
| mpm02 | 100.0% | 3 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.04, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.03 | 1.03 | 181 |
| jnb02 | 1.04 | 1.03 | 26 |
| mpm02 | 1.32 | 1.32 | 3 |

Path stability is high: 93.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 32
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 93.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 31 / 210 measurements have a reverse traceroute (14.8%)

### February 2026

Reachability stands at 93.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 96.2% | 158 |
| jnb02 | 78.3% | 23 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.03, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.03 | 1.03 | 158 |
| jnb02 | 1.03 | 1.03 | 23 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 27
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 181 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability stands at 78.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 78.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 79.7% | 251 |
| jnb02 | 16.7% | 6 |
| mpm02 | 100.0% | 1 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.26, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.27 | 1.03 | 251 |
| jnb02 | 1.03 | 1.03 | 6 |
| mpm02 | 1.32 | 1.32 | 1 |

Path stability is high: 93.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 32
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 93.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 258 measurements have a reverse traceroute (2.3%)

### April 2026

Reachability is low at 74.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 74.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 74.7% | 182 |
| jnb02 | 75.0% | 4 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.65$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.65, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.66 | 1.03 | 182 |
| jnb02 | 1.03 | 1.03 | 4 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 27
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 37 / 186 measurements have a reverse traceroute (19.9%)

### May 2026

Reachability is low at 56.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 56.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 57.6% | 151 |
| jnb02 | 52.9% | 34 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.68$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.68, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.83 | 1.03 | 151 |
| jnb02 | 1.03 | 1.03 | 34 |

Path stability is high: 92.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 25
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 35 / 185 measurements have a reverse traceroute (18.9%)

### June 2026

Reachability is low at 63.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 63.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 66.1% | 186 |
| jnb02 | 64.0% | 25 |
| mpm02 | 0.0% | 8 |

The median detour ratio $\rho = 1.08$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 23.78$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=23.78, median=1.08
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 25.19 | 6.25 | 186 |
| jnb02 | 19.46 | 1.03 | 25 |
| mpm02 | 4.49 | 1.09 | 8 |

Path stability is high: 90.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 31
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 24 / 219 measurements have a reverse traceroute (11.0%)

### July 2026

Reachability is low at 60.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 63.0% | 162 |
| jnb02 | 100.0% | 2 |
| jnb03 | 39.3% | 28 |
| mpm02 | 66.7% | 6 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 21.77$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=21.77, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 23.52 | 1.03 | 162 |
| jnb02 | 1.03 | 1.03 | 2 |
| jnb03 | 10.84 | 1.03 | 28 |
| mpm02 | 32.54 | 1.30 | 6 |

Path stability is high: 83.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 24
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 25 / 198 measurements have a reverse traceroute (12.6%)

### August 2026

Reachability stands at 89.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 92.4% | 276 |
| jnb03 | 76.9% | 39 |
| mpm02 | 66.7% | 9 |

The median detour ratio $\rho = 1.04$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.51, median=1.04
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.20 | 1.04 | 276 |
| jnb03 | 1.21 | 1.12 | 39 |
| mpm02 | 12.30 | 1.34 | 9 |

Path stability is high: 95.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 42
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 55 / 324 measurements have a reverse traceroute (17.0%)

### September 2026

Reachability is low at 60.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 63.2% | 250 |
| jnb03 | 43.5% | 46 |
| mpm02 | 61.5% | 13 |

The median detour ratio $\rho = 1.12$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 7.80$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.80, median=1.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 6.00 | 1.12 | 250 |
| jnb03 | 15.85 | 1.04 | 46 |
| mpm02 | 13.90 | 1.75 | 13 |

Path stability is high: 83.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 31
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 83.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 84 / 309 measurements have a reverse traceroute (27.2%)

### October 2026

Reachability is low at 40.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 40.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 39.5% | 190 |
| jnb03 | 41.4% | 29 |
| mpm02 | 60.0% | 5 |

The median detour ratio $\rho = 1.08$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 18.33$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=18.33, median=1.08
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 18.88 | 1.05 | 190 |
| jnb03 | 14.92 | 1.04 | 29 |
| mpm02 | 17.53 | 1.98 | 5 |

Path stability is high: 85.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 27
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 85.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 56 / 224 measurements have a reverse traceroute (25.0%)

### November 2026

Reachability stands at 91.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 91.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 80.0% | 5 |
| dfw02 | 100.0% | 2 |
| dfw03 | 0.0% | 1 |
| dfw15830 | 0.0% | 1 |
| jnb01 | 93.9% | 228 |
| jnb03 | 80.6% | 36 |
| mpm02 | 100.0% | 2 |

The median detour ratio $\rho = 1.12$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.36$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.36, median=1.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.30 | 3.66 | 5 |
| dfw02 | 1.56 | 1.56 | 2 |
| dfw03 | 1.29 | 1.29 | 1 |
| dfw15830 | 1.58 | 1.58 | 1 |
| jnb01 | 1.76 | 1.12 | 228 |
| jnb03 | 6.11 | 1.89 | 36 |
| mpm02 | 3.10 | 3.10 | 2 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 35
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 73 / 275 measurements have a reverse traceroute (26.5%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### December 2025

The single largest RTT contributor is **AS30844**, adding a mean of **8.6 ms** per traceroute (65.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) | 8.6 | 7.3 | 65.5% | 31 |
| [AS2018](https://asrank.caida.org/asns/2018) | 4.1 | 1.7 | 29.6% | 30 |
| [AS15169](https://asrank.caida.org/asns/15169) | 12.3 | 10.0 | 100.9% | 3 |
| [AS33567](https://asrank.caida.org/asns/33567) | 7.8 | 7.8 | 63.3% | 1 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.0 | 0.0 | 0.0% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 2.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.3 | 0.6 | 186 |
| LS | 2.6 | 0.0 | 3 |

### January 2026

The single largest RTT contributor is **AS2018**, adding a mean of **7.6 ms** per traceroute (57.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.6 | 2.2 | 57.1% | 181 |
| [AS37662](https://asrank.caida.org/asns/37662) | 12.3 | 10.8 | 84.9% | 135 |
| [AS33567](https://asrank.caida.org/asns/33567) | 192.3 | 196.2 | 1428.1% | 135 |
| [AS30844](https://asrank.caida.org/asns/30844) | 7.8 | 7.4 | 67.3% | 72 |
| [AS15169](https://asrank.caida.org/asns/15169) | 11.9 | 11.8 | 81.2% | 26 |
| [AS36994](https://asrank.caida.org/asns/36994) | 11.3 | 7.3 | 40.7% | 3 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.0 | 8.5% | 3 |

By country, **ZA** contributes the most to RTT with a mean of 3.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.8 | 0.6 | 1,041 |
| LS | 64.1 | 5.1 | 405 |
| MZ | 2.1 | 2.0 | 3 |

### February 2026

The single largest RTT contributor is **AS33567**, adding a mean of **159.8 ms** per traceroute (1226.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS33567](https://asrank.caida.org/asns/33567) | 159.8 | 158.5 | 1226.8% | 167 |
| [AS37662](https://asrank.caida.org/asns/37662) | 10.1 | 8.3 | 63.5% | 165 |
| [AS2018](https://asrank.caida.org/asns/2018) | 5.3 | 1.5 | 35.7% | 155 |
| [AS37187](https://asrank.caida.org/asns/37187) | 12.9 | 10.9 | 91.7% | 47 |
| [AS15169](https://asrank.caida.org/asns/15169) | 15.8 | 13.0 | 113.5% | 23 |
| [AS23058](https://asrank.caida.org/asns/23058) | 0.8 | 0.0 | 3.1% | 8 |

By country, **ZA** contributes the most to RTT with a mean of 4.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.2 | 0.8 | 822 |
| LS | 53.3 | 2.4 | 501 |

### March 2026

The single largest RTT contributor is **AS2018**, adding a mean of **9.2 ms** per traceroute (51.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 9.2 | 2.5 | 51.1% | 251 |
| [AS37187](https://asrank.caida.org/asns/37187) | 12.1 | 10.4 | 83.7% | 220 |
| [AS33567](https://asrank.caida.org/asns/33567) | 130.5 | 15.9 | 1033.2% | 202 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.5 | 0.0 | 2.5% | 184 |
| [AS23058](https://asrank.caida.org/asns/23058) | 0.1 | 0.0 | 0.7% | 40 |
| [AS15169](https://asrank.caida.org/asns/15169) | 17.6 | 10.5 | 103.8% | 6 |
| [AS36994](https://asrank.caida.org/asns/36994) | 5.0 | 3.7 | 17.1% | 6 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 6.5% | 1 |

By country, **ZA** contributes the most to RTT with a mean of 4.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.2 | 0.6 | 1,230 |
| LS | 43.5 | 0.0 | 606 |
| MZ | 2.2 | 2.2 | 1 |

### April 2026

The single largest RTT contributor is **AS2018**, adding a mean of **10.7 ms** per traceroute (61.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 10.7 | 2.7 | 61.2% | 182 |
| [AS23058](https://asrank.caida.org/asns/23058) | 0.1 | 0.0 | 0.6% | 162 |
| [AS37187](https://asrank.caida.org/asns/37187) | 12.8 | 10.6 | 80.4% | 159 |
| [AS33567](https://asrank.caida.org/asns/33567) | 113.8 | 15.9 | 820.8% | 139 |
| [AS15169](https://asrank.caida.org/asns/15169) | 14.9 | 12.0 | 110.2% | 4 |

By country, **ZA** contributes the most to RTT with a mean of 4.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.5 | 0.6 | 891 |
| LS | 37.9 | 2.5 | 417 |

### May 2026

The single largest RTT contributor is **AS2018**, adding a mean of **10.1 ms** per traceroute (39.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 10.1 | 4.2 | 39.6% | 151 |
| [AS37187](https://asrank.caida.org/asns/37187) | 14.0 | 10.7 | 78.9% | 114 |
| [AS33567](https://asrank.caida.org/asns/33567) | 149.6 | 128.1 | 1137.8% | 105 |
| [AS23058](https://asrank.caida.org/asns/23058) | 0.2 | 0.0 | 0.9% | 91 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.4 | 0.0 | 1.4% | 47 |
| [AS15169](https://asrank.caida.org/asns/15169) | 18.1 | 21.5 | 107.5% | 34 |
| [AS36994](https://asrank.caida.org/asns/36994) | 24.0 | 23.7 | 53.0% | 7 |

By country, **ZA** contributes the most to RTT with a mean of 5.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 5.1 | 0.8 | 771 |
| LS | 53.1 | 3.3 | 296 |

### June 2026

The single largest RTT contributor is **AS2018**, adding a mean of **13.2 ms** per traceroute (43.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 13.2 | 6.1 | 43.9% | 186 |
| [AS33567](https://asrank.caida.org/asns/33567) | 141.1 | 34.8 | 1074.0% | 89 |
| [AS37187](https://asrank.caida.org/asns/37187) | 11.9 | 10.4 | 87.1% | 86 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.1 | 0.0 | 0.5% | 59 |
| [AS14593](https://asrank.caida.org/asns/14593) | 910.6 | 0.4 | 4094.7% | 50 |
| [AS23058](https://asrank.caida.org/asns/23058) | 0.0 | 0.0 | 0.2% | 39 |
| [AS15169](https://asrank.caida.org/asns/15169) | 31.1 | 22.2 | 97.3% | 25 |
| [AS36994](https://asrank.caida.org/asns/36994) | 1.7 | 0.0 | 5.9% | 9 |
| [AS37223](https://asrank.caida.org/asns/37223) | 21.0 | 2.2 | 13.4% | 8 |
| [AS3356](https://asrank.caida.org/asns/3356) | 24.9 | 24.9 | 12.6% | 2 |

By country, **ZA** contributes the most to RTT with a mean of 54.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 54.9 | 0.7 | 901 |
| LS | 49.3 | 3.3 | 255 |
| US | 0.0 | 0.0 | 80 |
| MZ | 21.0 | 2.2 | 8 |
| ES | 78.9 | 79.3 | 4 |
| FR | 12.5 | 12.1 | 4 |
| DE | 14.1 | 14.1 | 2 |

### July 2026

The single largest RTT contributor is **AS2018**, adding a mean of **12.5 ms** per traceroute (42.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 12.5 | 7.1 | 42.1% | 162 |
| [AS33567](https://asrank.caida.org/asns/33567) | 143.4 | 40.5 | 1023.6% | 75 |
| [AS37187](https://asrank.caida.org/asns/37187) | 13.7 | 10.5 | 89.2% | 65 |
| [AS23058](https://asrank.caida.org/asns/23058) | 0.3 | 0.0 | 1.3% | 50 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1033.7 | 0.3 | 4620.6% | 44 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1316.9 | 10.4 | 6311.2% | 30 |
| [AS37662](https://asrank.caida.org/asns/37662) | 0.6 | 0.0 | 0.6% | 27 |
| [AS36994](https://asrank.caida.org/asns/36994) | 17.6 | 19.6 | 33.6% | 14 |
| [AS30844](https://asrank.caida.org/asns/30844) | 14.0 | 8.2 | 79.1% | 7 |
| [AS37223](https://asrank.caida.org/asns/37223) | 53.0 | 2.6 | 29.0% | 6 |

By country, **ZA** contributes the most to RTT with a mean of 109.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 109.0 | 0.7 | 810 |
| LS | 54.6 | 2.2 | 197 |
| US | 0.0 | 0.0 | 78 |
| MZ | 31.8 | 2.0 | 10 |
| DE | 16.4 | 16.0 | 5 |
| KE | 0.5 | 0.5 | 2 |
| PT | 0.1 | 0.1 | 2 |
| FR | 22.7 | 22.7 | 1 |

### August 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.6 ms** per traceroute (23.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.6 | 1.1 | 23.6% | 276 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1468.9 | 0.4 | 6889.2% | 121 |
| [AS37057](https://asrank.caida.org/asns/37057) | 6.9 | 6.2 | 17.9% | 89 |
| [AS33567](https://asrank.caida.org/asns/33567) | 175.8 | 96.8 | 1364.1% | 81 |
| [AS23058](https://asrank.caida.org/asns/23058) | 15.5 | 10.4 | 97.2% | 81 |
| [AS37187](https://asrank.caida.org/asns/37187) | 0.9 | 0.0 | 4.8% | 74 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1.4 | 1.4 | 6.5% | 28 |
| [AS30844](https://asrank.caida.org/asns/30844) | 14.8 | 8.4 | 106.5% | 23 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.4 | 0.5 | 3.4% | 21 |
| [AS36994](https://asrank.caida.org/asns/36994) | 33.4 | 6.5 | 27.4% | 17 |

By country, **ZA** contributes the most to RTT with a mean of 92.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 92.3 | 0.8 | 1,037 |
| LS | 60.1 | 4.1 | 237 |
| DE | 85.2 | 84.3 | 6 |
| FR | 8.8 | 9.6 | 3 |
| PT | 24.8 | 25.2 | 3 |

### September 2026

The single largest RTT contributor is **AS2018**, adding a mean of **8.1 ms** per traceroute (46.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 8.1 | 3.0 | 46.0% | 250 |
| [AS33567](https://asrank.caida.org/asns/33567) | 101.4 | 7.7 | 841.0% | 93 |
| [AS23058](https://asrank.caida.org/asns/23058) | 7.2 | 7.9 | 55.5% | 93 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4291.2 | 0.4 | 18708.4% | 74 |
| [AS37057](https://asrank.caida.org/asns/37057) | 0.9 | 0.5 | 2.5% | 55 |
| [AS37187](https://asrank.caida.org/asns/37187) | 0.8 | 0.0 | 3.9% | 45 |
| [AS37662](https://asrank.caida.org/asns/37662) | 8.5 | 8.9 | 70.7% | 43 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2729.0 | 1.9 | 5112.9% | 40 |
| [AS33767](https://asrank.caida.org/asns/33767) | 191.7 | 161.7 | 1697.9% | 37 |
| [AS327999](https://asrank.caida.org/asns/327999) | 0.0 | 0.0 | 0.0% | 37 |

By country, **ZA** contributes the most to RTT with a mean of 303.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 303.4 | 0.8 | 1,083 |
| LS | 57.0 | 0.9 | 290 |
| US | 1293.0 | 0.0 | 27 |
| MZ | 22.7 | 1.4 | 7 |
| ES | 79.2 | 81.9 | 4 |
| FR | 2.8 | 0.5 | 4 |
| DE | 100.0 | 100.0 | 2 |
| SG | 0.0 | 0.0 | 2 |

### October 2026

The single largest RTT contributor is **AS2018**, adding a mean of **8.3 ms** per traceroute (38.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 8.3 | 2.5 | 38.4% | 189 |
| [AS14593](https://asrank.caida.org/asns/14593) | 8834.7 | 4.9 | 44923.0% | 44 |
| [AS23058](https://asrank.caida.org/asns/23058) | 4.8 | 0.0 | 38.2% | 43 |
| [AS33567](https://asrank.caida.org/asns/33567) | 105.8 | 11.0 | 736.4% | 43 |
| [AS33767](https://asrank.caida.org/asns/33767) | 24.5 | 0.0 | 244.9% | 36 |
| [AS37662](https://asrank.caida.org/asns/37662) | 9.5 | 10.4 | 66.6% | 35 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1296.2 | 11.8 | 6501.8% | 28 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.2 | 1.4 | 11.5% | 14 |
| [AS30844](https://asrank.caida.org/asns/30844) | 7.5 | 8.2 | 62.3% | 10 |
| [AS37223](https://asrank.caida.org/asns/37223) | 39.3 | 1.3 | 20.7% | 4 |

By country, **ZA** contributes the most to RTT with a mean of 506.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 506.0 | 0.6 | 844 |
| LS | 41.2 | 0.9 | 132 |
| US | 2.4 | 0.0 | 43 |
| MZ | 26.2 | 1.3 | 6 |
| ES | 76.9 | 76.0 | 4 |
| FR | 6.9 | 6.7 | 4 |
| DE | 43.6 | 43.6 | 1 |

### November 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.5 ms** per traceroute (25.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.5 | 1.2 | 25.7% | 233 |
| [AS23058](https://asrank.caida.org/asns/23058) | 15.0 | 11.3 | 83.5% | 94 |
| [AS33567](https://asrank.caida.org/asns/33567) | 2.3 | 1.2 | 11.8% | 94 |
| [AS33767](https://asrank.caida.org/asns/33767) | 163.3 | 111.1 | 1078.6% | 93 |
| [AS14593](https://asrank.caida.org/asns/14593) | 11824.6 | 207.9 | 55462.3% | 86 |
| [AS37662](https://asrank.caida.org/asns/37662) | 5.2 | 0.1 | 3.3% | 81 |
| [AS37057](https://asrank.caida.org/asns/37057) | 2.1 | 0.6 | 5.0% | 72 |
| [AS15169](https://asrank.caida.org/asns/15169) | 31.1 | 1.6 | 36.6% | 20 |
| [AS30844](https://asrank.caida.org/asns/30844) | 30.9 | 9.9 | 87.0% | 11 |
| [AS36994](https://asrank.caida.org/asns/36994) | 3.9 | 1.2 | 14.8% | 11 |

By country, **ZA** contributes the most to RTT with a mean of 955.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 955.3 | 0.7 | 992 |
| LS | 52.0 | 0.7 | 296 |
| GB | 33.3 | 0.5 | 18 |
| US | 19.7 | 0.6 | 14 |
| PT | 2.8 | 1.0 | 6 |
| ES | 1.2 | 1.2 | 1 |
| BE | 101.2 | 101.2 | 1 |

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

