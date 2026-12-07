# Turks and Caicos Islands School Traceroute Analysis Results

**Country:** Turks and Caicos Islands (TC)  
**Analysis date:** 2026-12-04  
**Periods:** May 2025, June 2025, July 2025, August 2025, September 2025, October 2025, November 2025, December 2025, January 2026, February 2026, March 2026, April 2026, May 2026, June 2026, July 2026, August 2026, September 2026, October 2026, November 2026
---

## How to Read This Report

- **Direction.** Every path is a traceroute from an M-Lab server towards the school. Routing is often asymmetric, so these findings need not hold for traffic leaving the school.
- **Source ASN.** The AS announcing the school's IP — in practice the ISP holding the connectivity contract.
- **Loss is not reachability.** Loss is end-to-end from the NDT transfer; reachability is whether traceroute probes arrived. A transfer can show zero loss while its traceroute stops short.
- **Thresholds are relative.** "Underserved", "high" and "low" are cut from this country's own distribution, so they do not compare across countries.

---

## Dataset Overview

Coverage of the measurement dataset: school IPs that contributed tests, M-Lab destination servers selected by NDT clients, and source ASNs. These figures set the context for downstream analyses. Interpret a period with very few tests or schools cautiously.

| Metric | May 2025 | June 2025 | July 2025 | August 2025 | September 2025 | October 2025 | November 2025 | December 2025 | January 2026 | February 2026 | March 2026 | April 2026 | May 2026 | June 2026 | July 2026 | August 2026 | September 2026 | October 2026 | November 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| School measurements | 1,098 | 2,799 | 651 | 87 | 0 | 169 | 2 | 50 | 29 | 132 | 244 | 0 | 5 | 0 | 0 | 250 | 788 | 569 | 830 |
| …with a usable traceroute | 1,098 (100.0%) | 2,799 (100.0%) | 651 (100.0%) | 87 (100.0%) | 0 | 169 (100.0%) | 2 (100.0%) | 50 (100.0%) | 29 (100.0%) | 132 (100.0%) | 244 (100.0%) | 0 | 5 (100.0%) | 0 | 0 | 250 (100.0%) | 788 (100.0%) | 569 (100.0%) | 830 (100.0%) |
| Total rows | 1,098 | 2,799 | 651 | 87 | 0 | 169 | 2 | 50 | 29 | 132 | 244 | 0 | 5 | 0 | 0 | 250 | 788 | 569 | 830 |
| Unique school IPs | 14 | 57 | 27 | 14 | 0 | 22 | 1 | 5 | 3 | 6 | 36 | 0 | 3 | 0 | 0 | 32 | 60 | 43 | 47 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 23 | 60 | 62 | 57 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 22 | 2 | 50 | 29 | 132 | 53 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 1,098 | 2,799 | 651 | 87 | 0 | 169 | 2 | 42 | 25 | 120 | 118 | 0 | 5 | 0 | 0 | 30 | 129 | 105 | 234 |
| Date range | 2025-05-08 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-26 to 2025-08-31 | nan to nan | 2025-10-07 to 2025-10-30 | 2025-11-08 to 2025-11-08 | 2025-12-01 to 2025-12-30 | 2026-01-01 to 2026-01-30 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-30 | nan to nan | 2026-05-19 to 2026-05-20 | nan to nan | nan to nan | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bog05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 100.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| chs396982 | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 4.0% | 0.0% | 3.0% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| dub01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| fra03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd63770 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| mad06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| mia02 | 343 | 862 | 219 | 28 | -- | 56 | -- | 15 | 8 | 31 | 85 | -- | -- | -- | -- | 78 | 266 | 213 | 291 | 31.2% | 30.8% | 33.6% | 32.2% | -- | 33.1% | 0.0% | 30.0% | 27.6% | 23.5% | 34.8% | -- | 0.0% | -- | -- | 31.2% | 33.8% | 37.4% | 35.1% |
| mia04 | 402 | 987 | 216 | 28 | -- | 49 | 1 | 17 | 9 | 25 | 88 | -- | -- | -- | -- | 80 | 244 | 164 | 279 | 36.6% | 35.3% | 33.2% | 32.2% | -- | 29.0% | 50.0% | 34.0% | 31.0% | 18.9% | 36.1% | -- | 0.0% | -- | -- | 32.0% | 31.0% | 28.8% | 33.6% |
| mia05 | 353 | 950 | 216 | 31 | -- | 64 | 1 | 16 | 12 | 41 | 71 | -- | -- | -- | -- | 92 | 278 | 192 | 260 | 32.1% | 33.9% | 33.2% | 35.6% | -- | 37.9% | 50.0% | 32.0% | 41.4% | 31.1% | 29.1% | -- | 0.0% | -- | -- | 36.8% | 35.3% | 33.7% | 31.3% |
| mil07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| ord06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| par05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| sea08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| svg01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| syd396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |
| yul06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | -- | 0.0% | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 662 | 6 | 1,730 | 28 | 160 | 6 | 11 | 2 | -- | -- | 56 | 7 | -- | -- | -- | -- | -- | -- | -- | -- | 68 | 17 | -- | -- | -- | -- | -- | -- | -- | -- | 28 | 9 | 299 | 27 | 253 | 22 | 254 | 20 |
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caicos | 436 | 8 | 1,069 | 29 | 491 | 21 | 76 | 12 | -- | -- | 91 | 13 | -- | -- | -- | -- | -- | -- | -- | -- | 123 | 17 | -- | -- | -- | -- | -- | -- | -- | -- | 222 | 23 | 489 | 33 | 316 | 21 | 576 | 27 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 22 | 2 | 2 | 1 | 50 | 5 | 29 | 3 | 132 | 6 | 53 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barbados) . | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### May 2025

The AS-level graph for this period contains 10 autonomous systems connected by 14 observed edges, built from 1,098 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 14 | 1,098 |
| AS-city | 19 | 26 | 1,098 |
- IXP nodes in AS-city graph: **0**

### June 2025

The AS-level graph for this period contains 10 autonomous systems connected by 14 observed edges, built from 2,799 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 14 | 2,799 |
| AS-city | 19 | 26 | 2,799 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 10 autonomous systems connected by 16 observed edges, built from 651 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 16 | 651 |
| AS-city | 19 | 30 | 651 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 9 autonomous systems connected by 12 observed edges, built from 84 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 12 | 84 |
| AS-city | 23 | 32 | 84 |
- IXP nodes in AS-city graph: **0**

### September 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 11 autonomous systems connected by 21 observed edges, built from 149 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 21 | 149 |
| AS-city | 29 | 44 | 164 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 2 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 2 |
| AS-city | 8 | 7 | 2 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 7 autonomous systems connected by 6 observed edges, built from 50 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 6 | 50 |
| AS-city | 16 | 20 | 50 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 5 autonomous systems connected by 4 observed edges, built from 29 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 4 | 29 |
| AS-city | 14 | 18 | 29 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 15 autonomous systems connected by 17 observed edges, built from 132 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 17 | 132 |
| AS-city | 81 | 91 | 132 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 10 autonomous systems connected by 20 observed edges, built from 221 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 20 | 221 |
| AS-city | 40 | 66 | 242 |
- IXP nodes in AS-city graph: **0**

### April 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 3 autonomous systems connected by 2 observed edges, built from 1 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 3 | 2 | 1 |
| AS-city | 9 | 9 | 5 |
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

The AS-level graph for this period contains 9 autonomous systems connected by 15 observed edges, built from 191 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 15 | 191 |
| AS-city | 22 | 36 | 191 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 9 autonomous systems connected by 18 observed edges, built from 708 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 18 | 708 |
| AS-city | 23 | 43 | 710 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 9 autonomous systems connected by 18 observed edges, built from 551 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 18 | 551 |
| AS-city | 22 | 41 | 552 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 9 autonomous systems connected by 16 observed edges, built from 822 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 16 | 822 |
| AS-city | 21 | 39 | 822 |
- IXP nodes in AS-city graph: **0**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### May 2025

Across all destinations this period, traceroutes traverse a mean of **8.9 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 1,596 km (median 1,054 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.9 / 9.0 | 8.9 / 9.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 1595.8 / 1054.2 | 1595.8 / 1054.2 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 1,881 km (median 1,045 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 8.0 | 8.3 / 8.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 1881.3 / 1045.0 | 1881.3 / 1045.0 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **8.6 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 1,613 km (median 1,059 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.6 / 8.0 | 8.6 / 8.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 1613.1 / 1059.1 | 1613.1 / 1059.1 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 1,711 km (median 1,012 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 9.0 | 8.1 / 9.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 1711.0 / 1012.4 | 1711.0 / 1012.4 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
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

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 2,089 km (median 2,407 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 7.0 | 6.7 / 7.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 2089.0 / 2406.9 | 2089.0 / 2406.9 |
| **Countries Traversed** | 1.6 / 2.0 | 1.6 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 1,924 km (median 1,924 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 5.5 | 5.5 / 5.5 |
| **AS Path Length** | 2.5 / 2.5 | 2.5 / 2.5 |
| **Geographic Distance (km)** | 1924.1 / 1924.1 | 1924.1 / 1924.1 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 930 km (median 10 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 5.0 | 5.5 / 5.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 930.4 / 10.4 | 930.4 / 10.4 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 15 km (median 10 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 5.0 | 5.9 / 5.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 14.8 / 10.4 | 14.8 / 10.4 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 1,488 km (median 19 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 5.0 | 6.7 / 5.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 1487.8 / 19.0 | 1487.8 / 19.0 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 2,241 km (median 3,328 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 7.0 | 7.0 / 7.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 2241.0 / 3327.6 | 2241.0 / 3327.6 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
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

Across all destinations this period, traceroutes traverse a mean of **3.8 IP hops** and cross **1.4 autonomous systems** on average. The mean geographic path distance is 4,559 km (median 4,485 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 3.8 / 3.0 | 3.8 / 3.0 |
| **AS Path Length** | 1.4 / 1.0 | 1.4 / 1.0 |
| **Geographic Distance (km)** | 4559.0 / 4485.4 | 4559.0 / 4485.4 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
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

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 1,654 km (median 1,092 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 7.0 | 6.8 / 7.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 1654.1 / 1092.0 | 1654.1 / 1092.0 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **7.9 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 1,864 km (median 1,517 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.9 / 9.0 | 7.9 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 1864.3 / 1516.8 | 1864.3 / 1516.8 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 2,221 km (median 1,508 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 9.0 | 8.2 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 2221.2 / 1508.2 | 2221.2 / 1508.2 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 1,591 km (median 1,090 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 7.0 | 7.4 / 7.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 1590.9 / 1090.2 | 1590.9 / 1090.2 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,098 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,098)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 343 |
| mia04 | 0.0% | 0.00 | 402 |
| mia05 | 0.0% | 0.00 | 353 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 436 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 662 | -- |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2,799 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,799)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 862 |
| mia04 | 0.0% | 0.00 | 987 |
| mia05 | 0.0% | 0.00 | 950 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 1,069 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 1,730 | -- |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 651 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 651)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 219 |
| mia04 | 0.0% | 0.00 | 216 |
| mia05 | 0.0% | 0.00 | 216 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 491 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 160 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 87 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 87)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 28 |
| mia04 | 0.0% | 0.00 | 28 |
| mia05 | 0.0% | 0.00 | 31 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 76 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 11 | -- |

### September 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### October 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 169 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 169)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 56 |
| mia04 | 0.0% | 0.00 | 49 |
| mia05 | 0.0% | 0.00 | 64 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 22 | -- |
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 91 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 56 | -- |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia04 | 0.0% | 0.00 | 1 |
| mia05 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 2 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 50 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 50)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| chs396982 | 0.0% | 0.00 | 2 |
| mia02 | 0.0% | 0.00 | 15 |
| mia04 | 0.0% | 0.00 | 17 |
| mia05 | 0.0% | 0.00 | 16 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 50 | -- |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 29 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 29)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 8 |
| mia04 | 0.0% | 0.00 | 9 |
| mia05 | 0.0% | 0.00 | 12 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 29 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 132 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 132)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| chs396982 | 0.0% | 0.00 | 4 |
| dfw396982 | 0.0% | 0.00 | 3 |
| dub01 | 0.0% | 0.00 | 3 |
| fra03 | 0.0% | 0.00 | 1 |
| hnd63770 | 0.0% | 0.00 | 1 |
| lhr04 | 0.0% | 0.00 | 1 |
| lhr396982 | 0.0% | 0.00 | 3 |
| mad06 | 0.0% | 0.00 | 3 |
| mia02 | 0.0% | 0.00 | 31 |
| mia04 | 0.0% | 0.00 | 25 |
| mia05 | 0.0% | 0.00 | 41 |
| mil07 | 0.0% | 0.00 | 2 |
| nuq03 | 0.0% | 0.00 | 2 |
| ord06 | 0.0% | 0.00 | 3 |
| par05 | 0.0% | 0.00 | 1 |
| sea08 | 0.0% | 0.00 | 3 |
| svg01 | 0.0% | 0.00 | 3 |
| syd396982 | 0.0% | 0.00 | 1 |
| yul06 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 132 | -- |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 244 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 244)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 85 |
| mia04 | 0.0% | 0.00 | 88 |
| mia05 | 0.0% | 0.00 | 71 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 53 | -- |
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 123 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 68 | -- |

### April 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 5 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 5)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog05 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 5 | -- |

### June 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### July 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 250 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 250)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 78 |
| mia04 | 0.0% | 0.00 | 80 |
| mia05 | 0.0% | 0.00 | 92 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 222 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 28 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 788 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 788)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 266 |
| mia04 | 0.0% | 0.00 | 244 |
| mia05 | 0.0% | 0.00 | 278 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 489 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 299 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 569 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 569)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 213 |
| mia04 | 0.0% | 0.00 | 164 |
| mia05 | 0.0% | 0.00 | 192 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 316 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 253 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 830 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 830)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mia02 | 0.0% | 0.00 | 291 |
| mia04 | 0.0% | 0.00 | 279 |
| mia05 | 0.0% | 0.00 | 260 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | Cable and Wireless, Turks and Caic. | 0.0% | 576 | -- |
| [AS394311](https://asrank.caida.org/asns/394311) | Digicel Turks and Caicos Ltd | 0.0% | 254 | -- |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### May 2025

By IP geolocation, **PR** is the most common transit country (25.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PR | 25.2% | 277 |
| CO | 9.6% | 105 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| JM | 60.3% **DOMINANT** | 662 |
| NL | 15.5% | 170 |
| SE | 11.1% | 122 |

### June 2025

By IP geolocation, **PR** is the most common transit country (14.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PR | 14.6% | 409 |
| CO | 11.9% | 332 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| JM | 61.8% **DOMINANT** | 1,730 |
| NL | 13.3% | 373 |
| SE | 11.6% | 325 |

### July 2025

By IP geolocation, **PR** is the most common transit country (16.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PR | 16.0% | 104 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| JM | 24.6% | 160 |
| SE | 23.2% | 151 |
| NL | 11.7% | 76 |

### August 2025

By IP geolocation, **PR** is the most common transit country (35.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PR | 35.6% | 31 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 13.8% | 12 |
| JM | 12.6% | 11 |

### September 2025


### October 2025

By IP geolocation, **PR** is the most common transit country (23.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PR | 23.7% | 40 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 20.1% | 34 |
| JM | 8.3% | 14 |
| NL | 0.6% | 1 |

### November 2025


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 50.0% | 1 |

### December 2025


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 62.0% **DOMINANT** | 31 |

### January 2026


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 69.0% **DOMINANT** | 20 |

### February 2026

By IP geolocation, **US** is the most common transit country (15.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 15.2% | 20 |
| GB | 4.5% | 6 |
| FR | 1.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 59.1% **DOMINANT** | 78 |
| US | 15.2% | 20 |
| EU | 2.3% | 3 |

### March 2026

By IP geolocation, **KN** is the most common transit country (31.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KN | 31.1% | 76 |
| PR | 9.4% | 23 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 26.6% | 65 |
| JM | 14.3% | 35 |

### April 2026


### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 5 |
| PR | 20.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IT | 100.0% **DOMINANT** | 5 |
| BB | 20.0% | 1 |
| US | 20.0% | 1 |

### June 2026


### July 2026


### August 2026

By IP geolocation, **DO** is the most common transit country (18.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DO | 18.0% | 45 |
| PR | 13.2% | 33 |
| KN | 7.2% | 18 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 21.6% | 54 |
| JM | 11.2% | 28 |

### September 2026

By IP geolocation, **DO** is the most common transit country (47.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DO | 47.7% | 376 |
| KN | 14.6% | 115 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| JM | 37.4% | 295 |
| SE | 14.6% | 115 |

### October 2026

By IP geolocation, **DO** is the most common transit country (22.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DO | 22.8% | 130 |
| KN | 5.6% | 32 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| JM | 41.7% | 237 |
| SE | 7.4% | 42 |

### November 2026

By IP geolocation, **DO** is the most common transit country (1.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DO | 1.3% | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| JM | 30.5% | 253 |
| SE | 1.6% | 13 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from TC is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### May 2025

1,098 of 1,098 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 74.8% | 821 |
| `TC -> PR -> US` | 15.7% | 172 |
| `TC -> PR -> CO -> US` | 9.6% | 105 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 74.8% | 821 |
| TC → PR | 25.2% | 277 |
| PR → US | 15.7% | 172 |
| PR → CO | 9.6% | 105 |
| CO → US | 9.6% | 105 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,098 | 3 | TC (75%) *(first hop)* | -- |
| PR | 277 | 1 | TC (100%) *(first hop)* | -- |
| CO | 105 | 1 | PR (100%) **gated** | PR |

Gated relationships found: **CO** behind **PR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

2,799 of 2,799 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 85.4% | 2,390 |
| `TC -> PR -> CO -> US` | 11.9% | 332 |
| `TC -> PR -> US` | 2.8% | 77 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 85.4% | 2,390 |
| TC → PR | 14.6% | 409 |
| PR → CO | 11.9% | 332 |
| CO → US | 11.9% | 332 |
| PR → US | 2.8% | 77 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,799 | 3 | TC (85%) *(first hop)* | -- |
| PR | 409 | 1 | TC (100%) *(first hop)* | -- |
| CO | 332 | 1 | PR (100%) **gated** | PR |

Gated relationships found: **CO** behind **PR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

651 of 651 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 84.0% | 547 |
| `TC -> PR -> US` | 16.0% | 104 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 84.0% | 547 |
| TC → PR | 16.0% | 104 |
| PR → US | 16.0% | 104 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 651 | 2 | TC (84%) *(first hop)* | -- |
| PR | 104 | 1 | TC (100%) *(first hop)* | -- |


### August 2025

87 of 87 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 64.4% | 56 |
| `TC -> PR -> US` | 35.6% | 31 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 64.4% | 56 |
| TC → PR | 35.6% | 31 |
| PR → US | 35.6% | 31 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 87 | 2 | TC (64%) *(first hop)* | -- |
| PR | 31 | 1 | TC (100%) *(first hop)* | -- |


### October 2025

169 of 169 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 76.3% | 129 |
| `TC -> PR -> US` | 23.7% | 40 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 76.3% | 129 |
| TC → PR | 23.7% | 40 |
| PR → US | 23.7% | 40 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 169 | 2 | TC (76%) *(first hop)* | -- |
| PR | 40 | 1 | TC (100%) *(first hop)* | -- |


### November 2025

2 of 2 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 100.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 100.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2 | 1 | TC (100%) *(first hop)* | -- |


### December 2025

50 of 50 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 100.0% | 50 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 100.0% | 50 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 50 | 1 | TC (100%) *(first hop)* | -- |


### January 2026

29 of 29 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 100.0% | 29 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 100.0% | 29 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 29 | 1 | TC (100%) *(first hop)* | -- |


### February 2026

132 of 132 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 84.8% | 112 |
| `TC -> US -> GB` | 3.0% | 4 |
| `TC -> US -> GB -> IE` | 2.3% | 3 |
| `TC -> US -> ES` | 2.3% | 3 |
| `TC -> US -> GB -> NO` | 2.3% | 3 |
| `TC -> US -> FR -> IT` | 1.5% | 2 |
| `TC -> US -> DE` | 0.8% | 1 |
| `TC -> US -> CA` | 0.8% | 1 |
| `TC -> US -> AU` | 0.8% | 1 |
| `TC -> US -> FR` | 0.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 100.0% | 132 |
| US → GB | 7.6% | 10 |
| GB → IE | 2.3% | 3 |
| US → FR | 2.3% | 3 |
| US → ES | 2.3% | 3 |
| GB → NO | 2.3% | 3 |
| FR → IT | 1.5% | 2 |
| US → DE | 0.8% | 1 |
| US → CA | 0.8% | 1 |
| US → AU | 0.8% | 1 |
| US → JP | 0.8% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 132 | 1 | TC (100%) *(first hop)* | -- |
| GB | 10 | 1 | US (100%) **gated** | US |
| IE | 3 | 1 | GB (100%) **gated** | GB, US |
| FR | 3 | 1 | US (100%) **gated** | US |
| ES | 3 | 1 | US (100%) **gated** | US |
| NO | 3 | 1 | GB (100%) **gated** | GB, US |
| IT | 2 | 1 | FR (100%) **gated** | FR, US |
| DE | 1 | 1 | US (100%) **gated** | US |
| CA | 1 | 1 | US (100%) **gated** | US |
| AU | 1 | 1 | US (100%) **gated** | US |
| JP | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **GB** behind **US** (100%), **IE** behind **GB** (100%), **FR** behind **US** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

244 of 244 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 66.0% | 161 |
| `TC -> KN -> US` | 24.6% | 60 |
| `TC -> PR -> KN -> US` | 6.6% | 16 |
| `TC -> PR -> US` | 2.9% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 66.0% | 161 |
| KN → US | 31.1% | 76 |
| TC → KN | 24.6% | 60 |
| TC → PR | 9.4% | 23 |
| PR → KN | 6.6% | 16 |
| PR → US | 2.9% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 244 | 3 | TC (66%) *(first hop)* | -- |
| KN | 76 | 2 | TC (79%) *(first hop)* | -- |
| PR | 23 | 1 | TC (100%) *(first hop)* | -- |


### May 2026

5 of 5 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US -> CO` | 80.0% | 4 |
| `TC -> PR -> US -> CO` | 20.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 100.0% | 5 |
| TC → US | 80.0% | 4 |
| TC → PR | 20.0% | 1 |
| PR → US | 20.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 5 | 2 | TC (80%) *(first hop)* | -- |
| CO | 5 | 1 | US (100%) **gated** | US |
| PR | 1 | 1 | TC (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

250 of 250 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 61.6% | 154 |
| `TC -> DO -> US` | 18.0% | 45 |
| `TC -> PR -> US` | 13.2% | 33 |
| `TC -> KN -> US` | 7.2% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 61.6% | 154 |
| TC → DO | 18.0% | 45 |
| DO → US | 18.0% | 45 |
| TC → PR | 13.2% | 33 |
| PR → US | 13.2% | 33 |
| TC → KN | 7.2% | 18 |
| KN → US | 7.2% | 18 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 250 | 4 | TC (62%) *(first hop)* | -- |
| DO | 45 | 1 | TC (100%) *(first hop)* | -- |
| PR | 33 | 1 | TC (100%) *(first hop)* | -- |
| KN | 18 | 1 | TC (100%) *(first hop)* | -- |


### September 2026

788 of 788 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 49.1% | 387 |
| `TC -> DO -> US` | 36.3% | 286 |
| `TC -> DO -> KN -> US` | 11.4% | 90 |
| `TC -> KN -> US` | 3.2% | 25 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 49.1% | 387 |
| TC → DO | 47.7% | 376 |
| DO → US | 36.3% | 286 |
| KN → US | 14.6% | 115 |
| DO → KN | 11.4% | 90 |
| TC → KN | 3.2% | 25 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 788 | 3 | TC (49%) *(first hop)* | -- |
| DO | 376 | 1 | TC (100%) *(first hop)* | -- |
| KN | 115 | 2 | DO (78%) | -- |


### October 2026

569 of 569 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 77.2% | 439 |
| `TC -> DO -> US` | 17.2% | 98 |
| `TC -> DO -> KN -> US` | 5.6% | 32 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 77.2% | 439 |
| TC → DO | 22.8% | 130 |
| DO → US | 17.2% | 98 |
| DO → KN | 5.6% | 32 |
| KN → US | 5.6% | 32 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 569 | 3 | TC (77%) *(first hop)* | -- |
| DO | 130 | 1 | TC (100%) *(first hop)* | -- |
| KN | 32 | 1 | DO (100%) **gated** | DO |

Gated relationships found: **KN** behind **DO** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

830 of 830 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `TC -> US` | 98.7% | 819 |
| `TC -> DO -> US` | 1.3% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| TC → US | 98.7% | 819 |
| TC → DO | 1.3% | 11 |
| DO → US | 1.3% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 830 | 2 | TC (99%) *(first hop)* | -- |
| DO | 11 | 1 | TC (100%) *(first hop)* | -- |


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### May 2025

Chokepoint coverage: **46.4%** of international tests traverse the single most-used transit AS (AS33576), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.166$, top operator AS33576 carries 21.1% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.166$, top operator AS33576 carries 21.1% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.166$, top operator AS33576 carries 21.1% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 509 | 46.4% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 436 | 39.7% |
| 3 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 403 | 36.7% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 188 | 17.1% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 170 | 15.5% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 122 | 11.1% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 27 | 2.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 436 | 0.34 | [AS6830](https://asrank.caida.org/asns/6830) (39%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 662 | 0.31 | [AS33576](https://asrank.caida.org/asns/33576) (35%) |


### June 2025

Chokepoint coverage: **51.2%** of international tests traverse the single most-used transit AS (AS33576), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.152$, top operator AS33576 carries 21.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.152$, top operator AS33576 carries 21.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.152$, top operator AS33576 carries 21.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 1,433 | 51.2% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,069 | 38.2% |
| 3 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 827 | 29.5% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 373 | 13.3% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 355 | 12.7% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 325 | 11.6% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 289 | 10.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 1,069 | 0.33 | [AS6830](https://asrank.caida.org/asns/6830) (35%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 1,730 | 0.27 | [AS33576](https://asrank.caida.org/asns/33576) (35%) |


### July 2025

Chokepoint coverage: **75.4%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.180$, top operator AS23520 carries 28.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.180$, top operator AS23520 carries 28.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.180$, top operator AS23520 carries 28.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 491 | 75.4% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 151 | 23.2% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 145 | 22.3% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 80 | 12.3% |
| 5 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 76 | 11.7% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 55 | 8.4% |
| 7 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 47 | 7.2% |
| 8 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 19 | 2.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 491 | 0.29 | [AS23520](https://asrank.caida.org/asns/23520) (37%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 160 | 0.29 | [AS33576](https://asrank.caida.org/asns/33576) (36%) |


### August 2025

Chokepoint coverage: **83.9%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.302$, top operator AS174 carries 44.0% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.302$, top operator AS174 carries 44.0% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.302$, top operator AS174 carries 44.0% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 73 | 83.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 37 | 42.5% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 12 | 13.8% |
| 4 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 9 | 10.3% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 7 | 8.0% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 4 | 4.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 76 | 0.39 | [AS174](https://asrank.caida.org/asns/174) (49%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 11 | 0.37 | [AS40786](https://asrank.caida.org/asns/40786) (45%) |


### October 2025

Chokepoint coverage: **50.9%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.205$, top operator AS23520 carries 24.6% of tests (27 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.205$, top operator AS23520 carries 24.6% of tests (27 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.205$, top operator AS23520 carries 24.6% of tests (27 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 86 | 50.9% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 34 | 20.1% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 31 | 18.3% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 27 | 16.0% |
| 5 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 10 | 5.9% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 6 | 3.6% |
| 7 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 5 | 3.0% |
| 8 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 1 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 22 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (68%) |
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 91 | 0.34 | [AS23520](https://asrank.caida.org/asns/23520) (38%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 56 | 0.47 | [AS3257](https://asrank.caida.org/asns/3257) (48%) |


### November 2025

Chokepoint coverage: **50.0%** of international tests traverse the single most-used transit AS (AS1299), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 50.0% |


### December 2025

Chokepoint coverage: **62.0%** of international tests traverse the single most-used transit AS (AS1299), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (19 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (19 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (19 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 31 | 62.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 50 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (62%) |


### January 2026

Chokepoint coverage: **69.0%** of international tests traverse the single most-used transit AS (AS1299), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (9 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (9 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS1299 carries 100.0% of tests (9 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 20 | 69.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 29 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (69%) |


### February 2026

Chokepoint coverage: **59.1%** of international tests traverse the single most-used transit AS (AS1299), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.683$, top operator AS1299 carries 81.2% of tests (36 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.683$, top operator AS1299 carries 81.2% of tests (36 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.683$, top operator AS1299 carries 81.2% of tests (36 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 78 | 59.1% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 18 | 13.6% |
| 3 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 2.3% |
| 4 | [AS2497](https://asrank.caida.org/asns/2497) | Internet Initiative Japan | JP | 1 | 0.8% |
| 5 | [AS2907](https://asrank.caida.org/asns/2907) | National Institute of Informa. | JP | 1 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 132 | 0.68 | [AS1299](https://asrank.caida.org/asns/1299) (59%) |


### March 2026

Chokepoint coverage: **50.4%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.255$, top operator AS23520 carries 35.7% of tests (37 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.255$, top operator AS23520 carries 35.7% of tests (37 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.255$, top operator AS23520 carries 35.7% of tests (37 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 123 | 50.4% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 65 | 26.6% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 29 | 11.9% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 21 | 8.6% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 20 | 8.2% |
| 6 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 8 | 3.3% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 6 | 2.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 53 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (70%) |
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 123 | 0.44 | [AS23520](https://asrank.caida.org/asns/23520) (60%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 68 | 0.35 | [AS3257](https://asrank.caida.org/asns/3257) (29%) |


### May 2026

Chokepoint coverage: **20.0%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS23520 carries 100.0% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS23520 carries 100.0% of tests (4 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS23520 carries 100.0% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1 | 20.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14813](https://asrank.caida.org/asns/14813) (Columbus Telecommunicati.) | 5 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (20%) |


### August 2026

Chokepoint coverage: **64.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.259$, top operator AS23520 carries 33.5% of tests (59 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.253$, top operator AS23520 carries 30.2% of tests (68 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.259$, top operator AS23520 carries 33.5% of tests (59 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 162 | 64.8% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 54 | 21.6% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 45 | 18.0% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 27 | 10.8% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 6 | 2.4% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 2 | 0.8% |
| 7 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 2 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 222 | 0.34 | [AS23520](https://asrank.caida.org/asns/23520) (29%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 28 | 0.51 | [AS33576](https://asrank.caida.org/asns/33576) (68%) |


### September 2026

Chokepoint coverage: **52.2%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.186$, top operator AS23520 carries 30.7% of tests (81 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.184$, top operator AS23520 carries 30.1% of tests (87 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.186$, top operator AS23520 carries 30.7% of tests (81 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 411 | 52.2% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 224 | 28.4% |
| 3 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 136 | 17.3% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 115 | 14.6% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 88 | 11.2% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 79 | 10.0% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 25 | 3.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 489 | 0.39 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 299 | 0.30 | [AS33576](https://asrank.caida.org/asns/33576) (39%) |


### October 2026

Chokepoint coverage: **52.9%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.206$, top operator AS23520 carries 35.7% of tests (23 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.206$, top operator AS23520 carries 35.7% of tests (23 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.206$, top operator AS23520 carries 35.7% of tests (23 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 301 | 52.9% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 175 | 30.8% |
| 3 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 128 | 22.5% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 71 | 12.5% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 64 | 11.2% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 42 | 7.4% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 23 | 4.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 316 | 0.48 | [AS23520](https://asrank.caida.org/asns/23520) (62%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 253 | 0.29 | [AS33576](https://asrank.caida.org/asns/33576) (36%) |


### November 2026

Chokepoint coverage: **68.4%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.294$, top operator AS23520 carries 47.1% of tests (8 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.208$, top operator AS174 carries 28.9% of tests (249 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.294$, top operator AS23520 carries 47.1% of tests (8 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 568 | 68.4% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 196 | 23.6% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 168 | 20.2% |
| 4 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 119 | 14.3% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 64 | 7.7% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 22 | 2.7% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 13 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) (Cable and Wireless, Turk.) | 576 | 0.55 | [AS23520](https://asrank.caida.org/asns/23520) (67%) |
| [AS394311](https://asrank.caida.org/asns/394311) (Digicel Turks and Caicos.) | 254 | 0.32 | [AS33576](https://asrank.caida.org/asns/33576) (44%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### May 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0726), and lowest for **5 AS hops** (mean loss 0.0151). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 393 | 0.0760 | 0.0726 | [0.0133, 0.1197] |
| 4 | 468 | 0.0752 | 0.0680 | [0.0193, 0.0934] |
| 5 | 34 | 0.0075 | 0.0151 | [0.0017, 0.0244] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1076), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 146 | 978 | 0.1122 | 0.1076 |
| 1,000–5,000 km | 952 | 1,061 | 0.0758 | 0.0707 |

### June 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0475), and lowest for **5 AS hops** (mean loss 0.0165). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 961 | 0.0360 | 0.0475 | [0.0027, 0.0757] |
| 4 | 1,236 | 0.0402 | 0.0445 | [0.0013, 0.0756] |
| 5 | 41 | 0.0030 | 0.0165 | [0.0011, 0.0309] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0993), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 242 | 986 | 0.1051 | 0.0993 |
| 1,000–5,000 km | 2,557 | 1,051 | 0.0437 | 0.0513 |

### July 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0587), and lowest for **5 AS hops** (mean loss 0.0163). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 251 | 0.0593 | 0.0587 | [0.0347, 0.0831] |
| 4 | 387 | 0.0551 | 0.0565 | [0.0402, 0.0722] |
| 5 | 9 | 0.0062 | 0.0163 | [0.0062, 0.0304] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0603), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 8 | 976 | 0.0603 | 0.0603 |
| 1,000–5,000 km | 643 | 1,059 | 0.0551 | 0.0566 |

### August 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0741), and lowest for **5 AS hops** (mean loss 0.0008). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 30 | 0.0614 | 0.0691 | [0.0419, 0.1001] |
| 4 | 49 | 0.0662 | 0.0741 | [0.0543, 0.0905] |
| 5 | 3 | 0.0010 | 0.0008 | [0.0006, 0.0012] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0810), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2 | 934 | 0.0810 | 0.0810 |
| 1,000–5,000 km | 85 | 1,012 | 0.0627 | 0.0696 |

### September 2025


### October 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1012), and lowest for **2 AS hops** (mean loss 0.0471). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7 | 0.0150 | 0.0471 | [0.0106, 0.0474] |
| 3 | 36 | 0.0615 | 0.0808 | [0.0227, 0.1378] |
| 4 | 32 | 0.1235 | 0.1012 | [0.0368, 0.1517] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0942), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 19 | 10 | 0.0239 | 0.0622 |
| 200–1,000 km | 40 | 936 | 0.1177 | 0.0942 |
| 1,000–5,000 km | 110 | 3,322 | 0.0336 | 0.0545 |

### November 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2357), and lowest for **2 AS hops** (mean loss 0.0109). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0109 | 0.0109 | [0.0109, 0.0109] |
| 3 | 1 | 0.2357 | 0.2357 | [0.2357, 0.2357] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.2357), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1 | 10 | 0.0109 | 0.0109 |
| 1,000–5,000 km | 1 | 3,838 | 0.2357 | 0.2357 |

### December 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0348), and lowest for **2 AS hops** (mean loss 0.0236). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 19 | 0.0044 | 0.0236 | [0.0014, 0.0231] |
| 3 | 30 | 0.0057 | 0.0348 | [0.0003, 0.0470] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0338), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 38 | 10 | 0.0049 | 0.0287 |
| 1,000–5,000 km | 12 | 3,838 | 0.0081 | 0.0338 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0250), and lowest for **3 AS hops** (mean loss 0.0244). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 9 | 0.0069 | 0.0250 | [0.0020, 0.0139] |
| 3 | 20 | 0.0105 | 0.0244 | [0.0052, 0.0346] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0246), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 29 | 10 | 0.0069 | 0.0246 |

### February 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0836), and lowest for **4 AS hops** (mean loss 0.0044). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 36 | 0.0123 | 0.0466 | [0.0027, 0.0485] |
| 3 | 92 | 0.0396 | 0.0836 | [0.0033, 0.1293] |
| 4 | 3 | 0.0010 | 0.0044 | [0.0007, 0.0063] |
| 5 | 1 | 0.0525 | 0.0525 | [0.0525, 0.0525] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.1154), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 89 | 10 | 0.0638 | 0.0923 |
| 50–200 km | 8 | 50 | 0.0484 | 0.1154 |
| 1,000–5,000 km | 19 | 3,828 | 0.0034 | 0.0078 |
| $>5{,}000$ km | 16 | 7,498 | 0.0032 | 0.0092 |

### March 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1162), and lowest for **2 AS hops** (mean loss 0.0452). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 14 | 0.0259 | 0.0452 | [0.0093, 0.0786] |
| 3 | 76 | 0.0778 | 0.0805 | [0.0249, 0.1138] |
| 4 | 41 | 0.1078 | 0.1162 | [0.0714, 0.1461] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1315), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 53 | 10 | 0.0252 | 0.0566 |
| 200–1,000 km | 40 | 936 | 0.1427 | 0.1315 |
| 1,000–5,000 km | 151 | 3,569 | 0.0688 | 0.0745 |

### April 2026


### May 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0009), and lowest for **3 AS hops** (mean loss 0.0009). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 1 | 0.0009 | 0.0009 | [0.0009, 0.0009] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0040), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 5 | 4,485 | 0.0016 | 0.0040 |

### June 2026


### July 2026


### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0713), and lowest for **3 AS hops** (mean loss 0.0638). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 82 | 0.0636 | 0.0638 | [0.0396, 0.0731] |
| 4 | 105 | 0.0681 | 0.0713 | [0.0548, 0.0739] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0691), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 116 | 936 | 0.0673 | 0.0679 |
| 1,000–5,000 km | 134 | 1,516 | 0.0681 | 0.0691 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0544), and lowest for **2 AS hops** (mean loss 0.0156). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0156 | 0.0156 | [0.0156, 0.0156] |
| 3 | 329 | 0.0251 | 0.0485 | [0.0117, 0.0728] |
| 4 | 210 | 0.0334 | 0.0544 | [0.0085, 0.0889] |
| 5 | 49 | 0.0169 | 0.0279 | [0.0053, 0.0280] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0551), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 287 | 939 | 0.0211 | 0.0412 |
| 1,000–5,000 km | 501 | 1,787 | 0.0435 | 0.0551 |

### October 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0575), and lowest for **5 AS hops** (mean loss 0.0214). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 5 | 0.0554 | 0.0575 | [0.0401, 0.0752] |
| 3 | 267 | 0.0143 | 0.0411 | [0.0000, 0.0689] |
| 4 | 125 | 0.0430 | 0.0543 | [0.0001, 0.0936] |
| 5 | 42 | 0.0014 | 0.0214 | [0.0004, 0.0243] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0540), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 146 | 940 | 0.0035 | 0.0293 |
| 1,000–5,000 km | 422 | 2,550 | 0.0402 | 0.0540 |
| $>5{,}000$ km | 1 | 6,151 | 0.0127 | 0.0127 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0505), and lowest for **5 AS hops** (mean loss 0.0172). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 336 | 0.0257 | 0.0450 | [0.0003, 0.0603] |
| 4 | 136 | 0.0212 | 0.0505 | [0.0000, 0.0928] |
| 5 | 49 | 0.0153 | 0.0172 | [0.0012, 0.0198] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0515), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 406 | 942 | 0.0268 | 0.0400 |
| 1,000–5,000 km | 424 | 1,111 | 0.0340 | 0.0515 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### May 2025

14.3% of schools (2 of 14) are underserved (RTT $\geq 45.1$ ms and loss $\geq 0.1057$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **14**
- Underserved (top quartile RTT + loss): **2** (14.3%)
- Thresholds: RTT $\geq 45.1$ ms, loss $\geq 0.1057$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 8 | 44.1 | 45.2 | 0.0851 | 1 |
| [AS394311](https://asrank.caida.org/asns/394311) | 6 | 41.3 | 82.8 | 0.0473 | 1 |

### June 2025

Only 2.0% of schools (1 of 51) are underserved (RTT $\geq 51.2$ ms and loss $\geq 0.0822$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **51**
- Underserved (top quartile RTT + loss): **1** (2.0%)
- Thresholds: RTT $\geq 51.2$ ms, loss $\geq 0.0822$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 27 | 31.6 | 51.1 | 0.0731 | 0 |
| [AS394311](https://asrank.caida.org/asns/394311) | 24 | 52.1 | 309.3 | 0.0073 | 1 |

### July 2025

Only 9.1% of schools (2 of 22) are underserved (RTT $\geq 45.0$ ms and loss $\geq 0.0632$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **2** (9.1%)
- Thresholds: RTT $\geq 45.0$ ms, loss $\geq 0.0632$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 17 | 30.8 | 53.6 | 0.0593 | 2 |
| [AS394311](https://asrank.caida.org/asns/394311) | 5 | 59.2 | 179.4 | 0.0153 | 0 |

### August 2025

Only 0.0% of schools (0 of 4) are underserved (RTT $\geq 43.9$ ms and loss $\geq 0.0968$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 43.9$ ms, loss $\geq 0.0968$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 3 | 43.8 | 61.1 | 0.0928 | 0 |
| [AS394311](https://asrank.caida.org/asns/394311) | 1 | 22.8 | 74.5 | 0.0013 | 0 |

### September 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### October 2025

Only 0.0% of schools (0 of 10) are underserved (RTT $\geq 51.3$ ms and loss $\geq 0.0857$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **10**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 51.3$ ms, loss $\geq 0.0857$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 5 | 43.8 | 102.7 | 0.1032 | 0 |
| [AS394311](https://asrank.caida.org/asns/394311) | 4 | 54.0 | 62.9 | 0.0301 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 23.6 | 52.5 | 0.0274 | 0 |

### November 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### December 2025

25.0% of schools (1 of 4) are underserved (RTT $\geq 24.6$ ms and loss $\geq 0.0174$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **1** (25.0%)
- Thresholds: RTT $\geq 24.6$ ms, loss $\geq 0.0174$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 24.0 | 70.8 | 0.0084 | 1 |

### January 2026

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 22.0$ ms and loss $\geq 0.0117$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 22.0$ ms, loss $\geq 0.0117$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 21.5 | 67.3 | 0.0101 | 1 |

### February 2026

Only 0.0% of schools (0 of 4) are underserved (RTT $\geq 44.9$ ms and loss $\geq 0.1187$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **4**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 44.9$ ms, loss $\geq 0.1187$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 30.4 | 15.2 | 0.0657 | 0 |

### March 2026

Only 0.0% of schools (0 of 15) are underserved (RTT $\geq 61.6$ ms and loss $\geq 0.1155$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 61.6$ ms, loss $\geq 0.1155$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS394311](https://asrank.caida.org/asns/394311) | 7 | 65.2 | 77.8 | 0.0738 | 0 |
| [AS22933](https://asrank.caida.org/asns/22933) | 6 | 43.4 | 120.4 | 0.0920 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 20.4 | 56.3 | 0.0328 | 0 |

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

15.4% of schools (2 of 13) are underserved (RTT $\geq 43.5$ ms and loss $\geq 0.0788$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **13**
- Underserved (top quartile RTT + loss): **2** (15.4%)
- Thresholds: RTT $\geq 43.5$ ms, loss $\geq 0.0788$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 11 | 43.3 | 54.3 | 0.0685 | 2 |
| [AS394311](https://asrank.caida.org/asns/394311) | 2 | 30.3 | 47.8 | 0.0659 | 0 |

### September 2026

Only 0.0% of schools (0 of 32) are underserved (RTT $\geq 45.2$ ms and loss $\geq 0.0865$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **32**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 45.2$ ms, loss $\geq 0.0865$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 21 | 43.3 | 54.2 | 0.0709 | 0 |
| [AS394311](https://asrank.caida.org/asns/394311) | 11 | 20.2 | 92.1 | 0.0055 | 0 |

### October 2026

Only 4.5% of schools (1 of 22) are underserved (RTT $\geq 45.2$ ms and loss $\geq 0.0939$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **22**
- Underserved (top quartile RTT + loss): **1** (4.5%)
- Thresholds: RTT $\geq 45.2$ ms, loss $\geq 0.0939$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 17 | 37.1 | 52.9 | 0.0723 | 1 |
| [AS394311](https://asrank.caida.org/asns/394311) | 5 | 21.0 | 58.0 | 0.0347 | 0 |

### November 2026

Only 5.3% of schools (1 of 19) are underserved (RTT $\geq 38.8$ ms and loss $\geq 0.0747$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **19**
- Underserved (top quartile RTT + loss): **1** (5.3%)
- Thresholds: RTT $\geq 38.8$ ms, loss $\geq 0.0747$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 16 | 37.8 | 54.8 | 0.0416 | 1 |
| [AS394311](https://asrank.caida.org/asns/394311) | 3 | 16.9 | 87.7 | 0.0172 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 689 of 830 traceroutes (83.0%) were attributed to a school, covering 12 of 12 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 45 client IPs carry 12 schools: counting IPs overstates the school count by $3.75\times$. 1 IPs (2.2%) serve more than one school (up to 2), and 9 schools (75.0%) appear on more than one IP (up to 8). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 11 schools with at least 5 attributed tests, median RTT across schools is 37 ms and 1 (9.1%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.0% of their tests on average, and take a median of 5 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 17% of the variance in school median RTT (log scale; 2 ISPs, 11 schools), leaving 83% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| AS path length vs median RTT | $-0.21$ | $0.538$ | 11 | no |
| Path churn vs median loss | $+0.10$ | $0.779$ | 11 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `06296209` | Digicel Turks and Caicos Ltd ([AS394311](https://asrank.caida.org/asns/394311)) | Grand Turk-Grand Turk-TC | 14 | 48 | 49.0 | 0.001 | 0% | — | 3 |  |
| `0c71e4c3` | Digicel Turks and Caicos Ltd ([AS394311](https://asrank.caida.org/asns/394311)) | Grand Turk-Grand Turk-TC | 44 | 46 | 87.7 | 0.037 | 0% | — | 3 |  |
| `01321b59` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 39 | 39 | 46.9 | 0.081 | 0% | — | 3 | yes |
| `57a504f5` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 62 | 38 | 38.2 | 0.017 | 0% | — | 2 |  |
| `25c1ef5a` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 26 | 38 | 41.0 | 0.000 | 0% | — | 3 |  |
| `c030ac73` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 35 | 37 | 76.0 | 0.145 | 0% | — | 3 |  |
| `d4624e2a` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 88 | 37 | 91.8 | 0.000 | 0% | — | 3 |  |
| `d7394980` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 121 | 37 | 54.8 | 0.062 | 0% | — | 2 |  |
| `8db79362` | Cable and Wireless, Turks and Caicos ([AS22933](https://asrank.caida.org/asns/22933)) | Grand Turk-Grand Turk-TC | 66 | 37 | 232.1 | 0.153 | 0% | — | 3 |  |
| `4793fd81` | Digicel Turks and Caicos Ltd ([AS394311](https://asrank.caida.org/asns/394311)) | Grand Turk-Grand Turk-TC | 76 | 17 | 37.9 | 0.018 | 0% | — | 4 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Cable and Wireless, Turks and Caicos | [AS22933](https://asrank.caida.org/asns/22933) | 7 | 37 | 2 | 0% ± 0% | 1 |
| Digicel Turks and Caicos Ltd | [AS394311](https://asrank.caida.org/asns/394311) | 4 | 32 | 30 | 0% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 139 of 689 attributed tests (20.2%) reported a Wi-Fi link, across 5 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.09 km from the school GIGA has registered, but 5 km at the 90th percentile and 5 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 4 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 4 | 100% |
| Band | 2.4 GHz | 3 | 75% |
| Band | 5 GHz | 1 | 25% |
| Security | WPA2 | 3 | 75% |
| Security | WPA3 | 1 | 25% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 43.4 Mb/s — a ratio of 0.27. Only 16.9% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

3 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 3 | 41.0 | 72 | -50 | 38 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 4 | 45.0 | 108 | 38 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### May 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **58.3 ms** between the best hour (01:00, 19.7 ms) and the worst (20:00, 78.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (141 tests); quietest: 20:00 (6)
- Median RTT: best at 01:00 (19.7 ms), worst at 20:00 (78.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 192 | 30.9 | 79.5 | 0.0866 |
| Tuesday | 214 | 31.8 | 69.7 | 0.0815 |
| Wednesday | 197 | 34.0 | 53.3 | 0.0802 |
| Thursday | 164 | 34.6 | 85.5 | 0.0711 |
| Friday | 168 | 32.1 | 80.0 | 0.0682 |
| Saturday | 79 | 32.0 | 100.3 | 0.0862 |
| Sunday | 84 | 31.2 | 100.8 | 0.0786 |

- Tests/day: mean=58, min=3, max=168
- IPs/day: mean=4

### June 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **32.8 ms** between the best hour (06:00, 26.1 ms) and the worst (21:00, 58.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (399 tests); quietest: 01:00 (4)
- Median RTT: best at 06:00 (26.1 ms), worst at 21:00 (58.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 481 | 31.6 | 66.1 | 0.0433 |
| Tuesday | 536 | 30.2 | 61.5 | 0.0443 |
| Wednesday | 500 | 28.7 | 61.8 | 0.0592 |
| Thursday | 471 | 30.7 | 66.3 | 0.0432 |
| Friday | 425 | 30.6 | 60.0 | 0.0472 |
| Saturday | 185 | 33.0 | 201.1 | 0.0613 |
| Sunday | 201 | 32.0 | 202.5 | 0.0560 |

- Tests/day: mean=82, min=3, max=200
- IPs/day: mean=7

### July 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **52.0 ms** between the best hour (07:00, 14.0 ms) and the worst (04:00, 66.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (156 tests); quietest: 06:00 (3)
- Median RTT: best at 07:00 (14.0 ms), worst at 04:00 (66.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 166 | 28.4 | 54.5 | 0.0489 |
| Tuesday | 157 | 31.5 | 53.8 | 0.0624 |
| Wednesday | 112 | 29.7 | 54.8 | 0.0578 |
| Thursday | 101 | 28.6 | 55.3 | 0.0558 |
| Friday | 73 | 28.4 | 53.5 | 0.0542 |
| Saturday | 29 | 60.0 | 56.0 | 0.0545 |
| Sunday | 13 | 28.7 | 72.6 | 0.0570 |

- Tests/day: mean=20, min=2, max=65
- IPs/day: mean=3

### August 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **21.6 ms** between the best hour (19:00, 23.7 ms) and the worst (15:00, 45.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (20 tests); quietest: 16:00 (1)
- Median RTT: best at 19:00 (23.7 ms), worst at 15:00 (45.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10 | 43.8 | 52.8 | 0.0880 |
| Tuesday | 9 | 43.8 | 47.1 | 0.0826 |
| Wednesday | 23 | 28.9 | 52.0 | 0.0605 |
| Thursday | 18 | 28.8 | 53.7 | 0.0617 |
| Friday | 16 | 30.5 | 54.4 | 0.0720 |
| Saturday | 6 | 28.5 | 55.2 | 0.0423 |
| Sunday | 5 | 28.3 | 54.4 | 0.0471 |

- Tests/day: mean=7, min=1, max=14
- IPs/day: mean=3

### September 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._


### October 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **34.6 ms** between the best hour (21:00, 23.7 ms) and the worst (17:00, 58.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (19 tests); quietest: 06:00 (1)
- Median RTT: best at 21:00 (23.7 ms), worst at 17:00 (58.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 30 | 36.9 | 154.8 | 0.0340 |
| Tuesday | 14 | 38.9 | 186.5 | 0.1066 |
| Wednesday | 36 | 43.7 | 87.5 | 0.0337 |
| Thursday | 29 | 37.7 | 88.3 | 0.0180 |
| Friday | 15 | 43.3 | 62.1 | 0.0152 |
| Saturday | 29 | 31.5 | 20.5 | 0.0476 |
| Sunday | 16 | 43.9 | 98.7 | 0.0450 |

- Tests/day: mean=13, min=1, max=31
- IPs/day: mean=4

### November 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

RTT variation across the day is modest (9.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1 tests); quietest: 08:00 (1)
- Median RTT: best at 08:00 (22.6 ms), worst at 18:00 (31.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Saturday | 2 | 27.2 | 113.8 | 0.1233 |

### December 2025

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **38.3 ms** between the best hour (14:00, 15.7 ms) and the worst (01:00, 54.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (6 tests); quietest: 02:00 (1)
- Median RTT: best at 14:00 (15.7 ms), worst at 01:00 (54.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 15 | 22.2 | 72.3 | 0.0228 |
| Tuesday | 7 | 23.5 | 24.5 | 0.0010 |
| Wednesday | 6 | 23.6 | 33.6 | 0.0012 |
| Thursday | 5 | 26.0 | 194.8 | 0.0152 |
| Friday | 12 | 15.7 | 158.6 | 0.0024 |
| Sunday | 5 | 18.1 | 77.9 | 0.0368 |

- Tests/day: mean=2, min=1, max=9
- IPs/day: mean=1

### January 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

RTT variation across the day is modest (6.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (12 tests); quietest: 05:00 (1)
- Median RTT: best at 19:00 (17.6 ms), worst at 22:00 (24.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5 | 20.1 | 258.3 | 0.0053 |
| Wednesday | 13 | 22.5 | 38.3 | 0.0064 |
| Thursday | 1 | 20.0 | 21.4 | 0.0001 |
| Friday | 1 | 23.9 | 200.0 | 0.0060 |
| Saturday | 8 | 18.8 | 4.5 | 0.0511 |
| Sunday | 1 | 24.1 | 164.2 | 0.0169 |

- Tests/day: mean=3, min=1, max=10
- IPs/day: mean=1

### February 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **216.5 ms** between the best hour (14:00, 20.4 ms) and the worst (20:00, 237.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **01:00** (43 tests); quietest: 10:00 (1)
- Median RTT: best at 14:00 (20.4 ms), worst at 20:00 (237.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 23 | 41.4 | 64.7 | 0.0167 |
| Tuesday | 35 | 30.7 | 3.0 | 0.0864 |
| Wednesday | 9 | 24.7 | 5.1 | 0.0592 |
| Thursday | 7 | 20.5 | 59.2 | 0.0417 |
| Friday | 7 | 26.1 | 5.2 | 0.0504 |
| Saturday | 25 | 44.6 | 34.6 | 0.0031 |
| Sunday | 26 | 118.4 | 16.6 | 0.0051 |

- Tests/day: mean=6, min=1, max=24
- IPs/day: mean=1

### March 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **36.7 ms** between the best hour (22:00, 20.0 ms) and the worst (00:00, 56.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (22 tests); quietest: 01:00 (1)
- Median RTT: best at 22:00 (20.0 ms), worst at 00:00 (56.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 65 | 44.4 | 78.8 | 0.0775 |
| Tuesday | 48 | 43.0 | 77.4 | 0.0703 |
| Wednesday | 28 | 43.1 | 76.8 | 0.0750 |
| Thursday | 20 | 44.6 | 68.0 | 0.0556 |
| Friday | 35 | 43.5 | 82.3 | 0.0688 |
| Saturday | 22 | 43.5 | 59.1 | 0.0896 |
| Sunday | 26 | 43.6 | 108.3 | 0.0735 |

- Tests/day: mean=8, min=1, max=36
- IPs/day: mean=4

### April 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._


### May 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **38.8 ms** between the best hour (16:00, 132.0 ms) and the worst (09:00, 170.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (2 tests); quietest: 09:00 (1)
- Median RTT: best at 16:00 (132.0 ms), worst at 09:00 (170.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3 | 169.4 | 22.3 | 0.0016 |
| Tuesday | 1 | 170.7 | 20.4 | 0.0009 |
| Wednesday | 1 | 132.0 | 1.3 | 0.0151 |

- Tests/day: mean=2, min=1, max=3
- IPs/day: mean=1

### June 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._


### July 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._


### August 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **29.1 ms** between the best hour (07:00, 20.9 ms) and the worst (21:00, 50.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (50 tests); quietest: 06:00 (1)
- Median RTT: best at 07:00 (20.9 ms), worst at 21:00 (50.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 40 | 42.8 | 54.6 | 0.0679 |
| Tuesday | 49 | 43.3 | 54.0 | 0.0664 |
| Wednesday | 31 | 42.7 | 54.3 | 0.0662 |
| Thursday | 38 | 42.9 | 54.9 | 0.0657 |
| Friday | 40 | 43.1 | 54.4 | 0.0644 |
| Saturday | 22 | 43.1 | 54.5 | 0.0693 |
| Sunday | 30 | 43.5 | 53.6 | 0.0681 |

- Tests/day: mean=7, min=1, max=25
- IPs/day: mean=3

### September 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **28.9 ms** between the best hour (05:00, 18.0 ms) and the worst (03:00, 46.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (123 tests); quietest: 01:00 (2)
- Median RTT: best at 05:00 (18.0 ms), worst at 03:00 (46.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 160 | 30.5 | 56.8 | 0.0315 |
| Tuesday | 166 | 30.3 | 64.5 | 0.0248 |
| Wednesday | 139 | 29.8 | 66.7 | 0.0270 |
| Thursday | 130 | 30.1 | 65.5 | 0.0257 |
| Friday | 103 | 43.0 | 56.9 | 0.0256 |
| Saturday | 42 | 43.5 | 54.3 | 0.0210 |
| Sunday | 48 | 43.4 | 54.4 | 0.0252 |

- Tests/day: mean=21, min=1, max=51
- IPs/day: mean=7

### October 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **35.1 ms** between the best hour (01:00, 19.9 ms) and the worst (23:00, 55.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (106 tests); quietest: 03:00 (2)
- Median RTT: best at 01:00 (19.9 ms), worst at 23:00 (55.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 85 | 29.7 | 54.2 | 0.0416 |
| Tuesday | 112 | 30.0 | 57.9 | 0.0355 |
| Wednesday | 97 | 30.6 | 60.2 | 0.0187 |
| Thursday | 99 | 30.3 | 68.8 | 0.0187 |
| Friday | 114 | 33.6 | 60.8 | 0.0375 |
| Saturday | 42 | 37.0 | 93.6 | 0.0120 |
| Sunday | 20 | 46.2 | 44.2 | 0.0129 |

- Tests/day: mean=17, min=1, max=33
- IPs/day: mean=7

### November 2026

_Day-of-week and hour-of-day are in local time (America/Grand_Turk)._

There is a pronounced diurnal RTT swing of **49.3 ms** between the best hour (23:00, 33.7 ms) and the worst (20:00, 83.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (124 tests); quietest: 02:00 (1)
- Median RTT: best at 23:00 (33.7 ms), worst at 20:00 (83.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 168 | 36.6 | 58.5 | 0.0321 |
| Tuesday | 143 | 38.3 | 54.1 | 0.0295 |
| Wednesday | 140 | 37.6 | 54.0 | 0.0214 |
| Thursday | 129 | 36.8 | 61.8 | 0.0204 |
| Friday | 104 | 36.6 | 64.2 | 0.0339 |
| Saturday | 72 | 36.8 | 89.7 | 0.0223 |
| Sunday | 74 | 36.7 | 92.2 | 0.0372 |

- Tests/day: mean=25, min=2, max=53
- IPs/day: mean=8

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### May 2025

Reachability stands at 81.5%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 81.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 78.4% | 343 |
| mia04 | 86.1% | 402 |
| mia05 | 79.3% | 353 |

The median detour ratio $\rho = 1.08$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.63$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.63, median=1.08
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.63 | 1.07 | 343 |
| mia04 | 1.60 | 1.10 | 402 |
| mia05 | 1.68 | 1.07 | 353 |

Path stability is high: 85.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 34
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 85.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 95 / 1,098 measurements have a reverse traceroute (8.7%)

### June 2025

Reachability stands at 80.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 80.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 76.2% | 862 |
| mia04 | 82.2% | 987 |
| mia05 | 81.1% | 950 |

The median detour ratio $\rho = 1.06$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.91$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.91, median=1.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.90 | 1.07 | 862 |
| mia04 | 2.01 | 1.06 | 987 |
| mia05 | 1.80 | 1.06 | 950 |

Path stability is high: 92.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 127
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 92.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 699 / 2,799 measurements have a reverse traceroute (25.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.5, reverse: 3.9

### July 2025

Reachability is high at 99.4%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 98.2% | 219 |
| mia04 | 100.0% | 216 |
| mia05 | 100.0% | 216 |

The median detour ratio $\rho = 1.09$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.66$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.66, median=1.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.59 | 1.08 | 219 |
| mia04 | 1.55 | 1.10 | 216 |
| mia05 | 1.85 | 1.13 | 216 |

Path stability is high: 88.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 53
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 88.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 168 / 651 measurements have a reverse traceroute (25.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.6, reverse: 3.6

### August 2025

Reachability stands at 94.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 94.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 96.4% | 28 |
| mia04 | 89.3% | 28 |
| mia05 | 96.8% | 31 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.71$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.71, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.49 | 1.00 | 28 |
| mia04 | 1.85 | 1.01 | 28 |
| mia05 | 1.78 | 1.00 | 31 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 12 / 87 measurements have a reverse traceroute (13.8%)

### September 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is low at 44.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 44.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 46.4% | 56 |
| mia04 | 40.8% | 49 |
| mia05 | 45.3% | 64 |

The median detour ratio $\rho = 2.57$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 9.00$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.00, median=2.57
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 15.61 | 2.57 | 56 |
| mia04 | 2.14 | 1.03 | 49 |
| mia05 | 8.48 | 3.55 | 64 |

Path stability is high: 92.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 25
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 19 / 169 measurements have a reverse traceroute (11.2%)

### November 2025

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia04 | 100.0% | 1 |
| mia05 | 100.0% | 1 |

The median detour ratio $\rho = 190.06$ is substantially above 1.0, indicating that typical school traffic travels roughly 190.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=190.06, median=190.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia04 | 1.03 | 1.03 | 1 |
| mia05 | 379.10 | 379.10 | 1 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is high at 98.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| chs396982 | 100.0% | 2 |
| mia02 | 93.3% | 15 |
| mia04 | 100.0% | 17 |
| mia05 | 100.0% | 16 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 76.97$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=76.97, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| chs396982 | 5.83 | 5.83 | 2 |
| mia02 | 127.05 | 1.03 | 15 |
| mia04 | 1.03 | 1.03 | 17 |
| mia05 | 119.61 | 1.03 | 16 |

Path stability is high: 83.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 50 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 100.0% | 8 |
| mia04 | 100.0% | 9 |
| mia05 | 100.0% | 12 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.33, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.03 | 1.03 | 8 |
| mia04 | 1.03 | 1.03 | 9 |
| mia05 | 1.76 | 1.45 | 12 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 29 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is high at 100.0%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 100.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| chs396982 | 100.0% | 4 |
| dfw396982 | 100.0% | 3 |
| dub01 | 100.0% | 3 |
| fra03 | 100.0% | 1 |
| hnd63770 | 100.0% | 1 |
| lhr04 | 100.0% | 1 |
| lhr396982 | 100.0% | 3 |
| mad06 | 100.0% | 3 |
| mia02 | 100.0% | 31 |
| mia04 | 100.0% | 25 |
| mia05 | 100.0% | 41 |
| mil07 | 100.0% | 2 |
| nuq03 | 100.0% | 2 |
| ord06 | 100.0% | 3 |
| par05 | 100.0% | 1 |
| sea08 | 100.0% | 3 |
| svg01 | 100.0% | 3 |
| syd396982 | 100.0% | 1 |
| yul06 | 100.0% | 1 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.96$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.96, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| chs396982 | 5.83 | 5.83 | 4 |
| dfw396982 | 3.11 | 3.11 | 3 |
| dub01 | 1.09 | 1.09 | 3 |
| fra03 | 1.01 | 1.01 | 1 |
| hnd63770 | 1.00 | 1.00 | 1 |
| lhr04 | 1.01 | 1.01 | 1 |
| lhr396982 | 1.54 | 1.54 | 3 |
| mad06 | 1.00 | 1.00 | 3 |
| mia02 | 1.03 | 1.03 | 31 |
| mia04 | 1.03 | 1.03 | 25 |
| mia05 | 3.34 | 2.99 | 41 |
| mil07 | 1.05 | 1.05 | 2 |
| nuq03 | 1.00 | 1.00 | 2 |
| ord06 | 1.01 | 1.01 | 3 |
| par05 | 1.05 | 1.05 | 1 |
| sea08 | 1.21 | 1.11 | 3 |
| svg01 | 1.15 | 1.15 | 3 |
| syd396982 | 1.25 | 1.25 | 1 |
| yul06 | 1.01 | 1.01 | 1 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 18
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 132 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 53.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 53.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 60.0% | 85 |
| mia04 | 38.6% | 88 |
| mia05 | 64.8% | 71 |

The median detour ratio $\rho = 3.81$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.65, median=3.81
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 2.91 | 3.81 | 85 |
| mia04 | 2.69 | 3.81 | 88 |
| mia05 | 2.28 | 1.03 | 71 |

Path stability is high: 90.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 32
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 90.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 244 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 20.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog05 | 20.0% | 5 |

The median detour ratio $\rho = 2.39$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.46, median=2.39
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog05 | 2.46 | 2.39 | 5 |

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 5 measurements have a reverse traceroute (20.0%)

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

Reachability is low at 74.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 74.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 89.7% | 78 |
| mia04 | 32.5% | 80 |
| mia05 | 98.9% | 92 |

The median detour ratio $\rho = 1.17$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 1.77$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.77, median=1.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.25 | 1.03 | 78 |
| mia04 | 1.17 | 1.00 | 80 |
| mia05 | 2.72 | 3.56 | 92 |

Path stability is high: 90.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 21
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 137 / 250 measurements have a reverse traceroute (54.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 4.0

### September 2026

Reachability is low at 74.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 74.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 77.4% | 266 |
| mia04 | 61.9% | 244 |
| mia05 | 83.5% | 278 |

The median detour ratio $\rho = 1.63$ indicates moderate routing inefficiency. Typical paths are about 63\% longer than the geographic optimum.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.99, median=1.63
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.65 | 1.62 | 266 |
| mia04 | 1.50 | 1.03 | 244 |
| mia05 | 2.76 | 1.92 | 278 |

Path stability is moderate: 71.8% of flows use a single AS path, with an average of 1.28 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 71
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 71.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 413 / 788 measurements have a reverse traceroute (52.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 4.0

### October 2026

Reachability stands at 77.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 77.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 72.3% | 213 |
| mia04 | 87.2% | 164 |
| mia05 | 74.0% | 192 |

The median detour ratio $\rho = 1.60$ indicates moderate routing inefficiency. Typical paths are about 60\% longer than the geographic optimum.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.36, median=1.60
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 2.05 | 1.58 | 213 |
| mia04 | 2.32 | 1.19 | 164 |
| mia05 | 2.74 | 2.72 | 192 |

Path stability is moderate: 75.0% of flows use a single AS path, with an average of 1.32 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 56
- Mean distinct AS paths per flow: 1.32
- Flows with a single stable path: 75.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 299 / 569 measurements have a reverse traceroute (52.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.7

### November 2026

Reachability is low at 62.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mia02 | 62.9% | 291 |
| mia04 | 60.2% | 279 |
| mia05 | 65.4% | 260 |

The median detour ratio $\rho = 1.16$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.70, median=1.16
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mia02 | 1.76 | 1.16 | 291 |
| mia04 | 1.58 | 1.03 | 279 |
| mia05 | 1.75 | 1.17 | 260 |

Path stability is moderate: 79.6% of flows use a single AS path, with an average of 1.20 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 54
- Mean distinct AS paths per flow: 1.20
- Flows with a single stable path: 79.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 288 / 830 measurements have a reverse traceroute (34.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.4, reverse: 3.8

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### May 2025

The single largest RTT contributor is **AS6461**, adding a mean of **4.8 ms** per traceroute (17.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6461](https://asrank.caida.org/asns/6461) | 4.8 | 0.7 | 17.5% | 538 |
| [AS33576](https://asrank.caida.org/asns/33576) | 14.7 | 13.5 | 56.2% | 509 |
| [AS394311](https://asrank.caida.org/asns/394311) | 8.8 | 4.0 | 28.3% | 456 |
| [AS22933](https://asrank.caida.org/asns/22933) | 4.5 | 2.7 | 12.5% | 436 |
| [AS23520](https://asrank.caida.org/asns/23520) | 24.1 | 36.5 | 55.0% | 436 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.9 | 2.1 | 29.5% | 429 |
| [AS40786](https://asrank.caida.org/asns/40786) | 25.1 | 28.4 | 104.6% | 400 |
| [AS174](https://asrank.caida.org/asns/174) | 10.2 | 6.1 | 33.7% | 343 |
| [AS6830](https://asrank.caida.org/asns/6830) | 16.6 | 9.1 | 51.3% | 170 |
| [AS1299](https://asrank.caida.org/asns/1299) | 14.4 | 6.4 | 39.2% | 122 |

By country, **US** contributes the most to RTT with a mean of 8.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.5 | 1.4 | 4,922 |
| TC | 2.9 | 0.0 | 2,026 |
| PR | 0.4 | 0.4 | 277 |
| CO | 12.7 | 12.7 | 105 |

### June 2025

The single largest RTT contributor is **AS33576**, adding a mean of **14.5 ms** per traceroute (47.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS33576](https://asrank.caida.org/asns/33576) | 14.5 | 13.6 | 47.3% | 1,433 |
| [AS6461](https://asrank.caida.org/asns/6461) | 7.4 | 1.4 | 21.5% | 1,304 |
| [AS3257](https://asrank.caida.org/asns/3257) | 12.5 | 2.2 | 29.9% | 1,276 |
| [AS394311](https://asrank.caida.org/asns/394311) | 3.6 | 0.3 | 15.8% | 1,211 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.2 | 0.4 | 34.3% | 1,069 |
| [AS22933](https://asrank.caida.org/asns/22933) | 3.1 | 1.3 | 9.7% | 1,026 |
| [AS174](https://asrank.caida.org/asns/174) | 11.2 | 5.9 | 39.2% | 862 |
| [AS40786](https://asrank.caida.org/asns/40786) | 21.3 | 20.2 | 93.3% | 826 |
| [AS6830](https://asrank.caida.org/asns/6830) | 17.8 | 25.3 | 60.5% | 373 |
| [AS1299](https://asrank.caida.org/asns/1299) | 21.8 | 28.7 | 70.8% | 325 |

By country, **US** contributes the most to RTT with a mean of 7.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 7.9 | 0.8 | 12,481 |
| TC | 1.8 | 0.0 | 4,177 |
| PR | 0.4 | 0.3 | 409 |
| CO | 13.7 | 12.6 | 332 |

### July 2025

The single largest RTT contributor is **AS23520**, adding a mean of **8.5 ms** per traceroute (19.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 8.5 | 0.3 | 19.7% | 491 |
| [AS22933](https://asrank.caida.org/asns/22933) | 3.8 | 1.3 | 14.8% | 491 |
| [AS174](https://asrank.caida.org/asns/174) | 19.1 | 25.8 | 71.2% | 299 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.7 | 1.5 | 24.4% | 271 |
| [AS6461](https://asrank.caida.org/asns/6461) | 6.9 | 0.9 | 14.8% | 230 |
| [AS1299](https://asrank.caida.org/asns/1299) | 23.4 | 28.8 | 79.7% | 151 |
| [AS394311](https://asrank.caida.org/asns/394311) | 3.0 | 0.0 | 12.6% | 151 |
| [AS33576](https://asrank.caida.org/asns/33576) | 16.9 | 17.4 | 41.1% | 145 |
| [AS6830](https://asrank.caida.org/asns/6830) | 17.5 | 13.3 | 83.7% | 76 |
| [AS40786](https://asrank.caida.org/asns/40786) | 18.0 | 17.5 | 79.1% | 42 |

By country, **US** contributes the most to RTT with a mean of 7.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 7.6 | 0.8 | 2,953 |
| TC | 1.8 | 0.0 | 1,262 |
| PR | 0.4 | 0.4 | 104 |

### August 2025

The single largest RTT contributor is **AS23520**, adding a mean of **11.1 ms** per traceroute (25.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 11.1 | 0.5 | 25.2% | 73 |
| [AS22933](https://asrank.caida.org/asns/22933) | 3.8 | 1.2 | 11.7% | 72 |
| [AS174](https://asrank.caida.org/asns/174) | 23.6 | 27.8 | 77.7% | 65 |
| [AS6461](https://asrank.caida.org/asns/6461) | 5.0 | 0.8 | 15.7% | 35 |
| [AS3257](https://asrank.caida.org/asns/3257) | 3.2 | 1.1 | 9.4% | 28 |
| [AS1299](https://asrank.caida.org/asns/1299) | 26.3 | 26.5 | 58.6% | 12 |
| [AS394311](https://asrank.caida.org/asns/394311) | 18.7 | 28.5 | 76.8% | 10 |
| [AS40786](https://asrank.caida.org/asns/40786) | 29.6 | 20.8 | 119.8% | 9 |
| [AS33576](https://asrank.caida.org/asns/33576) | 9.0 | 6.6 | 39.9% | 7 |

By country, **US** contributes the most to RTT with a mean of 10.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.1 | 2.3 | 322 |
| TC | 2.8 | 0.0 | 164 |
| PR | 0.4 | 0.4 | 31 |

### October 2025

The single largest RTT contributor is **AS174**, adding a mean of **11.8 ms** per traceroute (35.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 11.8 | 1.5 | 35.7% | 87 |
| [AS23520](https://asrank.caida.org/asns/23520) | 8.0 | 0.4 | 18.5% | 86 |
| [AS3257](https://asrank.caida.org/asns/3257) | 18.8 | 1.8 | 39.2% | 76 |
| [AS6461](https://asrank.caida.org/asns/6461) | 40.0 | 17.7 | 123.2% | 70 |
| [AS22933](https://asrank.caida.org/asns/22933) | 1.5 | 1.0 | 4.9% | 52 |
| [AS1299](https://asrank.caida.org/asns/1299) | 28.1 | 42.1 | 70.7% | 34 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 22 |
| [AS40786](https://asrank.caida.org/asns/40786) | 14.2 | 14.1 | 45.1% | 10 |
| [AS33576](https://asrank.caida.org/asns/33576) | 12.5 | 14.4 | 33.9% | 5 |
| [AS6830](https://asrank.caida.org/asns/6830) | 41.3 | 41.3 | 91.4% | 1 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 0.5 | 647 |
| TC | 0.6 | 0.0 | 124 |
| PR | 1.2 | 0.2 | 40 |

### November 2025

The single largest RTT contributor is **AS14593**, adding a mean of **0.0 ms** per traceroute (0.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 2 |
| [AS1299](https://asrank.caida.org/asns/1299) | 0.3 | 0.3 | 1.0% | 1 |
| [AS3257](https://asrank.caida.org/asns/3257) | 0.4 | 0.4 | 1.8% | 1 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.7 | 0.7 | 2.2% | 1 |

By country, **US** contributes the most to RTT with a mean of 0.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 0.2 | 0.2 | 8 |

### December 2025

The single largest RTT contributor is **AS14593**, adding a mean of **1.4 ms** per traceroute (4.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 1.4 | 0.0 | 4.4% | 49 |
| [AS1299](https://asrank.caida.org/asns/1299) | 1005.7 | 0.5 | 5538.3% | 31 |
| [AS3257](https://asrank.caida.org/asns/3257) | 65.4 | 0.4 | 411.3% | 17 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.6 | 0.6 | 2.8% | 16 |
| [AS174](https://asrank.caida.org/asns/174) | 0.5 | 0.5 | 2.5% | 15 |
| [AS15169](https://asrank.caida.org/asns/15169) | 12.4 | 12.4 | 39.0% | 2 |

By country, **US** contributes the most to RTT with a mean of 156.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 156.5 | 0.1 | 207 |

### January 2026

The single largest RTT contributor is **AS14593**, adding a mean of **0.0 ms** per traceroute (0.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 29 |
| [AS1299](https://asrank.caida.org/asns/1299) | 271.2 | 8.4 | 1336.8% | 20 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.6 | 0.6 | 2.5% | 12 |
| [AS3257](https://asrank.caida.org/asns/3257) | 38.5 | 0.5 | 180.4% | 9 |
| [AS174](https://asrank.caida.org/asns/174) | 0.5 | 0.5 | 2.3% | 8 |

By country, **US** contributes the most to RTT with a mean of 44.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 44.1 | 0.0 | 131 |

### February 2026

The single largest RTT contributor is **AS14593**, adding a mean of **0.1 ms** per traceroute (0.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 0.1 | 0.0 | 0.1% | 132 |
| [AS1299](https://asrank.caida.org/asns/1299) | 328.4 | 0.4 | 1338.7% | 78 |
| [AS3257](https://asrank.caida.org/asns/3257) | 607.0 | 0.5 | 2187.4% | 43 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.2 | 0.6 | 2.8% | 41 |
| [AS174](https://asrank.caida.org/asns/174) | 5.8 | 0.5 | 9.7% | 37 |
| [AS15169](https://asrank.caida.org/asns/15169) | 57.2 | 29.5 | 67.2% | 11 |
| [AS3356](https://asrank.caida.org/asns/3356) | 70.8 | 73.5 | 77.2% | 6 |
| [AS6453](https://asrank.caida.org/asns/6453) | 81.7 | 124.3 | 60.7% | 5 |
| [AS1213](https://asrank.caida.org/asns/1213) | 4.4 | 2.3 | 3.6% | 3 |
| [AS29695](https://asrank.caida.org/asns/29695) | 153.5 | 13.6 | 114.3% | 3 |

By country, **US** contributes the most to RTT with a mean of 78.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 78.4 | 0.0 | 662 |
| GB | 38.9 | 0.4 | 11 |
| IE | 35.6 | 1.7 | 9 |
| ES | 41.6 | 1.1 | 9 |
| JP | 0.5 | 0.5 | 6 |
| IT | 5.7 | 0.5 | 6 |
| NO | 76.8 | 6.4 | 6 |
| FR | 47.3 | 76.3 | 5 |

### March 2026

The single largest RTT contributor is **AS23520**, adding a mean of **21.9 ms** per traceroute (49.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 21.9 | 18.4 | 49.2% | 123 |
| [AS3257](https://asrank.caida.org/asns/3257) | 719.3 | 29.9 | 2947.6% | 108 |
| [AS174](https://asrank.caida.org/asns/174) | 10.7 | 4.1 | 31.4% | 106 |
| [AS6461](https://asrank.caida.org/asns/6461) | 22.7 | 0.6 | 73.9% | 77 |
| [AS1299](https://asrank.caida.org/asns/1299) | 79.4 | 29.7 | 399.7% | 65 |
| [AS22933](https://asrank.caida.org/asns/22933) | 3.5 | 1.1 | 9.3% | 59 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 51 |
| [AS33576](https://asrank.caida.org/asns/33576) | 35.3 | 35.4 | 71.8% | 29 |
| [AS394311](https://asrank.caida.org/asns/394311) | 6.1 | 1.0 | 9.4% | 21 |
| [AS40786](https://asrank.caida.org/asns/40786) | 47.1 | 51.6 | 79.7% | 8 |

By country, **US** contributes the most to RTT with a mean of 93.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 93.7 | 0.6 | 947 |
| TC | 1.9 | 0.1 | 224 |
| KN | 13.4 | 12.8 | 76 |
| PR | 0.3 | 0.3 | 23 |

### May 2026

The single largest RTT contributor is **AS6762**, adding a mean of **78.9 ms** per traceroute (48.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 78.9 | 68.9 | 48.7% | 5 |
| [AS14813](https://asrank.caida.org/asns/14813) | 0.0 | 0.0 | 0.0% | 1 |
| [AS23520](https://asrank.caida.org/asns/23520) | 1.7 | 1.7 | 1.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 15.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.1 | 0.8 | 6 |
| CO | 60.7 | 60.0 | 5 |
| PR | 1.7 | 1.7 | 1 |

### August 2026

The single largest RTT contributor is **AS22933**, adding a mean of **2.3 ms** per traceroute (6.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS22933](https://asrank.caida.org/asns/22933) | 2.3 | 1.2 | 6.8% | 162 |
| [AS23520](https://asrank.caida.org/asns/23520) | 28.8 | 35.9 | 71.4% | 162 |
| [AS174](https://asrank.caida.org/asns/174) | 32.1 | 1.2 | 103.1% | 115 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.0 | 0.4 | 3.7% | 98 |
| [AS1299](https://asrank.caida.org/asns/1299) | 9.0 | 6.7 | 20.2% | 54 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.8 | 0.0 | 4.0% | 27 |
| [AS394311](https://asrank.caida.org/asns/394311) | 16.1 | 8.9 | 62.2% | 25 |
| [AS3257](https://asrank.caida.org/asns/3257) | 15.5 | 4.4 | 35.9% | 13 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.0 | 0.0 | 0.0% | 2 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 0.5 | 506 |
| TC | 5.9 | 1.1 | 408 |
| DO | 16.3 | 27.1 | 45 |
| PR | 22.3 | 23.4 | 37 |
| KN | 23.2 | 23.4 | 18 |

### September 2026

The single largest RTT contributor is **AS23520**, adding a mean of **31.0 ms** per traceroute (87.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 31.0 | 27.7 | 87.2% | 411 |
| [AS6461](https://asrank.caida.org/asns/6461) | 10.4 | 0.7 | 37.6% | 365 |
| [AS22933](https://asrank.caida.org/asns/22933) | 2.5 | 1.3 | 7.4% | 334 |
| [AS174](https://asrank.caida.org/asns/174) | 30.6 | 2.5 | 97.6% | 260 |
| [AS394311](https://asrank.caida.org/asns/394311) | 10.8 | 4.3 | 49.7% | 255 |
| [AS33576](https://asrank.caida.org/asns/33576) | 10.0 | 1.5 | 47.9% | 224 |
| [AS3257](https://asrank.caida.org/asns/3257) | 18.1 | 7.6 | 49.3% | 143 |
| [AS40786](https://asrank.caida.org/asns/40786) | 5.0 | 0.2 | 25.7% | 136 |
| [AS1299](https://asrank.caida.org/asns/1299) | 14.4 | 6.9 | 32.0% | 115 |

By country, **US** contributes the most to RTT with a mean of 9.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.6 | 0.5 | 1,996 |
| TC | 3.2 | 0.4 | 1,292 |
| DO | 23.4 | 12.8 | 419 |
| KN | 19.3 | 23.2 | 115 |

### October 2026

The single largest RTT contributor is **AS23520**, adding a mean of **7.3 ms** per traceroute (15.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 7.3 | 0.5 | 15.9% | 301 |
| [AS174](https://asrank.caida.org/asns/174) | 19.3 | 5.0 | 52.2% | 273 |
| [AS6461](https://asrank.caida.org/asns/6461) | 26.7 | 2.0 | 85.2% | 263 |
| [AS394311](https://asrank.caida.org/asns/394311) | 12.8 | 3.3 | 40.1% | 234 |
| [AS22933](https://asrank.caida.org/asns/22933) | 2.0 | 1.2 | 6.4% | 205 |
| [AS33576](https://asrank.caida.org/asns/33576) | 21.7 | 14.4 | 72.3% | 175 |
| [AS3257](https://asrank.caida.org/asns/3257) | 17.4 | 15.5 | 56.8% | 165 |
| [AS40786](https://asrank.caida.org/asns/40786) | 16.0 | 17.1 | 82.5% | 128 |
| [AS1299](https://asrank.caida.org/asns/1299) | 30.5 | 29.8 | 64.8% | 42 |

By country, **US** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.8 | 0.6 | 1,990 |
| TC | 3.4 | 0.1 | 992 |
| DO | 3.7 | 0.2 | 151 |
| KN | 13.3 | 12.8 | 32 |

### November 2026

The single largest RTT contributor is **AS23520**, adding a mean of **28.2 ms** per traceroute (68.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 28.2 | 35.7 | 68.1% | 568 |
| [AS174](https://asrank.caida.org/asns/174) | 55.3 | 13.5 | 146.8% | 375 |
| [AS6461](https://asrank.caida.org/asns/6461) | 3.3 | 0.5 | 16.8% | 322 |
| [AS22933](https://asrank.caida.org/asns/22933) | 11.0 | 1.3 | 28.4% | 275 |
| [AS394311](https://asrank.caida.org/asns/394311) | 18.8 | 14.1 | 82.9% | 246 |
| [AS33576](https://asrank.caida.org/asns/33576) | 7.2 | 2.9 | 42.5% | 196 |
| [AS3257](https://asrank.caida.org/asns/3257) | 5.8 | 1.1 | 19.7% | 149 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.1 | 0.0 | 0.7% | 119 |
| [AS1299](https://asrank.caida.org/asns/1299) | 9.3 | 6.9 | 15.1% | 13 |

By country, **US** contributes the most to RTT with a mean of 16.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 16.8 | 0.5 | 1,713 |
| TC | 11.6 | 0.7 | 1,571 |
| DO | 74.3 | 75.5 | 11 |

---

## Comparative Analysis

### Server Selection

| Server | May 2025 % | June 2025 % | Change |
|---|---|---|---|
| mia02 | 31.2% | 30.8% | -0.4pp |
| mia04 | 36.6% | 35.3% | -1.3pp |
| mia05 | 32.1% | 33.9% | +1.8pp |

### Path Metrics (Overall)

| Metric | May 2025 | June 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 8.9 | 8.3 | -0.6 |
| **AS Path Length** (mean) | 3.5 | 3.5 | -0.0 |
| **Geo Distance** (mean) | 1595.8 km | 1881.3 km | +285.5 km |
| **Countries Traversed** (mean) | 2.2 | 2.1 | -0.1 |

### IXP Crossing

- **May 2025:** 0.0% (0 / 1,098)
- **June 2025:** 0.0% (0 / 2,799)


### Transit Concentration

| Metric | May 2025 | June 2025 |
|---|---|---|
| International tests | 1,098 | 2,799 |
| Unique transit ASNs | 7 | 7 |
| HHI | 0.201 | 0.199 |
| Top-1 share | 46.4% | 51.2% |

### Loss Rate by Distance

| Distance | May 2025 Median Loss | June 2025 Median Loss | May 2025 n | June 2025 n |
|---|---|---|---|---|
| 200–1,000 km | 0.1122 | 0.1051 | 146 | 242 |
| 1,000–5,000 km | 0.0758 | 0.0437 | 952 | 2,557 |
