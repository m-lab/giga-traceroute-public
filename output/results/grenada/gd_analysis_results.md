# Grenada School Traceroute Analysis Results

**Country:** Grenada (GD)  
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
| School measurements | 503 | 1,931 | 2,216 | 1,199 | 1,681 | 903 | 652 | 69 | 68 | 93 | 62 | 49 | 59 | 52 | 72 | 31 | 93 | 6 | 137 | 126 | 181 | 195 | 380 |
| …with a usable traceroute | 503 (100.0%) | 1,931 (100.0%) | 2,216 (100.0%) | 1,199 (100.0%) | 1,681 (100.0%) | 903 (100.0%) | 652 (100.0%) | 69 (100.0%) | 68 (100.0%) | 93 (100.0%) | 62 (100.0%) | 49 (100.0%) | 59 (100.0%) | 52 (100.0%) | 72 (100.0%) | 31 (100.0%) | 93 (100.0%) | 6 (100.0%) | 137 (100.0%) | 126 (100.0%) | 181 (100.0%) | 195 (100.0%) | 380 (100.0%) |
| Total rows | 503 | 1,931 | 2,216 | 1,199 | 1,681 | 903 | 652 | 69 | 68 | 93 | 62 | 49 | 59 | 52 | 72 | 31 | 93 | 6 | 137 | 126 | 181 | 195 | 380 |
| Unique school IPs | 78 | 147 | 172 | 107 | 157 | 126 | 61 | 4 | 6 | 12 | 15 | 6 | 6 | 10 | 38 | 5 | 21 | 2 | 5 | 8 | 36 | 30 | 107 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 39 |
| …from schools geolocated abroad | 95 | 359 | 567 | 283 | 400 | 163 | 8 | 1 | 3 | 13 | 17 | 6 | 4 | 9 | 8 | 2 | 62 | 0 | 0 | 7 | 43 | 61 | 88 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 17 | 35 | 84 |
| …not run by the Giga Meter app | 503 | 1,931 | 2,216 | 1,199 | 1,681 | 903 | 652 | 69 | 68 | 93 | 60 | 44 | 57 | 48 | 54 | 31 | 76 | 4 | 137 | 87 | 39 | 17 | 49 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-29 | 2025-09-01 to 2025-09-29 | 2025-10-01 to 2025-10-31 | 2025-11-03 to 2025-11-28 | 2025-12-03 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-08 | 2026-04-03 to 2026-04-30 | 2026-05-09 to 2026-05-27 | 2026-06-29 to 2026-06-29 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

88 school tests (23.2%) in November 2026 are from schools GIGA lists in Grenada that geolocation places elsewhere (DM 88). They are counted here.

57 tests geolocated here were dropped because their IP is listed by more than one country in the same month.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bog02 | 243 | 922 | 905 | 540 | 832 | 406 | 255 | 35 | 34 | 34 | 37 | 25 | 27 | 18 | 42 | 13 | 40 | -- | 43 | 65 | 79 | 84 | 165 | 48.3% | 47.7% | 40.8% | 45.0% | 49.5% | 45.0% | 39.1% | 50.7% | 50.0% | 36.6% | 59.7% | 51.0% | 45.8% | 34.6% | 58.3% | 41.9% | 43.0% | 0.0% | 31.4% | 51.6% | 43.6% | 43.1% | 43.4% |
| bog05 | 260 | 1,009 | 1,260 | 571 | 800 | 457 | 345 | 33 | 33 | 47 | 25 | 21 | 27 | 30 | 25 | 14 | 47 | 6 | 84 | 55 | 80 | 98 | 182 | 51.7% | 52.3% | 56.9% | 47.6% | 47.6% | 50.6% | 52.9% | 47.8% | 48.5% | 50.5% | 40.3% | 42.9% | 45.8% | 57.7% | 34.7% | 45.2% | 50.5% | 100.0% | 61.3% | 43.7% | 44.2% | 50.3% | 47.9% |
| bvb1916 | -- | -- | 51 | 88 | 49 | 40 | 52 | 1 | 1 | 12 | -- | 3 | 5 | 4 | 5 | 4 | 6 | -- | 10 | 6 | 22 | 13 | 33 | 0.0% | 0.0% | 2.3% | 7.3% | 2.9% | 4.4% | 8.0% | 1.4% | 1.5% | 12.9% | 0.0% | 6.1% | 8.5% | 7.7% | 6.9% | 12.9% | 6.5% | 0.0% | 7.3% | 4.8% | 12.2% | 6.7% | 8.7% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 424 | 73 | 1,658 | 131 | 1,790 | 153 | 1,018 | 94 | 1,331 | 138 | 645 | 114 | 462 | 54 | -- | -- | -- | -- | -- | -- | 9 | 4 | -- | -- | -- | -- | -- | -- | 49 | 36 | 1 | 1 | 10 | 7 | 6 | 2 | -- | -- | 9 | 4 | 72 | 31 | 77 | 24 | 230 | 101 |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Ltd. | 34 | 1 | 130 | 2 | 331 | 3 | 111 | 3 | 231 | 3 | 208 | 3 | 186 | 5 | 68 | 3 | 48 | 3 | 73 | 2 | 36 | 2 | 43 | 3 | 55 | 2 | 43 | 4 | 23 | 2 | 28 | 3 | 21 | 2 | -- | -- | 137 | 5 | 116 | 3 | 109 | 5 | 118 | 6 | 150 | 6 |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 45 | 4 | 143 | 14 | 95 | 16 | 70 | 10 | 116 | 15 | 50 | 9 | 4 | 2 | -- | -- | 1 | 1 | 13 | 9 | 17 | 9 | 6 | 3 | 4 | 4 | 9 | 6 | -- | -- | 2 | 1 | 62 | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS23520](https://asrank.caida.org/asns/23520) | Columbus Networks USA, Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 17 | 1 | 7 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barbados) . | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | -- | -- | -- | -- | 1 | 1 | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 10 autonomous systems connected by 11 observed edges, built from 503 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 11 | 503 |
| AS-city | 23 | 31 | 503 |
- IXP nodes in AS-city graph: **0**

### February 2025

The AS-level graph for this period contains 11 autonomous systems connected by 14 observed edges, built from 1,931 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 14 | 1,931 |
| AS-city | 30 | 43 | 1,931 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 12 autonomous systems connected by 14 observed edges, built from 2,214 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 14 | 2,214 |
| AS-city | 40 | 62 | 2,215 |
- IXP nodes in AS-city graph: **0**

### April 2025

The AS-level graph for this period contains 14 autonomous systems connected by 21 observed edges, built from 1,194 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 21 | 1,194 |
| AS-city | 39 | 71 | 1,199 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 15 autonomous systems connected by 19 observed edges, built from 1,649 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 19 | 1,649 |
| AS-city | 50 | 88 | 1,677 |
- IXP nodes in AS-city graph: **0**

### June 2025

The AS-level graph for this period contains 14 autonomous systems connected by 21 observed edges, built from 866 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 21 | 866 |
| AS-city | 41 | 74 | 903 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 14 autonomous systems connected by 21 observed edges, built from 650 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 21 | 650 |
| AS-city | 34 | 55 | 652 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 66 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 66 |
| AS-city | 23 | 34 | 69 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 11 autonomous systems connected by 13 observed edges, built from 63 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 13 | 63 |
| AS-city | 27 | 34 | 68 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 11 autonomous systems connected by 16 observed edges, built from 77 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 16 | 77 |
| AS-city | 22 | 33 | 92 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 55 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 55 |
| AS-city | 24 | 32 | 62 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 48 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 48 |
| AS-city | 24 | 40 | 49 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 9 autonomous systems connected by 9 observed edges, built from 53 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 9 | 53 |
| AS-city | 35 | 49 | 59 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 9 autonomous systems connected by 11 observed edges, built from 46 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 11 | 46 |
| AS-city | 36 | 57 | 52 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 12 autonomous systems connected by 15 observed edges, built from 72 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 15 | 72 |
| AS-city | 37 | 53 | 72 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 10 autonomous systems connected by 11 observed edges, built from 31 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 11 | 31 |
| AS-city | 20 | 24 | 31 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 12 autonomous systems connected by 15 observed edges, built from 87 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 15 | 87 |
| AS-city | 24 | 33 | 93 |
- IXP nodes in AS-city graph: **0**

### June 2026

The AS-level graph for this period contains 3 autonomous systems connected by 2 observed edges, built from 6 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 3 | 2 | 6 |
| AS-city | 7 | 6 | 6 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 56 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 56 |
| AS-city | 18 | 24 | 136 |
- IXP nodes in AS-city graph: **0**

### August 2026

The AS-level graph for this period contains 10 autonomous systems connected by 12 observed edges, built from 83 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 12 | 83 |
| AS-city | 29 | 43 | 126 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 10 autonomous systems connected by 13 observed edges, built from 161 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 13 | 161 |
| AS-city | 27 | 42 | 180 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 10 autonomous systems connected by 13 observed edges, built from 166 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 13 | 166 |
| AS-city | 27 | 41 | 194 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 13 autonomous systems connected by 19 observed edges, built from 361 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 45 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 19 | 361 |
| AS-city | 45 | 66 | 380 |
- IXP nodes in AS-city graph: **3**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 7,460 km (median 4,937 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 8.0 | 7.0 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 7460.1 / 4936.6 | 7460.1 / 4936.6 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **6.9 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 8,535 km (median 4,937 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.9 / 8.0 | 6.9 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 8535.1 / 4936.8 | 8535.1 / 4936.8 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 6,022 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 8.0 | 7.0 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 6022.4 / 4917.0 | 6022.4 / 4917.0 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 6,188 km (median 4,937 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 6187.8 / 4936.6 | 6187.8 / 4936.6 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 7,312 km (median 5,787 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 7311.6 / 5787.1 | 7311.6 / 5787.1 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 7,613 km (median 8,224 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 7613.5 / 8223.7 | 7613.5 / 8223.7 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 10,300 km (median 4,968 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 10300.4 / 4968.1 | 10300.4 / 4968.1 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 10,789 km (median 5,863 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 8.0 | 8.5 / 8.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 10788.5 / 5863.1 | 10788.5 / 5863.1 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **8.9 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 9,915 km (median 7,781 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.9 / 10.0 | 8.9 / 10.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 9914.7 / 7780.6 | 9914.7 / 7780.6 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 8,730 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 9.0 | 8.3 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 8729.6 / 4917.1 | 8729.6 / 4917.1 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 9,532 km (median 5,156 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 8.0 | 8.2 / 8.0 |
| **AS Path Length** | 2.6 / 2.0 | 2.6 / 2.0 |
| **Geographic Distance (km)** | 9532.3 / 5156.3 | 9532.3 / 5156.3 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **10.2 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 11,227 km (median 12,640 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.2 / 9.0 | 10.2 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 11227.4 / 12640.5 | 11227.4 / 12640.5 |
| **Countries Traversed** | 3.6 / 3.0 | 3.6 / 3.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 8,421 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 11.0 | 9.4 / 11.0 |
| **AS Path Length** | 3.3 / 4.0 | 3.3 / 4.0 |
| **Geographic Distance (km)** | 8420.9 / 4917.1 | 8420.9 / 4917.1 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 5,600 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 7.0 | 8.5 / 7.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 5600.2 / 4917.1 | 5600.2 / 4917.1 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,569 km (median 4,947 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 8.0 | 8.5 / 8.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 5569.2 / 4947.1 | 5569.2 / 4947.1 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 5,916 km (median 4,932 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 11.0 | 9.5 / 11.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 5916.3 / 4931.8 | 5916.3 / 4931.8 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **7.2 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 5,379 km (median 4,865 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.2 / 8.0 | 7.2 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 5379.3 / 4865.2 | 5379.3 / 4865.2 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **5.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 4,917 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.0 / 5.0 | 5.0 / 5.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 4917.0 / 4917.0 | 4917.0 / 4917.0 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,583 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 4.0 | 5.5 / 4.0 |
| **AS Path Length** | 1.8 / 1.0 | 1.8 / 1.0 |
| **Geographic Distance (km)** | 5582.5 / 4917.1 | 5582.5 / 4917.1 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **8.5 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 5,108 km (median 4,946 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.5 / 9.0 | 8.5 / 9.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 5107.7 / 4946.2 | 5107.7 / 4946.2 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **8.8 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 5,603 km (median 4,924 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.8 / 9.0 | 8.8 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 5602.5 / 4924.2 | 5602.5 / 4924.2 |
| **Countries Traversed** | 2.5 / 3.0 | 2.5 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **7.9 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 5,429 km (median 4,917 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.9 / 8.0 | 7.9 / 8.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 5429.2 / 4916.7 | 5429.2 / 4916.7 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **8.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 5,181 km (median 4,922 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.7 / 9.0 | 8.7 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 5180.6 / 4922.1 | 5180.6 / 4922.1 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 503 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 503)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 243 |
| bog05 | 0.0% | 0.00 | 260 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 45 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 34 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 424 | -- |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,931 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,931)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 922 |
| bog05 | 0.0% | 0.00 | 1,009 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 143 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 130 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 1,658 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2,216 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,216)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 905 |
| bog05 | 0.0% | 0.00 | 1,260 |
| bvb1916 | 0.0% | 0.00 | 51 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 95 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 331 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 1,790 | -- |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,199 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,199)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 540 |
| bog05 | 0.0% | 0.00 | 571 |
| bvb1916 | 0.0% | 0.00 | 88 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 70 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 111 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 1,018 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,681 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,681)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 832 |
| bog05 | 0.0% | 0.00 | 800 |
| bvb1916 | 0.0% | 0.00 | 49 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 3 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 116 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 231 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 1,331 | -- |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 903 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 903)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 406 |
| bog05 | 0.0% | 0.00 | 457 |
| bvb1916 | 0.0% | 0.00 | 40 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 50 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 208 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 645 | -- |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 652 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 652)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 255 |
| bog05 | 0.0% | 0.00 | 345 |
| bvb1916 | 0.0% | 0.00 | 52 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 4 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 186 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 462 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 69 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 69)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 35 |
| bog05 | 0.0% | 0.00 | 33 |
| bvb1916 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 1 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 68 | -- |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 68 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 68)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 34 |
| bog05 | 0.0% | 0.00 | 33 |
| bvb1916 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 2 | -- |
| [AS23520](https://asrank.caida.org/asns/23520) | Columbus Networks USA, Inc. | 0.0% | 17 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 1 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 48 | -- |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 93 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 93)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 34 |
| bog05 | 0.0% | 0.00 | 47 |
| bvb1916 | 0.0% | 0.00 | 12 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | Columbus Networks USA, Inc. | 0.0% | 7 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 13 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 73 | -- |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 62 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 62)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 37 |
| bog05 | 0.0% | 0.00 | 25 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 17 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 36 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 9 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 49 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 49)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 25 |
| bog05 | 0.0% | 0.00 | 21 |
| bvb1916 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 6 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 43 | -- |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 59 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 59)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 27 |
| bog05 | 0.0% | 0.00 | 27 |
| bvb1916 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 4 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 55 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 52 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 52)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 18 |
| bog05 | 0.0% | 0.00 | 30 |
| bvb1916 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 9 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 43 | -- |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 72 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 72)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 42 |
| bog05 | 0.0% | 0.00 | 25 |
| bvb1916 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 23 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 49 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 31 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 31)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 13 |
| bog05 | 0.0% | 0.00 | 14 |
| bvb1916 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 2 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 28 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 1 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 93 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 93)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 40 |
| bog05 | 0.0% | 0.00 | 47 |
| bvb1916 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 62 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 21 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 10 | -- |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 6 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 6)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog05 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 6 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 137 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 137)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 43 |
| bog05 | 0.0% | 0.00 | 84 |
| bvb1916 | 0.0% | 0.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 137 | -- |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 126 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 126)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 65 |
| bog05 | 0.0% | 0.00 | 55 |
| bvb1916 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 1 | -- |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 116 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 9 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 181 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 181)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 79 |
| bog05 | 0.0% | 0.00 | 80 |
| bvb1916 | 0.0% | 0.00 | 22 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 109 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 72 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 195 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 195)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 84 |
| bog05 | 0.0% | 0.00 | 98 |
| bvb1916 | 0.0% | 0.00 | 13 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 118 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 77 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 3 / 380 = 0.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.8% of tests cross at least one IXP (3 / 380)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 165 |
| bog05 | 0.0% | 0.00 | 182 |
| bvb1916 | 9.1% | 0.09 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 1.3% | 230 | [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) (0.4%), [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) (0.4%), [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) (0.4%) |
| [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grenada Lt. | 0.0% | 150 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) | 1 | BR | bvb1916 |
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 1 | BR | bvb1916 |
| [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) | 1 | BR | bvb1916 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 503 |
| ES | 18.3% | 92 |
| LC | 7.8% | 39 |
| PR | 6.8% | 34 |
| BB | 1.2% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 503 |
| IT | 51.7% **DOMINANT** | 260 |
| ES | 48.3% | 243 |
| LC | 8.9% | 45 |
| JM | 8.9% | 45 |
| NL | 2.6% | 13 |

### February 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,931 |
| ES | 27.1% | 523 |
| LC | 6.7% | 129 |
| PR | 6.6% | 127 |
| BB | 0.7% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,931 |
| IT | 52.3% **DOMINANT** | 1,009 |
| ES | 47.7% | 922 |
| LC | 7.4% | 143 |
| JM | 7.4% | 143 |
| NL | 2.8% | 54 |
| SE | 0.2% | 3 |

### March 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 2,215 |
| CW | 10.3% | 228 |
| ES | 4.9% | 109 |
| LC | 4.2% | 93 |
| JM | 3.3% | 73 |
| PR | 0.4% | 8 |
| CO | 0.1% | 3 |
| BB | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.9% **DOMINANT** | 2,214 |
| IT | 56.9% **DOMINANT** | 1,260 |
| ES | 40.8% | 905 |
| JM | 6.4% | 142 |
| SE | 6.3% | 140 |
| LC | 4.2% | 94 |

### April 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,199 |
| CW | 6.5% | 78 |
| LC | 5.6% | 67 |
| JM | 2.3% | 28 |
| CL | 1.7% | 20 |
| ES | 0.5% | 6 |
| CO | 0.5% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 1,194 |
| IT | 47.6% | 571 |
| ES | 45.0% | 540 |
| JM | 12.4% | 149 |
| LC | 5.6% | 67 |
| SE | 3.3% | 39 |

### May 2025

By IP geolocation, **US** is the dominant transit country, appearing in 99.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.8% **DOMINANT** | 1,677 |
| CW | 7.2% | 121 |
| LC | 6.8% | 114 |
| JM | 4.6% | 78 |
| CL | 4.4% | 74 |
| ES | 2.8% | 47 |
| CH | 2.7% | 45 |
| CO | 1.0% | 16 |
| IT | 0.2% | 4 |
| PR | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.1% **DOMINANT** | 1,649 |
| ES | 49.5% | 832 |
| IT | 47.6% | 800 |
| JM | 8.7% | 147 |
| LC | 6.8% | 114 |
| SE | 5.9% | 100 |
| BB | 0.2% | 3 |

### June 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 903 |
| CW | 9.4% | 85 |
| JM | 5.9% | 53 |
| PR | 4.1% | 37 |
| LC | 4.0% | 36 |
| ES | 2.7% | 24 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.9% **DOMINANT** | 866 |
| IT | 50.6% **DOMINANT** | 457 |
| ES | 45.0% | 406 |
| SE | 8.3% | 75 |
| JM | 7.6% | 69 |
| LC | 4.0% | 36 |

### July 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 652 |
| ES | 37.0% | 241 |
| PR | 19.3% | 126 |
| CW | 8.9% | 58 |
| LC | 0.6% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.7% **DOMINANT** | 650 |
| IT | 52.9% **DOMINANT** | 345 |
| ES | 39.1% | 255 |
| JM | 5.8% | 38 |
| SE | 3.7% | 24 |
| LC | 0.6% | 4 |

### August 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 69 |
| ES | 44.9% | 31 |
| PR | 33.3% | 23 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.7% **DOMINANT** | 66 |
| ES | 50.7% **DOMINANT** | 35 |
| IT | 47.8% | 33 |

### September 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 68 |
| ES | 26.5% | 18 |
| KN | 2.9% | 2 |
| LC | 1.5% | 1 |
| JM | 1.5% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 92.6% **DOMINANT** | 63 |
| ES | 50.0% | 34 |
| IT | 48.5% | 33 |
| BB | 2.9% | 2 |
| LC | 1.5% | 1 |
| JM | 1.5% | 1 |
| SE | 1.5% | 1 |

### October 2025

By IP geolocation, **US** is the dominant transit country, appearing in 98.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.9% **DOMINANT** | 92 |
| ES | 22.6% | 21 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 82.8% **DOMINANT** | 77 |
| IT | 50.5% **DOMINANT** | 47 |
| ES | 36.6% | 34 |
| SE | 6.5% | 6 |
| JM | 1.1% | 1 |

### November 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 62 |
| CW | 46.8% | 29 |
| ES | 35.5% | 22 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 88.7% **DOMINANT** | 55 |
| ES | 59.7% **DOMINANT** | 37 |
| IT | 40.3% | 25 |
| SE | 25.8% | 16 |

### December 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 49 |
| ES | 44.9% | 22 |
| CW | 18.4% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.0% **DOMINANT** | 48 |
| ES | 51.0% **DOMINANT** | 25 |
| IT | 42.9% | 21 |
| SE | 8.2% | 4 |

### January 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 59 |
| ES | 22.0% | 13 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 89.8% **DOMINANT** | 53 |
| ES | 45.8% | 27 |
| IT | 45.8% | 27 |
| SE | 11.9% | 7 |

### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 52 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 88.5% **DOMINANT** | 46 |
| IT | 76.9% **DOMINANT** | 40 |
| ES | 34.6% | 18 |
| SE | 15.4% | 8 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 72 |
| KN | 2.8% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 72 |
| ES | 58.3% **DOMINANT** | 42 |
| IT | 34.7% | 25 |
| SE | 23.6% | 17 |
| JM | 4.2% | 3 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 31 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 31 |
| IT | 45.2% | 14 |
| ES | 41.9% | 13 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 93 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 93.5% **DOMINANT** | 87 |
| IT | 50.5% **DOMINANT** | 47 |
| ES | 43.0% | 40 |
| JM | 3.2% | 3 |

### June 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 6 |
| IT | 100.0% **DOMINANT** | 6 |

### July 2026

By IP geolocation, **US** is the dominant transit country, appearing in 89.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 89.8% **DOMINANT** | 123 |
| ES | 2.9% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IT | 61.3% **DOMINANT** | 84 |
| US | 40.9% | 56 |
| ES | 31.4% | 43 |

### August 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 126 |
| BB | 0.8% | 1 |
| KN | 0.8% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 65.9% **DOMINANT** | 83 |
| ES | 51.6% **DOMINANT** | 65 |
| IT | 43.7% | 55 |
| JM | 7.1% | 9 |
| BB | 0.8% | 1 |

### September 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.4% **DOMINANT** | 180 |
| VI | 1.7% | 3 |
| KN | 1.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 89.0% **DOMINANT** | 161 |
| ES | 45.3% | 82 |
| IT | 44.2% | 80 |
| JM | 19.9% | 36 |

### October 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.5% **DOMINANT** | 194 |
| AG | 10.8% | 21 |
| KN | 4.1% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 85.1% **DOMINANT** | 166 |
| IT | 50.3% **DOMINANT** | 98 |
| ES | 43.6% | 85 |
| JM | 3.1% | 6 |

### November 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 380 |
| PA | 22.1% | 84 |
| VI | 8.9% | 34 |
| AG | 2.1% | 8 |
| KN | 0.8% | 3 |
| DM | 0.3% | 1 |
| BS | 0.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.0% **DOMINANT** | 361 |
| JM | 60.3% **DOMINANT** | 229 |
| IT | 47.9% | 182 |
| ES | 44.5% | 169 |
| LC | 0.8% | 3 |
| DM | 0.3% | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from GD is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

503 of 503 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 69.2% | 348 |
| `GD -> US -> ES -> CO` | 15.1% | 76 |
| `GD -> LC -> US -> CO` | 5.8% | 29 |
| `GD -> PR -> US -> CO` | 5.6% | 28 |
| `GD -> LC -> US -> ES -> CO` | 2.0% | 10 |
| `GD -> BB -> US -> CO` | 1.2% | 6 |
| `GD -> PR -> US -> ES -> CO` | 1.2% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 84.3% | 424 |
| US → CO | 81.7% | 411 |
| US → ES | 18.3% | 92 |
| ES → CO | 18.3% | 92 |
| GD → LC | 7.8% | 39 |
| LC → US | 7.8% | 39 |
| GD → PR | 6.8% | 34 |
| PR → US | 6.8% | 34 |
| GD → BB | 1.2% | 6 |
| BB → US | 1.2% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 503 | 4 | GD (84%) *(first hop)* | -- |
| CO | 503 | 2 | US (82%) **gated** | US |
| ES | 92 | 1 | US (100%) **gated** | US |
| LC | 39 | 1 | GD (100%) *(first hop)* | -- |
| PR | 34 | 1 | GD (100%) *(first hop)* | -- |
| BB | 6 | 1 | GD (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (82%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

1,931 of 1,931 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 60.7% | 1,173 |
| `GD -> US -> ES -> CO` | 25.3% | 488 |
| `GD -> PR -> US -> CO` | 5.8% | 112 |
| `GD -> LC -> US -> CO` | 5.6% | 109 |
| `GD -> LC -> US -> ES -> CO` | 1.0% | 20 |
| `GD -> PR -> US -> ES -> CO` | 0.8% | 15 |
| `GD -> BB -> US -> CO` | 0.7% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 86.0% | 1,661 |
| US → CO | 72.9% | 1,408 |
| US → ES | 27.1% | 523 |
| ES → CO | 27.1% | 523 |
| GD → LC | 6.7% | 129 |
| LC → US | 6.7% | 129 |
| GD → PR | 6.6% | 127 |
| PR → US | 6.6% | 127 |
| GD → BB | 0.7% | 14 |
| BB → US | 0.7% | 14 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,931 | 4 | GD (86%) *(first hop)* | -- |
| CO | 1,931 | 2 | US (73%) | US |
| ES | 523 | 1 | US (100%) **gated** | US |
| LC | 129 | 1 | GD (100%) *(first hop)* | -- |
| PR | 127 | 1 | GD (100%) *(first hop)* | -- |
| BB | 14 | 1 | GD (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

2,216 of 2,216 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 77.6% | 1,720 |
| `GD -> CW -> US -> CO` | 7.3% | 161 |
| `GD -> LC -> US -> CO` | 4.2% | 93 |
| `GD -> JM -> US -> CO` | 3.3% | 73 |
| `GD -> CW -> US -> ES -> CO` | 2.9% | 64 |
| `GD -> US -> BR` | 2.2% | 48 |
| `GD -> US -> ES -> CO` | 2.0% | 44 |
| `GD -> PR -> US -> CO` | 0.3% | 7 |
| `GD -> CO -> CW -> US -> BR` | 0.1% | 3 |
| `GD -> PR -> US -> ES -> CO` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 92.7% | 2,055 |
| GD → US | 81.8% | 1,812 |
| CW → US | 10.3% | 228 |
| GD → CW | 10.2% | 225 |
| US → ES | 4.9% | 109 |
| ES → CO | 4.9% | 109 |
| GD → LC | 4.2% | 93 |
| LC → US | 4.2% | 93 |
| GD → JM | 3.3% | 73 |
| JM → US | 3.3% | 73 |
| US → BR | 2.3% | 51 |
| GD → PR | 0.4% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,215 | 6 | GD (82%) *(first hop)* | -- |
| CO | 2,168 | 3 | US (95%) **gated** | -- |
| CW | 228 | 2 | GD (99%) *(first hop)* | -- |
| ES | 109 | 1 | US (100%) **gated** | US |
| LC | 93 | 1 | GD (100%) *(first hop)* | -- |
| JM | 73 | 1 | GD (100%) *(first hop)* | -- |
| BR | 51 | 1 | US (100%) **gated** | US |
| PR | 8 | 1 | GD (100%) *(first hop)* | -- |
| BB | 1 | 1 | GD (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (95%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

1,199 of 1,199 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 78.7% | 944 |
| `GD -> US -> BR` | 6.8% | 82 |
| `GD -> LC -> US -> CO` | 5.6% | 67 |
| `GD -> CW -> US -> CO` | 4.3% | 51 |
| `GD -> JM -> US -> CO` | 2.1% | 25 |
| `GD -> CW -> US -> CL -> CO` | 1.3% | 15 |
| `GD -> CO -> CW -> US -> BR` | 0.5% | 6 |
| `GD -> CW -> US -> ES -> CO` | 0.3% | 4 |
| `GD -> JM -> US -> CL -> CO` | 0.3% | 3 |
| `GD -> CW -> US -> CL -> ES -> CO` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 90.7% | 1,087 |
| GD → US | 85.6% | 1,026 |
| US → BR | 7.3% | 88 |
| CW → US | 6.5% | 78 |
| GD → CW | 6.0% | 72 |
| GD → LC | 5.6% | 67 |
| LC → US | 5.6% | 67 |
| GD → JM | 2.3% | 28 |
| JM → US | 2.3% | 28 |
| US → CL | 1.7% | 20 |
| CL → CO | 1.5% | 18 |
| ES → CO | 0.5% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,199 | 4 | GD (86%) *(first hop)* | -- |
| CO | 1,117 | 4 | US (97%) **gated** | -- |
| BR | 88 | 1 | US (100%) **gated** | US |
| CW | 78 | 2 | GD (92%) *(first hop)* | -- |
| LC | 67 | 1 | GD (100%) *(first hop)* | -- |
| JM | 28 | 1 | GD (100%) *(first hop)* | -- |
| CL | 20 | 1 | US (100%) **gated** | US |
| ES | 6 | 2 | US (67%) | CW, US |

Gated relationships found: **CO** behind **US** (97%), **BR** behind **US** (100%), **CL** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

1,681 of 1,681 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 77.6% | 1,304 |
| `GD -> LC -> US -> CO` | 6.8% | 114 |
| `GD -> JM -> US -> CO` | 2.6% | 44 |
| `GD -> CW -> US -> CO` | 2.5% | 42 |
| `GD -> US -> BR` | 2.0% | 33 |
| `GD -> US -> ES -> CO` | 1.5% | 26 |
| `GD -> CW -> US -> CL -> CO` | 1.5% | 25 |
| `GD -> JM -> US -> CL -> CO` | 1.4% | 24 |
| `GD -> CW -> CH -> US -> CL -> CO` | 0.9% | 15 |
| `GD -> CW -> CH -> US -> CO` | 0.8% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 90.2% | 1,517 |
| GD → US | 81.1% | 1,363 |
| GD → LC | 6.8% | 114 |
| LC → US | 6.8% | 114 |
| GD → CW | 6.2% | 105 |
| GD → JM | 4.6% | 78 |
| JM → US | 4.6% | 78 |
| CW → US | 4.6% | 77 |
| US → CL | 4.2% | 70 |
| CL → CO | 3.8% | 64 |
| US → BR | 2.9% | 49 |
| ES → CO | 2.8% | 47 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,677 | 5 | GD (81%) *(first hop)* | -- |
| CO | 1,648 | 4 | US (92%) **gated** | -- |
| CW | 121 | 2 | GD (87%) *(first hop)* | -- |
| LC | 114 | 1 | GD (100%) *(first hop)* | -- |
| JM | 78 | 1 | GD (100%) *(first hop)* | -- |
| CL | 74 | 2 | US (95%) **gated** | US |
| BR | 49 | 1 | US (100%) **gated** | US |
| ES | 47 | 2 | US (79%) | US |
| CH | 45 | 2 | CW (98%) **gated** | -- |
| IT | 4 | 1 | US (100%) **gated** | CH, CW, US |
| PR | 1 | 1 | GD (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (92%), **CL** behind **US** (95%), **BR** behind **US** (100%), **CH** behind **CW** (98%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

903 of 903 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 73.8% | 666 |
| `GD -> CW -> US -> CO` | 7.1% | 64 |
| `GD -> JM -> US -> CO` | 5.1% | 46 |
| `GD -> US -> BR` | 3.7% | 33 |
| `GD -> LC -> US -> CO` | 3.4% | 31 |
| `GD -> PR -> US -> CO` | 2.8% | 25 |
| `GD -> CW -> US -> ES -> CO` | 1.1% | 10 |
| `GD -> PR -> US -> ES -> CO` | 1.0% | 9 |
| `GD -> CW -> JM -> US -> CO` | 0.8% | 7 |
| `GD -> LC -> US -> ES -> CO` | 0.6% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 92.9% | 839 |
| GD → US | 77.4% | 699 |
| GD → CW | 9.4% | 85 |
| CW → US | 8.6% | 78 |
| JM → US | 5.9% | 53 |
| GD → JM | 5.1% | 46 |
| US → BR | 4.4% | 40 |
| GD → PR | 4.1% | 37 |
| PR → US | 4.1% | 37 |
| GD → LC | 4.0% | 36 |
| LC → US | 4.0% | 36 |
| US → ES | 2.7% | 24 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 903 | 5 | GD (77%) *(first hop)* | -- |
| CO | 863 | 2 | US (97%) **gated** | US |
| CW | 85 | 1 | GD (100%) *(first hop)* | -- |
| JM | 53 | 2 | GD (87%) *(first hop)* | -- |
| BR | 40 | 1 | US (100%) **gated** | US |
| PR | 37 | 1 | GD (100%) *(first hop)* | -- |
| LC | 36 | 1 | GD (100%) *(first hop)* | -- |
| ES | 24 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (97%), **BR** behind **US** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

652 of 652 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 39.4% | 257 |
| `GD -> US -> ES -> CO` | 26.5% | 173 |
| `GD -> PR -> US -> CO` | 12.4% | 81 |
| `GD -> US -> BR` | 5.2% | 34 |
| `GD -> PR -> US -> ES -> CO` | 5.2% | 34 |
| `GD -> CW -> US -> ES -> CO` | 5.1% | 33 |
| `GD -> CW -> US -> CO` | 2.8% | 18 |
| `GD -> PR -> US -> BR` | 1.7% | 11 |
| `GD -> CW -> US -> BR` | 1.1% | 7 |
| `GD -> LC -> US -> CO` | 0.5% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 71.2% | 464 |
| US → CO | 55.1% | 359 |
| US → ES | 37.0% | 241 |
| ES → CO | 37.0% | 241 |
| GD → PR | 19.3% | 126 |
| PR → US | 19.3% | 126 |
| GD → CW | 8.9% | 58 |
| CW → US | 8.9% | 58 |
| US → BR | 8.0% | 52 |
| GD → LC | 0.6% | 4 |
| LC → US | 0.6% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 652 | 4 | GD (71%) *(first hop)* | -- |
| CO | 600 | 2 | US (60%) | US |
| ES | 241 | 1 | US (100%) **gated** | US |
| PR | 126 | 1 | GD (100%) *(first hop)* | -- |
| CW | 58 | 1 | GD (100%) *(first hop)* | -- |
| BR | 52 | 1 | US (100%) **gated** | US |
| LC | 4 | 1 | GD (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

69 of 69 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 34.8% | 24 |
| `GD -> US -> ES -> CO` | 30.4% | 21 |
| `GD -> PR -> US -> CO` | 18.8% | 13 |
| `GD -> PR -> US -> ES -> CO` | 14.5% | 10 |
| `GD -> US -> BR` | 1.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 66.7% | 46 |
| US → CO | 53.6% | 37 |
| US → ES | 44.9% | 31 |
| ES → CO | 44.9% | 31 |
| GD → PR | 33.3% | 23 |
| PR → US | 33.3% | 23 |
| US → BR | 1.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 69 | 2 | GD (67%) *(first hop)* | -- |
| CO | 68 | 2 | US (54%) | US |
| ES | 31 | 1 | US (100%) **gated** | US |
| PR | 23 | 1 | GD (100%) *(first hop)* | -- |
| BR | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

68 of 68 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 67.6% | 46 |
| `GD -> US -> ES -> CO` | 26.5% | 18 |
| `GD -> US -> BR` | 1.5% | 1 |
| `GD -> LC -> US -> CO` | 1.5% | 1 |
| `GD -> KN -> JM -> US -> CO` | 1.5% | 1 |
| `GD -> KN -> US -> CO` | 1.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 95.6% | 65 |
| US → CO | 72.1% | 49 |
| US → ES | 26.5% | 18 |
| ES → CO | 26.5% | 18 |
| GD → KN | 2.9% | 2 |
| US → BR | 1.5% | 1 |
| GD → LC | 1.5% | 1 |
| LC → US | 1.5% | 1 |
| KN → JM | 1.5% | 1 |
| JM → US | 1.5% | 1 |
| KN → US | 1.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 68 | 4 | GD (96%) *(first hop)* | -- |
| CO | 67 | 2 | US (73%) | US |
| ES | 18 | 1 | US (100%) **gated** | US |
| KN | 2 | 1 | GD (100%) *(first hop)* | -- |
| BR | 1 | 1 | US (100%) **gated** | US |
| LC | 1 | 1 | GD (100%) *(first hop)* | -- |
| JM | 1 | 1 | KN (100%) **gated** | KN |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%), **JM** behind **KN** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

93 of 93 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 63.4% | 59 |
| `GD -> US -> ES -> CO` | 22.6% | 21 |
| `GD -> US -> BR` | 12.9% | 12 |
| `GD -> CO` | 1.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 98.9% | 92 |
| US → CO | 63.4% | 59 |
| US → ES | 22.6% | 21 |
| ES → CO | 22.6% | 21 |
| US → BR | 12.9% | 12 |
| GD → CO | 1.1% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 92 | 1 | GD (100%) *(first hop)* | -- |
| CO | 81 | 3 | US (73%) | -- |
| ES | 21 | 1 | US (100%) **gated** | US |
| BR | 12 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

62 of 62 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> CW -> US -> CO` | 38.7% | 24 |
| `GD -> US -> ES -> CO` | 27.4% | 17 |
| `GD -> US -> CO` | 25.8% | 16 |
| `GD -> CW -> US -> ES -> CO` | 8.1% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 64.5% | 40 |
| GD → US | 53.2% | 33 |
| GD → CW | 46.8% | 29 |
| CW → US | 46.8% | 29 |
| US → ES | 35.5% | 22 |
| ES → CO | 35.5% | 22 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 62 | 2 | GD (53%) *(first hop)* | -- |
| CO | 62 | 2 | US (65%) | US |
| CW | 29 | 1 | GD (100%) *(first hop)* | -- |
| ES | 22 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

49 of 49 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 38.8% | 19 |
| `GD -> US -> ES -> CO` | 36.7% | 18 |
| `GD -> CW -> US -> CO` | 10.2% | 5 |
| `GD -> CW -> US -> ES -> CO` | 8.2% | 4 |
| `GD -> US -> BR` | 6.1% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 81.6% | 40 |
| US → CO | 49.0% | 24 |
| US → ES | 44.9% | 22 |
| ES → CO | 44.9% | 22 |
| GD → CW | 18.4% | 9 |
| CW → US | 18.4% | 9 |
| US → BR | 6.1% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 49 | 2 | GD (82%) *(first hop)* | -- |
| CO | 46 | 2 | US (52%) | US |
| ES | 22 | 1 | US (100%) **gated** | US |
| CW | 9 | 1 | GD (100%) *(first hop)* | -- |
| BR | 3 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

59 of 59 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 69.5% | 41 |
| `GD -> US -> ES -> CO` | 22.0% | 13 |
| `GD -> US -> BR` | 8.5% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 100.0% | 59 |
| US → CO | 69.5% | 41 |
| US → ES | 22.0% | 13 |
| ES → CO | 22.0% | 13 |
| US → BR | 8.5% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 59 | 1 | GD (100%) *(first hop)* | -- |
| CO | 54 | 2 | US (76%) | US |
| ES | 13 | 1 | US (100%) **gated** | US |
| BR | 5 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

52 of 52 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 92.3% | 48 |
| `GD -> US -> BR` | 7.7% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 100.0% | 52 |
| US → CO | 92.3% | 48 |
| US → BR | 7.7% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 52 | 1 | GD (100%) *(first hop)* | -- |
| CO | 48 | 1 | US (100%) **gated** | US |
| BR | 4 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

72 of 72 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 90.3% | 65 |
| `GD -> US -> BR` | 6.9% | 5 |
| `GD -> KN -> US -> CO` | 2.8% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 97.2% | 70 |
| US → CO | 93.1% | 67 |
| US → BR | 6.9% | 5 |
| GD → KN | 2.8% | 2 |
| KN → US | 2.8% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 72 | 2 | GD (97%) *(first hop)* | -- |
| CO | 67 | 1 | US (100%) **gated** | US |
| BR | 5 | 1 | US (100%) **gated** | US |
| KN | 2 | 1 | GD (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

31 of 31 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 87.1% | 27 |
| `GD -> US -> BR` | 12.9% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 100.0% | 31 |
| US → CO | 87.1% | 27 |
| US → BR | 12.9% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 31 | 1 | GD (100%) *(first hop)* | -- |
| CO | 27 | 1 | US (100%) **gated** | US |
| BR | 4 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

93 of 93 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 93.5% | 87 |
| `GD -> US -> BR` | 6.5% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 100.0% | 93 |
| US → CO | 93.5% | 87 |
| US → BR | 6.5% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 93 | 1 | GD (100%) *(first hop)* | -- |
| CO | 87 | 1 | US (100%) **gated** | US |
| BR | 6 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

6 of 6 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 100.0% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 100.0% | 6 |
| US → CO | 100.0% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 6 | 1 | GD (100%) *(first hop)* | -- |
| CO | 6 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

137 of 137 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 80.3% | 110 |
| `GD -> CO` | 9.5% | 13 |
| `GD -> US -> BR` | 7.3% | 10 |
| `GD -> US -> ES -> CO` | 2.2% | 3 |
| `GD -> ES -> CO` | 0.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 89.8% | 123 |
| US → CO | 80.3% | 110 |
| GD → CO | 9.5% | 13 |
| US → BR | 7.3% | 10 |
| ES → CO | 2.9% | 4 |
| US → ES | 2.2% | 3 |
| GD → ES | 0.7% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| CO | 127 | 3 | US (87%) **gated** | -- |
| US | 123 | 1 | GD (100%) *(first hop)* | -- |
| BR | 10 | 1 | US (100%) **gated** | US |
| ES | 4 | 2 | US (75%) | -- |

Gated relationships found: **CO** behind **US** (87%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

126 of 126 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 93.7% | 118 |
| `GD -> US -> BR` | 4.8% | 6 |
| `GD -> BB -> US -> CO` | 0.8% | 1 |
| `GD -> US -> KN -> CO` | 0.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 99.2% | 125 |
| US → CO | 94.4% | 119 |
| US → BR | 4.8% | 6 |
| GD → BB | 0.8% | 1 |
| BB → US | 0.8% | 1 |
| US → KN | 0.8% | 1 |
| KN → CO | 0.8% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 126 | 2 | GD (99%) *(first hop)* | -- |
| CO | 120 | 2 | US (99%) **gated** | US |
| BR | 6 | 1 | US (100%) **gated** | US |
| BB | 1 | 1 | GD (100%) *(first hop)* | -- |
| KN | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **KN** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

181 of 181 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 86.2% | 156 |
| `GD -> US -> BR` | 11.6% | 21 |
| `GD -> VI -> KN -> US -> CO` | 1.1% | 2 |
| `GD -> CO` | 0.6% | 1 |
| `GD -> VI -> US -> BR` | 0.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 97.8% | 177 |
| US → CO | 87.3% | 158 |
| US → BR | 12.2% | 22 |
| GD → VI | 1.7% | 3 |
| VI → KN | 1.1% | 2 |
| KN → US | 1.1% | 2 |
| GD → CO | 0.6% | 1 |
| VI → US | 0.6% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 180 | 3 | GD (98%) *(first hop)* | -- |
| CO | 159 | 2 | US (99%) **gated** | -- |
| BR | 22 | 1 | US (100%) **gated** | US |
| VI | 3 | 1 | GD (100%) *(first hop)* | -- |
| KN | 2 | 1 | VI (100%) **gated** | VI |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **KN** behind **VI** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

195 of 195 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 83.1% | 162 |
| `GD -> AG -> US -> CO` | 5.6% | 11 |
| `GD -> US -> BR` | 5.6% | 11 |
| `GD -> AG -> KN -> US -> CO` | 4.1% | 8 |
| `GD -> AG -> US -> BR` | 1.0% | 2 |
| `GD -> CO` | 0.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 92.8% | 181 |
| GD → US | 88.7% | 173 |
| GD → AG | 10.8% | 21 |
| AG → US | 6.7% | 13 |
| US → BR | 6.7% | 13 |
| AG → KN | 4.1% | 8 |
| KN → US | 4.1% | 8 |
| GD → CO | 0.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 194 | 3 | GD (89%) *(first hop)* | -- |
| CO | 182 | 2 | US (99%) **gated** | -- |
| AG | 21 | 1 | GD (100%) *(first hop)* | -- |
| BR | 13 | 1 | US (100%) **gated** | US |
| KN | 8 | 1 | AG (100%) **gated** | AG |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **KN** behind **AG** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

380 of 380 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `GD -> US -> CO` | 64.2% | 244 |
| `GD -> US -> PA -> CO` | 16.3% | 62 |
| `GD -> US -> BR` | 7.9% | 30 |
| `GD -> VI -> US -> PA -> CO` | 5.0% | 19 |
| `GD -> VI -> US -> CO` | 2.9% | 11 |
| `GD -> AG -> US -> CO` | 2.1% | 8 |
| `GD -> VI -> KN -> US -> PA -> CO` | 0.8% | 3 |
| `GD -> DM -> US -> BR` | 0.3% | 1 |
| `GD -> US -> BS -> BR` | 0.3% | 1 |
| `GD -> VI -> US -> BR` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GD → US | 88.7% | 337 |
| US → CO | 69.2% | 263 |
| US → PA | 22.1% | 84 |
| PA → CO | 22.1% | 84 |
| GD → VI | 8.9% | 34 |
| US → BR | 8.4% | 32 |
| VI → US | 8.2% | 31 |
| GD → AG | 2.1% | 8 |
| AG → US | 2.1% | 8 |
| VI → KN | 0.8% | 3 |
| KN → US | 0.8% | 3 |
| GD → DM | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 380 | 5 | GD (89%) *(first hop)* | -- |
| CO | 347 | 2 | US (76%) | US |
| PA | 84 | 1 | US (100%) **gated** | US |
| VI | 34 | 1 | GD (100%) *(first hop)* | -- |
| BR | 33 | 2 | US (97%) **gated** | US |
| AG | 8 | 1 | GD (100%) *(first hop)* | -- |
| KN | 3 | 1 | VI (100%) **gated** | VI |
| DM | 1 | 1 | GD (100%) *(first hop)* | -- |
| BS | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **PA** behind **US** (100%), **BR** behind **US** (97%), **KN** behind **VI** (100%), **BS** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **49.9%** of international tests traverse the single most-used transit AS (AS3257), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.439$, top operator AS3257 carries 49.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.439$, top operator AS3257 carries 49.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.439$, top operator AS3257 carries 49.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 251 | 49.9% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 218 | 43.3% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 45 | 8.9% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 34 | 6.8% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 13 | 2.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 45 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 34 | 0.53 | [AS23520](https://asrank.caida.org/asns/23520) (62%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 424 | 0.50 | [AS6461](https://asrank.caida.org/asns/6461) (51%) |


### February 2025

Chokepoint coverage: **67.9%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.528$, top operator AS3257 carries 67.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.528$, top operator AS3257 carries 67.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.528$, top operator AS3257 carries 67.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,312 | 67.9% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 489 | 25.3% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 143 | 7.4% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 130 | 6.7% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 54 | 2.8% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 143 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 130 | 0.49 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 1,658 | 0.58 | [AS3257](https://asrank.caida.org/asns/3257) (71%) |


### March 2025

Chokepoint coverage: **85.1%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.700$, top operator AS3257 carries 83.0% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.700$, top operator AS3257 carries 83.0% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.700$, top operator AS3257 carries 83.0% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,885 | 85.1% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 329 | 14.8% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 142 | 6.4% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 140 | 6.3% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 48 | 2.2% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 95 | 0.98 | [AS3257](https://asrank.caida.org/asns/3257) (99%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 331 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 1,790 | 0.95 | [AS3257](https://asrank.caida.org/asns/3257) (97%) |


### April 2025

Chokepoint coverage: **86.7%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.674$, top operator AS3257 carries 81.6% of tests (5 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.674$, top operator AS3257 carries 81.6% of tests (5 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.674$, top operator AS3257 carries 81.6% of tests (5 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,040 | 86.7% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 133 | 11.1% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 106 | 8.8% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 76 | 6.3% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 48 | 4.0% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 39 | 3.3% |
| 7 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 16 | 1.3% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 12 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 70 | 0.92 | [AS3257](https://asrank.caida.org/asns/3257) (96%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 111 | 0.47 | [AS23520](https://asrank.caida.org/asns/23520) (55%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 1,018 | 0.80 | [AS3257](https://asrank.caida.org/asns/3257) (89%) |


### May 2025

Chokepoint coverage: **84.2%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.741$, top operator AS3257 carries 85.7% of tests (32 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.741$, top operator AS3257 carries 85.7% of tests (32 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.741$, top operator AS3257 carries 85.7% of tests (32 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,416 | 84.2% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 202 | 12.0% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 116 | 6.9% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 100 | 5.9% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 55 | 3.3% |
| 6 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 31 | 1.8% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 31 | 1.8% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 27 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 116 | 0.97 | [AS3257](https://asrank.caida.org/asns/3257) (98%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 231 | 0.37 | [AS1299](https://asrank.caida.org/asns/1299) (42%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 1,331 | 0.95 | [AS3257](https://asrank.caida.org/asns/3257) (98%) |


### June 2025

Chokepoint coverage: **73.9%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.555$, top operator AS3257 carries 73.4% of tests (37 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.555$, top operator AS3257 carries 73.4% of tests (37 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.555$, top operator AS3257 carries 73.4% of tests (37 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 667 | 73.9% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 171 | 18.9% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 75 | 8.3% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 67 | 7.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 53 | 5.9% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 32 | 3.5% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 28 | 3.1% |
| 8 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 2 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 50 | 0.60 | [AS3257](https://asrank.caida.org/asns/3257) (72%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 208 | 0.35 | [AS1299](https://asrank.caida.org/asns/1299) (36%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 645 | 0.87 | [AS3257](https://asrank.caida.org/asns/3257) (93%) |


### July 2025

Chokepoint coverage: **64.4%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.400$, top operator AS3257 carries 60.0% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.400$, top operator AS3257 carries 60.0% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.400$, top operator AS3257 carries 60.0% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 420 | 64.4% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 184 | 28.2% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 69 | 10.6% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 46 | 7.1% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 34 | 5.2% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 30 | 4.6% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 24 | 3.7% |
| 8 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 4 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 186 | 0.41 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 462 | 0.71 | [AS3257](https://asrank.caida.org/asns/3257) (84%) |


### August 2025

Chokepoint coverage: **95.7%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.500$, top operator AS174 carries 50.0% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.516$, top operator AS174 carries 58.9% of tests (13 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.500$, top operator AS174 carries 50.0% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 66 | 95.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 33 | 47.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 68 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (49%) |


### September 2025

Chokepoint coverage: **72.1%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.444$, top operator AS174 carries 55.7% of tests (7 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.565$, top operator AS174 carries 70.8% of tests (20 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.488$, top operator AS174 carries 58.6% of tests (10 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 49 | 72.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 34 | 50.0% |
| 3 | [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grena. | GD | 9 | 13.2% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 1 | 1.5% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1 | 1.5% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) (LIBERTY-NETWORKS) | 17 | 0.58 | [AS174](https://asrank.caida.org/asns/174) (41%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 48 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (56%) |


### October 2025

Chokepoint coverage: **62.4%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.301$, top operator AS174 carries 46.8% of tests (16 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.401$, top operator AS174 carries 60.0% of tests (33 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.332$, top operator AS174 carries 49.3% of tests (20 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 58 | 62.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 36 | 38.7% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 8 | 8.6% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 6 | 6.5% |
| 5 | [AS46650](https://asrank.caida.org/asns/46650) | Columbus Communications Grena. | GD | 6 | 6.5% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 5 | 5.4% |
| 7 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 1 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) (LIBERTY-NETWORKS) | 7 | 0.56 | [AS46650](https://asrank.caida.org/asns/46650) (57%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 13 | 0.44 | [AS6461](https://asrank.caida.org/asns/6461) (54%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 73 | 0.44 | [AS174](https://asrank.caida.org/asns/174) (45%) |


### November 2025

Chokepoint coverage: **46.8%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.347$, top operator AS3257 carries 45.5% of tests (7 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.347$, top operator AS3257 carries 45.5% of tests (7 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.347$, top operator AS3257 carries 45.5% of tests (7 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 29 | 46.8% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 25 | 40.3% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 16 | 25.8% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 1 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 17 | 0.89 | [AS3257](https://asrank.caida.org/asns/3257) (94%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 36 | 0.51 | [AS1299](https://asrank.caida.org/asns/1299) (44%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 9 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### December 2025

Chokepoint coverage: **81.6%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.337$, top operator AS174 carries 41.7% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.336$, top operator AS174 carries 46.5% of tests (6 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.337$, top operator AS174 carries 41.7% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 40 | 81.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 20 | 40.8% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 6 | 12.2% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 4 | 8.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 6 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 43 | 0.42 | [AS174](https://asrank.caida.org/asns/174) (47%) |


### January 2026

Chokepoint coverage: **83.1%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.349$, top operator AS174 carries 47.2% of tests (6 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.481$, top operator AS174 carries 65.8% of tests (21 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.349$, top operator AS174 carries 47.2% of tests (6 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 49 | 83.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 25 | 42.4% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 7 | 11.9% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 4 | 6.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 55 | 0.40 | [AS174](https://asrank.caida.org/asns/174) (45%) |


### February 2026

Chokepoint coverage: **71.2%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.213$, top operator AS23520 carries 28.3% of tests (6 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.244$, top operator AS6762 carries 29.4% of tests (18 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.213$, top operator AS23520 carries 28.3% of tests (6 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 37 | 71.2% |
| 2 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 10 | 19.2% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 9 | 17.3% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 8 | 15.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 11.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 9 | 1.00 | [AS6461](https://asrank.caida.org/asns/6461) (100%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 43 | 0.27 | [AS23520](https://asrank.caida.org/asns/23520) (30%) |


### March 2026

Chokepoint coverage: **34.7%** of international tests traverse the single most-used transit AS (AS3257), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.269$, top operator AS6461 carries 33.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.269$, top operator AS6461 carries 33.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.269$, top operator AS6461 carries 33.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 25 | 34.7% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 24 | 33.3% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 23 | 31.9% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 17 | 23.6% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 8.3% |
| 6 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 3 | 4.2% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 4.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 23 | 0.61 | [AS1299](https://asrank.caida.org/asns/1299) (74%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 49 | 0.45 | [AS6461](https://asrank.caida.org/asns/6461) (49%) |


### April 2026

Chokepoint coverage: **90.3%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.421$, top operator AS174 carries 51.6% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.655$, top operator AS174 carries 80.0% of tests (11 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.421$, top operator AS174 carries 51.6% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 28 | 90.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 16 | 51.6% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 2 | 6.5% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 1 | 3.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 28 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (57%) |


### May 2026

Chokepoint coverage: **39.8%** of international tests traverse the single most-used transit AS (AS3257), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.334$, top operator AS6461 carries 40.2% of tests (6 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.348$, top operator AS6461 carries 41.2% of tests (8 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.334$, top operator AS6461 carries 40.2% of tests (6 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 37 | 39.8% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 35 | 37.6% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 15 | 16.1% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 11 | 11.8% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 3 | 3.2% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 3.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 62 | 0.47 | [AS6461](https://asrank.caida.org/asns/6461) (56%) |
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 21 | 0.61 | [AS174](https://asrank.caida.org/asns/174) (52%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 10 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### June 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS3257), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS3257 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 6 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 6 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### July 2026

Chokepoint coverage: **40.9%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.707$, top operator AS23520 carries 82.1% of tests (81 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.556$, top operator AS23520 carries 66.7% of tests (107 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.707$, top operator AS23520 carries 82.1% of tests (81 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 56 | 40.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 10 | 7.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 137 | 0.71 | [AS23520](https://asrank.caida.org/asns/23520) (34%) |


### August 2026

Chokepoint coverage: **54.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.412$, top operator AS174 carries 48.2% of tests (43 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.465$, top operator AS174 carries 62.5% of tests (62 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.412$, top operator AS174 carries 48.2% of tests (43 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 69 | 54.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 40 | 31.7% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 9 | 7.1% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 9 | 7.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 116 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (34%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 9 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### September 2026

Chokepoint coverage: **49.2%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.361$, top operator AS174 carries 41.6% of tests (20 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.404$, top operator AS174 carries 45.0% of tests (32 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.361$, top operator AS174 carries 41.6% of tests (20 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 89 | 49.2% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 72 | 39.8% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 67 | 37.0% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 36 | 19.9% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 3 | 1.7% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 109 | 0.63 | [AS174](https://asrank.caida.org/asns/174) (61%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 72 | 0.84 | [AS3257](https://asrank.caida.org/asns/3257) (92%) |


### October 2026

Chokepoint coverage: **45.6%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.351$, top operator AS3257 carries 44.0% of tests (29 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.386$, top operator AS3257 carries 47.7% of tests (42 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.351$, top operator AS3257 carries 44.0% of tests (29 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 89 | 45.6% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 77 | 39.5% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 58 | 29.7% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 6 | 3.1% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 3 | 1.5% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 1 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 118 | 0.55 | [AS174](https://asrank.caida.org/asns/174) (49%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 77 | 0.90 | [AS3257](https://asrank.caida.org/asns/3257) (95%) |


### November 2026

Chokepoint coverage: **60.3%** of international tests traverse the single most-used transit AS (AS33576), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.404$, top operator AS3257 carries 57.9% of tests (19 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.469$, top operator AS3257 carries 63.9% of tests (53 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.404$, top operator AS3257 carries 57.9% of tests (19 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 229 | 60.3% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 227 | 59.7% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 131 | 34.5% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 76 | 20.0% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 14 | 3.7% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 4 | 1.1% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 4 | 1.1% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 3 | 0.8% |
| 9 | [AS40945](https://asrank.caida.org/asns/40945) | Digicel Dominica | DM | 1 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) (Columbus Communications .) | 150 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (51%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 230 | 0.83 | [AS3257](https://asrank.caida.org/asns/3257) (91%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0394), and lowest for **4 AS hops** (mean loss 0.0394). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 45 | 0.0251 | 0.0394 | [0.0005, 0.0855] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0388), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 376 | 4,917 | 0.0250 | 0.0388 |
| $>5{,}000$ km | 127 | 17,605 | 0.0251 | 0.0339 |

### February 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0442), and lowest for **4 AS hops** (mean loss 0.0303). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 3 | 0.0543 | 0.0442 | [0.0392, 0.0543] |
| 4 | 143 | 0.0010 | 0.0303 | [0.0000, 0.0495] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0340), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,279 | 4,917 | 0.0081 | 0.0340 |
| $>5{,}000$ km | 652 | 17,605 | 0.0112 | 0.0327 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0654), and lowest for **3 AS hops** (mean loss 0.0534). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 56 | 0.0463 | 0.0534 | [0.0193, 0.0662] |
| 4 | 134 | 0.0317 | 0.0654 | [0.0008, 0.1125] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0373), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,707 | 4,917 | 0.0066 | 0.0317 |
| $>5{,}000$ km | 509 | 7,481 | 0.0074 | 0.0373 |

### April 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0788), and lowest for **4 AS hops** (mean loss 0.0669). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 19 | 0.0674 | 0.0788 | [0.0433, 0.1256] |
| 4 | 82 | 0.0603 | 0.0669 | [0.0093, 0.1138] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0483), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 779 | 4,917 | 0.0247 | 0.0391 |
| $>5{,}000$ km | 418 | 5,976 | 0.0385 | 0.0483 |

### May 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0791), and lowest for **3 AS hops** (mean loss 0.0639). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 29 | 0.0433 | 0.0639 | [0.0040, 0.0897] |
| 4 | 182 | 0.0650 | 0.0791 | [0.0266, 0.1287] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0541), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 718 | 4,917 | 0.0300 | 0.0470 |
| $>5{,}000$ km | 942 | 5,976 | 0.0318 | 0.0541 |

### June 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0923), and lowest for **4 AS hops** (mean loss 0.0819). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 26 | 0.0880 | 0.0923 | [0.0179, 0.1000] |
| 4 | 88 | 0.0688 | 0.0819 | [0.0078, 0.1288] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0496), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 335 | 4,937 | 0.0317 | 0.0482 |
| $>5{,}000$ km | 567 | 8,224 | 0.0160 | 0.0496 |

### July 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1137), and lowest for **3 AS hops** (mean loss 0.1092). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 19 | 0.0866 | 0.1092 | [0.0248, 0.1433] |
| 4 | 40 | 0.1143 | 0.1137 | [0.0585, 0.1457] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0601), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 338 | 4,895 | 0.0161 | 0.0443 |
| $>5{,}000$ km | 314 | 17,605 | 0.0465 | 0.0601 |

### August 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0857), and lowest for **4 AS hops** (mean loss 0.0813). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4 | 0.0651 | 0.0857 | [0.0334, 0.1174] |
| 4 | 6 | 0.0708 | 0.0813 | [0.0041, 0.1375] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0437), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 33 | 4,933 | 0.0107 | 0.0437 |
| $>5{,}000$ km | 36 | 17,601 | 0.0078 | 0.0433 |

### September 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0722), and lowest for **2 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 3 | 17 | 0.0397 | 0.0722 | [0.0128, 0.1362] |
| 4 | 29 | 0.0116 | 0.0689 | [0.0000, 0.1342] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0758), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 15 | 4,917 | 0.0181 | 0.0642 |
| $>5{,}000$ km | 53 | 7,781 | 0.0446 | 0.0758 |

### October 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0493), and lowest for **4 AS hops** (mean loss 0.0433). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 22 | 0.0141 | 0.0493 | [0.0006, 0.1112] |
| 4 | 39 | 0.0165 | 0.0433 | [0.0060, 0.0414] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0517), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 60 | 4,917 | 0.0201 | 0.0495 |
| $>5{,}000$ km | 33 | 17,585 | 0.0177 | 0.0517 |

### November 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0432), and lowest for **3 AS hops** (mean loss 0.0359). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 13 | 0.0184 | 0.0359 | [0.0051, 0.0470] |
| 4 | 16 | 0.0247 | 0.0432 | [0.0147, 0.0826] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0361), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 16 | 4,917 | 0.0003 | 0.0194 |
| $>5{,}000$ km | 46 | 5,779 | 0.0213 | 0.0361 |

### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0403), and lowest for **4 AS hops** (mean loss 0.0329). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 19 | 0.0176 | 0.0403 | [0.0037, 0.0674] |
| 4 | 20 | 0.0155 | 0.0329 | [0.0020, 0.0401] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0441), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 19 | 4,917 | 0.0178 | 0.0415 |
| $>5{,}000$ km | 30 | 17,605 | 0.0082 | 0.0441 |

### January 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0633), and lowest for **3 AS hops** (mean loss 0.0296). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 17 | 0.0164 | 0.0296 | [0.0049, 0.0365] |
| 4 | 32 | 0.0440 | 0.0633 | [0.0123, 0.0816] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0825), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 41 | 4,917 | 0.0203 | 0.0359 |
| $>5{,}000$ km | 18 | 17,605 | 0.0477 | 0.0825 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0363), and lowest for **3 AS hops** (mean loss 0.0174). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 9 | 0.0055 | 0.0174 | [0.0029, 0.0163] |
| 4 | 23 | 0.0090 | 0.0363 | [0.0009, 0.0611] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0795), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 43 | 4,917 | 0.0051 | 0.0209 |
| $>5{,}000$ km | 9 | 5,968 | 0.0679 | 0.0795 |

### March 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0268), and lowest for **4 AS hops** (mean loss 0.0268). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 21 | 0.0103 | 0.0268 | [0.0030, 0.0312] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0524), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 60 | 4,947 | 0.0282 | 0.0524 |
| $>5{,}000$ km | 12 | 6,008 | 0.0111 | 0.0326 |

### April 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0566), and lowest for **3 AS hops** (mean loss 0.0199). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 9 | 0.0003 | 0.0199 | [0.0000, 0.0530] |
| 4 | 15 | 0.0257 | 0.0566 | [0.0023, 0.0681] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1276), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 27 | 4,917 | 0.0240 | 0.0303 |
| $>5{,}000$ km | 4 | 12,638 | 0.1204 | 0.1276 |

### May 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0347), and lowest for **3 AS hops** (mean loss 0.0268). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4 | 0.0107 | 0.0268 | [0.0098, 0.0277] |
| 4 | 11 | 0.0177 | 0.0347 | [0.0113, 0.0333] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0687), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 87 | 4,865 | 0.0024 | 0.0230 |
| $>5{,}000$ km | 6 | 12,604 | 0.0201 | 0.0687 |

### June 2026


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0246), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 6 | 4,917 | 0.0000 | 0.0246 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0911), and lowest for **3 AS hops** (mean loss 0.0349). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 35 | 0.0129 | 0.0349 | [0.0074, 0.0430] |
| 4 | 10 | 0.0677 | 0.0911 | [0.0298, 0.0979] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1211), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 123 | 4,917 | 0.0103 | 0.0281 |
| $>5{,}000$ km | 14 | 12,998 | 0.0802 | 0.1211 |

### August 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0002), and lowest for **3 AS hops** (mean loss 0.0002). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.0002 | 0.0002 | [0.0002, 0.0002] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0512), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 118 | 4,946 | 0.0181 | 0.0429 |
| $>5{,}000$ km | 8 | 5,795 | 0.0233 | 0.0512 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0448), and lowest for **3 AS hops** (mean loss 0.0031). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 12 | 0.0000 | 0.0031 | [0.0000, 0.0027] |
| 4 | 40 | 0.0090 | 0.0448 | [0.0005, 0.0510] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0622), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 157 | 4,917 | 0.0185 | 0.0517 |
| $>5{,}000$ km | 24 | 12,632 | 0.0311 | 0.0622 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0373), and lowest for **3 AS hops** (mean loss 0.0056). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 8 | 0.0004 | 0.0056 | [0.0000, 0.0035] |
| 4 | 34 | 0.0046 | 0.0373 | [0.0000, 0.0365] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0607), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 163 | 4,917 | 0.0163 | 0.0479 |
| $>5{,}000$ km | 32 | 5,464 | 0.0167 | 0.0607 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0662), and lowest for **4 AS hops** (mean loss 0.0580). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 1 | 0.0580 | 0.0580 | [0.0580, 0.0580] |
| 5 | 2 | 0.0662 | 0.0662 | [0.0594, 0.0731] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0346), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 264 | 4,918 | 0.0007 | 0.0322 |
| $>5{,}000$ km | 116 | 5,213 | 0.0008 | 0.0346 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 5.3% of schools (2 of 38) are underserved (RTT $\geq 107.9$ ms and loss $\geq 0.0540$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **38**
- Underserved (top quartile RTT + loss): **2** (5.3%)
- Thresholds: RTT $\geq 107.9$ ms, loss $\geq 0.0540$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 33 | 103.8 | 54.7 | 0.0417 | 1 |
| [AS33582](https://asrank.caida.org/asns/33582) | 4 | 124.9 | 41.0 | 0.0192 | 1 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1 | 110.3 | 147.8 | 0.0030 | 0 |

### February 2025

Only 4.8% of schools (5 of 104) are underserved (RTT $\geq 107.7$ ms and loss $\geq 0.0532$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **104**
- Underserved (top quartile RTT + loss): **5** (4.8%)
- Thresholds: RTT $\geq 107.7$ ms, loss $\geq 0.0532$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 92 | 103.4 | 55.6 | 0.0233 | 2 |
| [AS33582](https://asrank.caida.org/asns/33582) | 11 | 146.6 | 41.2 | 0.0065 | 3 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1 | 107.9 | 64.2 | 0.0099 | 0 |

### March 2025

Only 5.1% of schools (5 of 99) are underserved (RTT $\geq 108.4$ ms and loss $\geq 0.0555$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **99**
- Underserved (top quartile RTT + loss): **5** (5.1%)
- Thresholds: RTT $\geq 108.4$ ms, loss $\geq 0.0555$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 87 | 104.6 | 50.1 | 0.0210 | 2 |
| [AS33582](https://asrank.caida.org/asns/33582) | 9 | 128.7 | 54.1 | 0.0158 | 3 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 107.9 | 107.9 | 0.0074 | 0 |

### April 2025

Only 6.9% of schools (4 of 58) are underserved (RTT $\geq 107.9$ ms and loss $\geq 0.0777$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **58**
- Underserved (top quartile RTT + loss): **4** (6.9%)
- Thresholds: RTT $\geq 107.9$ ms, loss $\geq 0.0777$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 49 | 103.9 | 50.8 | 0.0446 | 3 |
| [AS33582](https://asrank.caida.org/asns/33582) | 6 | 129.7 | 46.1 | 0.0578 | 1 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 107.9 | 26.7 | 0.0183 | 0 |

### May 2025

Only 6.4% of schools (7 of 110) are underserved (RTT $\geq 107.1$ ms and loss $\geq 0.0723$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **110**
- Underserved (top quartile RTT + loss): **7** (6.4%)
- Thresholds: RTT $\geq 107.1$ ms, loss $\geq 0.0723$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 98 | 104.1 | 54.7 | 0.0315 | 4 |
| [AS33582](https://asrank.caida.org/asns/33582) | 9 | 125.7 | 61.5 | 0.0563 | 3 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 108.1 | 49.6 | 0.0112 | 0 |

### June 2025

Only 7.1% of schools (3 of 42) are underserved (RTT $\geq 129.2$ ms and loss $\geq 0.0655$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **42**
- Underserved (top quartile RTT + loss): **3** (7.1%)
- Thresholds: RTT $\geq 129.2$ ms, loss $\geq 0.0655$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 35 | 107.2 | 57.8 | 0.0427 | 1 |
| [AS33582](https://asrank.caida.org/asns/33582) | 4 | 175.9 | 77.2 | 0.0284 | 1 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 107.1 | 21.5 | 0.0880 | 1 |

### July 2025

Only 8.1% of schools (3 of 37) are underserved (RTT $\geq 111.2$ ms and loss $\geq 0.0919$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **37**
- Underserved (top quartile RTT + loss): **3** (8.1%)
- Thresholds: RTT $\geq 111.2$ ms, loss $\geq 0.0919$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 33 | 104.6 | 32.5 | 0.0635 | 3 |
| [AS46650](https://asrank.caida.org/asns/46650) | 4 | 110.9 | 19.7 | 0.0775 | 0 |

### August 2025

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 108.8$ ms and loss $\geq 0.0510$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 108.8$ ms, loss $\geq 0.0510$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 2 | 108.8 | 39.4 | 0.0369 | 1 |

### September 2025

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 110.2$ ms and loss $\geq 0.1218$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 110.2$ ms, loss $\geq 0.1218$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 2 | 109.9 | 21.0 | 0.1218 | 0 |
| [AS23520](https://asrank.caida.org/asns/23520) | 1 | 109.3 | 188.0 | 0.0000 | 0 |

### October 2025

A notable 33.3% of schools (1 of 3) fall into the underserved category (RTT $\geq 113.7$ ms and loss $\geq 0.0715$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **1** (33.3%)
- Thresholds: RTT $\geq 113.7$ ms, loss $\geq 0.0715$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 2 | 112.5 | 39.5 | 0.0715 | 1 |
| [AS23520](https://asrank.caida.org/asns/23520) | 1 | 113.3 | 60.7 | 0.0128 | 0 |

### November 2025

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 109.0$ ms and loss $\geq 0.0726$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 109.0$ ms, loss $\geq 0.0726$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 2 | 108.5 | 67.6 | 0.0550 | 0 |

### December 2025

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 109.0$ ms and loss $\geq 0.0119$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 109.0$ ms, loss $\geq 0.0119$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 2 | 108.9 | 69.2 | 0.0115 | 1 |

### January 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 110.7$ ms and loss $\geq 0.0346$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 110.7$ ms, loss $\geq 0.0346$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 1 | 110.7 | 82.8 | 0.0346 | 1 |

### February 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 113.4$ ms and loss $\geq 0.0104$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 113.4$ ms, loss $\geq 0.0104$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 110.3 | 84.4 | 0.0069 | 0 |

### March 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 108.2$ ms and loss $\geq 0.0103$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 108.2$ ms, loss $\geq 0.0103$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 1 | 108.2 | 108.6 | 0.0103 | 1 |

### April 2026

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 109.8$ ms and loss $\geq 0.0086$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 109.8$ ms, loss $\geq 0.0086$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 1 | 109.8 | 113.3 | 0.0086 | 1 |

### May 2026

25.0% of schools (1 of 4) are underserved (RTT $\geq 112.3$ ms and loss $\geq 0.0184$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **1** (25.0%)
- Thresholds: RTT $\geq 112.3$ ms, loss $\geq 0.0184$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | 2 | 95.7 | 130.5 | 0.0086 | 0 |
| [AS46650](https://asrank.caida.org/asns/46650) | 2 | 112.9 | 66.8 | 0.0168 | 1 |

### June 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### July 2026

Only 0.0% of schools (0 of 4) are underserved (RTT $\geq 114.6$ ms and loss $\geq 0.0323$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 114.6$ ms, loss $\geq 0.0323$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 4 | 112.5 | 66.0 | 0.0121 | 0 |

### August 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 110.4$ ms and loss $\geq 0.0713$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 110.4$ ms, loss $\geq 0.0713$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 108.9 | 41.8 | 0.0307 | 0 |

### September 2026

Only 0.0% of schools (0 of 8) are underserved (RTT $\geq 114.8$ ms and loss $\geq 0.1136$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **8**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 114.8$ ms, loss $\geq 0.1136$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 5 | 111.8 | 62.4 | 0.1004 | 0 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 112.7 | 77.4 | 0.0133 | 0 |

### October 2026

14.3% of schools (1 of 7) are underserved (RTT $\geq 119.4$ ms and loss $\geq 0.0725$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **1** (14.3%)
- Thresholds: RTT $\geq 119.4$ ms, loss $\geq 0.0725$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 4 | 116.6 | 70.4 | 0.0725 | 1 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3 | 113.3 | 173.0 | 0.0000 | 0 |

### November 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 117.2$ ms and loss $\geq 0.0294$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 117.2$ ms, loss $\geq 0.0294$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 7 | 114.9 | 35.4 | 0.0022 | 0 |
| [AS46650](https://asrank.caida.org/asns/46650) | 4 | 112.7 | 44.6 | 0.0008 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 370 of 380 traceroutes (97.4%) were attributed to a school, covering 15 of 24 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 106 client IPs carry 15 schools: counting IPs overstates the school count by $7.07\times$. 20 IPs (18.9%) serve more than one school (up to 3), and 12 schools (80.0%) appear on more than one IP (up to 26). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 12 schools with at least 5 attributed tests, median RTT across schools is 115 ms and 1 (8.3%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.3% of their tests on average, and take a median of 4 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 1% of the variance in school median RTT (log scale; 2 ISPs, 12 schools), leaving 99% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Transit countries vs median RTT | $-0.77$ | $0.003$ | 12 | yes |
| Path churn vs median loss | $+0.43$ | $0.158$ | 12 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 2 distinct IXPs; 2 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 1 | 0.3% | 1 | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) |
| [IX.br (PTT.br) Fortaleza: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Fortaleza%3A%20ATM/MPLA) | 1 | 0.3% | 1 | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `3b479fc9` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Saint George's-Saint George-GD | 49 | 125 | 74.5 | 0.000 | 4% | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 3 |  |
| `36853b8a` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Saint George's-Saint George-GD | 16 | 123 | 51.4 | 0.000 | 0% | — | 3 |  |
| `1c8953fc` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Saint George's-Saint George-GD | 6 | 121 | 55.8 | 0.075 | 0% | — | 3 | yes |
| `2632c27f` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Saint George's-Saint George-GD | 11 | 119 | 1.1 | 0.234 | 0% | — | 3 |  |
| `dabd9054` | Absolute Connections, LLC ([AS46650](https://asrank.caida.org/asns/46650)) | Saint George's-Saint George-GD | 24 | 116 | 4.5 | 0.009 | 0% | — | 3 |  |
| `f0fbd00b` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Saint George's-Saint George-GD | 7 | 115 | 50.1 | 0.001 | 0% | — | 3 |  |
| `a61f45bc` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Saint George's-Saint George-GD | 9 | 115 | 14.7 | 0.194 | 0% | — | 3 |  |
| `c64b4e22` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Roseau-Saint George-DM | 45 | 114 | 35.4 | 0.001 | 0% | — | 3 |  |
| `10f68a67` | Absolute Connections, LLC ([AS46650](https://asrank.caida.org/asns/46650)) | Roseau-Saint George-DM | 35 | 113 | 24.3 | 0.007 | 0% | — | 3 |  |
| `7669d243` | Absolute Connections, LLC ([AS46650](https://asrank.caida.org/asns/46650)) | Saint George's-Saint George-GD | 102 | 110 | 170.0 | 0.000 | 0% | — | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Absolute Connections, LLC | [AS395561](https://asrank.caida.org/asns/395561) | 9 | 115 | 7 | 0% ± 1% | 1 |
| Absolute Connections, LLC | [AS46650](https://asrank.caida.org/asns/46650) | 3 | 113 | 3 | 0% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 323 of 370 attributed tests (87.3%) reported a Wi-Fi link, across 8 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.71 km from the school GIGA has registered, but 6 km at the 90th percentile and 6 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 8 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ac | 4 | 50% |
| Generation | 802.11n | 3 | 38% |
| Generation | 802.11ax | 1 | 12% |
| Band | 5 GHz | 5 | 62% |
| Band | 2.4 GHz | 3 | 38% |
| Security | WPA2 | 8 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 156 Mb/s against a median measured 74.5 Mb/s — a ratio of 0.37. Only 28.4% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so a substantial minority of these results were capped inside the school; for those, the measured throughput is a floor on the school's connection, not a measure of it.

6 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 5 GHz | 5 | 35.4 | 173 | -55 | 110 |
| 2.4 GHz | 3 | 24.3 | 130 | -50 | 116 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11ac | 4 | 25.4 | 173 | 112 |
| 802.11n | 3 | 24.3 | 130 | 116 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **23.8 ms** between the best hour (20:00, 101.5 ms) and the worst (00:00, 125.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (79 tests); quietest: 06:00 (1)
- Median RTT: best at 20:00 (101.5 ms), worst at 00:00 (125.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 108 | 103.9 | 47.1 | 0.0153 |
| Tuesday | 101 | 105.7 | 47.9 | 0.0251 |
| Wednesday | 85 | 106.7 | 51.0 | 0.0331 |
| Thursday | 74 | 103.9 | 65.6 | 0.0385 |
| Friday | 85 | 102.4 | 56.9 | 0.0324 |
| Saturday | 21 | 110.7 | 117.3 | 0.0241 |
| Sunday | 29 | 109.1 | 16.1 | 0.0045 |

- Tests/day: mean=36, min=6, max=82
- IPs/day: mean=7

### February 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (5.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (328 tests); quietest: 20:00 (22)
- Median RTT: best at 20:00 (103.0 ms), worst at 18:00 (108.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 421 | 105.1 | 55.0 | 0.0158 |
| Tuesday | 365 | 104.0 | 63.3 | 0.0168 |
| Wednesday | 378 | 104.5 | 61.3 | 0.0119 |
| Thursday | 348 | 104.0 | 58.5 | 0.0021 |
| Friday | 246 | 103.8 | 62.9 | 0.0002 |
| Saturday | 93 | 106.4 | 113.0 | 0.0044 |
| Sunday | 80 | 107.0 | 110.9 | 0.0099 |

- Tests/day: mean=60, min=10, max=141
- IPs/day: mean=10

### March 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **20.4 ms** between the best hour (01:00, 102.9 ms) and the worst (06:00, 123.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (318 tests); quietest: 06:00 (3)
- Median RTT: best at 01:00 (102.9 ms), worst at 06:00 (123.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 389 | 104.5 | 60.9 | 0.0106 |
| Tuesday | 345 | 105.2 | 68.2 | 0.0185 |
| Wednesday | 443 | 105.6 | 64.0 | 0.0148 |
| Thursday | 354 | 104.9 | 60.3 | 0.0036 |
| Friday | 342 | 106.2 | 59.2 | 0.0047 |
| Saturday | 185 | 104.4 | 95.2 | 0.0001 |
| Sunday | 158 | 105.5 | 134.0 | 0.0023 |

- Tests/day: mean=58, min=1, max=152
- IPs/day: mean=10

### April 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (8.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (171 tests); quietest: 04:00 (3)
- Median RTT: best at 14:00 (101.4 ms), worst at 05:00 (109.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 179 | 103.8 | 58.7 | 0.0445 |
| Tuesday | 276 | 106.7 | 39.8 | 0.0272 |
| Wednesday | 229 | 103.1 | 48.9 | 0.0197 |
| Thursday | 178 | 106.6 | 38.4 | 0.0404 |
| Friday | 150 | 105.7 | 50.5 | 0.0222 |
| Saturday | 99 | 104.3 | 40.3 | 0.0376 |
| Sunday | 88 | 105.8 | 39.8 | 0.0283 |

- Tests/day: mean=33, min=2, max=97
- IPs/day: mean=6

### May 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (12.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (424 tests); quietest: 01:00 (4)
- Median RTT: best at 20:00 (98.8 ms), worst at 22:00 (111.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 314 | 104.1 | 61.0 | 0.0410 |
| Tuesday | 378 | 104.0 | 56.2 | 0.0330 |
| Wednesday | 352 | 105.2 | 54.6 | 0.0199 |
| Thursday | 229 | 103.2 | 53.0 | 0.0352 |
| Friday | 302 | 104.8 | 57.5 | 0.0355 |
| Saturday | 51 | 105.3 | 51.8 | 0.0121 |
| Sunday | 55 | 106.1 | 42.7 | 0.0112 |

- Tests/day: mean=48, min=5, max=120
- IPs/day: mean=8

### June 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **42.1 ms** between the best hour (00:00, 101.2 ms) and the worst (02:00, 143.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (197 tests); quietest: 02:00 (1)
- Median RTT: best at 00:00 (101.2 ms), worst at 02:00 (143.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 131 | 113.3 | 60.9 | 0.0407 |
| Tuesday | 197 | 106.7 | 61.7 | 0.0317 |
| Wednesday | 212 | 108.1 | 62.1 | 0.0374 |
| Thursday | 158 | 110.8 | 56.8 | 0.0243 |
| Friday | 100 | 107.4 | 56.2 | 0.0096 |
| Saturday | 51 | 106.3 | 177.2 | 0.0000 |
| Sunday | 54 | 106.2 | 111.6 | 0.0004 |

- Tests/day: mean=27, min=1, max=112
- IPs/day: mean=7

### July 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (14.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (88 tests); quietest: 04:00 (2)
- Median RTT: best at 13:00 (103.5 ms), worst at 05:00 (117.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 120 | 103.4 | 42.8 | 0.0341 |
| Tuesday | 127 | 104.4 | 62.8 | 0.0161 |
| Wednesday | 83 | 103.9 | 31.6 | 0.0383 |
| Thursday | 124 | 108.2 | 48.6 | 0.0500 |
| Friday | 68 | 108.4 | 56.8 | 0.0274 |
| Saturday | 82 | 110.1 | 59.4 | 0.0194 |
| Sunday | 48 | 109.7 | 89.1 | 0.0005 |

- Tests/day: mean=18, min=3, max=58
- IPs/day: mean=3

### August 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (12.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **13:00** (11 tests); quietest: 00:00 (2)
- Median RTT: best at 12:00 (106.4 ms), worst at 09:00 (118.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 12 | 111.6 | 96.0 | 0.0002 |
| Tuesday | 9 | 108.7 | 60.7 | 0.0028 |
| Wednesday | 11 | 107.7 | 20.5 | 0.0286 |
| Thursday | 10 | 108.5 | 16.7 | 0.0104 |
| Friday | 8 | 109.5 | 22.5 | 0.0570 |
| Saturday | 9 | 112.4 | 110.4 | 0.0043 |
| Sunday | 10 | 110.0 | 55.8 | 0.0135 |

- Tests/day: mean=3, min=1, max=5
- IPs/day: mean=1

### September 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (10.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **19:00** (8 tests); quietest: 05:00 (1)
- Median RTT: best at 20:00 (104.6 ms), worst at 12:00 (115.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8 | 110.7 | 21.1 | 0.0773 |
| Tuesday | 8 | 107.8 | 21.0 | 0.1063 |
| Wednesday | 17 | 109.7 | 21.2 | 0.0181 |
| Thursday | 12 | 109.4 | 21.3 | 0.1061 |
| Friday | 4 | 109.8 | 9.0 | 0.0520 |
| Saturday | 5 | 109.0 | 68.6 | 0.1295 |
| Sunday | 14 | 111.9 | 167.4 | 0.0026 |

- Tests/day: mean=3, min=1, max=9
- IPs/day: mean=2

### October 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **44.8 ms** between the best hour (13:00, 100.6 ms) and the worst (09:00, 145.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **14:00** (11 tests); quietest: 07:00 (1)
- Median RTT: best at 13:00 (100.6 ms), worst at 09:00 (145.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 14 | 111.8 | 40.9 | 0.0154 |
| Tuesday | 11 | 112.2 | 19.4 | 0.0164 |
| Wednesday | 14 | 110.4 | 38.3 | 0.0173 |
| Thursday | 10 | 105.4 | 47.9 | 0.1318 |
| Friday | 14 | 107.3 | 34.4 | 0.0220 |
| Saturday | 15 | 111.3 | 57.9 | 0.0141 |
| Sunday | 15 | 112.8 | 61.4 | 0.0128 |

- Tests/day: mean=3, min=1, max=6
- IPs/day: mean=2

### November 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

RTT variation across the day is modest (12.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (13 tests); quietest: 20:00 (1)
- Median RTT: best at 13:00 (103.7 ms), worst at 16:00 (116.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 18 | 109.3 | 87.0 | 0.0312 |
| Tuesday | 8 | 104.4 | 75.7 | 0.0417 |
| Wednesday | 11 | 106.9 | 45.2 | 0.0231 |
| Thursday | 8 | 107.0 | 73.3 | 0.0001 |
| Friday | 11 | 105.5 | 42.1 | 0.0002 |
| Saturday | 2 | 111.4 | 165.9 | 0.0101 |
| Sunday | 4 | 113.1 | 148.6 | 0.0191 |

- Tests/day: mean=3, min=1, max=8
- IPs/day: mean=2

### December 2025

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **40.5 ms** between the best hour (14:00, 103.0 ms) and the worst (19:00, 143.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **13:00** (8 tests); quietest: 15:00 (1)
- Median RTT: best at 14:00 (103.0 ms), worst at 19:00 (143.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6 | 108.0 | 13.8 | 0.0121 |
| Tuesday | 12 | 108.9 | 77.0 | 0.0826 |
| Wednesday | 9 | 110.4 | 72.7 | 0.0105 |
| Thursday | 4 | 107.0 | 38.0 | 0.0364 |
| Friday | 3 | 103.4 | 64.1 | 0.0017 |
| Saturday | 4 | 108.0 | 41.2 | 0.0201 |
| Sunday | 11 | 107.2 | 106.6 | 0.0095 |

- Tests/day: mean=3, min=1, max=4
- IPs/day: mean=1

### January 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **273.8 ms** between the best hour (07:00, 105.5 ms) and the worst (14:00, 379.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **19:00** (8 tests); quietest: 01:00 (1)
- Median RTT: best at 07:00 (105.5 ms), worst at 14:00 (379.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 13 | 114.0 | 75.9 | 0.0459 |
| Tuesday | 8 | 109.9 | 25.2 | 0.0242 |
| Wednesday | 4 | 114.5 | 59.4 | 0.0507 |
| Thursday | 8 | 110.5 | 56.9 | 0.0039 |
| Friday | 8 | 116.3 | 73.3 | 0.0449 |
| Saturday | 11 | 105.6 | 103.0 | 0.0140 |
| Sunday | 7 | 109.6 | 75.1 | 0.0236 |

- Tests/day: mean=2, min=1, max=6
- IPs/day: mean=1

### February 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **46.5 ms** between the best hour (00:00, 100.7 ms) and the worst (23:00, 147.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **06:00** (7 tests); quietest: 00:00 (1)
- Median RTT: best at 00:00 (100.7 ms), worst at 23:00 (147.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 110.3 | 61.2 | 0.0055 |
| Tuesday | 7 | 109.4 | 114.1 | 0.0000 |
| Wednesday | 4 | 112.6 | 53.4 | 0.0056 |
| Thursday | 7 | 113.1 | 70.6 | 0.0164 |
| Friday | 9 | 111.0 | 75.8 | 0.0300 |
| Saturday | 12 | 106.7 | 96.1 | 0.0386 |
| Sunday | 6 | 107.0 | 129.4 | 0.0071 |

- Tests/day: mean=2, min=1, max=4
- IPs/day: mean=1

### March 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **80.0 ms** between the best hour (16:00, 98.9 ms) and the worst (00:00, 178.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (16 tests); quietest: 00:00 (1)
- Median RTT: best at 16:00 (98.9 ms), worst at 00:00 (178.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 13 | 107.8 | 60.7 | 0.0059 |
| Tuesday | 20 | 103.3 | 67.7 | 0.0370 |
| Wednesday | 11 | 103.8 | 89.8 | 0.0583 |
| Thursday | 9 | 105.8 | 69.3 | 0.0243 |
| Friday | 6 | 104.3 | 66.6 | 0.0388 |
| Saturday | 5 | 105.0 | 13.4 | 0.0026 |
| Sunday | 8 | 108.5 | 111.5 | 0.0133 |

- Tests/day: mean=5, min=1, max=11
- IPs/day: mean=3

### April 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **88.5 ms** between the best hour (09:00, 91.8 ms) and the worst (14:00, 180.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (4 tests); quietest: 00:00 (1)
- Median RTT: best at 09:00 (91.8 ms), worst at 14:00 (180.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6 | 111.8 | 94.0 | 0.0156 |
| Tuesday | 3 | 110.0 | 169.3 | 0.0031 |
| Wednesday | 2 | 90.7 | 64.8 | 0.0421 |
| Thursday | 4 | 108.2 | 79.4 | 0.0515 |
| Friday | 2 | 113.7 | 126.3 | 0.0210 |
| Saturday | 6 | 108.0 | 77.2 | 0.0033 |
| Sunday | 8 | 112.9 | 108.4 | 0.0447 |

- Tests/day: mean=2, min=1, max=5
- IPs/day: mean=1

### May 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **23.8 ms** between the best hour (00:00, 92.1 ms) and the worst (05:00, 115.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (14 tests); quietest: 06:00 (1)
- Median RTT: best at 00:00 (92.1 ms), worst at 05:00 (115.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 13 | 96.6 | 41.8 | 0.0049 |
| Tuesday | 24 | 95.4 | 67.9 | 0.0087 |
| Wednesday | 8 | 93.8 | 228.4 | 0.0001 |
| Thursday | 12 | 97.4 | 92.2 | 0.0285 |
| Friday | 14 | 95.9 | 58.7 | 0.0005 |
| Saturday | 14 | 109.8 | 81.2 | 0.0103 |
| Sunday | 8 | 102.4 | 162.2 | 0.0066 |

- Tests/day: mean=4, min=1, max=9
- IPs/day: mean=2

### June 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **41.6 ms** between the best hour (10:00, 96.2 ms) and the worst (08:00, 137.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **14:00** (2 tests); quietest: 00:00 (1)
- Median RTT: best at 10:00 (96.2 ms), worst at 08:00 (137.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4 | 100.3 | 155.7 | 0.0153 |
| Tuesday | 2 | 117.7 | 191.8 | 0.0000 |

- Tests/day: mean=2, min=2, max=2
- IPs/day: mean=1

### July 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **66.7 ms** between the best hour (03:00, 104.8 ms) and the worst (23:00, 171.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (10 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (104.8 ms), worst at 23:00 (171.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 21 | 114.9 | 30.5 | 0.0122 |
| Tuesday | 16 | 116.8 | 39.9 | 0.0102 |
| Wednesday | 28 | 109.2 | 84.3 | 0.0123 |
| Thursday | 25 | 115.8 | 90.5 | 0.0129 |
| Friday | 18 | 110.2 | 78.0 | 0.0075 |
| Saturday | 17 | 115.5 | 73.5 | 0.0121 |
| Sunday | 12 | 114.6 | 71.3 | 0.0059 |

- Tests/day: mean=4, min=1, max=8
- IPs/day: mean=2

### August 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **38.4 ms** between the best hour (08:00, 103.3 ms) and the worst (05:00, 141.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (16 tests); quietest: 04:00 (1)
- Median RTT: best at 08:00 (103.3 ms), worst at 05:00 (141.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 17 | 105.5 | 60.3 | 0.0296 |
| Tuesday | 13 | 110.3 | 56.2 | 0.0180 |
| Wednesday | 20 | 110.5 | 59.2 | 0.0513 |
| Thursday | 16 | 110.2 | 48.6 | 0.0440 |
| Friday | 17 | 112.6 | 57.8 | 0.0079 |
| Saturday | 22 | 108.7 | 78.1 | 0.0039 |
| Sunday | 21 | 109.1 | 65.6 | 0.0098 |

- Tests/day: mean=4, min=1, max=7
- IPs/day: mean=2

### September 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **75.5 ms** between the best hour (14:00, 103.3 ms) and the worst (05:00, 178.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (31 tests); quietest: 02:00 (1)
- Median RTT: best at 14:00 (103.3 ms), worst at 05:00 (178.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 30 | 113.5 | 61.5 | 0.0232 |
| Tuesday | 25 | 115.7 | 30.3 | 0.0332 |
| Wednesday | 30 | 113.8 | 76.6 | 0.0258 |
| Thursday | 16 | 116.8 | 42.8 | 0.0104 |
| Friday | 31 | 117.2 | 45.2 | 0.0049 |
| Saturday | 26 | 111.2 | 67.8 | 0.0460 |
| Sunday | 23 | 109.0 | 68.5 | 0.0451 |

- Tests/day: mean=6, min=1, max=14
- IPs/day: mean=3

### October 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **68.3 ms** between the best hour (05:00, 108.1 ms) and the worst (01:00, 176.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (36 tests); quietest: 03:00 (1)
- Median RTT: best at 05:00 (108.1 ms), worst at 01:00 (176.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 19 | 116.0 | 66.6 | 0.0269 |
| Tuesday | 44 | 116.3 | 46.2 | 0.0646 |
| Wednesday | 38 | 116.5 | 62.4 | 0.0172 |
| Thursday | 47 | 113.9 | 49.2 | 0.0012 |
| Friday | 25 | 110.2 | 122.6 | 0.0003 |
| Saturday | 16 | 113.3 | 169.2 | 0.0018 |
| Sunday | 6 | 113.0 | 164.6 | 0.0021 |

- Tests/day: mean=6, min=1, max=21
- IPs/day: mean=2

### November 2026

_Day-of-week and hour-of-day are in local time (America/Grenada)._

There is a pronounced diurnal RTT swing of **32.6 ms** between the best hour (05:00, 104.7 ms) and the worst (02:00, 137.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (67 tests); quietest: 03:00 (1)
- Median RTT: best at 05:00 (104.7 ms), worst at 02:00 (137.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 87 | 112.8 | 63.2 | 0.0015 |
| Tuesday | 65 | 113.7 | 57.0 | 0.0004 |
| Wednesday | 74 | 115.8 | 64.8 | 0.0005 |
| Thursday | 61 | 113.6 | 61.0 | 0.0008 |
| Friday | 40 | 112.8 | 78.7 | 0.0005 |
| Saturday | 29 | 113.7 | 70.8 | 0.0022 |
| Sunday | 24 | 113.8 | 101.8 | 0.0064 |

- Tests/day: mean=13, min=2, max=26
- IPs/day: mean=6

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 8.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 11.1% | 243 |
| bog05 | 6.9% | 260 |

The median detour ratio $\rho = 3.11$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.58, median=3.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.18 | 3.11 | 243 |
| bog05 | 3.09 | 3.09 | 260 |

Path stability is high: 98.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 66
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 98.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 212 / 503 measurements have a reverse traceroute (42.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 4.2

### February 2025

Reachability is low at 7.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 6.5% | 922 |
| bog05 | 8.5% | 1,009 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.23$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.23, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.53 | 9.54 | 922 |
| bog05 | 3.14 | 3.09 | 1,009 |

Path stability is high: 85.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 193
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 85.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 690 / 1,931 measurements have a reverse traceroute (35.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 4.5

### March 2025

Reachability is low at 8.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 7.8% | 905 |
| bog05 | 9.2% | 1,260 |
| bvb1916 | 5.9% | 51 |

The median detour ratio $\rho = 3.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.77, median=3.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.15 | 3.10 | 905 |
| bog05 | 3.14 | 3.09 | 1,260 |
| bvb1916 | 12.54 | 13.14 | 51 |

Path stability is high: 99.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 188
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 585 / 2,216 measurements have a reverse traceroute (26.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 4.3

### April 2025

Reachability is low at 8.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 5.2% | 540 |
| bog05 | 11.7% | 571 |
| bvb1916 | 6.8% | 88 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.09, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.62 | 3.11 | 540 |
| bog05 | 3.20 | 3.09 | 571 |
| bvb1916 | 12.71 | 13.18 | 88 |

Path stability is high: 97.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 107
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 234 / 1,199 measurements have a reverse traceroute (19.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 4.4

### May 2025

Reachability is low at 12.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 12.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 11.5% | 832 |
| bog05 | 12.4% | 800 |
| bvb1916 | 32.7% | 49 |

The median detour ratio $\rho = 3.17$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.64, median=3.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 5.11 | 3.75 | 832 |
| bog05 | 3.47 | 3.09 | 800 |
| bvb1916 | 16.03 | 13.49 | 49 |

Path stability is high: 98.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 212
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 288 / 1,681 measurements have a reverse traceroute (17.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 4.5

### June 2025

Reachability is low at 12.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 12.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 15.0% | 406 |
| bog05 | 10.1% | 457 |
| bvb1916 | 17.5% | 40 |

The median detour ratio $\rho = 5.17$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.84, median=5.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.11 | 3.10 | 406 |
| bog05 | 4.86 | 5.17 | 457 |
| bvb1916 | 12.05 | 12.30 | 40 |

Path stability is high: 92.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 85
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 92.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 222 / 903 measurements have a reverse traceroute (24.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.5, reverse: 4.0

### July 2025

Reachability is low at 9.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 9.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 7.5% | 255 |
| bog05 | 6.4% | 345 |
| bvb1916 | 34.6% | 52 |

The median detour ratio $\rho = 3.13$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.81$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.81, median=3.13
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 10.66 | 11.05 | 255 |
| bog05 | 3.12 | 3.08 | 345 |
| bvb1916 | 12.40 | 12.30 | 52 |

Path stability is high: 98.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 79
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 98.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 130 / 652 measurements have a reverse traceroute (19.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 4.0

### August 2025

Reachability is low at 14.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 14.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 14.3% | 35 |
| bog05 | 12.1% | 33 |
| bvb1916 | 100.0% | 1 |

The median detour ratio $\rho = 3.69$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.79$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.79, median=3.69
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 10.09 | 10.97 | 35 |
| bog05 | 3.13 | 3.07 | 33 |
| bvb1916 | 12.26 | 12.26 | 1 |

Path stability is moderate: 75.0% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 75.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17 / 69 measurements have a reverse traceroute (24.6%)

### September 2025

Reachability is low at 70.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 70.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 82.4% | 34 |
| bog05 | 57.6% | 33 |
| bvb1916 | 100.0% | 1 |

The median detour ratio $\rho = 4.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.25, median=4.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.31 | 10.97 | 34 |
| bog05 | 4.98 | 4.89 | 33 |
| bvb1916 | 12.26 | 12.26 | 1 |

Path stability is low: only 33.3% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 33.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 22 / 68 measurements have a reverse traceroute (32.4%)

### October 2025

Reachability is low at 65.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 65.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 82.4% | 34 |
| bog05 | 46.8% | 47 |
| bvb1916 | 91.7% | 12 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.95$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.95, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.88 | 10.48 | 34 |
| bog05 | 2.99 | 3.09 | 47 |
| bvb1916 | 12.09 | 12.26 | 12 |

Path stability is low: only 33.3% of flows consistently use the same AS path, averaging 1.83 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.83
- Flows with a single stable path: 33.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 10 / 93 measurements have a reverse traceroute (10.8%)

### November 2025

Reachability is low at 46.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 46.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 43.2% | 37 |
| bog05 | 52.0% | 25 |

The median detour ratio $\rho = 3.25$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.78$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.78, median=3.25
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.58 | 9.89 | 37 |
| bog05 | 3.12 | 3.25 | 25 |

Path stability is high: 85.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 85.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 62 measurements have a reverse traceroute (9.7%)

### December 2025

Reachability stands at 79.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 79.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 76.0% | 25 |
| bog05 | 81.0% | 21 |
| bvb1916 | 100.0% | 3 |

The median detour ratio $\rho = 9.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 9.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.22, median=9.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 10.10 | 11.08 | 25 |
| bog05 | 3.07 | 3.10 | 21 |
| bvb1916 | 12.27 | 12.27 | 3 |

Path stability is low: only 40.0% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 40.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 49 measurements have a reverse traceroute (4.1%)

### January 2026

Reachability stands at 83.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 83.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 100.0% | 27 |
| bog05 | 63.0% | 27 |
| bvb1916 | 100.0% | 5 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.66$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.66, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.95 | 3.13 | 27 |
| bog05 | 3.04 | 3.10 | 27 |
| bvb1916 | 12.88 | 12.26 | 5 |

Path stability is moderate: 50.0% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 50.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 59 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 61.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 61.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 94.4% | 18 |
| bog05 | 36.7% | 30 |
| bvb1916 | 100.0% | 4 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.80, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.28 | 3.11 | 18 |
| bog05 | 2.99 | 3.09 | 30 |
| bvb1916 | 12.27 | 12.27 | 4 |

Path stability is moderate: 50.0% of flows use a single AS path, with an average of 1.83 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.83
- Flows with a single stable path: 50.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 52 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 29.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 29.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 42.9% | 42 |
| bog05 | 4.0% | 25 |
| bvb1916 | 40.0% | 5 |

The median detour ratio $\rho = 3.11$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.79, median=3.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.20 | 3.13 | 42 |
| bog05 | 3.10 | 3.09 | 25 |
| bvb1916 | 12.26 | 12.26 | 5 |

Path stability is low: only 0.0% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 0.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 72 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability stands at 77.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 77.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 84.6% | 13 |
| bog05 | 64.3% | 14 |
| bvb1916 | 100.0% | 4 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.26, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.08 | 3.11 | 13 |
| bog05 | 3.07 | 3.10 | 14 |
| bvb1916 | 12.26 | 12.26 | 4 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 31 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 16.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 20.0% | 40 |
| bog05 | 8.5% | 47 |
| bvb1916 | 50.0% | 6 |

The median detour ratio $\rho = 2.74$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.39, median=2.74
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.89 | 2.74 | 40 |
| bog05 | 2.83 | 2.74 | 47 |
| bvb1916 | 11.19 | 11.19 | 6 |

Path stability is high: 87.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.12. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.12
- Flows with a single stable path: 87.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 15 / 93 measurements have a reverse traceroute (16.1%)

### June 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog05 | 0.0% | 6 |

The median detour ratio $\rho = 3.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.09, median=3.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog05 | 3.09 | 3.09 | 6 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 6 measurements have a reverse traceroute (66.7%)

### July 2026

Reachability is low at 32.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 32.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 43 |
| bog05 | 41.7% | 84 |
| bvb1916 | 100.0% | 10 |

The median detour ratio $\rho = 3.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.82, median=3.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.29 | 3.09 | 43 |
| bog05 | 3.06 | 3.09 | 84 |
| bvb1916 | 12.47 | 12.26 | 10 |

Path stability is moderate: 55.6% of flows use a single AS path, with an average of 1.56 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 9
- Mean distinct AS paths per flow: 1.56
- Flows with a single stable path: 55.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 137 measurements have a reverse traceroute (0.0%)

### August 2026

Reachability is low at 0.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 65 |
| bog05 | 1.8% | 55 |
| bvb1916 | 0.0% | 6 |

The median detour ratio $\rho = 3.10$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.32, median=3.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.14 | 3.12 | 65 |
| bog05 | 3.06 | 3.09 | 55 |
| bvb1916 | 7.64 | 5.60 | 6 |

Path stability is low: only 14.3% of flows consistently use the same AS path, averaging 2.14 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7
- Mean distinct AS paths per flow: 2.14
- Flows with a single stable path: 14.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7 / 126 measurements have a reverse traceroute (5.6%)

### September 2026

Reachability is low at 28.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 28.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 38.0% | 79 |
| bog05 | 15.0% | 80 |
| bvb1916 | 45.5% | 22 |

The median detour ratio $\rho = 3.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.83, median=3.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.00 | 3.12 | 79 |
| bog05 | 2.94 | 3.09 | 80 |
| bvb1916 | 10.04 | 12.09 | 22 |

Path stability is low: only 35.7% of flows consistently use the same AS path, averaging 1.79 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 14
- Mean distinct AS paths per flow: 1.79
- Flows with a single stable path: 35.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 39 / 181 measurements have a reverse traceroute (21.5%)

### October 2026

Reachability is low at 21.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 21.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 29.8% | 84 |
| bog05 | 8.2% | 98 |
| bvb1916 | 69.2% | 13 |

The median detour ratio $\rho = 3.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.54, median=3.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.98 | 3.12 | 84 |
| bog05 | 2.94 | 3.08 | 98 |
| bvb1916 | 11.70 | 12.30 | 13 |

Path stability is moderate: 71.4% of flows use a single AS path, with an average of 1.29 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 14
- Mean distinct AS paths per flow: 1.29
- Flows with a single stable path: 71.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 51 / 195 measurements have a reverse traceroute (26.2%)

### November 2026

Reachability is low at 0.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 165 |
| bog05 | 0.0% | 182 |
| bvb1916 | 9.1% | 33 |

The median detour ratio $\rho = 3.09$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.36, median=3.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.08 | 3.17 | 165 |
| bog05 | 2.97 | 3.09 | 182 |
| bvb1916 | 6.91 | 5.60 | 33 |

Path stability is high: 92.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 27
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 92.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 100 / 380 measurements have a reverse traceroute (26.3%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS6762**, adding a mean of **77.0 ms** per traceroute (70.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 77.0 | 70.4 | 70.3% | 260 |
| [AS3257](https://asrank.caida.org/asns/3257) | 11.7 | 4.7 | 10.9% | 251 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.6 | 55.6 | 58.5% | 243 |
| [AS6461](https://asrank.caida.org/asns/6461) | 2.2 | 0.0 | 2.1% | 218 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 45 |
| [AS33576](https://asrank.caida.org/asns/33576) | 39.6 | 39.7 | 31.3% | 45 |
| [AS23520](https://asrank.caida.org/asns/23520) | 30.3 | 44.2 | 27.4% | 34 |
| [AS6830](https://asrank.caida.org/asns/6830) | 1.9 | 0.0 | 1.7% | 13 |

By country, **US** contributes the most to RTT with a mean of 5.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 5.3 | 0.2 | 1,923 |
| CO | 42.3 | 53.2 | 729 |
| ES | 0.6 | 0.0 | 121 |
| LC | 0.0 | 0.0 | 39 |
| PR | 0.2 | 0.2 | 34 |
| BB | 0.0 | 0.0 | 6 |

### February 2025

The single largest RTT contributor is **AS3257**, adding a mean of **6.3 ms** per traceroute (5.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 6.3 | 1.9 | 5.8% | 1,312 |
| [AS6762](https://asrank.caida.org/asns/6762) | 79.8 | 72.5 | 72.3% | 1,009 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.0 | 55.7 | 57.4% | 922 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.4 | 0.0 | 1.3% | 489 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 143 |
| [AS33576](https://asrank.caida.org/asns/33576) | 49.2 | 45.2 | 35.3% | 143 |
| [AS23520](https://asrank.caida.org/asns/23520) | 34.9 | 46.2 | 32.1% | 130 |
| [AS6830](https://asrank.caida.org/asns/6830) | 6.8 | 0.0 | 6.4% | 54 |
| [AS1299](https://asrank.caida.org/asns/1299) | 17.2 | 23.5 | 16.1% | 3 |
| [AS46650](https://asrank.caida.org/asns/46650) | 0.6 | 0.9 | 0.5% | 3 |

By country, **US** contributes the most to RTT with a mean of 4.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 4.8 | 0.1 | 7,295 |
| CO | 47.0 | 54.3 | 2,577 |
| ES | 0.6 | 0.0 | 773 |
| LC | 0.0 | 0.0 | 129 |
| PR | 0.7 | 0.0 | 127 |
| BB | 0.0 | 0.0 | 14 |

### March 2025

The single largest RTT contributor is **AS3257**, adding a mean of **7.4 ms** per traceroute (7.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 7.4 | 1.2 | 7.0% | 1,885 |
| [AS6762](https://asrank.caida.org/asns/6762) | 78.6 | 70.7 | 71.5% | 1,260 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.4 | 55.4 | 57.9% | 905 |
| [AS23520](https://asrank.caida.org/asns/23520) | 25.7 | 18.2 | 23.4% | 329 |
| [AS33576](https://asrank.caida.org/asns/33576) | 28.1 | 38.0 | 20.8% | 142 |
| [AS1299](https://asrank.caida.org/asns/1299) | 16.1 | 21.4 | 15.3% | 140 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.1 | 0.7 | 1.0% | 96 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 94 |
| [AS1916](https://asrank.caida.org/asns/1916) | 3.9 | 0.3 | 2.2% | 51 |
| [AS2914](https://asrank.caida.org/asns/2914) | 8.9 | 2.0 | 4.8% | 48 |

By country, **US** contributes the most to RTT with a mean of 5.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 5.7 | 0.2 | 8,170 |
| CO | 37.9 | 53.2 | 3,549 |
| BR | 26.4 | 13.3 | 264 |
| CW | 2.2 | 0.3 | 228 |
| ES | 0.4 | 0.0 | 131 |
| LC | 0.0 | 0.0 | 93 |
| JM | 1.2 | 1.6 | 73 |
| us | 8.9 | 2.0 | 48 |

### April 2025

The single largest RTT contributor is **AS3257**, adding a mean of **7.8 ms** per traceroute (6.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 7.8 | 2.5 | 6.9% | 1,040 |
| [AS6762](https://asrank.caida.org/asns/6762) | 80.5 | 73.3 | 72.7% | 571 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.0 | 55.5 | 57.6% | 540 |
| [AS33576](https://asrank.caida.org/asns/33576) | 19.3 | 30.4 | 14.9% | 133 |
| [AS23520](https://asrank.caida.org/asns/23520) | 25.7 | 18.2 | 22.5% | 106 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.4 | 0.4 | 0.2% | 88 |
| [AS2914](https://asrank.caida.org/asns/2914) | 7.0 | 0.8 | 3.7% | 76 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 67 |
| [AS6461](https://asrank.caida.org/asns/6461) | 7.5 | 7.0 | 5.8% | 48 |
| [AS1299](https://asrank.caida.org/asns/1299) | 16.8 | 23.6 | 15.9% | 39 |

By country, **US** contributes the most to RTT with a mean of 5.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 5.3 | 0.2 | 4,589 |
| CO | 36.3 | 53.2 | 1,877 |
| BR | 36.3 | 49.4 | 330 |
| CW | 3.3 | 0.0 | 78 |
| us | 7.0 | 0.8 | 76 |
| LC | 0.0 | 0.0 | 67 |
| CL | 7.7 | 0.5 | 41 |
| JM | 2.2 | 1.2 | 28 |

### May 2025

The single largest RTT contributor is **AS3257**, adding a mean of **8.8 ms** per traceroute (8.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 8.8 | 1.7 | 8.4% | 1,415 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.4 | 55.6 | 56.7% | 832 |
| [AS6762](https://asrank.caida.org/asns/6762) | 79.5 | 69.6 | 72.7% | 799 |
| [AS23520](https://asrank.caida.org/asns/23520) | 28.8 | 17.9 | 24.9% | 202 |
| [AS33576](https://asrank.caida.org/asns/33576) | 39.3 | 40.4 | 30.8% | 116 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 114 |
| [AS1299](https://asrank.caida.org/asns/1299) | 22.6 | 23.0 | 21.3% | 100 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.6 | 0.0 | 0.9% | 94 |
| [AS174](https://asrank.caida.org/asns/174) | 5.5 | 0.3 | 2.8% | 55 |
| [AS1916](https://asrank.caida.org/asns/1916) | 23.0 | 0.7 | 11.4% | 49 |

By country, **US** contributes the most to RTT with a mean of 6.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 6.5 | 0.2 | 6,433 |
| CO | 35.1 | 53.0 | 2,674 |
| BR | 28.5 | 12.8 | 304 |
| CL | 2.4 | 0.3 | 143 |
| CW | 3.2 | 0.0 | 121 |
| LC | 0.0 | 0.0 | 114 |
| JM | 0.7 | 0.0 | 80 |
| ES | 0.3 | 0.0 | 68 |

### June 2025

The single largest RTT contributor is **AS3257**, adding a mean of **6.2 ms** per traceroute (4.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 6.2 | 1.4 | 4.8% | 667 |
| [AS6762](https://asrank.caida.org/asns/6762) | 79.4 | 70.9 | 69.7% | 457 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.9 | 55.8 | 54.4% | 406 |
| [AS23520](https://asrank.caida.org/asns/23520) | 28.3 | 17.9 | 25.4% | 171 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.0 | 0.0 | 0.8% | 78 |
| [AS1299](https://asrank.caida.org/asns/1299) | 23.6 | 23.2 | 22.4% | 75 |
| [AS33576](https://asrank.caida.org/asns/33576) | 34.5 | 36.9 | 22.6% | 67 |
| [AS174](https://asrank.caida.org/asns/174) | 1.2 | 0.1 | 0.8% | 53 |
| [AS1916](https://asrank.caida.org/asns/1916) | 3.0 | 0.3 | 1.5% | 40 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 36 |

By country, **US** contributes the most to RTT with a mean of 13.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.4 | 0.6 | 3,757 |
| CO | 24.5 | 2.0 | 910 |
| BR | 36.8 | 52.5 | 150 |
| CW | 2.8 | 0.0 | 85 |
| JM | 4.9 | 2.2 | 78 |
| GD | 1.0 | 0.0 | 45 |
| PR | 4.4 | 0.0 | 37 |
| LC | 0.0 | 0.0 | 36 |

### July 2025

The single largest RTT contributor is **AS3257**, adding a mean of **6.2 ms** per traceroute (5.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 6.2 | 1.4 | 5.5% | 420 |
| [AS6762](https://asrank.caida.org/asns/6762) | 80.4 | 71.3 | 73.3% | 345 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.8 | 55.8 | 56.0% | 255 |
| [AS23520](https://asrank.caida.org/asns/23520) | 21.0 | 13.9 | 17.1% | 184 |
| [AS174](https://asrank.caida.org/asns/174) | 21.9 | 5.8 | 19.9% | 69 |
| [AS46650](https://asrank.caida.org/asns/46650) | 0.6 | 0.0 | 0.5% | 55 |
| [AS1916](https://asrank.caida.org/asns/1916) | 1.7 | 0.4 | 0.9% | 52 |
| [AS6461](https://asrank.caida.org/asns/6461) | 3.5 | 1.7 | 3.2% | 46 |
| [AS33576](https://asrank.caida.org/asns/33576) | 6.0 | 0.3 | 4.4% | 34 |
| [AS2914](https://asrank.caida.org/asns/2914) | 7.8 | 0.8 | 4.4% | 30 |

By country, **US** contributes the most to RTT with a mean of 13.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.2 | 0.6 | 2,507 |
| CO | 54.3 | 54.2 | 321 |
| ES | 0.3 | 0.0 | 243 |
| BR | 36.3 | 43.2 | 213 |
| PR | 4.5 | 0.0 | 126 |
| GD | 0.5 | 0.0 | 58 |
| CW | 7.3 | 1.3 | 58 |
| us | 7.8 | 0.8 | 30 |

### August 2025

The single largest RTT contributor is **AS23520**, adding a mean of **12.5 ms** per traceroute (10.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 12.5 | 0.2 | 10.9% | 66 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.0 | 56.1 | 54.0% | 35 |
| [AS174](https://asrank.caida.org/asns/174) | 47.4 | 49.1 | 44.2% | 33 |
| [AS6762](https://asrank.caida.org/asns/6762) | 93.0 | 96.5 | 82.2% | 33 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.4 | 1.2 | 1.1% | 10 |

By country, **US** contributes the most to RTT with a mean of 21.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 21.1 | 3.2 | 155 |
| CO | 57.4 | 56.7 | 72 |
| GD | 1.6 | 0.1 | 54 |
| ES | 0.3 | 0.0 | 35 |
| PR | 0.5 | 0.0 | 23 |
| BR | 42.5 | 50.4 | 3 |

### September 2025

The single largest RTT contributor is **AS23520**, adding a mean of **9.7 ms** per traceroute (8.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 9.7 | 1.6 | 8.2% | 61 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.4 | 0.0 | 1.2% | 42 |
| [AS12956](https://asrank.caida.org/asns/12956) | 56.7 | 56.4 | 51.5% | 34 |
| [AS174](https://asrank.caida.org/asns/174) | 48.3 | 47.2 | 43.0% | 34 |
| [AS6762](https://asrank.caida.org/asns/6762) | 89.5 | 95.7 | 78.1% | 33 |
| [AS14813](https://asrank.caida.org/asns/14813) | 0.0 | 0.0 | 0.0% | 2 |
| [AS1299](https://asrank.caida.org/asns/1299) | 24.9 | 24.9 | 20.7% | 1 |
| [AS3257](https://asrank.caida.org/asns/3257) | 3.4 | 3.4 | 2.4% | 1 |
| [AS33576](https://asrank.caida.org/asns/33576) | 49.9 | 49.9 | 35.2% | 1 |
| [AS33582](https://asrank.caida.org/asns/33582) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 29.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 29.1 | 37.3 | 176 |
| GD | 1.9 | 0.0 | 104 |
| CO | 34.3 | 53.1 | 56 |
| ES | 0.0 | 0.0 | 22 |
| BR | 42.6 | 43.5 | 3 |
| KN | 0.1 | 0.1 | 2 |
| JM | 13.1 | 13.1 | 1 |
| LC | 0.0 | 0.0 | 1 |

### October 2025

The single largest RTT contributor is **AS23520**, adding a mean of **14.0 ms** per traceroute (9.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 14.0 | 0.9 | 9.8% | 64 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.8 | 1.2 | 1.3% | 61 |
| [AS6762](https://asrank.caida.org/asns/6762) | 82.8 | 72.8 | 74.3% | 47 |
| [AS174](https://asrank.caida.org/asns/174) | 37.8 | 45.8 | 33.2% | 36 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.0 | 56.4 | 52.3% | 34 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.8 | 0.4 | 1.6% | 8 |
| [AS1299](https://asrank.caida.org/asns/1299) | 50.4 | 45.2 | 44.7% | 6 |
| [AS3257](https://asrank.caida.org/asns/3257) | 11.3 | 3.6 | 11.1% | 5 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.0 | 0.0 | 0.0% | 1 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 13.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.8 | 0.9 | 214 |
| GD | 5.1 | 0.0 | 134 |
| CO | 51.4 | 56.2 | 96 |
| BR | 28.8 | 14.0 | 56 |
| ES | 0.2 | 0.0 | 22 |

### November 2025

The single largest RTT contributor is **AS12956**, adding a mean of **58.1 ms** per traceroute (54.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS12956](https://asrank.caida.org/asns/12956) | 58.1 | 57.0 | 54.8% | 37 |
| [AS23520](https://asrank.caida.org/asns/23520) | 8.9 | 0.0 | 8.0% | 29 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3.0 | 1.7 | 2.7% | 29 |
| [AS3257](https://asrank.caida.org/asns/3257) | 37.8 | 0.7 | 35.0% | 25 |
| [AS6762](https://asrank.caida.org/asns/6762) | 82.9 | 72.2 | 74.8% | 25 |
| [AS1299](https://asrank.caida.org/asns/1299) | 53.4 | 45.4 | 48.6% | 16 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 12.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.7 | 0.3 | 211 |
| CO | 43.0 | 54.8 | 83 |
| CW | 0.7 | 0.0 | 30 |
| GD | 2.9 | 1.6 | 30 |
| ES | 0.3 | 0.1 | 23 |

### December 2025

The single largest RTT contributor is **AS23520**, adding a mean of **23.0 ms** per traceroute (19.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 23.0 | 9.4 | 19.4% | 40 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.5 | 1.2 | 1.2% | 39 |
| [AS12956](https://asrank.caida.org/asns/12956) | 73.7 | 57.5 | 69.0% | 25 |
| [AS6762](https://asrank.caida.org/asns/6762) | 82.1 | 70.6 | 73.3% | 21 |
| [AS174](https://asrank.caida.org/asns/174) | 48.9 | 45.9 | 45.1% | 20 |
| [AS3257](https://asrank.caida.org/asns/3257) | 3.0 | 0.2 | 2.9% | 6 |
| [AS1299](https://asrank.caida.org/asns/1299) | 48.6 | 45.3 | 46.5% | 4 |
| [AS1916](https://asrank.caida.org/asns/1916) | 9.3 | 0.0 | 4.7% | 3 |

By country, **US** contributes the most to RTT with a mean of 15.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.8 | 0.9 | 172 |
| GD | 2.4 | 0.5 | 76 |
| CO | 49.3 | 54.0 | 56 |
| ES | 2.9 | 0.0 | 26 |
| BR | 20.4 | 11.9 | 23 |
| CW | 0.6 | 0.3 | 9 |

### January 2026

The single largest RTT contributor is **AS23520**, adding a mean of **6.8 ms** per traceroute (4.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 6.8 | 0.9 | 4.7% | 49 |
| [AS46650](https://asrank.caida.org/asns/46650) | 2.4 | 0.0 | 1.2% | 49 |
| [AS6762](https://asrank.caida.org/asns/6762) | 99.5 | 104.7 | 78.8% | 27 |
| [AS12956](https://asrank.caida.org/asns/12956) | 63.9 | 55.8 | 59.2% | 27 |
| [AS174](https://asrank.caida.org/asns/174) | 41.4 | 46.2 | 37.4% | 25 |
| [AS1299](https://asrank.caida.org/asns/1299) | 46.2 | 44.5 | 42.8% | 7 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.1 | 0.0 | 0.1% | 4 |
| [AS1916](https://asrank.caida.org/asns/1916) | 54.1 | 54.1 | 25.6% | 2 |

By country, **US** contributes the most to RTT with a mean of 13.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.8 | 0.9 | 181 |
| GD | 3.4 | 0.1 | 103 |
| CO | 50.7 | 54.2 | 68 |
| BR | 27.5 | 11.5 | 25 |
| ES | 0.4 | 0.1 | 15 |

### February 2026

The single largest RTT contributor is **AS6762**, adding a mean of **65.4 ms** per traceroute (59.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 65.4 | 67.4 | 59.0% | 40 |
| [AS23520](https://asrank.caida.org/asns/23520) | 22.7 | 22.3 | 19.1% | 37 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.5 | 0.7 | 1.2% | 32 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.5 | 57.5 | 56.5% | 18 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.5 | 0.0 | 1.4% | 9 |
| [AS1299](https://asrank.caida.org/asns/1299) | 21.5 | 19.1 | 19.9% | 8 |
| [AS174](https://asrank.caida.org/asns/174) | 17.4 | 4.9 | 15.9% | 6 |
| [AS1916](https://asrank.caida.org/asns/1916) | 9.4 | 9.4 | 5.2% | 2 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 1.3 | 151 |
| CO | 39.5 | 54.1 | 75 |
| GD | 3.8 | 0.7 | 72 |
| BR | 36.3 | 54.8 | 14 |

### March 2026

The single largest RTT contributor is **AS12956**, adding a mean of **57.6 ms** per traceroute (55.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS12956](https://asrank.caida.org/asns/12956) | 57.6 | 56.7 | 55.2% | 42 |
| [AS3257](https://asrank.caida.org/asns/3257) | 94.8 | 44.0 | 80.8% | 25 |
| [AS6762](https://asrank.caida.org/asns/6762) | 66.5 | 62.6 | 61.2% | 25 |
| [AS6461](https://asrank.caida.org/asns/6461) | 2.5 | 0.0 | 2.3% | 24 |
| [AS23520](https://asrank.caida.org/asns/23520) | 16.0 | 2.0 | 13.4% | 23 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.0 | 0.5 | 0.7% | 21 |
| [AS1299](https://asrank.caida.org/asns/1299) | 29.1 | 43.1 | 27.5% | 17 |
| [AS174](https://asrank.caida.org/asns/174) | 32.0 | 45.8 | 29.0% | 6 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.3 | 0.2 | 0.2% | 3 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.2 | 0.0 | 0.1% | 3 |

By country, **US** contributes the most to RTT with a mean of 13.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.0 | 0.1 | 264 |
| CO | 33.5 | 53.2 | 119 |
| GD | 2.9 | 0.5 | 44 |
| BR | 22.2 | 6.9 | 29 |
| KN | 8.1 | 8.1 | 4 |
| us | 0.3 | 0.2 | 3 |

### April 2026

The single largest RTT contributor is **AS23520**, adding a mean of **9.0 ms** per traceroute (5.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 9.0 | 0.0 | 5.9% | 28 |
| [AS46650](https://asrank.caida.org/asns/46650) | 2.0 | 1.4 | 1.6% | 24 |
| [AS174](https://asrank.caida.org/asns/174) | 37.6 | 47.8 | 34.8% | 16 |
| [AS6762](https://asrank.caida.org/asns/6762) | 103.7 | 109.7 | 90.9% | 14 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.4 | 55.8 | 58.6% | 13 |
| [AS3257](https://asrank.caida.org/asns/3257) | 0.0 | 0.0 | 0.0% | 2 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.0 | 0.0 | 0.0% | 1 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 15.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.8 | 1.5 | 86 |
| GD | 4.5 | 0.2 | 56 |
| CO | 37.9 | 54.8 | 41 |
| BR | 36.8 | 50.9 | 13 |

### May 2026

The single largest RTT contributor is **AS6762**, adding a mean of **67.8 ms** per traceroute (66.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 67.8 | 63.8 | 66.8% | 47 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.3 | 55.6 | 61.0% | 40 |
| [AS3257](https://asrank.caida.org/asns/3257) | 5.1 | 1.5 | 4.4% | 37 |
| [AS6461](https://asrank.caida.org/asns/6461) | 3.4 | 2.5 | 3.5% | 35 |
| [AS46650](https://asrank.caida.org/asns/46650) | 1.3 | 1.1 | 1.0% | 15 |
| [AS23520](https://asrank.caida.org/asns/23520) | 16.1 | 0.4 | 11.3% | 15 |
| [AS174](https://asrank.caida.org/asns/174) | 34.3 | 45.1 | 31.4% | 11 |
| [AS2914](https://asrank.caida.org/asns/2914) | 1.6 | 0.1 | 1.0% | 3 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.0 | 0.0 | 0.0% | 3 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 3.4 | 0.0 | 315 |
| CO | 38.2 | 53.8 | 137 |
| GD | 4.8 | 0.0 | 35 |
| BR | 30.6 | 18.9 | 25 |
| us | 1.6 | 0.1 | 3 |

### June 2026

The single largest RTT contributor is **AS3257**, adding a mean of **0.9 ms** per traceroute (0.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 0.9 | 0.0 | 0.9% | 6 |
| [AS6762](https://asrank.caida.org/asns/6762) | 91.8 | 77.3 | 89.4% | 6 |

By country, **US** contributes the most to RTT with a mean of 9.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.0 | 0.0 | 16 |
| CO | 51.5 | 57.7 | 8 |

### July 2026

The single largest RTT contributor is **AS6762**, adding a mean of **89.3 ms** per traceroute (75.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 89.3 | 78.7 | 75.6% | 84 |
| [AS23520](https://asrank.caida.org/asns/23520) | 25.1 | 23.4 | 19.2% | 56 |
| [AS46650](https://asrank.caida.org/asns/46650) | 2.0 | 0.3 | 1.7% | 45 |
| [AS12956](https://asrank.caida.org/asns/12956) | 52.5 | 52.7 | 49.8% | 43 |
| [AS174](https://asrank.caida.org/asns/174) | 2.7 | 1.1 | 1.5% | 10 |
| [AS1916](https://asrank.caida.org/asns/1916) | 28.6 | 28.6 | 15.4% | 3 |

By country, **US** contributes the most to RTT with a mean of 13.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.9 | 1.1 | 198 |
| CO | 46.2 | 46.5 | 168 |
| GD | 5.8 | 0.1 | 111 |
| BR | 26.0 | 13.5 | 51 |
| ES | 33.5 | 33.0 | 4 |

### August 2026

The single largest RTT contributor is **AS23520**, adding a mean of **49.7 ms** per traceroute (43.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 49.7 | 49.3 | 43.3% | 69 |
| [AS12956](https://asrank.caida.org/asns/12956) | 52.5 | 52.5 | 49.6% | 65 |
| [AS6762](https://asrank.caida.org/asns/6762) | 67.6 | 63.8 | 58.7% | 55 |
| [AS174](https://asrank.caida.org/asns/174) | 15.1 | 4.6 | 14.3% | 40 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.4 | 0.1 | 0.4% | 9 |
| [AS3257](https://asrank.caida.org/asns/3257) | 2.9 | 0.1 | 2.7% | 9 |
| [AS1916](https://asrank.caida.org/asns/1916) | 29.4 | 28.1 | 14.4% | 6 |
| [AS14813](https://asrank.caida.org/asns/14813) | 1.6 | 1.6 | 0.6% | 1 |

By country, **US** contributes the most to RTT with a mean of 15.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.8 | 1.7 | 355 |
| GD | 17.4 | 2.0 | 189 |
| CO | 36.4 | 48.8 | 64 |
| BR | 28.6 | 28.6 | 2 |
| BB | 8.6 | 8.6 | 1 |
| KN | 28.5 | 28.5 | 1 |

### September 2026

The single largest RTT contributor is **AS23520**, adding a mean of **27.4 ms** per traceroute (20.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 27.4 | 42.1 | 20.2% | 89 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.0 | 56.3 | 54.9% | 82 |
| [AS6762](https://asrank.caida.org/asns/6762) | 74.4 | 65.8 | 63.9% | 80 |
| [AS3257](https://asrank.caida.org/asns/3257) | 4.4 | 1.6 | 3.6% | 72 |
| [AS174](https://asrank.caida.org/asns/174) | 29.7 | 39.7 | 27.0% | 67 |
| [AS46650](https://asrank.caida.org/asns/46650) | 2.1 | 1.7 | 1.6% | 52 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.6 | 0.0 | 0.4% | 36 |
| [AS1916](https://asrank.caida.org/asns/1916) | 17.5 | 0.9 | 7.8% | 10 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.2 | 0.3 | 0.1% | 3 |

By country, **US** contributes the most to RTT with a mean of 10.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.3 | 0.3 | 611 |
| CO | 36.6 | 52.8 | 210 |
| GD | 10.0 | 1.9 | 201 |
| BR | 24.4 | 5.4 | 69 |
| VI | 24.0 | 17.5 | 3 |
| us | 0.2 | 0.3 | 3 |
| KN | 1.9 | 1.9 | 2 |

### October 2026

The single largest RTT contributor is **AS6762**, adding a mean of **73.4 ms** per traceroute (64.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 73.4 | 64.5 | 64.3% | 98 |
| [AS23520](https://asrank.caida.org/asns/23520) | 26.4 | 40.1 | 21.6% | 89 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.6 | 56.1 | 55.7% | 85 |
| [AS3257](https://asrank.caida.org/asns/3257) | 2.8 | 1.0 | 2.5% | 77 |
| [AS174](https://asrank.caida.org/asns/174) | 30.4 | 45.5 | 26.5% | 58 |
| [AS46650](https://asrank.caida.org/asns/46650) | 3.3 | 1.9 | 2.3% | 42 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.9 | 1.7 | 1.1% | 6 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.0 | 0.0 | 0.0% | 3 |
| [AS1916](https://asrank.caida.org/asns/1916) | 18.2 | 18.2 | 9.5% | 1 |

By country, **US** contributes the most to RTT with a mean of 8.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.8 | 0.7 | 603 |
| CO | 35.4 | 51.3 | 298 |
| GD | 5.6 | 0.2 | 141 |
| BR | 29.9 | 13.2 | 56 |
| AG | 15.8 | 15.6 | 21 |
| KN | 1.8 | 1.9 | 8 |
| us | 0.0 | 0.0 | 3 |

### November 2026

The single largest RTT contributor is **AS33576**, adding a mean of **1.1 ms** per traceroute (0.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS33576](https://asrank.caida.org/asns/33576) | 1.1 | 0.1 | 0.8% | 229 |
| [AS3257](https://asrank.caida.org/asns/3257) | 5.4 | 2.6 | 4.7% | 227 |
| [AS6762](https://asrank.caida.org/asns/6762) | 62.0 | 62.9 | 54.0% | 182 |
| [AS12956](https://asrank.caida.org/asns/12956) | 55.0 | 53.7 | 50.2% | 169 |
| [AS23520](https://asrank.caida.org/asns/23520) | 48.1 | 48.8 | 41.2% | 131 |
| [AS174](https://asrank.caida.org/asns/174) | 8.6 | 2.3 | 7.2% | 76 |
| [AS1916](https://asrank.caida.org/asns/1916) | 11.3 | 1.0 | 5.4% | 33 |
| [AS2914](https://asrank.caida.org/asns/2914) | 50.1 | 14.9 | 27.1% | 14 |
| [AS6461](https://asrank.caida.org/asns/6461) | 13.8 | 3.6 | 7.9% | 4 |
| [AS6939](https://asrank.caida.org/asns/6939) | 91.9 | 93.1 | 40.6% | 3 |

By country, **US** contributes the most to RTT with a mean of 10.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.1 | 0.4 | 1,563 |
| GD | 18.4 | 3.8 | 282 |
| PA | 52.4 | 53.0 | 84 |
| CO | 52.8 | 53.0 | 65 |
| VI | 5.0 | 2.9 | 34 |
| us | 2.5 | 0.0 | 14 |
| BR | 30.8 | 4.2 | 13 |
| AG | 1.9 | 1.9 | 8 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| bog02 | 48.3% | 47.7% | -0.6pp |
| bog05 | 51.7% | 52.3% | +0.6pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 7.0 | 6.9 | -0.1 |
| **AS Path Length** (mean) | 2.2 | 2.2 | -0.0 |
| **Geo Distance** (mean) | 7460.1 km | 8535.1 km | +1075.0 km |
| **Countries Traversed** (mean) | 2.3 | 2.4 | +0.1 |

### IXP Crossing

- **January 2025:** 0.0% (0 / 503)
- **February 2025:** 0.0% (0 / 1,931)


### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 503 | 1,931 |
| Unique transit ASNs | 5 | 6 |
| HHI | 0.362 | 0.441 |
| Top-1 share | 49.9% | 67.9% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| 1,000–5,000 km | 0.0250 | 0.0081 | 376 | 1,279 |
| $>5{,}000$ km | 0.0251 | 0.0112 | 127 | 652 |
