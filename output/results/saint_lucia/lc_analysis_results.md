# Saint Lucia School Traceroute Analysis Results

**Country:** Saint Lucia (LC)  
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
| School measurements | 128 | 337 | 436 | 785 | 1,237 | 893 | 764 | 256 | 87 | 261 | 140 | 21 | 137 | 183 | 22 | 14 | 133 | 128 | 72 | 123 | 204 | 228 | 247 |
| …with a usable traceroute | 128 (100.0%) | 337 (100.0%) | 436 (100.0%) | 785 (100.0%) | 1,237 (100.0%) | 893 (100.0%) | 764 (100.0%) | 256 (100.0%) | 87 (100.0%) | 261 (100.0%) | 140 (100.0%) | 21 (100.0%) | 137 (100.0%) | 183 (100.0%) | 22 (100.0%) | 14 (100.0%) | 133 (100.0%) | 128 (100.0%) | 72 (100.0%) | 123 (100.0%) | 204 (100.0%) | 228 (100.0%) | 247 (100.0%) |
| Total rows | 128 | 337 | 436 | 785 | 1,237 | 893 | 764 | 256 | 87 | 261 | 140 | 21 | 137 | 183 | 22 | 14 | 133 | 128 | 72 | 123 | 204 | 228 | 247 |
| Unique school IPs | 10 | 14 | 14 | 14 | 14 | 16 | 13 | 10 | 13 | 15 | 15 | 8 | 15 | 15 | 9 | 7 | 16 | 24 | 16 | 19 | 29 | 25 | 28 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 3 | 3 | 20 | 27 | 37 |
| …not run by the Giga Meter app | 128 | 337 | 436 | 785 | 1,237 | 893 | 764 | 256 | 87 | 261 | 140 | 21 | 89 | 123 | 12 | 8 | 82 | 80 | 49 | 111 | 120 | 92 | 115 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-03 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-30 | 2025-06-02 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-02 to 2025-11-25 | 2025-12-03 to 2025-12-26 | 2026-01-04 to 2026-01-30 | 2026-02-02 to 2026-02-27 | 2026-03-02 to 2026-03-03 | 2026-04-29 to 2026-04-30 | 2026-05-09 to 2026-05-29 | 2026-06-01 to 2026-06-29 | 2026-07-01 to 2026-07-30 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-30 | 2026-11-02 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bog02 | 59 | 163 | 225 | 326 | 607 | 435 | 334 | 146 | 41 | 112 | 62 | 8 | 67 | 90 | 11 | 4 | 43 | 34 | 5 | 61 | 86 | 98 | 110 | 46.1% | 48.4% | 51.6% | 41.5% | 49.1% | 48.7% | 43.7% | 57.0% | 47.1% | 42.9% | 44.3% | 38.1% | 48.9% | 49.2% | 50.0% | 28.6% | 32.3% | 26.6% | 6.9% | 49.6% | 42.2% | 43.0% | 44.5% |
| bog05 | 69 | 174 | 197 | 409 | 597 | 426 | 362 | 105 | 39 | 129 | 62 | 12 | 60 | 83 | 7 | 10 | 78 | 84 | 54 | 55 | 99 | 113 | 111 | 53.9% | 51.6% | 45.2% | 52.1% | 48.3% | 47.7% | 47.4% | 41.0% | 44.8% | 49.4% | 44.3% | 57.1% | 43.8% | 45.4% | 31.8% | 71.4% | 58.6% | 65.6% | 75.0% | 44.7% | 48.5% | 49.6% | 44.9% |
| bvb1916 | -- | -- | 14 | 50 | 33 | 32 | 68 | 5 | 7 | 20 | 16 | 1 | 10 | 10 | 4 | -- | 12 | 10 | 12 | 7 | 19 | 17 | 26 | 0.0% | 0.0% | 3.2% | 6.4% | 2.7% | 3.6% | 8.9% | 2.0% | 8.0% | 7.7% | 11.4% | 4.8% | 7.3% | 5.5% | 18.2% | 0.0% | 9.0% | 7.8% | 16.7% | 5.7% | 9.3% | 7.5% | 10.5% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 128 | 10 | 337 | 14 | 436 | 14 | 785 | 14 | 1,237 | 14 | 872 | 14 | 749 | 12 | 234 | 9 | 85 | 12 | 252 | 14 | 134 | 14 | 16 | 7 | 132 | 14 | 182 | 14 | 22 | 9 | 14 | 7 | 129 | 14 | 128 | 24 | 65 | 14 | 101 | 16 | 196 | 27 | 224 | 24 | 212 | 26 |
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 21 | 2 | 15 | 1 | 22 | 1 | 2 | 1 | 9 | 1 | 6 | 1 | 5 | 1 | 5 | 1 | 1 | 1 | -- | -- | -- | -- | 4 | 2 | -- | -- | 7 | 2 | 22 | 3 | 8 | 2 | 4 | 1 | 35 | 2 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 128 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 128 |
| AS-city | 11 | 11 | 128 |
- IXP nodes in AS-city graph: **0**

### February 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 337 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 337 |
| AS-city | 12 | 14 | 337 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 7 autonomous systems connected by 7 observed edges, built from 436 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 7 | 436 |
| AS-city | 17 | 20 | 436 |
- IXP nodes in AS-city graph: **0**

### April 2025

The AS-level graph for this period contains 8 autonomous systems connected by 9 observed edges, built from 785 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 9 | 785 |
| AS-city | 18 | 22 | 785 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 7 autonomous systems connected by 7 observed edges, built from 1,237 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 7 | 1,237 |
| AS-city | 20 | 29 | 1,237 |
- IXP nodes in AS-city graph: **0**

### June 2025

The AS-level graph for this period contains 11 autonomous systems connected by 13 observed edges, built from 893 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 13 | 893 |
| AS-city | 30 | 42 | 893 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 10 autonomous systems connected by 13 observed edges, built from 764 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 13 | 764 |
| AS-city | 24 | 36 | 764 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 256 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 256 |
| AS-city | 25 | 38 | 256 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 11 autonomous systems connected by 14 observed edges, built from 87 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 14 | 87 |
| AS-city | 21 | 25 | 87 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 10 autonomous systems connected by 13 observed edges, built from 260 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 13 | 260 |
| AS-city | 25 | 37 | 261 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 10 autonomous systems connected by 11 observed edges, built from 140 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 11 | 140 |
| AS-city | 21 | 27 | 140 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 10 autonomous systems connected by 11 observed edges, built from 19 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 11 | 19 |
| AS-city | 21 | 25 | 21 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 10 autonomous systems connected by 12 observed edges, built from 137 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 12 | 137 |
| AS-city | 41 | 60 | 137 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 183 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 183 |
| AS-city | 32 | 45 | 183 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 7 autonomous systems connected by 7 observed edges, built from 22 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 7 | 22 |
| AS-city | 16 | 19 | 22 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 14 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 14 |
| AS-city | 10 | 9 | 14 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 10 autonomous systems connected by 14 observed edges, built from 133 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 14 | 133 |
| AS-city | 23 | 32 | 133 |
- IXP nodes in AS-city graph: **0**

### June 2026

The AS-level graph for this period contains 7 autonomous systems connected by 8 observed edges, built from 128 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 8 | 128 |
| AS-city | 20 | 25 | 128 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 10 autonomous systems connected by 14 observed edges, built from 72 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 14 | 72 |
| AS-city | 34 | 49 | 72 |
- IXP nodes in AS-city graph: **0**

### August 2026

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 120 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 120 |
| AS-city | 24 | 34 | 123 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 204 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 204 |
| AS-city | 21 | 28 | 204 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 8 autonomous systems connected by 8 observed edges, built from 228 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 8 | 228 |
| AS-city | 18 | 21 | 228 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 241 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 241 |
| AS-city | 20 | 26 | 247 |
- IXP nodes in AS-city graph: **0**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **6.9 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 10,628 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.9 / 6.0 | 6.9 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 10628.1 / 7459.2 | 10628.1 / 7459.2 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 10,091 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 6.0 | 7.0 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 10091.4 / 7459.2 | 10091.4 / 7459.2 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 8,302 km (median 7,464 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 8301.9 / 7464.2 | 8301.9 / 7464.2 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 8,158 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 6.0 | 7.1 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 8157.9 / 7459.2 | 8157.9 / 7459.2 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 8,641 km (median 7,472 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 8640.5 / 7471.8 | 8640.5 / 7471.8 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 10,445 km (median 7,501 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 10444.8 / 7501.3 | 10444.8 / 7501.3 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 13,455 km (median 15,248 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 8.0 | 7.6 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 13454.6 / 15247.9 | 13454.6 / 15247.9 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **7.5 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 13,358 km (median 7,472 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.5 / 8.0 | 7.5 / 8.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 13357.8 / 7472.0 | 13357.8 / 7472.0 |
| **Countries Traversed** | 2.6 / 2.5 | 2.6 / 2.5 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 13,141 km (median 10,320 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 13140.9 / 10319.5 | 13140.9 / 10319.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 11,937 km (median 7,467 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 11936.5 / 7466.5 | 11936.5 / 7466.5 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 12,833 km (median 7,470 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 8.0 | 7.7 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 12833.2 / 7469.6 | 12833.2 / 7469.6 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 12,333 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 7.0 | 7.1 / 7.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 12333.0 / 7458.6 | 12333.0 / 7458.6 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 8,504 km (median 7,499 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 8503.6 / 7499.0 | 8503.6 / 7499.0 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 7,895 km (median 7,469 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 7894.9 / 7469.0 | 7894.9 / 7469.0 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 8,869 km (median 7,479 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 8.0 | 8.0 / 8.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 8869.3 / 7479.2 | 8869.3 / 7479.2 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **6.6 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 7,462 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.6 / 6.0 | 6.6 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 7461.7 / 7458.6 | 7461.7 / 7458.6 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 8,155 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 6.0 | 7.3 / 6.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 8155.4 / 7458.6 | 8155.4 / 7458.6 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 7,600 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 6.0 | 7.1 / 6.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 7600.3 / 7458.6 | 7600.3 / 7458.6 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **7.8 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 8,581 km (median 7,459 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.8 / 6.0 | 7.8 / 6.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 8580.8 / 7458.6 | 8580.8 / 7458.6 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 5,734 km (median 4,895 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 9.0 | 8.5 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 5733.9 / 4895.4 | 5733.9 / 4895.4 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **7.8 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,561 km (median 4,866 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.8 / 8.0 | 7.8 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5561.5 / 4865.6 | 5561.5 / 4865.6 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **7.1 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 5,457 km (median 4,890 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.1 / 8.0 | 7.1 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 5457.4 / 4889.6 | 5457.4 / 4889.6 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 5,544 km (median 4,896 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 9.0 | 8.5 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 5544.1 / 4895.9 | 5544.1 / 4895.9 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 128 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 128)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 59 |
| bog05 | 0.0% | 0.00 | 69 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 128 | -- |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 337 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 337)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 163 |
| bog05 | 0.0% | 0.00 | 174 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 337 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 436 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 436)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 225 |
| bog05 | 0.0% | 0.00 | 197 |
| bvb1916 | 0.0% | 0.00 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 436 | -- |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 785 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 785)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 326 |
| bog05 | 0.0% | 0.00 | 409 |
| bvb1916 | 0.0% | 0.00 | 50 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 785 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,237 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,237)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 607 |
| bog05 | 0.0% | 0.00 | 597 |
| bvb1916 | 0.0% | 0.00 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 1,237 | -- |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 893 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 893)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 435 |
| bog05 | 0.0% | 0.00 | 426 |
| bvb1916 | 0.0% | 0.00 | 32 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 21 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 872 | -- |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 764 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 764)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 334 |
| bog05 | 0.0% | 0.00 | 362 |
| bvb1916 | 0.0% | 0.00 | 68 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 15 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 749 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 256 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 256)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 146 |
| bog05 | 0.0% | 0.00 | 105 |
| bvb1916 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 22 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 234 | -- |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 87 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 87)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 41 |
| bog05 | 0.0% | 0.00 | 39 |
| bvb1916 | 0.0% | 0.00 | 7 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 2 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 85 | -- |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 261 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 261)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 112 |
| bog05 | 0.0% | 0.00 | 129 |
| bvb1916 | 0.0% | 0.00 | 20 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 9 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 252 | -- |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 140 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 140)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 62 |
| bog05 | 0.0% | 0.00 | 62 |
| bvb1916 | 0.0% | 0.00 | 16 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 6 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 134 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 21 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 21)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 8 |
| bog05 | 0.0% | 0.00 | 12 |
| bvb1916 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 5 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 16 | -- |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 137 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 137)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 67 |
| bog05 | 0.0% | 0.00 | 60 |
| bvb1916 | 0.0% | 0.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 5 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 132 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 183 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 183)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 90 |
| bog05 | 0.0% | 0.00 | 83 |
| bvb1916 | 0.0% | 0.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 1 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 182 | -- |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 22 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 22)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 11 |
| bog05 | 0.0% | 0.00 | 7 |
| bvb1916 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 22 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 14 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 14)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 4 |
| bog05 | 0.0% | 0.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 14 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 133 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 133)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 43 |
| bog05 | 0.0% | 0.00 | 78 |
| bvb1916 | 0.0% | 0.00 | 12 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 4 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 129 | -- |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 128 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 128)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 34 |
| bog05 | 0.0% | 0.00 | 84 |
| bvb1916 | 0.0% | 0.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 128 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 72 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 72)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 5 |
| bog05 | 0.0% | 0.00 | 54 |
| bvb1916 | 0.0% | 0.00 | 12 |
| mia02 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 7 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 65 | -- |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 123 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 123)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 61 |
| bog05 | 0.0% | 0.00 | 55 |
| bvb1916 | 0.0% | 0.00 | 7 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 22 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 101 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 204 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 204)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 86 |
| bog05 | 0.0% | 0.00 | 99 |
| bvb1916 | 0.0% | 0.00 | 19 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 8 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 196 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 228 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 228)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 98 |
| bog05 | 0.0% | 0.00 | 113 |
| bvb1916 | 0.0% | 0.00 | 17 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 4 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 224 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 247 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 247)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 110 |
| bog05 | 0.0% | 0.00 | 111 |
| bvb1916 | 0.0% | 0.00 | 26 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | Karib Cable | 0.0% | 35 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 212 | -- |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 128 |
| ES | 25.0% | 32 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 128 |
| IT | 53.9% **DOMINANT** | 69 |
| ES | 46.1% | 59 |

### February 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 337 |
| ES | 20.8% | 70 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 337 |
| IT | 51.6% **DOMINANT** | 174 |
| ES | 48.4% | 163 |

### March 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 436 |
| ES | 4.4% | 19 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 436 |
| ES | 51.6% **DOMINANT** | 225 |
| IT | 45.2% | 197 |
| JM | 3.2% | 14 |

### April 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 785 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 785 |
| IT | 52.1% **DOMINANT** | 409 |
| ES | 41.5% | 326 |
| JM | 6.4% | 50 |

### May 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,237 |
| ES | 1.9% | 23 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,237 |
| ES | 49.1% | 607 |
| IT | 48.3% | 597 |
| JM | 2.7% | 33 |

### June 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 893 |
| ES | 13.9% | 124 |
| CW | 1.5% | 13 |
| PR | 0.9% | 8 |
| JM | 0.6% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 893 |
| ES | 48.7% | 435 |
| IT | 47.7% | 426 |
| JM | 3.6% | 32 |
| SE | 0.9% | 8 |

### July 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 764 |
| ES | 41.9% | 320 |
| CW | 2.0% | 15 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 764 |
| IT | 47.4% | 362 |
| ES | 43.7% | 334 |
| JM | 8.8% | 67 |

### August 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 256 |
| ES | 45.7% | 117 |
| CW | 3.9% | 10 |
| CO | 0.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 256 |
| ES | 57.0% **DOMINANT** | 146 |
| IT | 41.0% | 105 |
| JM | 1.6% | 4 |

### September 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 87 |
| ES | 29.9% | 26 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 87 |
| ES | 47.1% | 41 |
| IT | 44.8% | 39 |
| JM | 9.2% | 8 |

### October 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 261 |
| ES | 30.7% | 80 |
| PR | 0.8% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 260 |
| IT | 49.4% | 129 |
| ES | 42.9% | 112 |
| JM | 7.7% | 20 |

### November 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 140 |
| ES | 35.7% | 50 |
| CW | 4.3% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 140 |
| IT | 44.3% | 62 |
| ES | 44.3% | 62 |
| JM | 11.4% | 16 |
| SE | 1.4% | 2 |

### December 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 21 |
| ES | 38.1% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.5% **DOMINANT** | 19 |
| IT | 57.1% **DOMINANT** | 12 |
| ES | 38.1% | 8 |
| JM | 4.8% | 1 |
| SE | 4.8% | 1 |

### January 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 137 |
| CO | 1.5% | 2 |
| ES | 0.7% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 137 |
| ES | 48.9% | 67 |
| IT | 43.8% | 60 |
| JM | 5.8% | 8 |
| SE | 1.5% | 2 |

### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 183 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 183 |
| ES | 49.2% | 90 |
| IT | 45.4% | 83 |
| JM | 5.5% | 10 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 22 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 22 |
| ES | 50.0% | 11 |
| IT | 31.8% | 7 |
| JM | 18.2% | 4 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 14 |
| IT | 71.4% **DOMINANT** | 10 |
| ES | 28.6% | 4 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 133 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 133 |
| IT | 58.6% **DOMINANT** | 78 |
| ES | 34.6% | 46 |
| JM | 9.0% | 12 |

### June 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 128 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 128 |
| IT | 65.6% **DOMINANT** | 84 |
| ES | 34.4% | 44 |
| JM | 7.8% | 10 |

### July 2026

By IP geolocation, **US** is the dominant transit country, appearing in 98.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.6% **DOMINANT** | 71 |
| ES | 1.4% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.6% **DOMINANT** | 71 |
| IT | 75.0% **DOMINANT** | 54 |
| ES | 22.2% | 16 |
| JM | 15.3% | 11 |

### August 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 123 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.6% **DOMINANT** | 120 |
| JM | 82.1% **DOMINANT** | 101 |
| ES | 52.8% **DOMINANT** | 65 |
| IT | 44.7% | 55 |

### September 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 204 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 204 |
| JM | 53.4% **DOMINANT** | 109 |
| ES | 51.0% **DOMINANT** | 104 |
| IT | 48.5% | 99 |

### October 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 228 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 228 |
| ES | 50.4% **DOMINANT** | 115 |
| IT | 49.6% | 113 |
| JM | 11.8% | 27 |

### November 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 247 |
| PA | 30.8% | 76 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.6% **DOMINANT** | 241 |
| JM | 85.8% **DOMINANT** | 212 |
| ES | 52.6% **DOMINANT** | 130 |
| IT | 44.9% | 111 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from LC is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

128 of 128 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 75.0% | 96 |
| `LC -> US -> ES -> CO` | 25.0% | 32 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 128 |
| US → CO | 75.0% | 96 |
| US → ES | 25.0% | 32 |
| ES → CO | 25.0% | 32 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 128 | 1 | LC (100%) *(first hop)* | -- |
| CO | 128 | 2 | US (75%) | US |
| ES | 32 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

337 of 337 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 79.2% | 267 |
| `LC -> US -> ES -> CO` | 20.8% | 70 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 337 |
| US → CO | 79.2% | 267 |
| US → ES | 20.8% | 70 |
| ES → CO | 20.8% | 70 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 337 | 1 | LC (100%) *(first hop)* | -- |
| CO | 337 | 2 | US (79%) | US |
| ES | 70 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

436 of 436 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 92.4% | 403 |
| `LC -> US -> ES -> CO` | 4.4% | 19 |
| `LC -> US -> BR` | 3.2% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 436 |
| US → CO | 92.4% | 403 |
| US → ES | 4.4% | 19 |
| ES → CO | 4.4% | 19 |
| US → BR | 3.2% | 14 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 436 | 1 | LC (100%) *(first hop)* | -- |
| CO | 422 | 2 | US (95%) **gated** | US |
| ES | 19 | 1 | US (100%) **gated** | US |
| BR | 14 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (95%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

785 of 785 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 93.6% | 735 |
| `LC -> US -> BR` | 6.4% | 50 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 785 |
| US → CO | 93.6% | 735 |
| US → BR | 6.4% | 50 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 785 | 1 | LC (100%) *(first hop)* | -- |
| CO | 735 | 1 | US (100%) **gated** | US |
| BR | 50 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

1,237 of 1,237 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 95.5% | 1,181 |
| `LC -> US -> BR` | 2.7% | 33 |
| `LC -> US -> ES -> CO` | 1.9% | 23 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 1,237 |
| US → CO | 95.5% | 1,181 |
| US → BR | 2.7% | 33 |
| US → ES | 1.9% | 23 |
| ES → CO | 1.9% | 23 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,237 | 1 | LC (100%) *(first hop)* | -- |
| CO | 1,204 | 2 | US (98%) **gated** | US |
| BR | 33 | 1 | US (100%) **gated** | US |
| ES | 23 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

893 of 893 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 81.2% | 725 |
| `LC -> US -> ES -> CO` | 12.9% | 115 |
| `LC -> US -> BR` | 3.6% | 32 |
| `LC -> CW -> US -> ES -> CO` | 0.8% | 7 |
| `LC -> PR -> US -> CO` | 0.7% | 6 |
| `LC -> CW -> JM -> US -> CO` | 0.6% | 5 |
| `LC -> PR -> US -> ES -> CO` | 0.2% | 2 |
| `LC -> CW -> US -> CO` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 97.6% | 872 |
| US → CO | 82.5% | 737 |
| US → ES | 13.9% | 124 |
| ES → CO | 13.9% | 124 |
| US → BR | 3.6% | 32 |
| LC → CW | 1.5% | 13 |
| LC → PR | 0.9% | 8 |
| PR → US | 0.9% | 8 |
| CW → US | 0.9% | 8 |
| CW → JM | 0.6% | 5 |
| JM → US | 0.6% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 893 | 4 | LC (98%) *(first hop)* | -- |
| CO | 861 | 2 | US (86%) **gated** | US |
| ES | 124 | 1 | US (100%) **gated** | US |
| BR | 32 | 1 | US (100%) **gated** | US |
| CW | 13 | 1 | LC (100%) *(first hop)* | -- |
| PR | 8 | 1 | LC (100%) *(first hop)* | -- |
| JM | 5 | 1 | CW (100%) **gated** | CW |

Gated relationships found: **CO** behind **US** (86%), **ES** behind **US** (100%), **BR** behind **US** (100%), **JM** behind **CW** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

764 of 764 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 48.3% | 369 |
| `LC -> US -> ES -> CO` | 41.0% | 313 |
| `LC -> US -> BR` | 8.8% | 67 |
| `LC -> CW -> US -> ES -> CO` | 0.9% | 7 |
| `LC -> CW -> US -> CO` | 0.9% | 7 |
| `LC -> CW -> US -> BR` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 98.0% | 749 |
| US → CO | 49.2% | 376 |
| US → ES | 41.9% | 320 |
| ES → CO | 41.9% | 320 |
| US → BR | 8.9% | 68 |
| LC → CW | 2.0% | 15 |
| CW → US | 2.0% | 15 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 764 | 2 | LC (98%) *(first hop)* | -- |
| CO | 696 | 2 | US (54%) | US |
| ES | 320 | 1 | US (100%) **gated** | US |
| BR | 68 | 1 | US (100%) **gated** | US |
| CW | 15 | 1 | LC (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

256 of 256 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 51.2% | 131 |
| `LC -> US -> ES -> CO` | 43.0% | 110 |
| `LC -> CW -> US -> ES -> CO` | 2.7% | 7 |
| `LC -> US -> BR` | 1.6% | 4 |
| `LC -> CW -> US -> CO` | 1.2% | 3 |
| `LC -> CO -> US -> BR` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 95.7% | 245 |
| US → CO | 52.3% | 134 |
| US → ES | 45.7% | 117 |
| ES → CO | 45.7% | 117 |
| LC → CW | 3.9% | 10 |
| CW → US | 3.9% | 10 |
| US → BR | 2.0% | 5 |
| LC → CO | 0.4% | 1 |
| CO → US | 0.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 256 | 3 | LC (96%) *(first hop)* | -- |
| CO | 252 | 3 | US (53%) | -- |
| ES | 117 | 1 | US (100%) **gated** | US |
| CW | 10 | 1 | LC (100%) *(first hop)* | -- |
| BR | 5 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

87 of 87 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 62.1% | 54 |
| `LC -> US -> ES -> CO` | 29.9% | 26 |
| `LC -> US -> BR` | 8.0% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 87 |
| US → CO | 62.1% | 54 |
| US → ES | 29.9% | 26 |
| ES → CO | 29.9% | 26 |
| US → BR | 8.0% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 87 | 1 | LC (100%) *(first hop)* | -- |
| CO | 80 | 2 | US (68%) | US |
| ES | 26 | 1 | US (100%) **gated** | US |
| BR | 7 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

261 of 261 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 61.3% | 160 |
| `LC -> US -> ES -> CO` | 30.3% | 79 |
| `LC -> US -> BR` | 7.7% | 20 |
| `LC -> PR -> US -> ES -> CO` | 0.4% | 1 |
| `LC -> PR -> US -> CO` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 99.2% | 259 |
| US → CO | 61.7% | 161 |
| US → ES | 30.7% | 80 |
| ES → CO | 30.7% | 80 |
| US → BR | 7.7% | 20 |
| LC → PR | 0.8% | 2 |
| PR → US | 0.8% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 261 | 2 | LC (99%) *(first hop)* | -- |
| CO | 241 | 2 | US (67%) | US |
| ES | 80 | 1 | US (100%) **gated** | US |
| BR | 20 | 1 | US (100%) **gated** | US |
| PR | 2 | 1 | LC (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

140 of 140 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 49.3% | 69 |
| `LC -> US -> ES -> CO` | 35.0% | 49 |
| `LC -> US -> BR` | 11.4% | 16 |
| `LC -> CW -> US -> CO` | 3.6% | 5 |
| `LC -> CW -> US -> ES -> CO` | 0.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 95.7% | 134 |
| US → CO | 52.9% | 74 |
| US → ES | 35.7% | 50 |
| ES → CO | 35.7% | 50 |
| US → BR | 11.4% | 16 |
| LC → CW | 4.3% | 6 |
| CW → US | 4.3% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 140 | 2 | LC (96%) *(first hop)* | -- |
| CO | 124 | 2 | US (60%) | US |
| ES | 50 | 1 | US (100%) **gated** | US |
| BR | 16 | 1 | US (100%) **gated** | US |
| CW | 6 | 1 | LC (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

21 of 21 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 57.1% | 12 |
| `LC -> US -> ES -> CO` | 38.1% | 8 |
| `LC -> US -> BR` | 4.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 21 |
| US → CO | 57.1% | 12 |
| US → ES | 38.1% | 8 |
| ES → CO | 38.1% | 8 |
| US → BR | 4.8% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 21 | 1 | LC (100%) *(first hop)* | -- |
| CO | 20 | 2 | US (60%) | US |
| ES | 8 | 1 | US (100%) **gated** | US |
| BR | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

137 of 137 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 92.0% | 126 |
| `LC -> US -> BR` | 5.8% | 8 |
| `LC -> CO -> US -> BR` | 1.5% | 2 |
| `LC -> US -> ES -> CO` | 0.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 98.5% | 135 |
| US → CO | 92.0% | 126 |
| US → BR | 7.3% | 10 |
| LC → CO | 1.5% | 2 |
| CO → US | 1.5% | 2 |
| US → ES | 0.7% | 1 |
| ES → CO | 0.7% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 137 | 2 | LC (99%) *(first hop)* | -- |
| CO | 129 | 3 | US (98%) **gated** | -- |
| BR | 10 | 1 | US (100%) **gated** | US |
| ES | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

183 of 183 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 94.5% | 173 |
| `LC -> US -> BR` | 5.5% | 10 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 183 |
| US → CO | 94.5% | 173 |
| US → BR | 5.5% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 183 | 1 | LC (100%) *(first hop)* | -- |
| CO | 173 | 1 | US (100%) **gated** | US |
| BR | 10 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

22 of 22 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 81.8% | 18 |
| `LC -> US -> BR` | 18.2% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 22 |
| US → CO | 81.8% | 18 |
| US → BR | 18.2% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 22 | 1 | LC (100%) *(first hop)* | -- |
| CO | 18 | 1 | US (100%) **gated** | US |
| BR | 4 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

14 of 14 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 100.0% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 14 |
| US → CO | 100.0% | 14 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 14 | 1 | LC (100%) *(first hop)* | -- |
| CO | 14 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

133 of 133 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 91.0% | 121 |
| `LC -> US -> BR` | 9.0% | 12 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 133 |
| US → CO | 91.0% | 121 |
| US → BR | 9.0% | 12 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 133 | 1 | LC (100%) *(first hop)* | -- |
| CO | 121 | 1 | US (100%) **gated** | US |
| BR | 12 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

128 of 128 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 92.2% | 118 |
| `LC -> US -> BR` | 7.8% | 10 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 128 |
| US → CO | 92.2% | 118 |
| US → BR | 7.8% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 128 | 1 | LC (100%) *(first hop)* | -- |
| CO | 118 | 1 | US (100%) **gated** | US |
| BR | 10 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

72 of 72 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 80.6% | 58 |
| `LC -> US -> BR` | 16.7% | 12 |
| `LC -> US -> ES -> CO` | 1.4% | 1 |
| `LC -> US` | 1.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 72 |
| US → CO | 80.6% | 58 |
| US → BR | 16.7% | 12 |
| US → ES | 1.4% | 1 |
| ES → CO | 1.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 72 | 1 | LC (100%) *(first hop)* | -- |
| CO | 59 | 2 | US (98%) **gated** | US |
| BR | 12 | 1 | US (100%) **gated** | US |
| ES | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

123 of 123 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 94.3% | 116 |
| `LC -> US -> BR` | 5.7% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 123 |
| US → CO | 94.3% | 116 |
| US → BR | 5.7% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 123 | 1 | LC (100%) *(first hop)* | -- |
| CO | 116 | 1 | US (100%) **gated** | US |
| BR | 7 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

204 of 204 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 90.7% | 185 |
| `LC -> US -> BR` | 9.3% | 19 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 204 |
| US → CO | 90.7% | 185 |
| US → BR | 9.3% | 19 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 204 | 1 | LC (100%) *(first hop)* | -- |
| CO | 185 | 1 | US (100%) **gated** | US |
| BR | 19 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

228 of 228 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 92.5% | 211 |
| `LC -> US -> BR` | 7.5% | 17 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 228 |
| US → CO | 92.5% | 211 |
| US → BR | 7.5% | 17 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 228 | 1 | LC (100%) *(first hop)* | -- |
| CO | 211 | 1 | US (100%) **gated** | US |
| BR | 17 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

247 of 247 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LC -> US -> CO` | 58.7% | 145 |
| `LC -> US -> PA -> CO` | 30.8% | 76 |
| `LC -> US -> BR` | 10.5% | 26 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LC → US | 100.0% | 247 |
| US → CO | 58.7% | 145 |
| US → PA | 30.8% | 76 |
| PA → CO | 30.8% | 76 |
| US → BR | 10.5% | 26 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 247 | 1 | LC (100%) *(first hop)* | -- |
| CO | 221 | 2 | US (66%) | US |
| PA | 76 | 1 | US (100%) **gated** | US |
| BR | 26 | 1 | US (100%) **gated** | US |

Gated relationships found: **PA** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 128 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 128 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### February 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 337 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 337 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### March 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.938$, top operator AS3257 carries 96.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.938$, top operator AS3257 carries 96.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.938$, top operator AS3257 carries 96.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 436 | 100.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 14 | 3.2% |
| 3 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 14 | 3.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 436 | 0.94 | [AS3257](https://asrank.caida.org/asns/3257) (97%) |


### April 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.880$, top operator AS3257 carries 93.6% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.880$, top operator AS3257 carries 93.6% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.880$, top operator AS3257 carries 93.6% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 785 | 100.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 50 | 6.4% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 42 | 5.4% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 785 | 0.88 | [AS3257](https://asrank.caida.org/asns/3257) (94%) |


### May 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.948$, top operator AS3257 carries 97.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.948$, top operator AS3257 carries 97.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.948$, top operator AS3257 carries 97.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,237 | 100.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 33 | 2.7% |
| 3 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 33 | 2.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 1,237 | 0.95 | [AS3257](https://asrank.caida.org/asns/3257) (97%) |


### June 2025

Chokepoint coverage: **97.6%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.886$, top operator AS3257 carries 94.1% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.886$, top operator AS3257 carries 94.1% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.886$, top operator AS3257 carries 94.1% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 872 | 97.6% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 32 | 3.6% |
| 3 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 32 | 3.6% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 21 | 2.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 12 | 1.3% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 8 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 21 | 0.47 | [AS174](https://asrank.caida.org/asns/174) (57%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 872 | 0.93 | [AS3257](https://asrank.caida.org/asns/3257) (96%) |


### July 2025

Chokepoint coverage: **98.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.802$, top operator AS3257 carries 89.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.802$, top operator AS3257 carries 89.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.802$, top operator AS3257 carries 89.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 749 | 98.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 67 | 8.8% |
| 3 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 49 | 6.4% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 26 | 3.4% |
| 5 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 15 | 2.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 15 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (53%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 749 | 0.83 | [AS3257](https://asrank.caida.org/asns/3257) (91%) |


### August 2025

Chokepoint coverage: **91.4%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.813$, top operator AS3257 carries 89.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.813$, top operator AS3257 carries 89.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.813$, top operator AS3257 carries 89.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 234 | 91.4% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 22 | 8.6% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 16 | 6.2% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 4 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 22 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (55%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 234 | 0.97 | [AS3257](https://asrank.caida.org/asns/3257) (98%) |


### September 2025

Chokepoint coverage: **97.7%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.810$, top operator AS3257 carries 89.7% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.810$, top operator AS3257 carries 89.7% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.810$, top operator AS3257 carries 89.7% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 85 | 97.7% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 8 | 9.2% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 6.9% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 3.4% |
| 5 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 2 | 2.3% |
| 6 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 1 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 85 | 0.85 | [AS3257](https://asrank.caida.org/asns/3257) (92%) |


### October 2025

Chokepoint coverage: **96.6%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.805$, top operator AS3257 carries 89.2% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.805$, top operator AS3257 carries 89.2% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.805$, top operator AS3257 carries 89.2% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 252 | 96.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 24 | 9.2% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 20 | 7.7% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 8 | 3.1% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 9 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (56%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 252 | 0.85 | [AS3257](https://asrank.caida.org/asns/3257) (92%) |


### November 2025

Chokepoint coverage: **95.7%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.724$, top operator AS3257 carries 84.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.724$, top operator AS3257 carries 84.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.724$, top operator AS3257 carries 84.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 134 | 95.7% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 16 | 11.4% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 16 | 11.4% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 6 | 4.3% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 6 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 134 | 0.79 | [AS3257](https://asrank.caida.org/asns/3257) (88%) |


### December 2025

Chokepoint coverage: **76.2%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.640$, top operator AS3257 carries 78.9% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.640$, top operator AS3257 carries 78.9% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.640$, top operator AS3257 carries 78.9% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 16 | 76.2% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 3 | 14.3% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 1 | 4.8% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 4.8% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 4.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 5 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 16 | 0.88 | [AS3257](https://asrank.caida.org/asns/3257) (94%) |


### January 2026

Chokepoint coverage: **96.4%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.825$, top operator AS3257 carries 90.5% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.825$, top operator AS3257 carries 90.5% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.825$, top operator AS3257 carries 90.5% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 132 | 96.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 10 | 7.3% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 8 | 5.8% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 5 | 3.6% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 5 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (40%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 132 | 0.89 | [AS3257](https://asrank.caida.org/asns/3257) (94%) |


### February 2026

Chokepoint coverage: **99.5%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.887$, top operator AS3257 carries 94.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.887$, top operator AS3257 carries 94.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.887$, top operator AS3257 carries 94.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 182 | 99.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 11 | 6.0% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 10 | 5.5% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 182 | 0.90 | [AS3257](https://asrank.caida.org/asns/3257) (95%) |


### March 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.702$, top operator AS3257 carries 81.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.702$, top operator AS3257 carries 81.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.702$, top operator AS3257 carries 81.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 22 | 100.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 4 | 18.2% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 18.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 22 | 0.70 | [AS3257](https://asrank.caida.org/asns/3257) (82%) |


### April 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 14 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 14 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### May 2026

Chokepoint coverage: **97.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.780$, top operator AS3257 carries 88.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.780$, top operator AS3257 carries 88.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.780$, top operator AS3257 carries 88.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 129 | 97.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 12 | 9.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 9 | 6.8% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 4 | 3.0% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 3 | 2.3% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 2.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 129 | 0.83 | [AS3257](https://asrank.caida.org/asns/3257) (91%) |


### June 2026

Chokepoint coverage: **90.6%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.701$, top operator AS3257 carries 82.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.701$, top operator AS3257 carries 82.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.701$, top operator AS3257 carries 82.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 116 | 90.6% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 12 | 9.4% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 10 | 7.8% |
| 4 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 10 | 7.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 128 | 0.70 | [AS3257](https://asrank.caida.org/asns/3257) (83%) |


### July 2026

Chokepoint coverage: **87.5%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.551$, top operator AS3257 carries 72.2% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.551$, top operator AS3257 carries 72.2% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.551$, top operator AS3257 carries 72.2% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 63 | 87.5% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 11 | 15.3% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 11 | 15.3% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 7 | 9.7% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 5.6% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 2 | 2.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 7 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (57%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 65 | 0.67 | [AS3257](https://asrank.caida.org/asns/3257) (80%) |


### August 2026

Chokepoint coverage: **82.1%** of international tests traverse the single most-used transit AS (AS33576), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.667$, top operator AS3257 carries 80.8% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.748$, top operator AS3257 carries 85.8% of tests (10 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.667$, top operator AS3257 carries 80.8% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 101 | 82.1% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 101 | 82.1% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 19 | 15.4% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 11 | 8.9% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 4 | 3.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 22 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (50%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 101 | 0.92 | [AS3257](https://asrank.caida.org/asns/3257) (96%) |


### September 2026

Chokepoint coverage: **96.1%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.770$, top operator AS3257 carries 87.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.785$, top operator AS3257 carries 88.1% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.770$, top operator AS3257 carries 87.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 196 | 96.1% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 109 | 53.4% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 18 | 8.8% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 8 | 3.9% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 2.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 8 | 0.62 | [AS174](https://asrank.caida.org/asns/174) (75%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 196 | 0.83 | [AS3257](https://asrank.caida.org/asns/3257) (91%) |


### October 2026

Chokepoint coverage: **98.2%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.830$, top operator AS3257 carries 90.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.837$, top operator AS3257 carries 91.2% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.830$, top operator AS3257 carries 90.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 224 | 98.2% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 27 | 11.8% |
| 3 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 17 | 7.5% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 4 | 1.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 224 | 0.86 | [AS3257](https://asrank.caida.org/asns/3257) (92%) |


### November 2026

Chokepoint coverage: **85.8%** of international tests traverse the single most-used transit AS (AS33576), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.649$, top operator AS3257 carries 79.7% of tests (6 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.676$, top operator AS3257 carries 81.4% of tests (11 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.649$, top operator AS3257 carries 79.7% of tests (6 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 212 | 85.8% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 212 | 85.8% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 29 | 11.7% |
| 4 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 20 | 8.1% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 18 | 7.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) (Karib Cable) | 35 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (51%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 212 | 0.83 | [AS3257](https://asrank.caida.org/asns/3257) (91%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0158), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 128 | 7,459 | 0.0002 | 0.0158 |

### February 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0265), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 337 | 7,459 | 0.0013 | 0.0265 |

### March 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0408), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 436 | 7,464 | 0.0031 | 0.0408 |

### April 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0344), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 785 | 7,459 | 0.0029 | 0.0344 |

### May 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0184), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 1,235 | 7,472 | 0.0009 | 0.0184 |

### June 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0012), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 10 | 0.0000 | 0.0012 | [0.0000, 0.0030] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0124), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 893 | 7,501 | 0.0002 | 0.0124 |

### July 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0025), and lowest for **3 AS hops** (mean loss 0.0011). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 7 | 0.0000 | 0.0011 | [0.0000, 0.0026] |
| 4 | 5 | 0.0000 | 0.0025 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0705), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 764 | 15,248 | 0.0087 | 0.0705 |

### August 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0024), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 6 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 8 | 0.0000 | 0.0024 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0606), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 256 | 7,472 | 0.0009 | 0.0606 |

### September 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0000), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0643), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 87 | 10,320 | 0.0029 | 0.0643 |

### October 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0002), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 3 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 3 | 0.0000 | 0.0002 | [0.0000, 0.0003] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0440), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 4,845 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 260 | 7,468 | 0.0023 | 0.0440 |

### November 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0000), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0305), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 140 | 7,470 | 0.0010 | 0.0305 |

### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0000), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0278), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 2 | 4,845 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 19 | 7,459 | 0.0024 | 0.0278 |

### January 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0053), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 4 | 0.0036 | 0.0053 | [0.0000, 0.0089] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0214), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 137 | 7,499 | 0.0024 | 0.0214 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0000), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0190), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 183 | 7,469 | 0.0014 | 0.0190 |

### March 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0187), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 22 | 7,479 | 0.0036 | 0.0187 |

### April 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0489), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 14 | 7,459 | 0.0011 | 0.0489 |

### May 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0000), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0434), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 133 | 7,459 | 0.0025 | 0.0434 |

### June 2026


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0443), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 20 | 4,845 | 0.0282 | 0.0443 |
| $>5{,}000$ km | 108 | 7,459 | 0.0001 | 0.0395 |

### July 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0000), and lowest for **3 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 4 | 3 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0516), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 8 | 4,865 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 64 | 7,459 | 0.0000 | 0.0516 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0018), and lowest for **3 AS hops** (mean loss 0.0007). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 8 | 0.0000 | 0.0007 | [0.0000, 0.0006] |
| 4 | 11 | 0.0000 | 0.0018 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0602), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 88 | 4,880 | 0.0003 | 0.0304 |
| $>5{,}000$ km | 35 | 7,494 | 0.0262 | 0.0602 |

### September 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0023), and lowest for **4 AS hops** (mean loss 0.0006). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 2 | 0.0023 | 0.0023 | [0.0011, 0.0034] |
| 4 | 6 | 0.0000 | 0.0006 | [0.0000, 0.0008] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0704), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 185 | 4,846 | 0.0029 | 0.0378 |
| $>5{,}000$ km | 19 | 12,283 | 0.0369 | 0.0704 |

### October 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0008), and lowest for **3 AS hops** (mean loss 0.0008). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4 | 0.0000 | 0.0008 | [0.0000, 0.0008] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0653), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 211 | 4,847 | 0.0277 | 0.0466 |
| $>5{,}000$ km | 17 | 12,286 | 0.0645 | 0.0653 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0258), and lowest for **3 AS hops** (mean loss 0.0230). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 11 | 0.0000 | 0.0230 | [0.0000, 0.0000] |
| 4 | 18 | 0.0000 | 0.0258 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0357), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 145 | 4,847 | 0.0019 | 0.0357 |
| $>5{,}000$ km | 102 | 5,066 | 0.0001 | 0.0315 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

11.1% of schools (1 of 9) are underserved (RTT $\geq 161.0$ ms and loss $\geq 0.0011$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **1** (11.1%)
- Thresholds: RTT $\geq 161.0$ ms, loss $\geq 0.0011$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 9 | 155.3 | 12.0 | 0.0001 | 1 |

### February 2025

Only 7.1% of schools (1 of 14) are underserved (RTT $\geq 156.9$ ms and loss $\geq 0.0015$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **1** (7.1%)
- Thresholds: RTT $\geq 156.9$ ms, loss $\geq 0.0015$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 149.8 | 35.6 | 0.0009 | 1 |

### March 2025

Only 7.1% of schools (1 of 14) are underserved (RTT $\geq 140.2$ ms and loss $\geq 0.0126$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **1** (7.1%)
- Thresholds: RTT $\geq 140.2$ ms, loss $\geq 0.0126$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 136.9 | 96.7 | 0.0023 | 1 |

### April 2025

Only 0.0% of schools (0 of 14) are underserved (RTT $\geq 151.6$ ms and loss $\geq 0.0302$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 151.6$ ms, loss $\geq 0.0302$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 149.9 | 58.6 | 0.0019 | 0 |

### May 2025

Only 0.0% of schools (0 of 14) are underserved (RTT $\geq 158.8$ ms and loss $\geq 0.0010$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 158.8$ ms, loss $\geq 0.0010$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 157.1 | 53.2 | 0.0007 | 0 |

### June 2025

12.5% of schools (2 of 16) are underserved (RTT $\geq 224.5$ ms and loss $\geq 0.0016$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **2** (12.5%)
- Thresholds: RTT $\geq 224.5$ ms, loss $\geq 0.0016$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 213.5 | 37.5 | 0.0002 | 1 |
| [AS15344](https://asrank.caida.org/asns/15344) | 2 | 680.2 | 0.3 | 0.0037 | 1 |

### July 2025

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 225.8$ ms and loss $\geq 0.0177$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 225.8$ ms, loss $\geq 0.0177$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 11 | 206.7 | 29.6 | 0.0084 | 0 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 419.7 | 0.3 | 0.0000 | 0 |

### August 2025

14.3% of schools (1 of 7) are underserved (RTT $\geq 188.3$ ms and loss $\geq 0.1422$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **1** (14.3%)
- Thresholds: RTT $\geq 188.3$ ms, loss $\geq 0.1422$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 6 | 180.3 | 40.2 | 0.1058 | 1 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 150.5 | 0.3 | 0.0000 | 0 |

### September 2025

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 207.7$ ms and loss $\geq 0.1655$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 207.7$ ms, loss $\geq 0.1655$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 7 | 190.6 | 31.1 | 0.0152 | 0 |

### October 2025

Only 7.1% of schools (1 of 14) are underserved (RTT $\geq 207.4$ ms and loss $\geq 0.0110$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **1** (7.1%)
- Thresholds: RTT $\geq 207.4$ ms, loss $\geq 0.0110$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 13 | 199.6 | 37.2 | 0.0051 | 1 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 129.0 | 0.4 | 0.0000 | 0 |

### November 2025

Only 0.0% of schools (0 of 13) are underserved (RTT $\geq 222.1$ ms and loss $\geq 0.0026$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **13**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 222.1$ ms, loss $\geq 0.0026$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 12 | 213.2 | 30.1 | 0.0013 | 0 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 112.6 | 1.0 | 0.0000 | 0 |

### December 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 708.5$ ms and loss $\geq 0.0000$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 708.5$ ms, loss $\geq 0.0000$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 708.5 | 0.1 | 0.0000 | 1 |

### January 2026

Only 0.0% of schools (0 of 14) are underserved (RTT $\geq 211.4$ ms and loss $\geq 0.0035$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 211.4$ ms, loss $\geq 0.0035$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 13 | 202.5 | 24.8 | 0.0018 | 0 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 989.9 | 0.0 | 0.0000 | 0 |

### February 2026

Only 7.1% of schools (1 of 14) are underserved (RTT $\geq 202.2$ ms and loss $\geq 0.0024$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **1** (7.1%)
- Thresholds: RTT $\geq 202.2$ ms, loss $\geq 0.0024$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 197.8 | 23.1 | 0.0015 | 1 |

### March 2026

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 192.5$ ms and loss $\geq 0.0213$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 192.5$ ms, loss $\geq 0.0213$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 2 | 191.8 | 11.3 | 0.0146 | 1 |

### April 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### May 2026

Only 0.0% of schools (0 of 9) are underserved (RTT $\geq 128.6$ ms and loss $\geq 0.0072$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 128.6$ ms, loss $\geq 0.0072$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 9 | 126.7 | 32.2 | 0.0011 | 0 |

### June 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 121.1$ ms and loss $\geq 0.0028$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 121.1$ ms, loss $\geq 0.0028$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 11 | 118.4 | 34.1 | 0.0002 | 0 |

### July 2026

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 120.2$ ms and loss $\geq 0.0001$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 120.2$ ms, loss $\geq 0.0001$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 6 | 118.2 | 31.0 | 0.0001 | 0 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 258.5 | 0.4 | 0.0000 | 0 |

### August 2026

Only 8.3% of schools (1 of 12) are underserved (RTT $\geq 110.4$ ms and loss $\geq 0.0206$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **1** (8.3%)
- Thresholds: RTT $\geq 110.4$ ms, loss $\geq 0.0206$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 10 | 101.6 | 39.6 | 0.0036 | 1 |
| [AS15344](https://asrank.caida.org/asns/15344) | 2 | 493.5 | 0.2 | 0.0000 | 0 |

### September 2026

15.4% of schools (2 of 13) are underserved (RTT $\geq 98.1$ ms and loss $\geq 0.0364$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **13**
- Underserved (top quartile RTT + loss): **2** (15.4%)
- Thresholds: RTT $\geq 98.1$ ms, loss $\geq 0.0364$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 13 | 97.4 | 26.3 | 0.0069 | 2 |

### October 2026

21.4% of schools (3 of 14) are underserved (RTT $\geq 98.2$ ms and loss $\geq 0.0637$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **3** (21.4%)
- Thresholds: RTT $\geq 98.2$ ms, loss $\geq 0.0637$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 14 | 96.1 | 34.4 | 0.0316 | 3 |

### November 2026

Only 5.6% of schools (1 of 18) are underserved (RTT $\geq 111.6$ ms and loss $\geq 0.0397$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **18**
- Underserved (top quartile RTT + loss): **1** (5.6%)
- Thresholds: RTT $\geq 111.6$ ms, loss $\geq 0.0397$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 17 | 95.7 | 25.6 | 0.0106 | 1 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1 | 156.1 | 0.4 | 0.0000 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 241 of 247 traceroutes (97.6%) were attributed to a school, covering 18 of 21 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 28 client IPs carry 18 schools: counting IPs overstates the school count by $1.56\times$. 20 IPs (71.4%) serve more than one school (up to 4), and 12 schools (66.7%) appear on more than one IP (up to 12). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 7 schools with at least 5 attributed tests, median RTT across schools is 101 ms and 1 (14.3%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.0% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `c8d20970` | Karib Cable ([AS15344](https://asrank.caida.org/asns/15344)) | Castries-Castries-LC | 39 | 129 | 0.6 | 0.000 | 0% | — | 3 |  |
| `a61f45bc` | Digicel St.Lucia Ltd ([AS33582](https://asrank.caida.org/asns/33582)) | Castries-Castries-LC | 5 | 118 | 14.9 | 0.160 | 0% | — | 3 | yes |
| `c64b4e22` | Digicel St.Lucia Ltd ([AS33582](https://asrank.caida.org/asns/33582)) | Castries-Castries-LC | 5 | 116 | 14.7 | 0.000 | 0% | — | 3 |  |
| `db5b9a0f` | Digicel St.Lucia Ltd ([AS33582](https://asrank.caida.org/asns/33582)) | Castries-Castries-LC | 34 | 101 | 7.2 | 0.005 | 0% | — | 3 |  |
| `09595b42` | Digicel St.Lucia Ltd ([AS33582](https://asrank.caida.org/asns/33582)) | Castries-Castries-LC | 64 | 95 | 22.4 | 0.000 | 0% | — | 3 |  |
| `2580dfef` | Digicel St.Lucia Ltd ([AS33582](https://asrank.caida.org/asns/33582)) | Castries-Castries-LC | 44 | 94 | 186.6 | 0.015 | 0% | — | 3 |  |
| `436011f7` | Digicel St.Lucia Ltd ([AS33582](https://asrank.caida.org/asns/33582)) | Castries-Castries-LC | 23 | 90 | 58.9 | 0.104 | 0% | — | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Digicel St.Lucia Ltd | [AS33582](https://asrank.caida.org/asns/33582) | 6 | 98 | 19 | 0% ± 0% | 1 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 87 of 241 attributed tests (36.1%) reported a Wi-Fi link, across 8 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.01 km from the school GIGA has registered, but 0 km at the 90th percentile and 1 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 3 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ac | 2 | 67% |
| Generation | 802.11n | 1 | 33% |
| Band | 5 GHz | 2 | 67% |
| Band | 2.4 GHz | 1 | 33% |
| Security | WPA2 | 3 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 72 Mb/s against a median measured 22.0 Mb/s — a ratio of 0.32. Only 17.4% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

1 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **25.8 ms** between the best hour (12:00, 143.8 ms) and the worst (10:00, 169.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (35 tests); quietest: 12:00 (3)
- Median RTT: best at 12:00 (143.8 ms), worst at 10:00 (169.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 26 | 155.3 | 31.6 | 0.0002 |
| Tuesday | 24 | 162.5 | 13.0 | 0.0000 |
| Wednesday | 28 | 156.1 | 11.9 | 0.0000 |
| Thursday | 26 | 160.3 | 10.5 | 0.0008 |
| Friday | 21 | 161.0 | 10.5 | 0.0000 |
| Saturday | 3 | 152.1 | 32.1 | 0.0018 |

- Tests/day: mean=12, min=2, max=20
- IPs/day: mean=2

### February 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **55.8 ms** between the best hour (03:00, 135.0 ms) and the worst (05:00, 190.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (62 tests); quietest: 05:00 (3)
- Median RTT: best at 03:00 (135.0 ms), worst at 05:00 (190.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 70 | 151.5 | 33.7 | 0.0011 |
| Tuesday | 64 | 151.1 | 70.2 | 0.0015 |
| Wednesday | 83 | 155.9 | 13.0 | 0.0014 |
| Thursday | 62 | 158.1 | 18.4 | 0.0021 |
| Friday | 38 | 150.5 | 30.2 | 0.0004 |
| Saturday | 12 | 141.7 | 126.0 | 0.0003 |
| Sunday | 8 | 176.2 | 93.8 | 0.0020 |

- Tests/day: mean=12, min=2, max=32
- IPs/day: mean=2

### March 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **43.9 ms** between the best hour (07:00, 130.4 ms) and the worst (00:00, 174.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (76 tests); quietest: 00:00 (2)
- Median RTT: best at 07:00 (130.4 ms), worst at 00:00 (174.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 61 | 136.0 | 100.1 | 0.0035 |
| Tuesday | 77 | 135.0 | 83.4 | 0.0062 |
| Wednesday | 74 | 136.8 | 100.4 | 0.0021 |
| Thursday | 90 | 133.9 | 74.4 | 0.0032 |
| Friday | 82 | 142.2 | 86.7 | 0.0029 |
| Saturday | 28 | 140.4 | 139.3 | 0.0084 |
| Sunday | 24 | 133.5 | 139.0 | 0.0005 |

- Tests/day: mean=12, min=1, max=24
- IPs/day: mean=3

### April 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **54.0 ms** between the best hour (02:00, 146.0 ms) and the worst (18:00, 200.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (104 tests); quietest: 19:00 (8)
- Median RTT: best at 02:00 (146.0 ms), worst at 18:00 (200.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 151 | 149.0 | 56.0 | 0.0018 |
| Tuesday | 175 | 148.7 | 78.2 | 0.0029 |
| Wednesday | 165 | 151.6 | 57.4 | 0.0025 |
| Thursday | 103 | 152.5 | 56.6 | 0.0172 |
| Friday | 122 | 151.1 | 57.7 | 0.0017 |
| Saturday | 30 | 154.6 | 48.8 | 0.0378 |
| Sunday | 39 | 165.0 | 41.6 | 0.0531 |

- Tests/day: mean=24, min=1, max=58
- IPs/day: mean=3

### May 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **40.8 ms** between the best hour (05:00, 136.6 ms) and the worst (03:00, 177.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (195 tests); quietest: 06:00 (3)
- Median RTT: best at 05:00 (136.6 ms), worst at 03:00 (177.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 236 | 161.0 | 58.0 | 0.0009 |
| Tuesday | 245 | 155.9 | 50.3 | 0.0003 |
| Wednesday | 265 | 156.0 | 29.9 | 0.0003 |
| Thursday | 208 | 156.9 | 58.1 | 0.0007 |
| Friday | 223 | 160.7 | 66.2 | 0.0013 |
| Saturday | 29 | 167.1 | 54.8 | 0.0290 |
| Sunday | 31 | 178.9 | 60.9 | 0.0377 |

- Tests/day: mean=37, min=2, max=95
- IPs/day: mean=4

### June 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **91.6 ms** between the best hour (01:00, 144.3 ms) and the worst (00:00, 235.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (148 tests); quietest: 01:00 (4)
- Median RTT: best at 01:00 (144.3 ms), worst at 00:00 (235.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 187 | 224.3 | 32.8 | 0.0003 |
| Tuesday | 166 | 188.0 | 40.7 | 0.0002 |
| Wednesday | 203 | 192.1 | 39.5 | 0.0002 |
| Thursday | 138 | 216.5 | 33.1 | 0.0002 |
| Friday | 168 | 214.4 | 35.8 | 0.0002 |
| Saturday | 13 | 222.1 | 92.7 | 0.0099 |
| Sunday | 18 | 194.8 | 45.9 | 0.0579 |

- Tests/day: mean=29, min=1, max=88
- IPs/day: mean=4

### July 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **93.9 ms** between the best hour (19:00, 144.0 ms) and the worst (02:00, 237.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (102 tests); quietest: 04:00 (3)
- Median RTT: best at 19:00 (144.0 ms), worst at 02:00 (237.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 156 | 217.5 | 32.4 | 0.0014 |
| Tuesday | 164 | 216.4 | 30.4 | 0.0068 |
| Wednesday | 151 | 198.8 | 37.1 | 0.0146 |
| Thursday | 109 | 232.1 | 35.0 | 0.0631 |
| Friday | 99 | 169.4 | 37.7 | 0.0026 |
| Saturday | 47 | 214.3 | 31.3 | 0.0433 |
| Sunday | 38 | 190.8 | 41.4 | 0.0084 |

- Tests/day: mean=23, min=3, max=70
- IPs/day: mean=3

### August 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **92.5 ms** between the best hour (19:00, 134.4 ms) and the worst (02:00, 226.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (33 tests); quietest: 06:00 (1)
- Median RTT: best at 19:00 (134.4 ms), worst at 02:00 (226.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 43 | 194.1 | 44.1 | 0.0008 |
| Tuesday | 34 | 155.0 | 46.3 | 0.0010 |
| Wednesday | 45 | 202.8 | 38.4 | 0.0008 |
| Thursday | 48 | 178.2 | 25.3 | 0.0010 |
| Friday | 35 | 165.7 | 35.0 | 0.0012 |
| Saturday | 29 | 172.9 | 34.3 | 0.0007 |
| Sunday | 22 | 198.2 | 27.3 | 0.0029 |

- Tests/day: mean=7, min=1, max=20
- IPs/day: mean=2

### September 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **83.7 ms** between the best hour (16:00, 151.7 ms) and the worst (12:00, 235.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (18 tests); quietest: 16:00 (1)
- Median RTT: best at 16:00 (151.7 ms), worst at 12:00 (235.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 23 | 230.3 | 25.2 | 0.0058 |
| Tuesday | 25 | 216.8 | 27.4 | 0.0011 |
| Wednesday | 11 | 208.4 | 33.6 | 0.0027 |
| Thursday | 14 | 191.6 | 29.1 | 0.1346 |
| Friday | 14 | 201.8 | 28.7 | 0.0271 |

- Tests/day: mean=10, min=5, max=14
- IPs/day: mean=4

### October 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **140.6 ms** between the best hour (17:00, 145.9 ms) and the worst (16:00, 286.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (42 tests); quietest: 05:00 (1)
- Median RTT: best at 17:00 (145.9 ms), worst at 16:00 (286.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 42 | 206.8 | 35.4 | 0.0034 |
| Tuesday | 53 | 189.4 | 38.6 | 0.0023 |
| Wednesday | 50 | 205.3 | 33.4 | 0.0020 |
| Thursday | 66 | 183.2 | 42.0 | 0.0017 |
| Friday | 37 | 192.9 | 47.4 | 0.0017 |
| Saturday | 7 | 144.6 | 64.9 | 0.0759 |
| Sunday | 6 | 207.2 | 51.4 | 0.0217 |

- Tests/day: mean=11, min=1, max=19
- IPs/day: mean=4

### November 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **154.4 ms** between the best hour (13:00, 143.0 ms) and the worst (04:00, 297.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (25 tests); quietest: 01:00 (1)
- Median RTT: best at 13:00 (143.0 ms), worst at 04:00 (297.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 45 | 201.2 | 26.8 | 0.0015 |
| Tuesday | 21 | 214.5 | 32.6 | 0.0014 |
| Wednesday | 30 | 222.8 | 36.0 | 0.0000 |
| Thursday | 23 | 172.2 | 26.5 | 0.0010 |
| Friday | 12 | 217.9 | 34.4 | 0.0089 |
| Saturday | 4 | 221.8 | 18.1 | 0.0831 |
| Sunday | 5 | 181.8 | 29.0 | 0.0091 |

- Tests/day: mean=8, min=2, max=15
- IPs/day: mean=4

### December 2025

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **2512.7 ms** between the best hour (14:00, 74.4 ms) and the worst (18:00, 2587.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (7 tests); quietest: 10:00 (1)
- Median RTT: best at 14:00 (74.4 ms), worst at 18:00 (2587.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2 | 190.1 | 38.6 | 0.0182 |
| Tuesday | 3 | 148.8 | 0.1 | 0.0000 |
| Wednesday | 9 | 213.0 | 31.8 | 0.0024 |
| Thursday | 6 | 171.1 | 50.4 | 0.0208 |
| Friday | 1 | 945.0 | 0.1 | 0.0000 |

- Tests/day: mean=2, min=1, max=8
- IPs/day: mean=2

### January 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **658.6 ms** between the best hour (15:00, 154.3 ms) and the worst (20:00, 812.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (30 tests); quietest: 01:00 (1)
- Median RTT: best at 15:00 (154.3 ms), worst at 20:00 (812.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 25 | 219.2 | 21.9 | 0.0015 |
| Tuesday | 18 | 215.4 | 21.6 | 0.0006 |
| Wednesday | 25 | 204.5 | 19.2 | 0.0031 |
| Thursday | 35 | 198.4 | 32.3 | 0.0060 |
| Friday | 30 | 173.9 | 23.4 | 0.0032 |
| Saturday | 3 | 148.9 | 79.8 | 0.0190 |
| Sunday | 1 | 217.0 | 84.8 | 0.0000 |

- Tests/day: mean=6, min=1, max=10
- IPs/day: mean=3

### February 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **66.6 ms** between the best hour (19:00, 147.5 ms) and the worst (16:00, 214.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (44 tests); quietest: 02:00 (1)
- Median RTT: best at 19:00 (147.5 ms), worst at 16:00 (214.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 28 | 202.3 | 33.6 | 0.0014 |
| Tuesday | 42 | 200.5 | 42.0 | 0.0013 |
| Wednesday | 33 | 177.7 | 36.4 | 0.0012 |
| Thursday | 38 | 204.5 | 11.4 | 0.0012 |
| Friday | 34 | 164.8 | 11.6 | 0.0011 |
| Saturday | 3 | 205.9 | 32.9 | 0.0473 |
| Sunday | 5 | 155.6 | 46.8 | 0.0334 |

- Tests/day: mean=7, min=1, max=12
- IPs/day: mean=3

### March 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **63.5 ms** between the best hour (16:00, 146.9 ms) and the worst (08:00, 210.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (7 tests); quietest: 11:00 (1)
- Median RTT: best at 16:00 (146.9 ms), worst at 08:00 (210.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 12 | 193.3 | 12.9 | 0.0016 |
| Tuesday | 7 | 193.2 | 9.6 | 0.0019 |
| Wednesday | 2 | 221.2 | 41.1 | 0.0853 |
| Saturday | 1 | 146.9 | 67.2 | 0.0278 |

- Tests/day: mean=6, min=1, max=12
- IPs/day: mean=3

### April 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **31.3 ms** between the best hour (14:00, 125.8 ms) and the worst (07:00, 157.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (3 tests); quietest: 07:00 (1)
- Median RTT: best at 14:00 (125.8 ms), worst at 07:00 (157.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Wednesday | 8 | 135.8 | 29.3 | 0.0009 |
| Thursday | 6 | 135.5 | 31.1 | 0.0109 |

- Tests/day: mean=7, min=6, max=8
- IPs/day: mean=4

### May 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **33.1 ms** between the best hour (14:00, 120.1 ms) and the worst (17:00, 153.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (31 tests); quietest: 17:00 (4)
- Median RTT: best at 14:00 (120.1 ms), worst at 17:00 (153.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 29 | 123.0 | 28.5 | 0.0039 |
| Tuesday | 26 | 124.7 | 29.9 | 0.0037 |
| Wednesday | 24 | 138.2 | 32.3 | 0.0037 |
| Thursday | 26 | 121.4 | 29.5 | 0.0009 |
| Friday | 25 | 117.3 | 32.3 | 0.0010 |
| Saturday | 1 | 140.3 | 13.7 | 0.0119 |
| Sunday | 2 | 167.1 | 1.0 | 0.0063 |

- Tests/day: mean=6, min=1, max=13
- IPs/day: mean=3

### June 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **30.1 ms** between the best hour (16:00, 102.8 ms) and the worst (15:00, 132.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (35 tests); quietest: 16:00 (1)
- Median RTT: best at 16:00 (102.8 ms), worst at 15:00 (132.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 41 | 117.1 | 39.9 | 0.0001 |
| Tuesday | 23 | 126.1 | 26.3 | 0.0001 |
| Wednesday | 31 | 114.9 | 42.4 | 0.0013 |
| Thursday | 13 | 121.9 | 32.2 | 0.0052 |
| Friday | 17 | 126.1 | 29.0 | 0.0001 |
| Saturday | 1 | 118.4 | 55.7 | 0.0743 |
| Sunday | 2 | 115.6 | 57.7 | 0.1551 |

- Tests/day: mean=5, min=1, max=13
- IPs/day: mean=3

### July 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **107.6 ms** between the best hour (06:00, 113.6 ms) and the worst (16:00, 221.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (14 tests); quietest: 00:00 (1)
- Median RTT: best at 06:00 (113.6 ms), worst at 16:00 (221.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 12 | 116.1 | 30.3 | 0.0000 |
| Tuesday | 18 | 118.5 | 29.3 | 0.0025 |
| Wednesday | 21 | 119.1 | 26.7 | 0.0000 |
| Thursday | 14 | 119.2 | 30.3 | 0.0000 |
| Friday | 7 | 118.2 | 23.6 | 0.0000 |

- Tests/day: mean=4, min=1, max=8
- IPs/day: mean=2

### August 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **592.5 ms** between the best hour (11:00, 95.7 ms) and the worst (01:00, 688.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (29 tests); quietest: 01:00 (1)
- Median RTT: best at 11:00 (95.7 ms), worst at 01:00 (688.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 37 | 110.5 | 31.5 | 0.0052 |
| Tuesday | 23 | 116.0 | 39.5 | 0.0001 |
| Wednesday | 23 | 108.6 | 32.8 | 0.0161 |
| Thursday | 17 | 113.9 | 38.0 | 0.0004 |
| Friday | 15 | 112.0 | 29.5 | 0.0000 |
| Saturday | 5 | 94.9 | 124.5 | 0.0086 |
| Sunday | 3 | 95.7 | 123.9 | 0.0045 |

- Tests/day: mean=4, min=1, max=11
- IPs/day: mean=2

### September 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **20.5 ms** between the best hour (09:00, 93.6 ms) and the worst (12:00, 114.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (36 tests); quietest: 17:00 (3)
- Median RTT: best at 09:00 (93.6 ms), worst at 12:00 (114.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 32 | 95.1 | 33.9 | 0.0000 |
| Tuesday | 44 | 97.8 | 26.2 | 0.0009 |
| Wednesday | 45 | 96.8 | 26.4 | 0.0246 |
| Thursday | 39 | 100.8 | 29.9 | 0.0182 |
| Friday | 37 | 104.1 | 21.6 | 0.0064 |
| Saturday | 4 | 95.1 | 54.3 | 0.0601 |
| Sunday | 3 | 110.1 | 35.3 | 0.0002 |

- Tests/day: mean=8, min=1, max=14
- IPs/day: mean=4

### October 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **86.1 ms** between the best hour (07:00, 88.4 ms) and the worst (02:00, 174.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (52 tests); quietest: 02:00 (1)
- Median RTT: best at 07:00 (88.4 ms), worst at 02:00 (174.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 24 | 101.3 | 32.4 | 0.0312 |
| Tuesday | 57 | 99.5 | 27.6 | 0.0140 |
| Wednesday | 49 | 96.0 | 32.4 | 0.0439 |
| Thursday | 56 | 96.7 | 36.5 | 0.0420 |
| Friday | 39 | 97.2 | 26.4 | 0.0088 |
| Saturday | 1 | 174.5 | 54.4 | 0.1389 |
| Sunday | 2 | 106.2 | 34.1 | 0.0001 |

- Tests/day: mean=9, min=1, max=18
- IPs/day: mean=3

### November 2026

_Day-of-week and hour-of-day are in local time (America/St_Lucia)._

There is a pronounced diurnal RTT swing of **92.9 ms** between the best hour (01:00, 83.1 ms) and the worst (02:00, 176.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (55 tests); quietest: 01:00 (1)
- Median RTT: best at 01:00 (83.1 ms), worst at 02:00 (176.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 43 | 97.0 | 22.0 | 0.0079 |
| Tuesday | 46 | 103.1 | 31.7 | 0.0111 |
| Wednesday | 48 | 97.0 | 35.2 | 0.0170 |
| Thursday | 36 | 106.4 | 13.6 | 0.0014 |
| Friday | 46 | 95.2 | 18.2 | 0.0001 |
| Saturday | 14 | 122.0 | 0.8 | 0.0000 |
| Sunday | 14 | 117.8 | 7.8 | 0.0000 |

- Tests/day: mean=9, min=2, max=17
- IPs/day: mean=4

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
| bog02 | 0.0% | 59 |
| bog05 | 0.0% | 69 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.98, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 8.06 | 11.29 | 59 |
| bog05 | 4.20 | 4.21 | 69 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 16
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 128 measurements have a reverse traceroute (0.0%)

### February 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 163 |
| bog05 | 0.0% | 174 |

The median detour ratio $\rho = 4.20$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.68, median=4.20
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.26 | 4.21 | 163 |
| bog05 | 4.19 | 4.19 | 174 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 25
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 337 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 225 |
| bog05 | 0.0% | 197 |
| bvb1916 | 0.0% | 14 |

The median detour ratio $\rho = 4.19$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.79, median=4.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.80 | 4.19 | 225 |
| bog05 | 4.19 | 4.19 | 197 |
| bvb1916 | 13.21 | 12.93 | 14 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 28
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 436 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 326 |
| bog05 | 0.0% | 409 |
| bvb1916 | 0.0% | 50 |

The median detour ratio $\rho = 4.19$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.83, median=4.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.38 | 4.20 | 326 |
| bog05 | 4.19 | 4.18 | 409 |
| bvb1916 | 12.99 | 12.89 | 50 |

Path stability is high: 97.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 34
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 785 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 607 |
| bog05 | 0.0% | 597 |
| bvb1916 | 0.0% | 33 |

The median detour ratio $\rho = 4.22$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.99, median=4.22
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.93 | 4.77 | 607 |
| bog05 | 4.37 | 4.19 | 597 |
| bvb1916 | 17.38 | 19.40 | 33 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 35
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 1,237 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 1.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 2.3% | 435 |
| bog05 | 0.2% | 426 |
| bvb1916 | 0.0% | 32 |

The median detour ratio $\rho = 4.26$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.00, median=4.26
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.21 | 4.20 | 435 |
| bog05 | 5.31 | 6.03 | 426 |
| bvb1916 | 12.38 | 12.21 | 32 |

Path stability is high: 97.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 37
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 893 measurements have a reverse traceroute (0.3%)

### July 2025

Reachability is low at 1.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 1.2% | 334 |
| bog05 | 1.9% | 362 |
| bvb1916 | 1.5% | 68 |

The median detour ratio $\rho = 10.13$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.89, median=10.13
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 10.98 | 11.29 | 334 |
| bog05 | 4.15 | 4.17 | 362 |
| bvb1916 | 12.62 | 12.37 | 68 |

Path stability is high: 86.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 29
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 86.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 764 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 5.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 5.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 4.8% | 146 |
| bog05 | 5.7% | 105 |
| bvb1916 | 20.0% | 5 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.59$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.59, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 9.85 | 11.29 | 146 |
| bog05 | 4.21 | 4.20 | 105 |
| bvb1916 | 12.64 | 12.40 | 5 |

Path stability is high: 83.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 12
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 256 measurements have a reverse traceroute (2.3%)

### September 2025

Reachability is low at 2.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 2.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 4.9% | 41 |
| bog05 | 0.0% | 39 |
| bvb1916 | 0.0% | 7 |

The median detour ratio $\rho = 5.81$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.69, median=5.81
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 8.70 | 11.30 | 41 |
| bog05 | 5.80 | 5.81 | 39 |
| bvb1916 | 12.26 | 12.33 | 7 |

Path stability is high: 90.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 11
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 90.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 87 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is low at 2.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 2.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 2.7% | 112 |
| bog05 | 2.3% | 129 |
| bvb1916 | 0.0% | 20 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.01$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.01, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 9.26 | 11.35 | 112 |
| bog05 | 4.24 | 4.21 | 129 |
| bvb1916 | 12.22 | 12.22 | 20 |

Path stability is high: 96.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 28
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 96.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 261 measurements have a reverse traceroute (1.1%)

### November 2025

Reachability is low at 4.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 4.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 3.2% | 62 |
| bog05 | 6.5% | 62 |
| bvb1916 | 0.0% | 16 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.67, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 9.93 | 11.35 | 62 |
| bog05 | 4.13 | 4.21 | 62 |
| bvb1916 | 12.63 | 12.65 | 16 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 21
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 140 measurements have a reverse traceroute (0.7%)

### December 2025

Reachability is low at 14.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 14.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 12.5% | 8 |
| bog05 | 16.7% | 12 |
| bvb1916 | 0.0% | 1 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.13$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.13, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 11.32 | 11.35 | 8 |
| bog05 | 3.91 | 4.21 | 12 |
| bvb1916 | 12.25 | 12.25 | 1 |

Path stability is low: only 0.0% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 0.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 21 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is low at 3.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 3.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 3.0% | 67 |
| bog05 | 1.7% | 60 |
| bvb1916 | 20.0% | 10 |

The median detour ratio $\rho = 4.22$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.05, median=4.22
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.32 | 4.22 | 67 |
| bog05 | 4.70 | 4.20 | 60 |
| bvb1916 | 12.13 | 12.20 | 10 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 21
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 137 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 0.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 1.1% | 90 |
| bog05 | 0.0% | 83 |
| bvb1916 | 0.0% | 10 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.65, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.22 | 4.22 | 90 |
| bog05 | 4.20 | 4.20 | 83 |
| bvb1916 | 12.20 | 12.20 | 10 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 26
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 183 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 11 |
| bog05 | 0.0% | 7 |
| bvb1916 | 0.0% | 4 |

The median detour ratio $\rho = 4.19$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.63, median=4.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.20 | 4.20 | 11 |
| bog05 | 4.18 | 4.18 | 7 |
| bvb1916 | 12.14 | 12.14 | 4 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 22 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 4 |
| bog05 | 0.0% | 10 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.21, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.21 | 4.21 | 4 |
| bog05 | 4.21 | 4.21 | 10 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 14 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 1.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 2.3% | 43 |
| bog05 | 1.3% | 78 |
| bvb1916 | 0.0% | 12 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.93, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.19 | 4.21 | 43 |
| bog05 | 4.20 | 4.21 | 78 |
| bvb1916 | 12.34 | 12.30 | 12 |

Path stability is high: 93.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 16
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 93.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 133 measurements have a reverse traceroute (1.5%)

### June 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 34 |
| bog05 | 0.0% | 84 |
| bvb1916 | 0.0% | 10 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.56, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.87 | 4.21 | 34 |
| bog05 | 4.00 | 4.21 | 84 |
| bvb1916 | 11.61 | 12.39 | 10 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 19
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7 / 128 measurements have a reverse traceroute (5.5%)

### July 2026

Reachability is low at 6.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 6.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 40.0% | 5 |
| bog05 | 3.7% | 54 |
| bvb1916 | 8.3% | 12 |
| mia02 | 0.0% | 1 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.43, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.77 | 2.76 | 5 |
| bog05 | 4.07 | 4.21 | 54 |
| bvb1916 | 12.13 | 12.55 | 12 |
| mia02 | 2.09 | 2.09 | 1 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 72 measurements have a reverse traceroute (1.4%)

### August 2026

Reachability is low at 15.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 15.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 13.1% | 61 |
| bog05 | 14.5% | 55 |
| bvb1916 | 42.9% | 7 |

The median detour ratio $\rho = 2.75$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.35, median=2.75
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.13 | 2.75 | 61 |
| bog05 | 3.04 | 2.72 | 55 |
| bvb1916 | 7.70 | 9.83 | 7 |

Path stability is high: 95.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 24
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 95.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 16 / 123 measurements have a reverse traceroute (13.0%)

### September 2026

Reachability is low at 3.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 3.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 5.8% | 86 |
| bog05 | 2.0% | 99 |
| bvb1916 | 5.3% | 19 |

The median detour ratio $\rho = 2.73$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.40, median=2.73
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.74 | 2.75 | 86 |
| bog05 | 2.72 | 2.72 | 99 |
| bvb1916 | 9.87 | 9.90 | 19 |

Path stability is low: only 25.0% of flows consistently use the same AS path, averaging 1.75 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 28
- Mean distinct AS paths per flow: 1.75
- Flows with a single stable path: 25.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17 / 204 measurements have a reverse traceroute (8.3%)

### October 2026

Reachability is low at 1.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 98 |
| bog05 | 3.5% | 113 |
| bvb1916 | 0.0% | 17 |

The median detour ratio $\rho = 2.74$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.30, median=2.74
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.76 | 2.76 | 98 |
| bog05 | 2.73 | 2.73 | 113 |
| bvb1916 | 10.27 | 9.90 | 17 |

Path stability is moderate: 73.1% of flows use a single AS path, with an average of 1.27 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 26
- Mean distinct AS paths per flow: 1.27
- Flows with a single stable path: 73.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17 / 228 measurements have a reverse traceroute (7.5%)

### November 2026

Reachability is low at 11.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 11.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 10.9% | 110 |
| bog05 | 9.9% | 111 |
| bvb1916 | 23.1% | 26 |

The median detour ratio $\rho = 2.76$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.40, median=2.76
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.83 | 2.85 | 110 |
| bog05 | 2.73 | 2.73 | 111 |
| bvb1916 | 8.67 | 9.90 | 26 |

Path stability is high: 96.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 30
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 96.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 36 / 247 measurements have a reverse traceroute (14.6%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS3257**, adding a mean of **18.6 ms** per traceroute (11.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 18.6 | 10.7 | 11.7% | 128 |
| [AS6762](https://asrank.caida.org/asns/6762) | 100.2 | 95.1 | 64.0% | 69 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.8 | 55.1 | 36.2% | 59 |

By country, **US** contributes the most to RTT with a mean of 8.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.4 | 0.3 | 548 |
| CO | 49.2 | 53.5 | 165 |
| ES | 0.4 | 0.0 | 45 |

### February 2025

The single largest RTT contributor is **AS3257**, adding a mean of **17.1 ms** per traceroute (11.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 17.1 | 8.9 | 11.4% | 337 |
| [AS6762](https://asrank.caida.org/asns/6762) | 103.8 | 95.9 | 66.7% | 174 |
| [AS12956](https://asrank.caida.org/asns/12956) | 61.2 | 55.5 | 40.9% | 163 |

By country, **US** contributes the most to RTT with a mean of 8.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.5 | 0.5 | 1,423 |
| CO | 45.3 | 54.3 | 478 |
| ES | 0.6 | 0.0 | 104 |

### March 2025

The single largest RTT contributor is **AS3257**, adding a mean of **22.3 ms** per traceroute (15.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 22.3 | 27.5 | 15.8% | 436 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.5 | 55.1 | 42.6% | 225 |
| [AS6762](https://asrank.caida.org/asns/6762) | 98.4 | 91.9 | 70.6% | 197 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.7 | 0.3 | 0.3% | 14 |
| [AS2914](https://asrank.caida.org/asns/2914) | 8.6 | 1.7 | 3.9% | 14 |
| [AS33576](https://asrank.caida.org/asns/33576) | 6.4 | 0.2 | 2.9% | 14 |

By country, **US** contributes the most to RTT with a mean of 8.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.8 | 0.4 | 1,840 |
| CO | 35.1 | 53.0 | 744 |
| BR | 25.6 | 10.0 | 72 |
| ES | 1.3 | 0.3 | 22 |
| us | 8.6 | 1.7 | 14 |

### April 2025

The single largest RTT contributor is **AS3257**, adding a mean of **18.6 ms** per traceroute (11.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 18.6 | 9.0 | 11.9% | 769 |
| [AS6762](https://asrank.caida.org/asns/6762) | 118.8 | 95.8 | 77.3% | 406 |
| [AS12956](https://asrank.caida.org/asns/12956) | 83.9 | 55.6 | 56.5% | 313 |
| [AS1916](https://asrank.caida.org/asns/1916) | 1.1 | 0.4 | 0.5% | 50 |
| [AS33576](https://asrank.caida.org/asns/33576) | 4.2 | 2.7 | 1.8% | 50 |
| [AS174](https://asrank.caida.org/asns/174) | 5.2 | 0.7 | 2.0% | 42 |
| [AS2914](https://asrank.caida.org/asns/2914) | 3.1 | 0.1 | 1.5% | 8 |

By country, **US** contributes the most to RTT with a mean of 12.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.6 | 0.4 | 3,262 |
| CO | 39.9 | 53.1 | 1,203 |
| BR | 36.0 | 50.9 | 189 |
| us | 3.1 | 0.1 | 8 |

### May 2025

The single largest RTT contributor is **AS3257**, adding a mean of **18.2 ms** per traceroute (11.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 18.2 | 10.2 | 11.0% | 1,229 |
| [AS12956](https://asrank.caida.org/asns/12956) | 72.5 | 55.4 | 45.5% | 599 |
| [AS6762](https://asrank.caida.org/asns/6762) | 120.1 | 93.1 | 74.5% | 597 |
| [AS1916](https://asrank.caida.org/asns/1916) | 27.0 | 0.5 | 10.2% | 33 |
| [AS2914](https://asrank.caida.org/asns/2914) | 4.4 | 3.7 | 1.6% | 33 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.0 | 0.0 | 0.4% | 33 |

By country, **US** contributes the most to RTT with a mean of 10.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.3 | 0.3 | 5,438 |
| CO | 44.6 | 53.7 | 1,825 |
| BR | 24.0 | 11.8 | 245 |
| ES | 0.5 | 0.4 | 47 |
| us | 1.3 | 0.1 | 33 |

### June 2025

The single largest RTT contributor is **AS3257**, adding a mean of **17.6 ms** per traceroute (8.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 17.6 | 11.8 | 8.6% | 872 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.7 | 55.3 | 29.9% | 435 |
| [AS6762](https://asrank.caida.org/asns/6762) | 94.6 | 90.5 | 49.2% | 426 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.9 | 0.0 | 0.3% | 32 |
| [AS1916](https://asrank.caida.org/asns/1916) | 3.4 | 0.3 | 1.4% | 32 |
| [AS2914](https://asrank.caida.org/asns/2914) | 3.2 | 2.4 | 1.2% | 32 |
| [AS23520](https://asrank.caida.org/asns/23520) | 44.9 | 52.2 | 24.8% | 21 |
| [AS174](https://asrank.caida.org/asns/174) | 0.3 | 0.0 | 0.3% | 12 |
| [AS15344](https://asrank.caida.org/asns/15344) | 37.0 | 16.3 | 10.0% | 11 |
| [AS1299](https://asrank.caida.org/asns/1299) | 22.8 | 22.8 | 9.8% | 8 |

By country, **US** contributes the most to RTT with a mean of 14.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.0 | 0.9 | 4,211 |
| CO | 30.8 | 52.4 | 776 |
| BR | 34.0 | 34.1 | 128 |
| ES | 0.3 | 0.0 | 125 |
| us | 2.4 | 0.4 | 32 |
| CW | 1.8 | 0.0 | 13 |
| PR | 16.7 | 16.7 | 8 |
| LC | 15.5 | 16.3 | 6 |

### July 2025

The single largest RTT contributor is **AS3257**, adding a mean of **18.6 ms** per traceroute (9.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 18.6 | 16.5 | 9.1% | 744 |
| [AS6762](https://asrank.caida.org/asns/6762) | 115.9 | 95.3 | 63.9% | 362 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.7 | 54.9 | 31.2% | 329 |
| [AS1916](https://asrank.caida.org/asns/1916) | 9.7 | 0.4 | 3.8% | 68 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.5 | 0.0 | 0.2% | 67 |
| [AS2914](https://asrank.caida.org/asns/2914) | 2.1 | 3.0 | 0.7% | 49 |
| [AS174](https://asrank.caida.org/asns/174) | 6.9 | 0.3 | 5.6% | 26 |
| [AS23520](https://asrank.caida.org/asns/23520) | 25.7 | 13.9 | 7.4% | 15 |
| [AS15344](https://asrank.caida.org/asns/15344) | 25.1 | 13.5 | 7.7% | 12 |

By country, **US** contributes the most to RTT with a mean of 15.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.7 | 0.7 | 3,517 |
| BR | 23.6 | 9.4 | 464 |
| CO | 54.5 | 53.9 | 379 |
| ES | 0.3 | 0.0 | 329 |
| us | 0.6 | 0.0 | 49 |
| CW | 10.3 | 0.0 | 15 |
| LC | 23.2 | 11.0 | 13 |

### August 2025

The single largest RTT contributor is **AS3257**, adding a mean of **22.2 ms** per traceroute (12.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 22.2 | 27.8 | 12.0% | 232 |
| [AS12956](https://asrank.caida.org/asns/12956) | 61.1 | 56.3 | 34.1% | 144 |
| [AS6762](https://asrank.caida.org/asns/6762) | 100.8 | 95.3 | 54.6% | 105 |
| [AS23520](https://asrank.caida.org/asns/23520) | 12.8 | 16.0 | 4.9% | 22 |
| [AS174](https://asrank.caida.org/asns/174) | 38.4 | 53.4 | 23.6% | 16 |
| [AS15344](https://asrank.caida.org/asns/15344) | 16.5 | 17.8 | 9.8% | 14 |
| [AS1916](https://asrank.caida.org/asns/1916) | 18.5 | 0.8 | 5.6% | 4 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.2 | 0.0 | 0.1% | 4 |

By country, **US** contributes the most to RTT with a mean of 10.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.4 | 0.4 | 996 |
| CO | 53.6 | 56.4 | 281 |
| ES | 0.2 | 0.0 | 125 |
| BR | 22.8 | 4.0 | 36 |
| LC | 15.4 | 16.7 | 15 |
| CW | 1.7 | 0.0 | 10 |

### September 2025

The single largest RTT contributor is **AS3257**, adding a mean of **19.6 ms** per traceroute (9.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 19.6 | 22.9 | 9.9% | 85 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.4 | 55.6 | 31.4% | 41 |
| [AS6762](https://asrank.caida.org/asns/6762) | 96.3 | 90.9 | 49.3% | 39 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.0 | 0.1 | 0.3% | 8 |
| [AS174](https://asrank.caida.org/asns/174) | 19.5 | 0.9 | 16.6% | 6 |
| [AS2914](https://asrank.caida.org/asns/2914) | 3.1 | 0.1 | 1.3% | 3 |
| [AS15344](https://asrank.caida.org/asns/15344) | 19.2 | 19.2 | 16.5% | 2 |
| [AS23520](https://asrank.caida.org/asns/23520) | 0.8 | 0.8 | 0.7% | 2 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 14.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.1 | 1.2 | 405 |
| CO | 38.1 | 52.9 | 58 |
| ES | 0.2 | 0.0 | 27 |
| BR | 42.4 | 57.5 | 21 |
| us | 3.1 | 0.1 | 3 |
| LC | 19.2 | 19.2 | 2 |

### October 2025

The single largest RTT contributor is **AS3257**, adding a mean of **19.5 ms** per traceroute (10.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 19.5 | 6.7 | 10.4% | 252 |
| [AS6762](https://asrank.caida.org/asns/6762) | 118.7 | 97.9 | 64.0% | 129 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.0 | 56.1 | 34.6% | 112 |
| [AS174](https://asrank.caida.org/asns/174) | 10.5 | 0.5 | 5.9% | 24 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.5 | 0.0 | 0.2% | 20 |
| [AS23520](https://asrank.caida.org/asns/23520) | 11.6 | 6.7 | 9.8% | 8 |
| [AS15344](https://asrank.caida.org/asns/15344) | 4.0 | 1.4 | 1.7% | 6 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.1 | 0.0 | 0.0% | 5 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 9.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.1 | 0.4 | 1,121 |
| CO | 58.2 | 55.0 | 293 |
| BR | 34.4 | 14.3 | 87 |
| ES | 0.7 | 0.0 | 86 |
| LC | 4.0 | 1.4 | 6 |
| PR | 16.2 | 16.2 | 2 |
| us | 0.0 | 0.0 | 1 |

### November 2025

The single largest RTT contributor is **AS3257**, adding a mean of **20.6 ms** per traceroute (10.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 20.6 | 25.3 | 10.1% | 134 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.3 | 55.9 | 34.8% | 62 |
| [AS6762](https://asrank.caida.org/asns/6762) | 101.9 | 96.3 | 56.6% | 62 |
| [AS174](https://asrank.caida.org/asns/174) | 0.9 | 0.5 | 0.3% | 16 |
| [AS33576](https://asrank.caida.org/asns/33576) | 3.2 | 0.2 | 1.2% | 16 |
| [AS1916](https://asrank.caida.org/asns/1916) | 10.6 | 0.0 | 4.0% | 12 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1.9 | 1.0 | 1.7% | 6 |
| [AS23520](https://asrank.caida.org/asns/23520) | 0.9 | 0.0 | 0.8% | 6 |
| [AS1299](https://asrank.caida.org/asns/1299) | 57.6 | 57.6 | 53.6% | 2 |

By country, **US** contributes the most to RTT with a mean of 9.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.4 | 0.5 | 605 |
| CO | 54.4 | 55.4 | 137 |
| BR | 27.9 | 11.6 | 88 |
| ES | 0.2 | 0.0 | 53 |
| CW | 0.9 | 0.0 | 6 |
| LC | 1.9 | 1.0 | 6 |

### December 2025

The single largest RTT contributor is **AS3257**, adding a mean of **16.6 ms** per traceroute (9.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 16.6 | 11.0 | 9.3% | 16 |
| [AS6762](https://asrank.caida.org/asns/6762) | 97.2 | 100.8 | 43.7% | 11 |
| [AS12956](https://asrank.caida.org/asns/12956) | 67.9 | 59.3 | 39.9% | 8 |
| [AS15344](https://asrank.caida.org/asns/15344) | 3.6 | 3.6 | 0.5% | 2 |
| [AS23520](https://asrank.caida.org/asns/23520) | 0.0 | 0.0 | 0.0% | 2 |
| [AS1299](https://asrank.caida.org/asns/1299) | 63.1 | 63.1 | 35.6% | 1 |
| [AS174](https://asrank.caida.org/asns/174) | 0.6 | 0.6 | 0.2% | 1 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 9.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.2 | 1.4 | 79 |
| CO | 58.0 | 56.1 | 21 |
| ES | 0.0 | 0.0 | 9 |
| BR | 15.4 | 8.2 | 8 |
| LC | 3.6 | 3.6 | 2 |

### January 2026

The single largest RTT contributor is **AS3257**, adding a mean of **22.8 ms** per traceroute (12.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 22.8 | 28.1 | 12.4% | 132 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.7 | 56.4 | 34.1% | 67 |
| [AS6762](https://asrank.caida.org/asns/6762) | 106.3 | 101.6 | 54.1% | 60 |
| [AS174](https://asrank.caida.org/asns/174) | 0.7 | 0.3 | 0.2% | 10 |
| [AS33576](https://asrank.caida.org/asns/33576) | 3.2 | 0.2 | 1.0% | 8 |
| [AS15344](https://asrank.caida.org/asns/15344) | 0.8 | 0.2 | 0.1% | 5 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.9 | 0.0 | 1.4% | 5 |
| [AS1916](https://asrank.caida.org/asns/1916) | 13.9 | 8.5 | 3.0% | 4 |
| [AS1299](https://asrank.caida.org/asns/1299) | 57.7 | 57.7 | 25.9% | 2 |

By country, **US** contributes the most to RTT with a mean of 9.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.9 | 0.9 | 581 |
| CO | 40.2 | 53.8 | 199 |
| BR | 28.5 | 14.4 | 47 |
| LC | 0.6 | 0.0 | 7 |
| ES | 0.0 | 0.0 | 1 |

### February 2026

The single largest RTT contributor is **AS3257**, adding a mean of **22.1 ms** per traceroute (12.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 22.1 | 28.5 | 12.3% | 182 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.7 | 56.2 | 33.2% | 90 |
| [AS6762](https://asrank.caida.org/asns/6762) | 102.5 | 97.2 | 57.8% | 83 |
| [AS174](https://asrank.caida.org/asns/174) | 6.7 | 0.5 | 5.4% | 11 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.4 | 0.1 | 0.1% | 10 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.7 | 0.2 | 0.3% | 4 |
| [AS15344](https://asrank.caida.org/asns/15344) | 0.0 | 0.0 | 0.0% | 1 |
| [AS23520](https://asrank.caida.org/asns/23520) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 9.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.6 | 1.2 | 754 |
| CO | 39.8 | 53.7 | 266 |
| BR | 24.9 | 14.3 | 53 |
| LC | 0.0 | 0.0 | 1 |

### March 2026

The single largest RTT contributor is **AS3257**, adding a mean of **26.6 ms** per traceroute (13.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 26.6 | 29.2 | 13.4% | 22 |
| [AS12956](https://asrank.caida.org/asns/12956) | 79.5 | 56.3 | 45.1% | 11 |
| [AS6762](https://asrank.caida.org/asns/6762) | 94.9 | 95.2 | 52.4% | 7 |
| [AS174](https://asrank.caida.org/asns/174) | 0.6 | 0.6 | 0.2% | 4 |
| [AS33576](https://asrank.caida.org/asns/33576) | 7.5 | 0.0 | 2.6% | 4 |
| [AS1916](https://asrank.caida.org/asns/1916) | 17.7 | 17.7 | 6.4% | 2 |

By country, **US** contributes the most to RTT with a mean of 12.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.0 | 2.4 | 94 |
| CO | 35.5 | 53.5 | 30 |
| BR | 28.9 | 12.0 | 20 |

### April 2026

The single largest RTT contributor is **AS3257**, adding a mean of **12.6 ms** per traceroute (8.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 12.6 | 5.0 | 8.7% | 14 |
| [AS6762](https://asrank.caida.org/asns/6762) | 91.8 | 88.8 | 70.7% | 10 |
| [AS12956](https://asrank.caida.org/asns/12956) | 56.4 | 56.4 | 37.5% | 4 |

By country, **US** contributes the most to RTT with a mean of 8.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.7 | 0.6 | 57 |
| CO | 43.4 | 56.5 | 19 |

### May 2026

The single largest RTT contributor is **AS3257**, adding a mean of **18.9 ms** per traceroute (13.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 18.9 | 11.1 | 13.0% | 129 |
| [AS6762](https://asrank.caida.org/asns/6762) | 98.7 | 95.3 | 83.0% | 78 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.7 | 56.4 | 40.9% | 46 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.4 | 0.0 | 0.7% | 12 |
| [AS174](https://asrank.caida.org/asns/174) | 17.6 | 0.4 | 10.9% | 9 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.4 | 2.7 | 12.0% | 4 |
| [AS2914](https://asrank.caida.org/asns/2914) | 113.0 | 110.0 | 53.8% | 3 |
| [AS1916](https://asrank.caida.org/asns/1916) | 92.6 | 92.6 | 36.3% | 2 |
| [AS15344](https://asrank.caida.org/asns/15344) | 0.0 | 0.0 | 0.0% | 2 |

By country, **US** contributes the most to RTT with a mean of 10.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.8 | 1.4 | 556 |
| CO | 43.0 | 55.0 | 175 |
| BR | 27.8 | 9.7 | 59 |
| us | 0.0 | 0.0 | 3 |
| LC | 0.0 | 0.0 | 2 |

### June 2026

The single largest RTT contributor is **AS3257**, adding a mean of **13.3 ms** per traceroute (9.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 13.3 | 4.3 | 9.2% | 116 |
| [AS6762](https://asrank.caida.org/asns/6762) | 96.1 | 95.7 | 83.2% | 84 |
| [AS12956](https://asrank.caida.org/asns/12956) | 71.7 | 56.9 | 49.0% | 44 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.7 | 0.0 | 0.5% | 12 |
| [AS33576](https://asrank.caida.org/asns/33576) | 2.7 | 0.0 | 1.1% | 10 |

By country, **US** contributes the most to RTT with a mean of 10.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.7 | 0.5 | 524 |
| CO | 46.8 | 56.6 | 154 |
| BR | 10.9 | 1.2 | 76 |

### July 2026

The single largest RTT contributor is **AS3257**, adding a mean of **9.5 ms** per traceroute (6.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 9.5 | 2.9 | 6.6% | 63 |
| [AS6762](https://asrank.caida.org/asns/6762) | 98.4 | 95.4 | 84.2% | 54 |
| [AS12956](https://asrank.caida.org/asns/12956) | 95.8 | 108.9 | 48.9% | 16 |
| [AS33576](https://asrank.caida.org/asns/33576) | 2.6 | 0.0 | 1.2% | 11 |
| [AS23520](https://asrank.caida.org/asns/23520) | 33.4 | 55.8 | 22.9% | 7 |
| [AS174](https://asrank.caida.org/asns/174) | 34.4 | 53.1 | 10.7% | 5 |
| [AS15344](https://asrank.caida.org/asns/15344) | 0.1 | 0.0 | 0.0% | 5 |
| [AS6461](https://asrank.caida.org/asns/6461) | 6.9 | 6.9 | 6.3% | 2 |

By country, **US** contributes the most to RTT with a mean of 12.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.0 | 0.6 | 303 |
| BR | 12.2 | 5.0 | 89 |
| CO | 62.7 | 62.1 | 63 |
| LC | 5.6 | 0.0 | 13 |
| ES | 0.0 | 0.0 | 1 |

### August 2026

The single largest RTT contributor is **AS3257**, adding a mean of **15.1 ms** per traceroute (13.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 15.1 | 4.4 | 13.7% | 101 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.0 | 0.0 | 0.9% | 101 |
| [AS12956](https://asrank.caida.org/asns/12956) | 56.1 | 52.4 | 47.6% | 65 |
| [AS6762](https://asrank.caida.org/asns/6762) | 69.3 | 64.7 | 60.2% | 55 |
| [AS15344](https://asrank.caida.org/asns/15344) | 1.4 | 0.0 | 1.0% | 19 |
| [AS23520](https://asrank.caida.org/asns/23520) | 54.4 | 53.6 | 20.6% | 19 |
| [AS174](https://asrank.caida.org/asns/174) | 5.2 | 4.9 | 2.3% | 11 |
| [AS1916](https://asrank.caida.org/asns/1916) | 2.5 | 1.2 | 1.2% | 7 |

By country, **US** contributes the most to RTT with a mean of 11.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.1 | 0.3 | 540 |
| CO | 51.8 | 51.7 | 60 |
| LC | 20.0 | 0.0 | 53 |
| BR | 1.6 | 1.0 | 9 |

### September 2026

The single largest RTT contributor is **AS3257**, adding a mean of **6.4 ms** per traceroute (5.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 6.4 | 1.9 | 5.5% | 196 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.8 | 0.0 | 0.7% | 109 |
| [AS12956](https://asrank.caida.org/asns/12956) | 65.1 | 55.1 | 53.8% | 104 |
| [AS6762](https://asrank.caida.org/asns/6762) | 71.0 | 65.2 | 71.6% | 99 |
| [AS1916](https://asrank.caida.org/asns/1916) | 1.6 | 0.9 | 0.8% | 10 |
| [AS15344](https://asrank.caida.org/asns/15344) | 0.6 | 0.0 | 0.1% | 8 |
| [AS23520](https://asrank.caida.org/asns/23520) | 37.2 | 54.6 | 19.5% | 8 |
| [AS174](https://asrank.caida.org/asns/174) | 20.8 | 6.9 | 5.2% | 6 |

By country, **US** contributes the most to RTT with a mean of 8.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.2 | 0.1 | 862 |
| CO | 44.6 | 53.1 | 184 |
| BR | 7.1 | 1.4 | 88 |
| LC | 17.8 | 2.1 | 17 |

### October 2026

The single largest RTT contributor is **AS3257**, adding a mean of **4.9 ms** per traceroute (4.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 4.9 | 1.0 | 4.1% | 224 |
| [AS12956](https://asrank.caida.org/asns/12956) | 64.9 | 54.5 | 58.6% | 115 |
| [AS6762](https://asrank.caida.org/asns/6762) | 72.9 | 65.8 | 73.9% | 113 |
| [AS33576](https://asrank.caida.org/asns/33576) | 2.6 | 0.0 | 1.3% | 27 |
| [AS15344](https://asrank.caida.org/asns/15344) | 0.0 | 0.0 | 0.0% | 4 |
| [AS23520](https://asrank.caida.org/asns/23520) | 39.1 | 50.9 | 28.3% | 4 |
| [AS1916](https://asrank.caida.org/asns/1916) | 1.0 | 1.0 | 0.5% | 1 |

By country, **US** contributes the most to RTT with a mean of 5.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 5.7 | 0.1 | 800 |
| CO | 36.9 | 52.9 | 338 |
| BR | 8.3 | 1.4 | 125 |
| LC | 0.3 | 0.0 | 8 |

### November 2026

The single largest RTT contributor is **AS3257**, adding a mean of **7.9 ms** per traceroute (7.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 7.9 | 2.7 | 7.5% | 212 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.9 | 0.0 | 0.8% | 212 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.7 | 53.9 | 52.5% | 130 |
| [AS6762](https://asrank.caida.org/asns/6762) | 70.3 | 63.7 | 68.4% | 111 |
| [AS15344](https://asrank.caida.org/asns/15344) | 2.2 | 0.4 | 1.2% | 29 |
| [AS23520](https://asrank.caida.org/asns/23520) | 59.4 | 56.0 | 33.7% | 29 |
| [AS1916](https://asrank.caida.org/asns/1916) | 2.3 | 0.9 | 1.2% | 26 |
| [AS174](https://asrank.caida.org/asns/174) | 4.8 | 1.3 | 2.0% | 18 |

By country, **US** contributes the most to RTT with a mean of 10.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.4 | 0.2 | 1,088 |
| PA | 52.8 | 52.6 | 76 |
| LC | 24.4 | 5.3 | 62 |
| BR | 19.3 | 0.7 | 41 |
| CO | 53.6 | 53.2 | 34 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| bog02 | 46.1% | 48.4% | +2.3pp |
| bog05 | 53.9% | 51.6% | -2.3pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 6.9 | 7.0 | +0.0 |
| **AS Path Length** (mean) | 2.0 | 2.0 | 0.0 |
| **Geo Distance** (mean) | 10628.1 km | 10091.4 km | -536.7 km |
| **Countries Traversed** (mean) | 2.2 | 2.2 | -0.0 |

### IXP Crossing

- **January 2025:** 0.0% (0 / 128)
- **February 2025:** 0.0% (0 / 337)


### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 128 | 337 |
| Unique transit ASNs | 1 | 1 |
| HHI | 1.000 | 1.000 |
| Top-1 share | 100.0% | 100.0% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $>5{,}000$ km | 0.0002 | 0.0013 | 128 | 337 |
