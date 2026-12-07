# Saint Vincent and the Grenadines School Traceroute Analysis Results

**Country:** Saint Vincent and the Grenadines (VC)  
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
| School measurements | 128 | 598 | 690 | 295 | 787 | 568 | 52 | 0 | 110 | 153 | 95 | 64 | 131 | 210 | 607 | 363 | 523 | 331 | 23 | 67 | 429 | 528 | 871 |
| …with a usable traceroute | 128 (100.0%) | 598 (100.0%) | 690 (100.0%) | 295 (100.0%) | 787 (100.0%) | 568 (100.0%) | 52 (100.0%) | 0 | 110 (100.0%) | 153 (100.0%) | 95 (100.0%) | 64 (100.0%) | 131 (100.0%) | 210 (100.0%) | 607 (100.0%) | 363 (100.0%) | 523 (100.0%) | 331 (100.0%) | 23 (100.0%) | 67 (100.0%) | 429 (100.0%) | 528 (100.0%) | 871 (100.0%) |
| Total rows | 128 | 598 | 690 | 295 | 787 | 568 | 52 | 0 | 110 | 153 | 95 | 64 | 131 | 210 | 607 | 363 | 523 | 331 | 23 | 67 | 429 | 528 | 871 |
| Unique school IPs | 11 | 13 | 12 | 13 | 10 | 9 | 6 | 0 | 10 | 9 | 7 | 7 | 9 | 9 | 13 | 16 | 12 | 10 | 6 | 8 | 15 | 14 | 17 |
| …from schools geolocated abroad | 2 | 0 | 0 | 0 | 0 | 195 | 0 | 0 | 28 | 34 | 27 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| …not run by the Giga Meter app | 128 | 598 | 690 | 295 | 787 | 568 | 52 | 0 | 110 | 153 | 89 | 48 | 79 | 73 | 59 | 32 | 23 | 18 | 0 | 13 | 0 | 23 | 39 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-03 to 2025-02-28 | 2025-03-02 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-30 | 2025-06-01 to 2025-06-30 | 2025-07-02 to 2025-07-30 | nan to nan | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-02 to 2025-11-25 | 2025-12-01 to 2025-12-18 | 2026-01-01 to 2026-01-31 | 2026-02-02 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-29 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-29 | 2026-08-06 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2025-07. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bog02 | 63 | 287 | 303 | 140 | 409 | 181 | 27 | -- | 30 | 52 | 40 | 26 | 56 | 101 | 329 | 184 | 227 | 85 | 3 | 28 | 173 | 259 | 385 | 49.2% | 48.0% | 43.9% | 47.5% | 52.0% | 31.9% | 51.9% | -- | 27.3% | 34.0% | 42.1% | 40.6% | 42.7% | 48.1% | 54.2% | 50.7% | 43.4% | 25.7% | 13.0% | 41.8% | 40.3% | 49.1% | 44.2% |
| bog05 | 65 | 311 | 370 | 151 | 360 | 187 | 23 | -- | 43 | 62 | 28 | 37 | 62 | 93 | 265 | 164 | 253 | 206 | 19 | 39 | 217 | 237 | 408 | 50.8% | 52.0% | 53.6% | 51.2% | 45.7% | 32.9% | 44.2% | -- | 39.1% | 40.5% | 29.5% | 57.8% | 47.3% | 44.3% | 43.7% | 45.2% | 48.4% | 62.2% | 82.6% | 58.2% | 50.6% | 44.9% | 46.8% |
| bvb1916 | -- | -- | 17 | 4 | 18 | 5 | 2 | -- | 9 | 5 | -- | 1 | 8 | 16 | 13 | 15 | 43 | 40 | 1 | -- | 37 | 32 | 78 | 0.0% | 0.0% | 2.5% | 1.4% | 2.3% | 0.9% | 3.8% | -- | 8.2% | 3.3% | 0.0% | 1.6% | 6.1% | 7.6% | 2.1% | 4.1% | 8.2% | 12.1% | 4.3% | 0.0% | 8.6% | 6.1% | 9.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| mia02 | -- | -- | -- | -- | -- | 53 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.3% | 0.0% | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | 47 | -- | -- | 8 | 17 | 15 | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.3% | 0.0% | -- | 7.3% | 11.1% | 15.8% | 0.0% | 2.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | 95 | -- | -- | 20 | 17 | 12 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 16.7% | 0.0% | -- | 18.2% | 11.1% | 12.6% | 0.0% | 1.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and the Gre. | 30 | 6 | 145 | 6 | 177 | 6 | 160 | 6 | 555 | 6 | 312 | 6 | 13 | 3 | -- | -- | 74 | 6 | 116 | 6 | 68 | 6 | 62 | 6 | 123 | 6 | 170 | 6 | 507 | 6 | 200 | 6 | 321 | 6 | 240 | 6 | 8 | 3 | 51 | 6 | 260 | 6 | 305 | 6 | 497 | 6 |
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent and . | 96 | 4 | 453 | 7 | 513 | 6 | 135 | 7 | 232 | 4 | 61 | 2 | 39 | 3 | -- | -- | 8 | 2 | 3 | 2 | -- | -- | 2 | 1 | 3 | 2 | 40 | 3 | 100 | 7 | 163 | 10 | 202 | 6 | 91 | 4 | 15 | 3 | 16 | 2 | 169 | 9 | 223 | 8 | 374 | 11 |
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 195 | 1 | -- | -- | -- | -- | 28 | 2 | 34 | 1 | 27 | 1 | -- | -- | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 123 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 123 |
| AS-city | 21 | 28 | 128 |
- IXP nodes in AS-city graph: **0**

### February 2025

The AS-level graph for this period contains 10 autonomous systems connected by 14 observed edges, built from 598 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 14 | 598 |
| AS-city | 25 | 43 | 598 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 12 autonomous systems connected by 13 observed edges, built from 687 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 13 | 687 |
| AS-city | 31 | 52 | 690 |
- IXP nodes in AS-city graph: **0**

### April 2025

The AS-level graph for this period contains 9 autonomous systems connected by 9 observed edges, built from 294 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 9 | 294 |
| AS-city | 29 | 50 | 294 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 12 autonomous systems connected by 14 observed edges, built from 784 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 14 | 784 |
| AS-city | 31 | 50 | 784 |
- IXP nodes in AS-city graph: **0**

### June 2025

The AS-level graph for this period contains 12 autonomous systems connected by 17 observed edges, built from 373 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 17 | 373 |
| AS-city | 26 | 40 | 373 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 8 autonomous systems connected by 7 observed edges, built from 52 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 7 | 52 |
| AS-city | 22 | 25 | 52 |
- IXP nodes in AS-city graph: **0**

### August 2025


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 12 autonomous systems connected by 16 observed edges, built from 82 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 16 | 82 |
| AS-city | 23 | 31 | 82 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 13 autonomous systems connected by 19 observed edges, built from 119 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 19 | 119 |
| AS-city | 31 | 42 | 124 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 5 autonomous systems connected by 5 observed edges, built from 68 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 5 | 5 | 68 |
| AS-city | 18 | 24 | 68 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 11 autonomous systems connected by 12 observed edges, built from 64 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 12 | 64 |
| AS-city | 21 | 25 | 64 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 11 autonomous systems connected by 12 observed edges, built from 125 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 12 | 125 |
| AS-city | 39 | 55 | 127 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 12 autonomous systems connected by 15 observed edges, built from 198 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 15 | 198 |
| AS-city | 42 | 75 | 210 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 12 autonomous systems connected by 19 observed edges, built from 552 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 19 | 552 |
| AS-city | 52 | 106 | 594 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 11 autonomous systems connected by 12 observed edges, built from 359 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 12 | 359 |
| AS-city | 25 | 45 | 363 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 12 autonomous systems connected by 20 observed edges, built from 416 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 20 | 416 |
| AS-city | 28 | 55 | 523 |
- IXP nodes in AS-city graph: **0**

### June 2026

The AS-level graph for this period contains 9 autonomous systems connected by 13 observed edges, built from 276 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 13 | 276 |
| AS-city | 28 | 50 | 331 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 7 autonomous systems connected by 6 observed edges, built from 13 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 6 | 13 |
| AS-city | 18 | 23 | 23 |
- IXP nodes in AS-city graph: **0**

### August 2026

The AS-level graph for this period contains 8 autonomous systems connected by 8 observed edges, built from 63 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 8 | 63 |
| AS-city | 18 | 23 | 67 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 11 autonomous systems connected by 14 observed edges, built from 383 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 14 | 383 |
| AS-city | 34 | 62 | 429 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 9 autonomous systems connected by 12 observed edges, built from 475 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 12 | 475 |
| AS-city | 27 | 54 | 524 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 9 autonomous systems connected by 10 observed edges, built from 810 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 9 | 10 | 810 |
| AS-city | 26 | 48 | 871 |
- IXP nodes in AS-city graph: **0**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 9,232 km (median 6,873 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 8.0 | 7.6 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 9232.0 / 6872.6 | 9232.0 / 6872.6 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 7,268 km (median 7,001 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 8.0 | 8.2 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 7267.8 / 7001.1 | 7267.8 / 7001.1 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 6,483 km (median 5,880 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 8.0 | 8.0 / 8.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 6482.8 / 5880.4 | 6482.8 / 5880.4 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **7.5 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 7,590 km (median 5,937 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.5 / 8.0 | 7.5 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 7589.8 / 5936.7 | 7589.8 / 5936.7 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 8,745 km (median 5,932 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 8745.5 / 5932.0 | 8745.5 / 5932.0 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 5,305 km (median 4,903 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 5.0 | 5.3 / 5.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 5305.3 / 4902.5 | 5305.3 / 4902.5 |
| **Countries Traversed** | 1.9 / 2.0 | 1.9 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 12,288 km (median 17,561 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 8.0 | 8.1 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 12287.6 / 17561.4 | 12287.6 / 17561.4 |
| **Countries Traversed** | 3.6 / 4.0 | 3.6 / 4.0 |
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

Across all destinations this period, traceroutes traverse a mean of **5.6 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 6,822 km (median 7,730 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.6 / 5.0 | 5.6 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 6821.5 / 7729.5 | 6821.5 / 7729.5 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **5.8 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 7,174 km (median 4,882 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.8 / 5.0 | 5.8 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 7174.2 / 4882.0 | 7174.2 / 4882.0 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **5.4 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 6,973 km (median 4,882 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.4 / 5.0 | 5.4 / 5.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 6973.3 / 4882.0 | 6973.3 / 4882.0 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **6.4 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 8,998 km (median 4,902 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.4 / 5.0 | 6.4 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 8998.4 / 4901.9 | 8998.4 / 4901.9 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **6.6 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 6,090 km (median 4,902 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.6 / 6.0 | 6.6 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 6090.0 / 4901.9 | 6090.0 / 4901.9 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 5,595 km (median 4,932 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 5595.1 / 4931.9 | 5595.1 / 4931.9 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 4,936 km (median 4,902 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 8.0 | 6.7 / 8.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 4935.9 / 4901.9 | 4935.9 / 4901.9 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 5,380 km (median 4,902 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 8.0 | 8.0 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 5380.2 / 4901.9 | 5380.2 / 4901.9 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 5,782 km (median 5,219 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 8.0 | 8.2 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 5782.4 / 5218.7 | 5782.4 / 5218.7 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **7.9 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 6,084 km (median 5,219 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.9 / 8.0 | 7.9 / 8.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 6083.9 / 5218.7 | 6083.9 / 5218.7 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 5,398 km (median 5,219 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.2 / 6.0 | 6.2 / 6.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 5398.2 / 5218.7 | 5398.2 / 5218.7 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **8.6 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 5,137 km (median 5,219 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.6 / 9.0 | 8.6 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 5137.3 / 5219.3 | 5137.3 / 5219.3 |
| **Countries Traversed** | 3.3 / 4.0 | 3.3 / 4.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **8.9 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 5,650 km (median 5,013 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.9 / 8.0 | 8.9 / 8.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 5649.8 / 5013.4 | 5649.8 / 5013.4 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **9.0 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 5,425 km (median 4,927 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.0 / 8.0 | 9.0 / 8.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 5424.8 / 4926.9 | 5424.8 / 4926.9 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **9.8 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 6,250 km (median 5,016 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.8 / 9.0 | 9.8 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 6250.3 / 5015.9 | 6250.3 / 5015.9 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 128 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 128)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 63 |
| bog05 | 0.0% | 0.00 | 65 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 2 | -- |
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 96 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 30 | -- |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 598 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 598)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 287 |
| bog05 | 0.0% | 0.00 | 311 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 453 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 145 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 690 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 690)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 303 |
| bog05 | 0.0% | 0.00 | 370 |
| bvb1916 | 0.0% | 0.00 | 17 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 513 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 177 | -- |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 295 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 295)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 140 |
| bog05 | 0.0% | 0.00 | 151 |
| bvb1916 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 135 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 160 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 787 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 787)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 409 |
| bog05 | 0.0% | 0.00 | 360 |
| bvb1916 | 0.0% | 0.00 | 18 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 232 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 555 | -- |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 568 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 568)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 181 |
| bog05 | 0.0% | 0.00 | 187 |
| bvb1916 | 0.0% | 0.00 | 5 |
| mia02 | 0.0% | 0.00 | 53 |
| mia04 | 0.0% | 0.00 | 47 |
| mia05 | 0.0% | 0.00 | 95 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | 0.0% | 195 | -- |
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 61 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 312 | -- |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 52 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 52)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 27 |
| bog05 | 0.0% | 0.00 | 23 |
| bvb1916 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 39 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 13 | -- |

### August 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 110 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 110)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 30 |
| bog05 | 0.0% | 0.00 | 43 |
| bvb1916 | 0.0% | 0.00 | 9 |
| mia04 | 0.0% | 0.00 | 8 |
| mia05 | 0.0% | 0.00 | 20 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | 0.0% | 28 | -- |
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 8 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 74 | -- |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 153 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 153)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 52 |
| bog05 | 0.0% | 0.00 | 62 |
| bvb1916 | 0.0% | 0.00 | 5 |
| mia04 | 0.0% | 0.00 | 17 |
| mia05 | 0.0% | 0.00 | 17 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | 0.0% | 34 | -- |
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 3 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 116 | -- |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 95 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 95)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 40 |
| bog05 | 0.0% | 0.00 | 28 |
| mia04 | 0.0% | 0.00 | 15 |
| mia05 | 0.0% | 0.00 | 12 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | 0.0% | 27 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 68 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 64 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 64)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 26 |
| bog05 | 0.0% | 0.00 | 37 |
| bvb1916 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 2 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 62 | -- |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 131 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 131)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 56 |
| bog05 | 0.0% | 0.00 | 62 |
| bvb1916 | 0.0% | 0.00 | 8 |
| mia04 | 0.0% | 0.00 | 3 |
| mia05 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | 0.0% | 5 | -- |
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 3 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 123 | -- |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 210 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 210)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 101 |
| bog05 | 0.0% | 0.00 | 93 |
| bvb1916 | 0.0% | 0.00 | 16 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 40 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 170 | -- |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 607 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 607)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 329 |
| bog05 | 0.0% | 0.00 | 265 |
| bvb1916 | 0.0% | 0.00 | 13 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 100 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 507 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 363 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 363)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 184 |
| bog05 | 0.0% | 0.00 | 164 |
| bvb1916 | 0.0% | 0.00 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 163 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 200 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 523 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 523)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 227 |
| bog05 | 0.0% | 0.00 | 253 |
| bvb1916 | 0.0% | 0.00 | 43 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 202 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 321 | -- |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 331 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 331)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 85 |
| bog05 | 0.0% | 0.00 | 206 |
| bvb1916 | 0.0% | 0.00 | 40 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 91 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 240 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 23 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 23)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 3 |
| bog05 | 0.0% | 0.00 | 19 |
| bvb1916 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 15 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 8 | -- |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 67 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 67)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 28 |
| bog05 | 0.0% | 0.00 | 39 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 16 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 51 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 429 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 429)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 173 |
| bog05 | 0.0% | 0.00 | 217 |
| bvb1916 | 0.0% | 0.00 | 37 |
| dfw08 | 0.0% | 0.00 | 1 |
| dfw396982 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 169 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 260 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 528 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 528)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 259 |
| bog05 | 0.0% | 0.00 | 237 |
| bvb1916 | 0.0% | 0.00 | 32 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 223 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 305 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 871 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 871)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 385 |
| bog05 | 0.0% | 0.00 | 408 |
| bvb1916 | 0.0% | 0.00 | 78 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vincent. | 0.0% | 374 | -- |
| [AS398901](https://asrank.caida.org/asns/398901) | Government of Saint Vincent and th. | 0.0% | 497 | -- |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 128 |
| PR | 21.9% | 28 |
| ES | 21.1% | 27 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.1% **DOMINANT** | 123 |
| IT | 50.8% **DOMINANT** | 65 |
| ES | 49.2% | 63 |
| NL | 11.7% | 15 |

### February 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 598 |
| PR | 26.4% | 158 |
| ES | 7.0% | 42 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 598 |
| IT | 52.0% **DOMINANT** | 311 |
| ES | 48.0% | 287 |
| SE | 25.1% | 150 |
| NL | 6.4% | 38 |

### March 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 690 |
| CW | 27.8% | 192 |
| PR | 6.7% | 46 |
| ES | 2.9% | 20 |
| CO | 0.7% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 687 |
| IT | 53.6% **DOMINANT** | 370 |
| ES | 43.9% | 303 |
| SE | 32.3% | 223 |
| JM | 0.6% | 4 |

### April 2025

By IP geolocation, **US** is the dominant transit country, appearing in 99.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.7% **DOMINANT** | 294 |
| CW | 21.0% | 62 |
| CL | 12.5% | 37 |
| ES | 3.1% | 9 |
| CO | 0.3% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.7% **DOMINANT** | 294 |
| IT | 51.2% **DOMINANT** | 151 |
| ES | 47.5% | 140 |
| SE | 18.6% | 55 |

### May 2025

By IP geolocation, **US** is the dominant transit country, appearing in 99.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 784 |
| CL | 14.1% | 111 |
| CW | 12.7% | 100 |
| ES | 5.2% | 41 |
| CH | 5.0% | 39 |
| IT | 1.8% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 784 |
| ES | 52.0% **DOMINANT** | 409 |
| IT | 45.7% | 360 |
| SE | 8.8% | 69 |
| JM | 2.2% | 17 |

### June 2025

By IP geolocation, **US** is the dominant transit country, appearing in 65.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 65.7% **DOMINANT** | 373 |
| ES | 9.0% | 51 |
| CW | 7.0% | 40 |
| PR | 3.7% | 21 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 65.7% **DOMINANT** | 373 |
| IT | 32.9% | 187 |
| ES | 31.9% | 181 |
| SE | 1.9% | 11 |
| JM | 0.9% | 5 |

### July 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 52 |
| CW | 73.1% **DOMINANT** | 38 |
| ES | 51.9% **DOMINANT** | 27 |
| PR | 1.9% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 52 |
| ES | 51.9% **DOMINANT** | 27 |
| IT | 44.2% | 23 |

### August 2025


### September 2025

By IP geolocation, **US** is the dominant transit country, appearing in 74.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 74.5% **DOMINANT** | 82 |
| ES | 10.9% | 12 |
| CW | 7.3% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 74.5% **DOMINANT** | 82 |
| IT | 39.1% | 43 |
| ES | 27.3% | 30 |
| JM | 8.2% | 9 |

### October 2025

By IP geolocation, **US** is the dominant transit country, appearing in 77.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 77.8% **DOMINANT** | 119 |
| ES | 23.5% | 36 |
| CW | 1.3% | 2 |
| JM | 0.7% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 77.8% **DOMINANT** | 119 |
| IT | 40.5% | 62 |
| ES | 34.0% | 52 |
| JM | 3.3% | 5 |
| SE | 0.7% | 1 |

### November 2025

By IP geolocation, **US** is the dominant transit country, appearing in 71.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 71.6% **DOMINANT** | 68 |
| ES | 27.4% | 26 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 71.6% **DOMINANT** | 68 |
| ES | 42.1% | 40 |
| IT | 29.5% | 28 |

### December 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 64 |
| ES | 31.2% | 20 |
| CW | 3.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 64 |
| IT | 57.8% **DOMINANT** | 37 |
| ES | 40.6% | 26 |
| JM | 1.6% | 1 |

### January 2026

By IP geolocation, **US** is the dominant transit country, appearing in 96.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.2% **DOMINANT** | 126 |
| ES | 6.1% | 8 |
| PR | 1.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.4% **DOMINANT** | 125 |
| IT | 47.3% | 62 |
| ES | 42.7% | 56 |
| JM | 6.9% | 9 |
| SE | 0.8% | 1 |

### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 98.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.1% **DOMINANT** | 206 |
| CW | 12.9% | 27 |
| PR | 1.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.3% **DOMINANT** | 198 |
| ES | 48.1% | 101 |
| IT | 44.3% | 93 |
| JM | 5.2% | 11 |
| SE | 1.0% | 2 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 93.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 93.7% **DOMINANT** | 569 |
| CW | 4.0% | 24 |
| PR | 2.3% | 14 |
| JM | 1.3% | 8 |
| KN | 0.8% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.9% **DOMINANT** | 552 |
| ES | 54.2% **DOMINANT** | 329 |
| IT | 43.7% | 265 |
| JM | 1.3% | 8 |
| SE | 0.2% | 1 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 363 |
| CW | 22.0% | 80 |
| PR | 13.8% | 50 |
| JM | 8.5% | 31 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.9% **DOMINANT** | 359 |
| ES | 50.7% **DOMINANT** | 184 |
| IT | 45.2% | 164 |
| JM | 2.2% | 8 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 523 |
| CW | 54.5% **DOMINANT** | 285 |
| PR | 15.9% | 83 |
| KN | 3.1% | 16 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 79.5% **DOMINANT** | 416 |
| IT | 58.7% **DOMINANT** | 307 |
| ES | 43.8% | 229 |
| JM | 3.6% | 19 |
| SE | 0.6% | 3 |

### June 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 331 |
| CW | 63.7% **DOMINANT** | 211 |
| KN | 6.9% | 23 |
| PR | 1.8% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 83.4% **DOMINANT** | 276 |
| IT | 65.9% **DOMINANT** | 218 |
| ES | 30.2% | 100 |
| JM | 3.9% | 13 |

### July 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 23 |
| CW | 52.2% **DOMINANT** | 12 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IT | 82.6% **DOMINANT** | 19 |
| US | 56.5% **DOMINANT** | 13 |
| ES | 13.0% | 3 |

### August 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 67 |
| CW | 65.7% **DOMINANT** | 44 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.0% **DOMINANT** | 63 |
| IT | 58.2% **DOMINANT** | 39 |
| ES | 41.8% | 28 |
| JM | 28.4% | 19 |

### September 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.5% **DOMINANT** | 427 |
| CW | 30.8% | 132 |
| KN | 20.7% | 89 |
| VI | 8.4% | 36 |
| DO | 4.9% | 21 |
| VE | 0.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 88.8% **DOMINANT** | 381 |
| IT | 50.6% **DOMINANT** | 217 |
| ES | 46.6% | 200 |
| JM | 13.8% | 59 |

### October 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.2% **DOMINANT** | 524 |
| KN | 15.7% | 83 |
| AG | 12.9% | 68 |
| CW | 4.7% | 25 |
| VI | 2.1% | 11 |
| DO | 1.9% | 10 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.0% **DOMINANT** | 475 |
| ES | 51.9% **DOMINANT** | 274 |
| IT | 44.9% | 237 |
| JM | 5.1% | 27 |

### November 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 871 |
| PA | 29.2% | 254 |
| VI | 14.0% | 122 |
| AG | 1.7% | 15 |
| KN | 0.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 93.0% **DOMINANT** | 810 |
| ES | 49.4% | 430 |
| IT | 46.8% | 408 |
| JM | 30.7% | 267 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from VC is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

128 of 128 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 57.8% | 74 |
| `VC -> PR -> US -> CO` | 21.1% | 27 |
| `VC -> US -> ES -> CO` | 20.3% | 26 |
| `VC -> PR -> US -> ES -> CO` | 0.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 78.9% | 101 |
| VC → US | 78.1% | 100 |
| VC → PR | 21.9% | 28 |
| PR → US | 21.9% | 28 |
| US → ES | 21.1% | 27 |
| ES → CO | 21.1% | 27 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 128 | 2 | VC (78%) *(first hop)* | -- |
| CO | 128 | 2 | US (79%) | US |
| PR | 28 | 1 | VC (100%) *(first hop)* | -- |
| ES | 27 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

598 of 598 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 67.7% | 405 |
| `VC -> PR -> US -> CO` | 25.3% | 151 |
| `VC -> US -> ES -> CO` | 5.9% | 35 |
| `VC -> PR -> US -> ES -> CO` | 1.2% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 93.0% | 556 |
| VC → US | 73.6% | 440 |
| VC → PR | 26.4% | 158 |
| PR → US | 26.4% | 158 |
| US → ES | 7.0% | 42 |
| ES → CO | 7.0% | 42 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 598 | 2 | VC (74%) *(first hop)* | -- |
| CO | 598 | 2 | US (93%) **gated** | US |
| PR | 158 | 1 | VC (100%) *(first hop)* | -- |
| ES | 42 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (93%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

690 of 690 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 61.3% | 423 |
| `VC -> CW -> US -> CO` | 26.7% | 184 |
| `VC -> PR -> US -> CO` | 6.7% | 46 |
| `VC -> US -> ES -> CO` | 2.9% | 20 |
| `VC -> CW -> US -> BR` | 1.2% | 8 |
| `VC -> CO -> US -> BR` | 0.7% | 5 |
| `VC -> US -> BR` | 0.6% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 94.6% | 653 |
| VC → US | 64.8% | 447 |
| VC → CW | 27.8% | 192 |
| CW → US | 27.8% | 192 |
| VC → PR | 6.7% | 46 |
| PR → US | 6.7% | 46 |
| US → ES | 2.9% | 20 |
| ES → CO | 2.9% | 20 |
| US → BR | 2.5% | 17 |
| VC → CO | 0.7% | 5 |
| CO → US | 0.7% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 690 | 4 | VC (65%) *(first hop)* | -- |
| CO | 678 | 3 | US (96%) **gated** | -- |
| CW | 192 | 1 | VC (100%) *(first hop)* | -- |
| PR | 46 | 1 | VC (100%) *(first hop)* | -- |
| ES | 20 | 1 | US (100%) **gated** | US |
| BR | 17 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (96%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

295 of 295 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 71.2% | 210 |
| `VC -> CW -> US -> CO` | 13.9% | 41 |
| `VC -> CW -> US -> CL -> CO` | 5.8% | 17 |
| `VC -> US -> CL -> CO` | 4.4% | 13 |
| `VC -> US -> CL -> ES -> CO` | 2.4% | 7 |
| `VC -> CW -> US -> BR` | 1.0% | 3 |
| `VC -> CW -> US -> ES -> CO` | 0.3% | 1 |
| `VC -> CO` | 0.3% | 1 |
| `VC -> US -> ES -> CO` | 0.3% | 1 |
| `VC -> CO -> US -> BR` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 85.1% | 251 |
| VC → US | 78.3% | 231 |
| VC → CW | 21.0% | 62 |
| CW → US | 21.0% | 62 |
| US → CL | 12.5% | 37 |
| CL → CO | 10.2% | 30 |
| ES → CO | 3.1% | 9 |
| CL → ES | 2.4% | 7 |
| US → BR | 1.4% | 4 |
| US → ES | 0.7% | 2 |
| VC → CO | 0.7% | 2 |
| CO → US | 0.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 294 | 3 | VC (79%) *(first hop)* | -- |
| CO | 292 | 4 | US (86%) **gated** | -- |
| CW | 62 | 1 | VC (100%) *(first hop)* | -- |
| CL | 37 | 1 | US (100%) **gated** | US |
| ES | 9 | 2 | CL (78%) | US |
| BR | 4 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (86%), **CL** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

787 of 787 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 75.3% | 593 |
| `VC -> US -> CL -> CO` | 5.5% | 43 |
| `VC -> CW -> US -> CO` | 4.6% | 36 |
| `VC -> US -> ES -> CO` | 3.3% | 26 |
| `VC -> CW -> CH -> US -> CL -> CO` | 3.2% | 25 |
| `VC -> CW -> US -> CL -> CO` | 3.0% | 24 |
| `VC -> US -> BR` | 2.2% | 17 |
| `VC -> CW -> CH -> US -> IT -> CL -> ES -> CO` | 1.3% | 10 |
| `VC -> US -> CL -> ES -> CO` | 0.6% | 5 |
| `VC -> CW -> CH -> US -> IT -> CL -> CO` | 0.5% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 86.9% | 684 |
| US → CO | 79.9% | 629 |
| VC → CW | 12.7% | 100 |
| US → CL | 12.3% | 97 |
| CL → CO | 12.2% | 96 |
| CW → US | 7.8% | 61 |
| ES → CO | 5.2% | 41 |
| CW → CH | 5.0% | 39 |
| CH → US | 5.0% | 39 |
| US → ES | 3.3% | 26 |
| US → BR | 2.3% | 18 |
| CL → ES | 1.9% | 15 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 784 | 3 | VC (87%) *(first hop)* | -- |
| CO | 769 | 4 | US (82%) **gated** | -- |
| CL | 111 | 2 | US (87%) **gated** | US |
| CW | 100 | 1 | VC (100%) *(first hop)* | -- |
| ES | 41 | 2 | US (63%) | US |
| CH | 39 | 1 | CW (100%) **gated** | CW |
| BR | 18 | 1 | US (100%) **gated** | US |
| IT | 14 | 1 | US (100%) **gated** | CH, CW, US |

Gated relationships found: **CO** behind **US** (82%), **CL** behind **US** (87%), **CH** behind **CW** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

568 of 568 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 47.9% | 272 |
| `VC -> US` | 34.3% | 195 |
| `VC -> US -> ES -> CO` | 6.2% | 35 |
| `VC -> CW -> US -> CO` | 4.2% | 24 |
| `VC -> PR -> US -> CO` | 3.7% | 21 |
| `VC -> CW -> US -> ES -> CO` | 2.8% | 16 |
| `VC -> US -> BR` | 0.9% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 89.3% | 507 |
| US → CO | 55.8% | 317 |
| US → ES | 9.0% | 51 |
| ES → CO | 9.0% | 51 |
| VC → CW | 7.0% | 40 |
| CW → US | 7.0% | 40 |
| VC → PR | 3.7% | 21 |
| PR → US | 3.7% | 21 |
| US → BR | 0.9% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 568 | 3 | VC (89%) *(first hop)* | -- |
| CO | 368 | 2 | US (86%) **gated** | US |
| ES | 51 | 1 | US (100%) **gated** | US |
| CW | 40 | 1 | VC (100%) *(first hop)* | -- |
| PR | 21 | 1 | VC (100%) *(first hop)* | -- |
| BR | 5 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (86%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

52 of 52 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> CW -> US -> CO` | 42.3% | 22 |
| `VC -> CW -> US -> ES -> CO` | 26.9% | 14 |
| `VC -> US -> ES -> CO` | 25.0% | 13 |
| `VC -> CW -> US -> BR` | 3.8% | 2 |
| `VC -> PR -> US -> CO` | 1.9% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → CW | 73.1% | 38 |
| CW → US | 73.1% | 38 |
| US → ES | 51.9% | 27 |
| ES → CO | 51.9% | 27 |
| US → CO | 44.2% | 23 |
| VC → US | 25.0% | 13 |
| US → BR | 3.8% | 2 |
| VC → PR | 1.9% | 1 |
| PR → US | 1.9% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 52 | 3 | CW (73%) | -- |
| CO | 50 | 2 | ES (54%) | US |
| CW | 38 | 1 | VC (100%) *(first hop)* | -- |
| ES | 27 | 1 | US (100%) **gated** | US |
| BR | 2 | 1 | US (100%) **gated** | CW, US |
| PR | 1 | 1 | VC (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

110 of 110 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 49.1% | 54 |
| `VC -> US` | 25.5% | 28 |
| `VC -> US -> ES -> CO` | 10.9% | 12 |
| `VC -> US -> BR` | 7.3% | 8 |
| `VC -> CW -> US -> CO` | 6.4% | 7 |
| `VC -> CW -> US -> BR` | 0.9% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 92.7% | 102 |
| US → CO | 55.5% | 61 |
| US → ES | 10.9% | 12 |
| ES → CO | 10.9% | 12 |
| US → BR | 8.2% | 9 |
| VC → CW | 7.3% | 8 |
| CW → US | 7.3% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 110 | 2 | VC (93%) *(first hop)* | -- |
| CO | 73 | 2 | US (84%) **gated** | US |
| ES | 12 | 1 | US (100%) **gated** | US |
| BR | 9 | 1 | US (100%) **gated** | US |
| CW | 8 | 1 | VC (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (84%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

153 of 153 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 49.7% | 76 |
| `VC -> US -> ES -> CO` | 22.9% | 35 |
| `VC -> US` | 22.2% | 34 |
| `VC -> US -> BR` | 3.3% | 5 |
| `VC -> CW -> US -> CO` | 1.3% | 2 |
| `VC -> US -> JM -> ES -> CO` | 0.7% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 98.7% | 151 |
| US → CO | 51.0% | 78 |
| ES → CO | 23.5% | 36 |
| US → ES | 22.9% | 35 |
| US → BR | 3.3% | 5 |
| VC → CW | 1.3% | 2 |
| CW → US | 1.3% | 2 |
| US → JM | 0.7% | 1 |
| JM → ES | 0.7% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 153 | 2 | VC (99%) *(first hop)* | -- |
| CO | 114 | 2 | US (68%) | US |
| ES | 36 | 2 | US (97%) **gated** | US |
| BR | 5 | 1 | US (100%) **gated** | US |
| CW | 2 | 1 | VC (100%) *(first hop)* | -- |
| JM | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (97%), **BR** behind **US** (100%), **JM** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

95 of 95 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 44.2% | 42 |
| `VC -> US` | 28.4% | 27 |
| `VC -> US -> ES -> CO` | 27.4% | 26 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 100.0% | 95 |
| US → CO | 44.2% | 42 |
| US → ES | 27.4% | 26 |
| ES → CO | 27.4% | 26 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 95 | 1 | VC (100%) *(first hop)* | -- |
| CO | 68 | 2 | US (62%) | US |
| ES | 26 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

64 of 64 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 64.1% | 41 |
| `VC -> US -> ES -> CO` | 31.2% | 20 |
| `VC -> CW -> US -> CO` | 3.1% | 2 |
| `VC -> US -> BR` | 1.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 96.9% | 62 |
| US → CO | 67.2% | 43 |
| US → ES | 31.2% | 20 |
| ES → CO | 31.2% | 20 |
| VC → CW | 3.1% | 2 |
| CW → US | 3.1% | 2 |
| US → BR | 1.6% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 64 | 2 | VC (97%) *(first hop)* | -- |
| CO | 63 | 2 | US (68%) | US |
| ES | 20 | 1 | US (100%) **gated** | US |
| CW | 2 | 1 | VC (100%) *(first hop)* | -- |
| BR | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

131 of 131 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 82.4% | 108 |
| `VC -> US -> ES -> CO` | 6.1% | 8 |
| `VC -> US -> BR` | 6.1% | 8 |
| `VC -> US` | 3.8% | 5 |
| `VC -> PR -> US -> CO` | 1.5% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 98.5% | 129 |
| US → CO | 84.0% | 110 |
| US → ES | 6.1% | 8 |
| ES → CO | 6.1% | 8 |
| US → BR | 6.1% | 8 |
| VC → PR | 1.5% | 2 |
| PR → US | 1.5% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 131 | 2 | VC (98%) *(first hop)* | -- |
| CO | 118 | 2 | US (93%) **gated** | US |
| ES | 8 | 1 | US (100%) **gated** | US |
| BR | 8 | 1 | US (100%) **gated** | US |
| PR | 2 | 1 | VC (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (93%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

210 of 210 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 79.0% | 166 |
| `VC -> CW -> US -> CO` | 10.5% | 22 |
| `VC -> US -> BR` | 5.2% | 11 |
| `VC -> CW -> US -> BR` | 2.4% | 5 |
| `VC -> CO` | 1.9% | 4 |
| `VC -> PR -> US -> CO` | 1.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 90.5% | 190 |
| VC → US | 84.3% | 177 |
| VC → CW | 12.9% | 27 |
| CW → US | 12.9% | 27 |
| US → BR | 7.6% | 16 |
| VC → CO | 1.9% | 4 |
| VC → PR | 1.0% | 2 |
| PR → US | 1.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 206 | 3 | VC (86%) *(first hop)* | -- |
| CO | 194 | 2 | US (98%) **gated** | -- |
| CW | 27 | 1 | VC (100%) *(first hop)* | -- |
| BR | 16 | 1 | US (100%) **gated** | US |
| PR | 2 | 1 | VC (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (98%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

607 of 607 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 84.8% | 515 |
| `VC -> CO` | 6.3% | 38 |
| `VC -> CW -> US -> CO` | 3.6% | 22 |
| `VC -> JM -> US -> CO` | 1.3% | 8 |
| `VC -> US -> BR` | 1.3% | 8 |
| `VC -> PR -> US -> CO` | 1.0% | 6 |
| `VC -> PR -> KN -> US -> CO` | 0.8% | 5 |
| `VC -> PR -> US -> BR` | 0.5% | 3 |
| `VC -> CW -> US -> BR` | 0.3% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 91.6% | 556 |
| VC → US | 86.2% | 523 |
| VC → CO | 6.3% | 38 |
| VC → CW | 4.0% | 24 |
| CW → US | 4.0% | 24 |
| VC → PR | 2.3% | 14 |
| US → BR | 2.1% | 13 |
| PR → US | 1.5% | 9 |
| VC → JM | 1.3% | 8 |
| JM → US | 1.3% | 8 |
| PR → KN | 0.8% | 5 |
| KN → US | 0.8% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| CO | 594 | 2 | US (94%) **gated** | -- |
| US | 569 | 5 | VC (92%) *(first hop)* | -- |
| CW | 24 | 1 | VC (100%) *(first hop)* | -- |
| PR | 14 | 1 | VC (100%) *(first hop)* | -- |
| BR | 13 | 1 | US (100%) **gated** | US |
| JM | 8 | 1 | VC (100%) *(first hop)* | -- |
| KN | 5 | 1 | PR (100%) **gated** | PR |

Gated relationships found: **CO** behind **US** (94%), **BR** behind **US** (100%), **KN** behind **PR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

363 of 363 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 54.0% | 196 |
| `VC -> CW -> US -> CO` | 21.2% | 77 |
| `VC -> PR -> US -> CO` | 12.9% | 47 |
| `VC -> JM -> US -> CO` | 7.4% | 27 |
| `VC -> US -> BR` | 2.2% | 8 |
| `VC -> CW -> US -> BR` | 0.8% | 3 |
| `VC -> JM -> US -> BR` | 0.6% | 2 |
| `VC -> JM -> PR -> US -> CO` | 0.3% | 1 |
| `VC -> PR -> US -> BR` | 0.3% | 1 |
| `VC -> JM -> PR -> US -> BR` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 95.9% | 348 |
| VC → US | 56.2% | 204 |
| VC → CW | 22.0% | 80 |
| CW → US | 22.0% | 80 |
| PR → US | 13.8% | 50 |
| VC → PR | 13.2% | 48 |
| VC → JM | 8.5% | 31 |
| JM → US | 8.0% | 29 |
| US → BR | 4.1% | 15 |
| JM → PR | 0.6% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 363 | 4 | VC (56%) *(first hop)* | -- |
| CO | 348 | 1 | US (100%) **gated** | US |
| CW | 80 | 1 | VC (100%) *(first hop)* | -- |
| PR | 50 | 2 | VC (96%) *(first hop)* | -- |
| JM | 31 | 1 | VC (100%) *(first hop)* | -- |
| BR | 15 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

523 of 523 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> CW -> US -> CO` | 51.4% | 269 |
| `VC -> US -> CO` | 24.1% | 126 |
| `VC -> PR -> US -> CO` | 13.4% | 70 |
| `VC -> US -> BR` | 3.6% | 19 |
| `VC -> CW -> US -> BR` | 3.1% | 16 |
| `VC -> KN -> US -> CO` | 1.9% | 10 |
| `VC -> PR -> US -> BR` | 1.3% | 7 |
| `VC -> KN -> PR -> US -> CO` | 1.0% | 5 |
| `VC -> KN -> PR -> US -> BR` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 91.8% | 480 |
| VC → CW | 54.5% | 285 |
| CW → US | 54.5% | 285 |
| VC → US | 27.7% | 145 |
| PR → US | 15.9% | 83 |
| VC → PR | 14.7% | 77 |
| US → BR | 8.2% | 43 |
| VC → KN | 3.1% | 16 |
| KN → US | 1.9% | 10 |
| KN → PR | 1.1% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 523 | 4 | CW (54%) | -- |
| CO | 480 | 1 | US (100%) **gated** | US |
| CW | 285 | 1 | VC (100%) *(first hop)* | -- |
| PR | 83 | 2 | VC (93%) *(first hop)* | -- |
| BR | 43 | 1 | US (100%) **gated** | US |
| KN | 16 | 1 | VC (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

331 of 331 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> CW -> US -> CO` | 56.8% | 188 |
| `VC -> US -> CO` | 25.4% | 84 |
| `VC -> CW -> US -> BR` | 6.9% | 23 |
| `VC -> KN -> US -> CO` | 3.9% | 13 |
| `VC -> US -> BR` | 3.9% | 13 |
| `VC -> KN -> PR -> US -> CO` | 1.8% | 6 |
| `VC -> KN -> US -> BR` | 1.2% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 87.9% | 291 |
| VC → CW | 63.7% | 211 |
| CW → US | 63.7% | 211 |
| VC → US | 29.3% | 97 |
| US → BR | 12.1% | 40 |
| VC → KN | 6.9% | 23 |
| KN → US | 5.1% | 17 |
| KN → PR | 1.8% | 6 |
| PR → US | 1.8% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 331 | 4 | CW (64%) | -- |
| CO | 291 | 1 | US (100%) **gated** | US |
| CW | 211 | 1 | VC (100%) *(first hop)* | -- |
| BR | 40 | 1 | US (100%) **gated** | US |
| KN | 23 | 1 | VC (100%) *(first hop)* | -- |
| PR | 6 | 1 | KN (100%) **gated** | KN |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%), **PR** behind **KN** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

23 of 23 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 47.8% | 11 |
| `VC -> CW -> US -> CO` | 47.8% | 11 |
| `VC -> CW -> US -> BR` | 4.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 95.7% | 22 |
| VC → CW | 52.2% | 12 |
| CW → US | 52.2% | 12 |
| VC → US | 47.8% | 11 |
| US → BR | 4.3% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 23 | 2 | CW (52%) | -- |
| CO | 22 | 1 | US (100%) **gated** | US |
| CW | 12 | 1 | VC (100%) *(first hop)* | -- |
| BR | 1 | 1 | US (100%) **gated** | CW, US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

67 of 67 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CO**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> CW -> US -> CO` | 65.7% | 44 |
| `VC -> US -> CO` | 34.3% | 23 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 100.0% | 67 |
| VC → CW | 65.7% | 44 |
| CW → US | 65.7% | 44 |
| VC → US | 34.3% | 23 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 67 | 2 | CW (66%) | -- |
| CO | 67 | 1 | US (100%) **gated** | US |
| CW | 44 | 1 | VC (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

429 of 429 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 40.6% | 174 |
| `VC -> CW -> US -> CO` | 29.6% | 127 |
| `VC -> KN -> US -> CO` | 12.6% | 54 |
| `VC -> US -> BR` | 6.5% | 28 |
| `VC -> KN -> VI -> DO -> US -> CO` | 4.4% | 19 |
| `VC -> KN -> VI -> US -> CO` | 2.3% | 10 |
| `VC -> KN -> US -> BR` | 0.9% | 4 |
| `VC -> CW -> US -> BR` | 0.7% | 3 |
| `VC -> VI -> DO -> US -> CO` | 0.5% | 2 |
| `VC -> VI -> US -> BR` | 0.5% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 90.7% | 389 |
| VC → US | 47.3% | 203 |
| VC → CW | 30.8% | 132 |
| CW → US | 30.5% | 131 |
| VC → KN | 20.3% | 87 |
| KN → US | 13.8% | 59 |
| US → BR | 8.6% | 37 |
| KN → VI | 6.8% | 29 |
| VI → DO | 4.9% | 21 |
| DO → US | 4.9% | 21 |
| VI → US | 3.3% | 14 |
| VC → VI | 1.6% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 429 | 6 | VC (47%) *(first hop)* | -- |
| CO | 390 | 2 | US (100%) **gated** | US |
| CW | 132 | 1 | VC (100%) *(first hop)* | -- |
| KN | 89 | 3 | VC (98%) *(first hop)* | -- |
| BR | 37 | 1 | US (100%) **gated** | US |
| VI | 36 | 2 | KN (81%) **gated** | -- |
| DO | 21 | 1 | VI (100%) **gated** | VI |
| VE | 1 | 1 | CW (100%) **gated** | CW |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%), **VI** behind **KN** (81%), **DO** behind **VI** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

528 of 528 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 68.8% | 363 |
| `VC -> KN -> US -> CO` | 6.2% | 33 |
| `VC -> AG -> US -> CO` | 5.1% | 27 |
| `VC -> CW -> US -> CO` | 4.7% | 25 |
| `VC -> US -> BR` | 3.6% | 19 |
| `VC -> AG -> KN -> US -> CO` | 3.0% | 16 |
| `VC -> KN -> AG -> US -> CO` | 2.3% | 12 |
| `VC -> AG -> US -> BR` | 1.3% | 7 |
| `VC -> KN -> VI -> US -> CO` | 1.1% | 6 |
| `VC -> KN -> VI -> DO -> US -> CO` | 0.9% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 93.2% | 492 |
| VC → US | 72.3% | 382 |
| VC → KN | 12.7% | 67 |
| KN → US | 10.2% | 54 |
| VC → AG | 9.5% | 50 |
| AG → US | 8.9% | 47 |
| US → BR | 6.1% | 32 |
| VC → CW | 4.7% | 25 |
| CW → US | 4.7% | 25 |
| KN → AG | 3.4% | 18 |
| AG → KN | 3.0% | 16 |
| KN → VI | 2.1% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 524 | 6 | VC (73%) *(first hop)* | -- |
| CO | 496 | 2 | US (99%) **gated** | -- |
| KN | 83 | 2 | VC (81%) *(first hop)* | -- |
| AG | 68 | 2 | VC (74%) *(first hop)* | -- |
| BR | 32 | 1 | US (100%) **gated** | US |
| CW | 25 | 1 | VC (100%) *(first hop)* | -- |
| VI | 11 | 1 | KN (100%) **gated** | KN |
| DO | 10 | 2 | VI (50%) | KN |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **VI** behind **KN** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

871 of 871 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `VC -> US -> CO` | 52.8% | 460 |
| `VC -> US -> PA -> CO` | 23.9% | 208 |
| `VC -> US -> BR` | 7.6% | 66 |
| `VC -> US -> VI -> PA -> CO` | 5.1% | 44 |
| `VC -> US -> VI -> CO` | 3.9% | 34 |
| `VC -> VI -> US -> CO` | 3.6% | 31 |
| `VC -> AG -> US -> CO` | 1.6% | 14 |
| `VC -> US -> VI -> BR` | 0.8% | 7 |
| `VC -> VI -> US -> BR` | 0.5% | 4 |
| `VC -> US -> VI -> KN -> PA -> CO` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| VC → US | 94.3% | 821 |
| US → CO | 58.0% | 505 |
| PA → CO | 29.2% | 254 |
| US → PA | 23.9% | 208 |
| US → VI | 10.0% | 87 |
| US → BR | 8.2% | 71 |
| VI → PA | 5.1% | 44 |
| VC → VI | 4.0% | 35 |
| VI → US | 4.0% | 35 |
| VI → CO | 3.9% | 34 |
| VC → AG | 1.7% | 15 |
| AG → US | 1.7% | 15 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 871 | 3 | VC (94%) *(first hop)* | -- |
| CO | 793 | 3 | US (64%) | US |
| PA | 254 | 3 | US (82%) **gated** | US |
| VI | 122 | 2 | US (71%) | -- |
| BR | 78 | 2 | US (91%) **gated** | US |
| AG | 15 | 1 | VC (100%) *(first hop)* | -- |
| KN | 2 | 1 | VI (100%) **gated** | US, VI |

Gated relationships found: **PA** behind **US** (82%), **BR** behind **US** (91%), **KN** behind **VI** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **71.1%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.299$, top operator AS23520 carries 42.3% of tests (5 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.299$, top operator AS23520 carries 42.3% of tests (5 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.299$, top operator AS23520 carries 42.3% of tests (5 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 91 | 71.1% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 32 | 25.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 24 | 18.8% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 15 | 11.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 96 | 0.42 | [AS23520](https://asrank.caida.org/asns/23520) (54%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 30 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### February 2025

Chokepoint coverage: **75.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.293$, top operator AS23520 carries 42.6% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.293$, top operator AS23520 carries 42.6% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.293$, top operator AS23520 carries 42.6% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 453 | 75.8% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 150 | 25.1% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 124 | 20.7% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 38 | 6.4% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 21 | 3.5% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 10 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 453 | 0.43 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 145 | 0.75 | [AS3257](https://asrank.caida.org/asns/3257) (86%) |


### March 2025

Chokepoint coverage: **73.9%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.328$, top operator AS23520 carries 39.9% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.328$, top operator AS23520 carries 39.9% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.328$, top operator AS23520 carries 39.9% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 510 | 73.9% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 223 | 32.3% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 173 | 25.1% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 13 | 1.9% |
| 5 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 4 | 0.6% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 4 | 0.6% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 4 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 513 | 0.48 | [AS23520](https://asrank.caida.org/asns/23520) (53%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 177 | 0.96 | [AS3257](https://asrank.caida.org/asns/3257) (98%) |


### April 2025

Chokepoint coverage: **54.2%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.396$, top operator AS3257 carries 54.4% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.396$, top operator AS3257 carries 54.4% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.396$, top operator AS3257 carries 54.4% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 160 | 54.2% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 134 | 45.4% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 55 | 18.6% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 135 | 0.48 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 160 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### May 2025

Chokepoint coverage: **68.4%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.502$, top operator AS3257 carries 68.6% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.502$, top operator AS3257 carries 68.6% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.502$, top operator AS3257 carries 68.6% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 538 | 68.4% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 229 | 29.1% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 69 | 8.8% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 52 | 6.6% |
| 5 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 17 | 2.2% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 17 | 2.2% |
| 7 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 17 | 2.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 232 | 0.36 | [AS23520](https://asrank.caida.org/asns/23520) (47%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 555 | 0.94 | [AS3257](https://asrank.caida.org/asns/3257) (97%) |


### June 2025

Chokepoint coverage: **53.3%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.671$, top operator AS3257 carries 81.2% of tests (195 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.671$, top operator AS3257 carries 81.2% of tests (195 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.671$, top operator AS3257 carries 81.2% of tests (195 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 303 | 53.3% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 61 | 10.7% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 17 | 3.0% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 11 | 1.9% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 9 | 1.6% |
| 6 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 5 | 0.9% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 4 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) (Amazon.com, Inc.) | 195 | 0.00 | direct |
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 61 | 0.41 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 312 | 0.94 | [AS3257](https://asrank.caida.org/asns/3257) (97%) |


### July 2025

Chokepoint coverage: **75.0%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.353$, top operator AS23520 carries 44.2% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.353$, top operator AS23520 carries 44.2% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.353$, top operator AS23520 carries 44.2% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 39 | 75.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 16 | 30.8% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 13 | 25.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 39 | 0.52 | [AS23520](https://asrank.caida.org/asns/23520) (59%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 13 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |


### September 2025

Chokepoint coverage: **35.5%** of international tests traverse the single most-used transit AS (AS3257), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.349$, top operator AS3257 carries 47.6% of tests (28 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.349$, top operator AS3257 carries 47.6% of tests (28 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.349$, top operator AS3257 carries 47.6% of tests (28 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 39 | 35.5% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 35 | 31.8% |
| 3 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 8 | 7.3% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8 | 7.3% |
| 5 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 8 | 7.3% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 2.7% |
| 7 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 1 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) (Amazon.com, Inc.) | 28 | 0.00 | direct |
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 8 | 0.53 | [AS23520](https://asrank.caida.org/asns/23520) (62%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 74 | 0.42 | [AS3257](https://asrank.caida.org/asns/3257) (53%) |


### October 2025

Chokepoint coverage: **42.5%** of international tests traverse the single most-used transit AS (AS6461), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.441$, top operator AS6461 carries 51.3% of tests (34 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.441$, top operator AS6461 carries 51.3% of tests (34 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.441$, top operator AS6461 carries 51.3% of tests (34 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 65 | 42.5% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 51 | 33.3% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 5 | 3.3% |
| 4 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 4 | 2.6% |
| 5 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 3 | 2.0% |
| 6 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 1 | 0.7% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.7% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) (Amazon.com, Inc.) | 34 | 0.00 | direct |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 116 | 0.46 | [AS6461](https://asrank.caida.org/asns/6461) (53%) |


### November 2025

Chokepoint coverage: **57.9%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.691$, top operator AS3257 carries 80.9% of tests (27 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.691$, top operator AS3257 carries 80.9% of tests (27 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.691$, top operator AS3257 carries 80.9% of tests (27 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 55 | 57.9% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 13 | 13.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) (Amazon.com, Inc.) | 27 | 0.00 | direct |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 68 | 0.69 | [AS3257](https://asrank.caida.org/asns/3257) (81%) |


### December 2025

Chokepoint coverage: **79.7%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.661$, top operator AS3257 carries 79.7% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.661$, top operator AS3257 carries 79.7% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.661$, top operator AS3257 carries 79.7% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 51 | 79.7% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 11 | 17.2% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 2 | 3.1% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 3.1% |
| 5 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 1 | 1.6% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 62 | 0.70 | [AS3257](https://asrank.caida.org/asns/3257) (82%) |


### January 2026

Chokepoint coverage: **51.9%** of international tests traverse the single most-used transit AS (AS6461), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.428$, top operator AS6461 carries 48.0% of tests (6 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.428$, top operator AS6461 carries 48.0% of tests (6 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.428$, top operator AS6461 carries 48.0% of tests (6 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 68 | 51.9% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 55 | 42.0% |
| 3 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 9 | 6.9% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8 | 6.1% |
| 5 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 2 | 1.5% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS16509](https://asrank.caida.org/asns/16509) (Amazon.com, Inc.) | 5 | 0.00 | direct |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 123 | 0.44 | [AS6461](https://asrank.caida.org/asns/6461) (49%) |


### February 2026

Chokepoint coverage: **41.0%** of international tests traverse the single most-used transit AS (AS6461), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.332$, top operator AS3257 carries 41.9% of tests (12 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.332$, top operator AS3257 carries 41.9% of tests (12 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.332$, top operator AS3257 carries 41.9% of tests (12 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 86 | 41.0% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 83 | 39.5% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 29 | 13.8% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 16 | 7.6% |
| 5 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 11 | 5.2% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 11 | 5.2% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 40 | 0.45 | [AS174](https://asrank.caida.org/asns/174) (40%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 170 | 0.44 | [AS3257](https://asrank.caida.org/asns/3257) (49%) |


### March 2026

Chokepoint coverage: **45.8%** of international tests traverse the single most-used transit AS (AS3257), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.416$, top operator AS3257 carries 50.4% of tests (55 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.416$, top operator AS3257 carries 50.4% of tests (55 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.416$, top operator AS3257 carries 50.4% of tests (55 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 278 | 45.8% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 228 | 37.6% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 46 | 7.6% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 19 | 3.1% |
| 5 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 8 | 1.3% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8 | 1.3% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 100 | 0.49 | [AS23520](https://asrank.caida.org/asns/23520) (26%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 507 | 0.49 | [AS3257](https://asrank.caida.org/asns/3257) (55%) |


### April 2026

Chokepoint coverage: **52.6%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.388$, top operator AS3257 carries 53.2% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.388$, top operator AS3257 carries 53.2% of tests (4 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.388$, top operator AS3257 carries 53.2% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 191 | 52.6% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 160 | 44.1% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 99 | 27.3% |
| 4 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 8 | 2.2% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8 | 2.2% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 8 | 2.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 163 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (61%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 200 | 0.92 | [AS3257](https://asrank.caida.org/asns/3257) (96%) |


### May 2026

Chokepoint coverage: **72.3%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.349$, top operator AS23520 carries 51.2% of tests (107 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.349$, top operator AS23520 carries 51.2% of tests (107 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.349$, top operator AS23520 carries 51.2% of tests (107 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 378 | 72.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 108 | 20.7% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 54 | 10.3% |
| 4 | [AS40786](https://asrank.caida.org/asns/40786) | Digicel Jamaica | JM | 19 | 3.6% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 19 | 3.6% |
| 6 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 19 | 3.6% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 19 | 3.6% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3 | 0.6% |
| 9 | [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vi. | VC | 2 | 0.4% |
| 10 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 2 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 202 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (53%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 321 | 0.41 | [AS23520](https://asrank.caida.org/asns/23520) (42%) |


### June 2026

Chokepoint coverage: **70.7%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.427$, top operator AS23520 carries 61.2% of tests (55 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.427$, top operator AS23520 carries 61.2% of tests (55 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.427$, top operator AS23520 carries 61.2% of tests (55 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 234 | 70.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 53 | 16.0% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 42 | 12.7% |
| 4 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 15 | 4.5% |
| 5 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 13 | 3.9% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 12 | 3.6% |
| 7 | [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vi. | VC | 12 | 3.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 91 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 240 | 0.43 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |


### July 2026

Chokepoint coverage: **56.5%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.740$, top operator AS23520 carries 84.6% of tests (10 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.740$, top operator AS23520 carries 84.6% of tests (10 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.740$, top operator AS23520 carries 84.6% of tests (10 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 13 | 56.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 8.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 15 | 0.65 | [AS23520](https://asrank.caida.org/asns/23520) (47%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 8 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |


### August 2026

Chokepoint coverage: **65.7%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.420$, top operator AS23520 carries 55.6% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.420$, top operator AS23520 carries 55.6% of tests (4 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.420$, top operator AS23520 carries 55.6% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 44 | 65.7% |
| 2 | [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vi. | VC | 28 | 41.8% |
| 3 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 19 | 28.4% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 19 | 28.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 9 | 13.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 16 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (56%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 51 | 0.52 | [AS23520](https://asrank.caida.org/asns/23520) (55%) |


### September 2026

Chokepoint coverage: **57.6%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.327$, top operator AS23520 carries 45.2% of tests (46 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.322$, top operator AS23520 carries 44.0% of tests (54 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.327$, top operator AS23520 carries 45.2% of tests (46 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 247 | 57.6% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 136 | 31.7% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 74 | 17.2% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 59 | 13.8% |
| 5 | [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vi. | VC | 41 | 9.6% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 27 | 6.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 169 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (44%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 260 | 0.41 | [AS3257](https://asrank.caida.org/asns/3257) (42%) |


### October 2026

Chokepoint coverage: **58.1%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.322$, top operator AS23520 carries 38.7% of tests (53 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.314$, top operator AS3257 carries 37.0% of tests (114 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.322$, top operator AS23520 carries 38.7% of tests (53 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 307 | 58.1% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 168 | 31.8% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 123 | 23.3% |
| 4 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 27 | 5.1% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 15 | 2.8% |
| 6 | [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vi. | VC | 11 | 2.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 223 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (55%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 305 | 0.46 | [AS3257](https://asrank.caida.org/asns/3257) (50%) |


### November 2026

Chokepoint coverage: **62.3%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.320$, top operator AS23520 carries 42.8% of tests (61 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.298$, top operator AS23520 carries 34.0% of tests (170 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.320$, top operator AS23520 carries 42.8% of tests (61 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 543 | 62.3% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 267 | 30.7% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 267 | 30.7% |
| 4 | [AS46408](https://asrank.caida.org/asns/46408) | Columbus Communication St. Vi. | VC | 214 | 24.6% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 196 | 22.5% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 45 | 5.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) (Columbus Communication S.) | 374 | 0.52 | [AS174](https://asrank.caida.org/asns/174) (52%) |
| [AS398901](https://asrank.caida.org/asns/398901) (Government of Saint Vinc.) | 497 | 0.42 | [AS3257](https://asrank.caida.org/asns/3257) (45%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.2200), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 32 | 4,907 | 0.2617 | 0.2200 |
| $>5{,}000$ km | 96 | 7,027 | 0.1702 | 0.1676 |

### February 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.2125), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 175 | 4,905 | 0.2384 | 0.2125 |
| $>5{,}000$ km | 423 | 7,011 | 0.1676 | 0.1726 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1151), and lowest for **4 AS hops** (mean loss 0.1151). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 13 | 0.0366 | 0.1151 | [0.0305, 0.2243] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.2181), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 197 | 4,893 | 0.1142 | 0.1360 |
| $>5{,}000$ km | 493 | 6,847 | 0.2425 | 0.2181 |

### April 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0763), and lowest for **4 AS hops** (mean loss 0.0763). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 4 | 0.0000 | 0.0763 | [0.0000, 0.0763] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1606), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 94 | 4,878 | 0.1205 | 0.1405 |
| $>5{,}000$ km | 198 | 5,941 | 0.1403 | 0.1606 |

### May 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0000), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1778), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 289 | 4,878 | 0.1142 | 0.1216 |
| $>5{,}000$ km | 484 | 5,941 | 0.1425 | 0.1778 |

### June 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1349), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 195 | 10 | 0.0024 | 0.0235 |
| 1,000–5,000 km | 165 | 4,898 | 0.1252 | 0.1276 |
| $>5{,}000$ km | 208 | 8,190 | 0.1255 | 0.1349 |

### July 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0811), and lowest for **4 AS hops** (mean loss 0.0811). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 2 | 0.0811 | 0.0811 | [0.0811, 0.0811] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.3327), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 4,916 | 0.3327 | 0.3327 |
| $>5{,}000$ km | 51 | 17,561 | 0.0032 | 0.0411 |

### August 2025


### September 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0243), and lowest for **4 AS hops** (mean loss 0.0243). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 1 | 0.0243 | 0.0243 | [0.0243, 0.0243] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1539), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 28 | 10 | 0.0005 | 0.0128 |
| 1,000–5,000 km | 16 | 4,902 | 0.1587 | 0.1539 |
| $>5{,}000$ km | 66 | 7,730 | 0.1238 | 0.1347 |

### October 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1276), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 29 | 10 | 0.0000 | 0.0017 |
| 1,000–5,000 km | 79 | 4,882 | 0.1198 | 0.1214 |
| $>5{,}000$ km | 45 | 17,570 | 0.1236 | 0.1276 |

### November 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1338), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 27 | 10 | 0.0000 | 0.0072 |
| 1,000–5,000 km | 42 | 4,882 | 0.1351 | 0.1333 |
| $>5{,}000$ km | 26 | 17,570 | 0.1315 | 0.1338 |

### December 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1164), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 41 | 4,882 | 0.1238 | 0.1164 |
| $>5{,}000$ km | 23 | 17,570 | 0.1295 | 0.1164 |

### January 2026


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1461), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 5 | 10 | 0.0001 | 0.0149 |
| 1,000–5,000 km | 109 | 4,902 | 0.1315 | 0.1389 |
| $>5{,}000$ km | 17 | 15,776 | 0.1318 | 0.1461 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1527), and lowest for **4 AS hops** (mean loss 0.1527). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 5 | 0.1976 | 0.1527 | [0.0810, 0.2415] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1966), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 172 | 4,902 | 0.1322 | 0.1330 |
| $>5{,}000$ km | 38 | 5,266 | 0.1969 | 0.1966 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2747), and lowest for **4 AS hops** (mean loss 0.1079). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 9 | 0.2913 | 0.2747 | [0.2506, 0.3527] |
| 4 | 5 | 0.0319 | 0.1079 | [0.0005, 0.1498] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.2254), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 557 | 4,902 | 0.1735 | 0.2115 |
| $>5{,}000$ km | 50 | 5,269 | 0.2619 | 0.2254 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2935), and lowest for **4 AS hops** (mean loss 0.0953). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 3 | 0.2734 | 0.2935 | [0.2694, 0.3075] |
| 4 | 9 | 0.0181 | 0.0953 | [0.0000, 0.2311] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.2364), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 226 | 4,902 | 0.2203 | 0.2364 |
| $>5{,}000$ km | 137 | 5,233 | 0.2413 | 0.1971 |

### May 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0511), and lowest for **4 AS hops** (mean loss 0.0511). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 22 | 0.0159 | 0.0511 | [0.0001, 0.0506] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.2074), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 189 | 4,882 | 0.1953 | 0.1992 |
| $>5{,}000$ km | 334 | 5,219 | 0.2043 | 0.2074 |

### June 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1062), and lowest for **4 AS hops** (mean loss 0.1062). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 15 | 0.0452 | 0.1062 | [0.0000, 0.1405] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1761), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 96 | 4,882 | 0.1886 | 0.1738 |
| $>5{,}000$ km | 235 | 5,219 | 0.1822 | 0.1761 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0012), and lowest for **4 AS hops** (mean loss 0.0012). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 4 | 1 | 0.0012 | 0.0012 | [0.0012, 0.0012] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1850), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 11 | 4,882 | 0.1988 | 0.1743 |
| $>5{,}000$ km | 12 | 5,219 | 0.1937 | 0.1850 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2130), and lowest for **3 AS hops** (mean loss 0.1775). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 7 | 0.2797 | 0.1775 | [0.0001, 0.3077] |
| 4 | 9 | 0.3076 | 0.2130 | [0.0014, 0.3192] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1506), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 23 | 4,928 | 0.0650 | 0.1045 |
| $>5{,}000$ km | 44 | 5,228 | 0.1172 | 0.1506 |

### September 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1750), and lowest for **4 AS hops** (mean loss 0.1374). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 48 | 0.1991 | 0.1750 | [0.0066, 0.3086] |
| 4 | 62 | 0.0672 | 0.1374 | [0.0005, 0.2717] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1639), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 198 | 4,933 | 0.1615 | 0.1584 |
| $>5{,}000$ km | 231 | 5,219 | 0.1555 | 0.1639 |

### October 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2501), and lowest for **4 AS hops** (mean loss 0.1954). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 64 | 0.2821 | 0.2501 | [0.2234, 0.3250] |
| 4 | 102 | 0.2283 | 0.1954 | [0.0538, 0.2966] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.2102), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 377 | 4,927 | 0.1883 | 0.1865 |
| $>5{,}000$ km | 151 | 5,219 | 0.2289 | 0.2102 |

### November 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2091), and lowest for **4 AS hops** (mean loss 0.1941). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 133 | 0.2290 | 0.2091 | [0.1170, 0.3077] |
| 4 | 196 | 0.2194 | 0.1941 | [0.0843, 0.3006] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1966), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 428 | 4,903 | 0.2128 | 0.1966 |
| $>5{,}000$ km | 443 | 7,522 | 0.1887 | 0.1849 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 143.5$ ms and loss $\geq 0.2766$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 143.5$ ms, loss $\geq 0.2766$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 4 | 109.9 | 11.5 | 0.2766 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 3 | 145.8 | 43.5 | 0.1376 | 0 |

### February 2025

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 141.1$ ms and loss $\geq 0.1939$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 141.1$ ms, loss $\geq 0.1939$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 6 | 108.7 | 18.4 | 0.1947 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 142.0 | 38.2 | 0.1396 | 0 |

### March 2025

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 124.7$ ms and loss $\geq 0.2607$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 124.7$ ms, loss $\geq 0.2607$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 6 | 108.6 | 17.1 | 0.2616 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 125.1 | 48.8 | 0.0989 | 0 |

### April 2025

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 127.1$ ms and loss $\geq 0.2529$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 127.1$ ms, loss $\geq 0.2529$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 6 | 112.3 | 12.1 | 0.2538 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 128.5 | 48.6 | 0.1335 | 0 |

### May 2025

Only 0.0% of schools (0 of 9) are underserved (RTT $\geq 126.5$ ms and loss $\geq 0.1290$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 126.5$ ms, loss $\geq 0.1290$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 126.2 | 57.4 | 0.1147 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 3 | 112.1 | 17.4 | 0.2959 | 0 |

### June 2025

22.2% of schools (2 of 9) are underserved (RTT $\geq 122.9$ ms and loss $\geq 0.1393$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **2** (22.2%)
- Thresholds: RTT $\geq 122.9$ ms, loss $\geq 0.1393$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 122.5 | 55.0 | 0.1276 | 2 |
| [AS46408](https://asrank.caida.org/asns/46408) | 2 | 112.6 | 15.6 | 0.1810 | 0 |
| [AS16509](https://asrank.caida.org/asns/16509) | 1 | 36.3 | 67.5 | 0.0024 | 0 |

### July 2025

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 119.2$ ms and loss $\geq 0.0663$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 119.2$ ms, loss $\geq 0.0663$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 2 | 119.2 | 71.8 | 0.0663 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 1 | 114.7 | 15.8 | 0.0006 | 0 |

### August 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### September 2025

11.1% of schools (1 of 9) are underserved (RTT $\geq 119.6$ ms and loss $\geq 0.1281$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **1** (11.1%)
- Thresholds: RTT $\geq 119.6$ ms, loss $\geq 0.1281$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 117.6 | 27.5 | 0.1246 | 1 |
| [AS16509](https://asrank.caida.org/asns/16509) | 2 | 59.0 | 24.3 | 0.0005 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 1 | 120.2 | 5.4 | 0.0800 | 0 |

### October 2025

14.3% of schools (1 of 7) are underserved (RTT $\geq 120.9$ ms and loss $\geq 0.1257$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **1** (14.3%)
- Thresholds: RTT $\geq 120.9$ ms, loss $\geq 0.1257$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 120.0 | 22.2 | 0.1213 | 1 |
| [AS16509](https://asrank.caida.org/asns/16509) | 1 | 27.2 | 157.2 | 0.0000 | 0 |

### November 2025

28.6% of schools (2 of 7) are underserved (RTT $\geq 122.5$ ms and loss $\geq 0.1397$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **2** (28.6%)
- Thresholds: RTT $\geq 122.5$ ms, loss $\geq 0.1397$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 120.6 | 20.1 | 0.1244 | 2 |
| [AS16509](https://asrank.caida.org/asns/16509) | 1 | 28.7 | 153.4 | 0.0000 | 0 |

### December 2025

16.7% of schools (1 of 6) are underserved (RTT $\geq 120.7$ ms and loss $\geq 0.1281$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **6**
- Underserved (top quartile RTT + loss): **1** (16.7%)
- Thresholds: RTT $\geq 120.7$ ms, loss $\geq 0.1281$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 118.1 | 18.4 | 0.1226 | 1 |

### January 2026

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 123.8$ ms and loss $\geq 0.1353$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 123.8$ ms, loss $\geq 0.1353$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 122.7 | 15.6 | 0.1330 | 0 |
| [AS16509](https://asrank.caida.org/asns/16509) | 1 | 59.0 | 12.2 | 0.0001 | 0 |

### February 2026

Only 0.0% of schools (0 of 8) are underserved (RTT $\geq 120.3$ ms and loss $\geq 0.1452$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **8**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 120.3$ ms, loss $\geq 0.1452$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 119.2 | 12.4 | 0.1319 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 2 | 110.3 | 46.9 | 0.1991 | 0 |

### March 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 112.0$ ms and loss $\geq 0.2839$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 112.0$ ms, loss $\geq 0.2839$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 112.0 | 6.1 | 0.1769 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 5 | 107.5 | 18.9 | 0.2967 | 0 |

### April 2026

15.4% of schools (2 of 13) are underserved (RTT $\geq 111.4$ ms and loss $\geq 0.2723$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **13**
- Underserved (top quartile RTT + loss): **2** (15.4%)
- Thresholds: RTT $\geq 111.4$ ms, loss $\geq 0.2723$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 7 | 111.4 | 18.9 | 0.2723 | 2 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 100.0 | 14.0 | 0.2171 | 0 |

### May 2026

18.2% of schools (2 of 11) are underserved (RTT $\geq 109.8$ ms and loss $\geq 0.2563$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **2** (18.2%)
- Thresholds: RTT $\geq 109.8$ ms, loss $\geq 0.2563$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 107.3 | 4.1 | 0.2007 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 5 | 110.9 | 16.8 | 0.2908 | 2 |

### June 2026

Only 0.0% of schools (0 of 9) are underserved (RTT $\geq 119.8$ ms and loss $\geq 0.2095$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 119.8$ ms, loss $\geq 0.2095$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 118.8 | 16.1 | 0.1895 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 3 | 114.1 | 19.9 | 0.2623 | 0 |

### July 2026

Only 0.0% of schools (0 of 2) are underserved (RTT $\geq 117.4$ ms and loss $\geq 0.1394$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 117.4$ ms, loss $\geq 0.1394$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 2 | 116.5 | 2.5 | 0.1199 | 0 |

### August 2026

Only 0.0% of schools (0 of 5) are underserved (RTT $\geq 119.8$ ms and loss $\geq 0.1658$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 119.8$ ms, loss $\geq 0.1658$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS398901](https://asrank.caida.org/asns/398901) | 4 | 119.0 | 65.2 | 0.0699 | 0 |
| [AS46408](https://asrank.caida.org/asns/46408) | 1 | 107.0 | 16.9 | 0.3076 | 0 |

### September 2026

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 123.3$ ms and loss $\geq 0.2342$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 123.3$ ms, loss $\geq 0.2342$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 6 | 108.3 | 16.1 | 0.2420 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 123.4 | 18.0 | 0.1739 | 0 |

### October 2026

Only 0.0% of schools (0 of 12) are underserved (RTT $\geq 124.4$ ms and loss $\geq 0.2411$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **12**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 124.4$ ms, loss $\geq 0.2411$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 6 | 106.9 | 17.3 | 0.2508 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 124.7 | 17.8 | 0.1923 | 0 |

### November 2026

Only 0.0% of schools (0 of 16) are underserved (RTT $\geq 118.7$ ms and loss $\geq 0.2360$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 118.7$ ms, loss $\geq 0.2360$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 10 | 107.9 | 15.7 | 0.2294 | 0 |
| [AS398901](https://asrank.caida.org/asns/398901) | 6 | 121.2 | 17.0 | 0.1864 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 844 of 871 traceroutes (96.9%) were attributed to a school, covering 19 of 19 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 17 client IPs carry 19 schools: counting IPs *understates* the school count — there are fewer distinct addresses than schools ($0.89\times$), because sharing outweighs address churn here. 6 IPs (35.3%) serve more than one school (up to 9), and 9 schools (47.4%) appear on more than one IP (up to 7). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 17 schools with at least 5 attributed tests, median RTT across schools is 115 ms and 2 (11.8%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.0% of their tests on average, and take a median of 4 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 63% of the variance in school median RTT (log scale; 2 ISPs, 17 schools), leaving 37% unexplained. Most of the gap between schools is therefore explained by *which* ISP they are on, making procurement the lever rather than routing. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Transit countries vs median RTT | $-0.73$ | $9.3\times 10^{-4}$ | 17 | yes |
| Path churn vs median loss | $-0.20$ | $0.444$ | 17 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `190abb01` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 39 | 122 | 16.8 | 0.241 | 0% | — | 3 | yes |
| `4b0fffb7` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 111 | 122 | 16.5 | 0.217 | 0% | — | 3 |  |
| `4411ef7e` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 54 | 122 | 16.0 | 0.250 | 0% | — | 3 | yes |
| `03799e3e` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 68 | 120 | 16.2 | 0.210 | 0% | — | 3 |  |
| `f5cc8cc6` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 68 | 119 | 63.6 | 0.094 | 0% | — | 3 |  |
| `8d09f6a9` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 65 | 117 | 53.7 | 0.118 | 0% | — | 3 |  |
| `07a55778` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS46408](https://asrank.caida.org/asns/46408)) | Kingstown-Saint George-VC | 9 | 117 | 20.7 | 0.321 | 0% | — | 3 |  |
| `58c2e643` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 99 | 116 | 16.1 | 0.213 | 0% | — | 3 |  |
| `258b42fd` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 18 | 115 | 61.5 | 0.098 | 0% | — | 3 |  |
| `f1e58fac` | Columbus Communication St. Vincent and the Grenadines Ltd. ([AS398901](https://asrank.caida.org/asns/398901)) | Kingstown-Saint George-VC | 9 | 114 | 101.0 | 0.101 | 0% | — | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Columbus Communication St. Vincent and the Grenadines Ltd. | [AS398901](https://asrank.caida.org/asns/398901) | 10 | 118 | 6 | 0% ± 0% | 2 |
| Columbus Communication St. Vincent and the Grenadines Ltd. | [AS46408](https://asrank.caida.org/asns/46408) | 7 | 108 | 4 | 0% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 259 of 844 attributed tests (30.7%) reported a Wi-Fi link, across 9 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.04 km from the school GIGA has registered, but 0 km at the 90th percentile and 2 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 7 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ac | 6 | 86% |
| Generation | 802.11ax | 1 | 14% |
| Band | 5 GHz | 7 | 100% |
| Security | WPA2 | 6 | 86% |
| Security | Open | 1 | 14% |

1 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 173 Mb/s against a median measured 15.0 Mb/s — a ratio of 0.06. Only 0.0% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 5 GHz | 7 | 14.9 | 173 | -52 | 108 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11ac | 6 | 15.0 | 160 | 108 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **69.6 ms** between the best hour (14:00, 106.1 ms) and the worst (17:00, 175.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (37 tests); quietest: 17:00 (1)
- Median RTT: best at 14:00 (106.1 ms), worst at 17:00 (175.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 13 | 105.7 | 29.3 | 0.2786 |
| Tuesday | 35 | 111.3 | 20.8 | 0.2569 |
| Wednesday | 34 | 114.9 | 21.3 | 0.0940 |
| Thursday | 24 | 112.8 | 42.3 | 0.1906 |
| Friday | 22 | 106.8 | 38.6 | 0.1815 |

- Tests/day: mean=13, min=4, max=26
- IPs/day: mean=4

### February 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **40.6 ms** between the best hour (10:00, 105.2 ms) and the worst (19:00, 145.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (130 tests); quietest: 19:00 (1)
- Median RTT: best at 10:00 (105.2 ms), worst at 19:00 (145.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 134 | 110.2 | 20.6 | 0.1746 |
| Tuesday | 101 | 110.5 | 20.8 | 0.2077 |
| Wednesday | 157 | 110.5 | 21.2 | 0.1741 |
| Thursday | 131 | 110.1 | 35.2 | 0.1563 |
| Friday | 71 | 107.1 | 21.3 | 0.2087 |
| Saturday | 4 | 139.4 | 34.3 | 0.0000 |

- Tests/day: mean=23, min=1, max=46
- IPs/day: mean=4

### March 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **22.3 ms** between the best hour (20:00, 101.1 ms) and the worst (17:00, 123.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (131 tests); quietest: 01:00 (1)
- Median RTT: best at 20:00 (101.1 ms), worst at 17:00 (123.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 140 | 113.1 | 20.0 | 0.1902 |
| Tuesday | 138 | 114.5 | 20.0 | 0.1477 |
| Wednesday | 132 | 110.8 | 19.5 | 0.1627 |
| Thursday | 121 | 111.1 | 19.9 | 0.2069 |
| Friday | 73 | 108.0 | 18.7 | 0.2345 |
| Saturday | 38 | 110.1 | 19.8 | 0.2289 |
| Sunday | 48 | 111.3 | 19.4 | 0.2726 |

- Tests/day: mean=22, min=4, max=52
- IPs/day: mean=4

### April 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **45.8 ms** between the best hour (01:00, 104.7 ms) and the worst (17:00, 150.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (59 tests); quietest: 01:00 (2)
- Median RTT: best at 01:00 (104.7 ms), worst at 17:00 (150.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 52 | 115.0 | 19.9 | 0.1142 |
| Tuesday | 69 | 119.7 | 21.6 | 0.1564 |
| Wednesday | 88 | 119.0 | 28.4 | 0.1518 |
| Thursday | 60 | 116.6 | 26.2 | 0.1420 |
| Friday | 24 | 135.3 | 43.9 | 0.1140 |
| Saturday | 2 | 131.0 | 0.7 | 0.0000 |

- Tests/day: mean=20, min=2, max=48
- IPs/day: mean=4

### May 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **23.7 ms** between the best hour (18:00, 102.1 ms) and the worst (12:00, 125.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (161 tests); quietest: 01:00 (2)
- Median RTT: best at 18:00 (102.1 ms), worst at 12:00 (125.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 173 | 123.9 | 29.3 | 0.1291 |
| Tuesday | 156 | 124.2 | 48.3 | 0.1363 |
| Wednesday | 107 | 120.3 | 37.8 | 0.1229 |
| Thursday | 116 | 121.9 | 56.1 | 0.1193 |
| Friday | 149 | 120.5 | 26.9 | 0.1346 |
| Saturday | 43 | 120.2 | 53.0 | 0.1616 |
| Sunday | 43 | 119.9 | 53.8 | 0.1482 |

- Tests/day: mean=27, min=2, max=64
- IPs/day: mean=4

### June 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **124.4 ms** between the best hour (05:00, 8.1 ms) and the worst (22:00, 132.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (107 tests); quietest: 02:00 (4)
- Median RTT: best at 05:00 (8.1 ms), worst at 22:00 (132.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 60 | 123.5 | 50.3 | 0.0820 |
| Tuesday | 181 | 120.6 | 45.5 | 0.0988 |
| Wednesday | 89 | 122.7 | 41.5 | 0.1077 |
| Thursday | 97 | 121.0 | 39.6 | 0.1051 |
| Friday | 93 | 117.4 | 68.4 | 0.0508 |
| Saturday | 32 | 8.2 | 595.6 | 0.0021 |
| Sunday | 16 | 56.8 | 34.7 | 0.0000 |

- Tests/day: mean=20, min=1, max=78
- IPs/day: mean=3

### July 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (6.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (13 tests); quietest: 15:00 (1)
- Median RTT: best at 15:00 (114.2 ms), worst at 07:00 (120.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 18 | 118.4 | 15.8 | 0.0006 |
| Tuesday | 4 | 119.7 | 67.9 | 0.0857 |
| Wednesday | 10 | 115.9 | 15.7 | 0.0056 |
| Thursday | 4 | 109.5 | 92.8 | 0.0032 |
| Friday | 16 | 114.7 | 23.2 | 0.0025 |

- Tests/day: mean=5, min=2, max=12
- IPs/day: mean=2

### August 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._


### September 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **193.7 ms** between the best hour (17:00, 37.0 ms) and the worst (00:00, 230.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (20 tests); quietest: 00:00 (1)
- Median RTT: best at 17:00 (37.0 ms), worst at 00:00 (230.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 17 | 123.3 | 20.7 | 0.1211 |
| Tuesday | 21 | 113.0 | 20.6 | 0.1302 |
| Wednesday | 21 | 108.6 | 21.1 | 0.0514 |
| Thursday | 23 | 112.8 | 20.8 | 0.0856 |
| Friday | 20 | 118.8 | 39.2 | 0.1214 |
| Saturday | 6 | 57.5 | 26.6 | 0.0010 |
| Sunday | 2 | 114.2 | 84.2 | 0.0000 |

- Tests/day: mean=5, min=1, max=10
- IPs/day: mean=2

### October 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **107.2 ms** between the best hour (05:00, 25.1 ms) and the worst (00:00, 132.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (26 tests); quietest: 00:00 (1)
- Median RTT: best at 05:00 (25.1 ms), worst at 00:00 (132.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 21 | 122.5 | 13.4 | 0.1348 |
| Tuesday | 30 | 114.5 | 27.2 | 0.0777 |
| Wednesday | 19 | 114.9 | 26.0 | 0.0938 |
| Thursday | 35 | 119.4 | 27.2 | 0.1266 |
| Friday | 34 | 117.1 | 26.0 | 0.1151 |
| Saturday | 5 | 83.6 | 92.4 | 0.0000 |
| Sunday | 9 | 68.6 | 82.0 | 0.0000 |

- Tests/day: mean=6, min=1, max=12
- IPs/day: mean=3

### November 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **243.2 ms** between the best hour (19:00, 27.0 ms) and the worst (01:00, 270.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (25 tests); quietest: 00:00 (1)
- Median RTT: best at 19:00 (27.0 ms), worst at 01:00 (270.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 31 | 119.6 | 8.6 | 0.1088 |
| Tuesday | 28 | 119.4 | 24.6 | 0.1168 |
| Wednesday | 8 | 70.2 | 66.9 | 0.0502 |
| Thursday | 11 | 119.2 | 8.5 | 0.1246 |
| Friday | 9 | 117.3 | 38.8 | 0.1613 |
| Saturday | 3 | 60.2 | 11.6 | 0.0001 |
| Sunday | 5 | 26.8 | 290.1 | 0.0000 |

- Tests/day: mean=5, min=1, max=14
- IPs/day: mean=2

### December 2025

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (12.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (20 tests); quietest: 17:00 (1)
- Median RTT: best at 12:00 (113.4 ms), worst at 19:00 (126.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 18 | 118.8 | 10.6 | 0.1226 |
| Tuesday | 16 | 118.9 | 18.7 | 0.1226 |
| Wednesday | 14 | 120.2 | 31.5 | 0.1335 |
| Thursday | 13 | 114.6 | 11.5 | 0.1398 |
| Sunday | 3 | 121.8 | 78.3 | 0.0455 |

- Tests/day: mean=5, min=2, max=9
- IPs/day: mean=2

### January 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **144.1 ms** between the best hour (17:00, 59.0 ms) and the worst (18:00, 203.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (26 tests); quietest: 00:00 (1)
- Median RTT: best at 17:00 (59.0 ms), worst at 18:00 (203.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 21 | 120.9 | 15.3 | 0.1283 |
| Tuesday | 26 | 118.6 | 16.8 | 0.1264 |
| Wednesday | 29 | 122.4 | 15.9 | 0.1579 |
| Thursday | 28 | 122.8 | 10.5 | 0.1272 |
| Friday | 27 | 124.0 | 27.8 | 0.1309 |

- Tests/day: mean=6, min=1, max=13
- IPs/day: mean=3

### February 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (13.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (39 tests); quietest: 17:00 (2)
- Median RTT: best at 16:00 (113.7 ms), worst at 19:00 (127.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 37 | 115.7 | 18.0 | 0.1483 |
| Tuesday | 49 | 117.7 | 14.7 | 0.1267 |
| Wednesday | 42 | 119.4 | 14.6 | 0.1495 |
| Thursday | 42 | 118.6 | 15.7 | 0.1292 |
| Friday | 31 | 118.8 | 19.3 | 0.1502 |
| Saturday | 9 | 124.6 | 73.2 | 0.0680 |

- Tests/day: mean=10, min=2, max=25
- IPs/day: mean=3

### March 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (14.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (110 tests); quietest: 02:00 (1)
- Median RTT: best at 17:00 (105.4 ms), worst at 07:00 (120.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 141 | 109.3 | 4.6 | 0.1543 |
| Tuesday | 167 | 111.7 | 11.2 | 0.1548 |
| Wednesday | 98 | 110.4 | 10.6 | 0.1741 |
| Thursday | 95 | 109.3 | 2.0 | 0.2621 |
| Friday | 76 | 109.3 | 14.2 | 0.2552 |
| Saturday | 14 | 106.6 | 18.2 | 0.2019 |
| Sunday | 16 | 117.2 | 19.2 | 0.1637 |

- Tests/day: mean=19, min=1, max=56
- IPs/day: mean=5

### April 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (17.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (51 tests); quietest: 03:00 (1)
- Median RTT: best at 07:00 (94.8 ms), worst at 23:00 (112.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 77 | 104.8 | 17.2 | 0.2093 |
| Tuesday | 79 | 104.3 | 17.4 | 0.2439 |
| Wednesday | 62 | 103.9 | 17.8 | 0.2112 |
| Thursday | 81 | 105.7 | 16.2 | 0.1955 |
| Friday | 14 | 107.5 | 19.1 | 0.3047 |
| Saturday | 29 | 99.8 | 16.9 | 0.2441 |
| Sunday | 21 | 107.0 | 19.0 | 0.2654 |

- Tests/day: mean=16, min=1, max=34
- IPs/day: mean=5

### May 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (7.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (109 tests); quietest: 01:00 (1)
- Median RTT: best at 13:00 (106.6 ms), worst at 07:00 (113.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 95 | 108.1 | 10.7 | 0.1893 |
| Tuesday | 96 | 108.8 | 7.8 | 0.2202 |
| Wednesday | 93 | 108.7 | 11.5 | 0.2032 |
| Thursday | 84 | 110.4 | 15.3 | 0.1970 |
| Friday | 121 | 106.8 | 8.1 | 0.2059 |
| Saturday | 21 | 110.0 | 17.6 | 0.1836 |
| Sunday | 13 | 112.8 | 18.8 | 0.2280 |

- Tests/day: mean=18, min=1, max=34
- IPs/day: mean=5

### June 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **21.2 ms** between the best hour (07:00, 111.3 ms) and the worst (17:00, 132.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (53 tests); quietest: 19:00 (1)
- Median RTT: best at 07:00 (111.3 ms), worst at 17:00 (132.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 74 | 112.5 | 10.4 | 0.2112 |
| Tuesday | 64 | 119.1 | 16.4 | 0.1929 |
| Wednesday | 62 | 117.3 | 17.3 | 0.1990 |
| Thursday | 45 | 119.7 | 15.8 | 0.1961 |
| Friday | 59 | 115.7 | 20.6 | 0.1615 |
| Saturday | 18 | 124.7 | 73.6 | 0.0700 |
| Sunday | 9 | 125.3 | 78.2 | 0.0352 |

- Tests/day: mean=12, min=2, max=23
- IPs/day: mean=4

### July 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **116.6 ms** between the best hour (18:00, 104.5 ms) and the worst (13:00, 221.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (7 tests); quietest: 09:00 (1)
- Median RTT: best at 18:00 (104.5 ms), worst at 13:00 (221.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Tuesday | 1 | 115.7 | 0.7 | 0.0000 |
| Wednesday | 10 | 126.6 | 5.9 | 0.1729 |
| Thursday | 6 | 123.1 | 16.5 | 0.2696 |
| Friday | 6 | 121.8 | 15.9 | 0.2443 |

- Tests/day: mean=3, min=1, max=8
- IPs/day: mean=2

### August 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **21.6 ms** between the best hour (08:00, 102.9 ms) and the worst (14:00, 124.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (13 tests); quietest: 08:00 (1)
- Median RTT: best at 08:00 (102.9 ms), worst at 14:00 (124.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 21 | 113.3 | 16.1 | 0.0681 |
| Tuesday | 12 | 109.1 | 20.5 | 0.1869 |
| Wednesday | 9 | 106.5 | 19.0 | 0.1517 |
| Thursday | 7 | 113.4 | 64.1 | 0.1093 |
| Friday | 9 | 113.0 | 21.1 | 0.2231 |
| Saturday | 5 | 126.1 | 68.5 | 0.0784 |
| Sunday | 4 | 124.3 | 78.0 | 0.0443 |

- Tests/day: mean=5, min=1, max=10
- IPs/day: mean=2

### September 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

RTT variation across the day is modest (10.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (78 tests); quietest: 02:00 (1)
- Median RTT: best at 14:00 (112.3 ms), worst at 07:00 (122.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 62 | 114.1 | 26.3 | 0.1256 |
| Tuesday | 105 | 114.5 | 17.2 | 0.1660 |
| Wednesday | 102 | 113.3 | 17.9 | 0.2076 |
| Thursday | 82 | 113.2 | 17.6 | 0.1700 |
| Friday | 55 | 112.8 | 18.0 | 0.1143 |
| Saturday | 15 | 111.0 | 19.1 | 0.1456 |
| Sunday | 8 | 118.0 | 40.1 | 0.0245 |

- Tests/day: mean=16, min=2, max=29
- IPs/day: mean=5

### October 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **20.6 ms** between the best hour (05:00, 103.3 ms) and the worst (17:00, 123.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (76 tests); quietest: 01:00 (1)
- Median RTT: best at 05:00 (103.3 ms), worst at 17:00 (123.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 70 | 114.8 | 16.7 | 0.1966 |
| Tuesday | 64 | 127.0 | 16.1 | 0.2139 |
| Wednesday | 86 | 112.0 | 18.1 | 0.1719 |
| Thursday | 106 | 111.1 | 17.7 | 0.1998 |
| Friday | 110 | 114.4 | 18.2 | 0.1830 |
| Saturday | 53 | 112.9 | 18.3 | 0.2289 |
| Sunday | 39 | 114.9 | 17.1 | 0.2456 |

- Tests/day: mean=18, min=1, max=39
- IPs/day: mean=6

### November 2026

_Day-of-week and hour-of-day are in local time (America/St_Vincent)._

There is a pronounced diurnal RTT swing of **85.0 ms** between the best hour (12:00, 110.8 ms) and the worst (04:00, 195.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (126 tests); quietest: 03:00 (1)
- Median RTT: best at 12:00 (110.8 ms), worst at 04:00 (195.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 160 | 114.8 | 17.2 | 0.1710 |
| Tuesday | 161 | 112.8 | 16.2 | 0.2129 |
| Wednesday | 138 | 112.8 | 17.2 | 0.1702 |
| Thursday | 132 | 114.0 | 16.7 | 0.1864 |
| Friday | 146 | 111.3 | 17.8 | 0.2129 |
| Saturday | 65 | 116.0 | 17.4 | 0.2453 |
| Sunday | 69 | 114.8 | 16.8 | 0.2382 |

- Tests/day: mean=29, min=8, max=56
- IPs/day: mean=7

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
| bog02 | 0.0% | 63 |
| bog05 | 0.0% | 65 |

The median detour ratio $\rho = 4.03$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.42, median=4.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.13 | 4.44 | 63 |
| bog05 | 3.76 | 4.03 | 65 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 11
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 40 / 128 measurements have a reverse traceroute (31.2%)

### February 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 287 |
| bog05 | 0.0% | 311 |

The median detour ratio $\rho = 4.11$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.27, median=4.11
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.82 | 4.12 | 287 |
| bog05 | 3.77 | 4.03 | 311 |

Path stability is moderate: 66.7% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 24
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 66.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 156 / 598 measurements have a reverse traceroute (26.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.5, reverse: 3.5

### March 2025

Reachability is low at 1.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 303 |
| bog05 | 0.0% | 370 |
| bvb1916 | 76.5% | 17 |

The median detour ratio $\rho = 3.46$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.91, median=3.46
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.02 | 3.48 | 303 |
| bog05 | 3.43 | 3.08 | 370 |
| bvb1916 | 12.62 | 12.07 | 17 |

Path stability is high: 96.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 25
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 111 / 690 measurements have a reverse traceroute (16.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.4, reverse: 3.4

### April 2025

Reachability is low at 1.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 1.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 140 |
| bog05 | 0.0% | 151 |
| bvb1916 | 100.0% | 4 |

The median detour ratio $\rho = 3.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.53, median=3.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 5.51 | 3.49 | 140 |
| bog05 | 3.35 | 2.87 | 151 |
| bvb1916 | 14.25 | 14.32 | 4 |

Path stability is high: 95.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 22
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 20 / 295 measurements have a reverse traceroute (6.8%)

### May 2025

Reachability is low at 0.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 409 |
| bog05 | 0.0% | 360 |
| bvb1916 | 5.6% | 18 |

The median detour ratio $\rho = 3.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.22, median=3.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.61 | 3.49 | 409 |
| bog05 | 3.29 | 2.87 | 360 |
| bvb1916 | 12.36 | 11.23 | 18 |

Path stability is high: 90.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 22
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 90.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 39 / 787 measurements have a reverse traceroute (5.0%)

### June 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 181 |
| bog05 | 0.0% | 187 |
| bvb1916 | 0.0% | 5 |
| mia02 | 0.0% | 53 |
| mia04 | 0.0% | 47 |
| mia05 | 0.0% | 95 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.50, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 5.14 | 2.88 | 181 |
| bog05 | 4.29 | 4.81 | 187 |
| bvb1916 | 11.37 | 11.05 | 5 |
| mia02 | 1.00 | 1.00 | 53 |
| mia04 | 1.00 | 1.00 | 47 |
| mia05 | 1.00 | 1.00 | 95 |

Path stability is high: 90.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 20
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 9 / 568 measurements have a reverse traceroute (1.6%)

### July 2025

Reachability is low at 3.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 3.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 27 |
| bog05 | 0.0% | 23 |
| bvb1916 | 100.0% | 2 |

The median detour ratio $\rho = 10.32$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.39, median=10.32
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 10.44 | 10.52 | 27 |
| bog05 | 3.42 | 3.55 | 23 |
| bvb1916 | 11.83 | 11.83 | 2 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 23 / 52 measurements have a reverse traceroute (44.2%)

### August 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 0.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 30 |
| bog05 | 0.0% | 43 |
| bvb1916 | 11.1% | 9 |
| mia04 | 0.0% | 8 |
| mia05 | 0.0% | 20 |

The median detour ratio $\rho = 4.54$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.56, median=4.54
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 5.87 | 2.88 | 30 |
| bog05 | 4.60 | 4.54 | 43 |
| bvb1916 | 11.00 | 10.97 | 9 |
| mia04 | 1.03 | 1.03 | 8 |
| mia05 | 1.00 | 1.00 | 20 |

Path stability is moderate: 66.7% of flows use a single AS path, with an average of 1.33 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 15
- Mean distinct AS paths per flow: 1.33
- Flows with a single stable path: 66.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 110 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 52 |
| bog05 | 0.0% | 62 |
| bvb1916 | 0.0% | 5 |
| mia04 | 0.0% | 17 |
| mia05 | 0.0% | 17 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 11.59$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=11.59, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 8.07 | 10.33 | 52 |
| bog05 | 2.93 | 2.87 | 62 |
| bvb1916 | 11.01 | 10.97 | 5 |
| mia04 | 1.03 | 1.03 | 17 |
| mia05 | 64.64 | 1.00 | 17 |

Path stability is high: 93.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 15
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2 / 153 measurements have a reverse traceroute (1.3%)

### November 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 40 |
| bog05 | 0.0% | 28 |
| mia04 | 0.0% | 15 |
| mia05 | 0.0% | 12 |

The median detour ratio $\rho = 2.87$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.39$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.39, median=2.87
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 7.72 | 10.33 | 40 |
| bog05 | 2.87 | 2.87 | 28 |
| mia04 | 1.03 | 1.03 | 15 |
| mia05 | 1.00 | 1.00 | 12 |

Path stability is moderate: 61.5% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 13
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 61.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 95 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 26 |
| bog05 | 0.0% | 37 |
| bvb1916 | 0.0% | 1 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.35$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.35, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 8.63 | 10.33 | 26 |
| bog05 | 2.87 | 2.87 | 37 |
| bvb1916 | 11.83 | 11.83 | 1 |

Path stability is moderate: 63.6% of flows use a single AS path, with an average of 1.36 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 11
- Mean distinct AS paths per flow: 1.36
- Flows with a single stable path: 63.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1 / 64 measurements have a reverse traceroute (1.6%)

### January 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 56 |
| bog05 | 0.0% | 62 |
| bvb1916 | 0.0% | 8 |
| mia04 | 0.0% | 3 |
| mia05 | 0.0% | 2 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.87, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.97 | 2.90 | 56 |
| bog05 | 2.87 | 2.87 | 62 |
| bvb1916 | 12.71 | 13.51 | 8 |
| mia04 | 1.03 | 1.03 | 3 |
| mia05 | 1.00 | 1.00 | 2 |

Path stability is high: 92.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 13
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 131 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 2.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 2.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 101 |
| bog05 | 0.0% | 93 |
| bvb1916 | 31.2% | 16 |

The median detour ratio $\rho = 2.90$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.60, median=2.90
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.85 | 2.90 | 101 |
| bog05 | 2.89 | 2.87 | 93 |
| bvb1916 | 12.40 | 12.27 | 16 |

Path stability is moderate: 78.9% of flows use a single AS path, with an average of 1.21 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 19
- Mean distinct AS paths per flow: 1.21
- Flows with a single stable path: 78.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 210 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 2.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 2.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 1.8% | 329 |
| bog05 | 1.1% | 265 |
| bvb1916 | 38.5% | 13 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.98, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.71 | 2.90 | 329 |
| bog05 | 2.89 | 2.87 | 265 |
| bvb1916 | 11.82 | 10.99 | 13 |

Path stability is moderate: 54.5% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 22
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 54.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 607 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 3.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 3.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 1.1% | 184 |
| bog05 | 1.8% | 164 |
| bvb1916 | 46.7% | 15 |

The median detour ratio $\rho = 2.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.32, median=2.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.99 | 2.89 | 184 |
| bog05 | 2.92 | 2.87 | 164 |
| bvb1916 | 11.78 | 11.20 | 15 |

Path stability is high: 92.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 26
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 46 / 363 measurements have a reverse traceroute (12.7%)

### May 2026

Reachability is low at 4.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 4.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 227 |
| bog05 | 0.0% | 253 |
| bvb1916 | 51.2% | 43 |

The median detour ratio $\rho = 3.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.71, median=3.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.00 | 2.94 | 227 |
| bog05 | 3.01 | 3.07 | 253 |
| bvb1916 | 11.56 | 11.26 | 43 |

Path stability is low: only 44.8% of flows consistently use the same AS path, averaging 1.79 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 29
- Mean distinct AS paths per flow: 1.79
- Flows with a single stable path: 44.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 46 / 523 measurements have a reverse traceroute (8.8%)

### June 2026

Reachability is low at 4.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 4.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 85 |
| bog05 | 0.0% | 206 |
| bvb1916 | 37.5% | 40 |

The median detour ratio $\rho = 3.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.02, median=3.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.97 | 2.90 | 85 |
| bog05 | 3.03 | 3.07 | 206 |
| bvb1916 | 11.41 | 11.26 | 40 |

Path stability is low: only 33.3% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 24
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 33.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 26 / 331 measurements have a reverse traceroute (7.9%)

### July 2026

Reachability is low at 4.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 4.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 0.0% | 3 |
| bog05 | 0.0% | 19 |
| bvb1916 | 100.0% | 1 |

The median detour ratio $\rho = 3.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.33, median=3.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.96 | 2.89 | 3 |
| bog05 | 2.97 | 3.07 | 19 |
| bvb1916 | 11.26 | 11.26 | 1 |

Path stability is moderate: 75.0% of flows use a single AS path, with an average of 1.25 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 75.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 23 measurements have a reverse traceroute (13.0%)

### August 2026

Reachability is low at 23.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 23.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 32.1% | 28 |
| bog05 | 17.9% | 39 |

The median detour ratio $\rho = 3.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.02, median=3.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.96 | 2.90 | 28 |
| bog05 | 3.06 | 3.07 | 39 |

Path stability is moderate: 66.7% of flows use a single AS path, with an average of 1.33 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 9
- Mean distinct AS paths per flow: 1.33
- Flows with a single stable path: 66.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 12 / 67 measurements have a reverse traceroute (17.9%)

### September 2026

Reachability is low at 25.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 25.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 30.1% | 173 |
| bog05 | 21.2% | 217 |
| bvb1916 | 27.0% | 37 |
| dfw08 | 100.0% | 1 |
| dfw396982 | 100.0% | 1 |

The median detour ratio $\rho = 2.94$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.61, median=2.94
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.96 | 2.90 | 173 |
| bog05 | 2.99 | 3.07 | 217 |
| bvb1916 | 10.24 | 11.08 | 37 |
| dfw08 | 3.89 | 3.89 | 1 |
| dfw396982 | 4.19 | 4.19 | 1 |

Path stability is low: only 43.3% of flows consistently use the same AS path, averaging 1.73 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 30
- Mean distinct AS paths per flow: 1.73
- Flows with a single stable path: 43.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 90 / 429 measurements have a reverse traceroute (21.0%)

### October 2026

Reachability is low at 31.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 31.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 32.8% | 259 |
| bog05 | 27.0% | 237 |
| bvb1916 | 53.1% | 32 |

The median detour ratio $\rho = 2.90$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.41, median=2.90
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.95 | 2.90 | 259 |
| bog05 | 2.88 | 2.89 | 237 |
| bvb1916 | 10.97 | 10.87 | 32 |

Path stability is moderate: 53.3% of flows use a single AS path, with an average of 1.53 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 30
- Mean distinct AS paths per flow: 1.53
- Flows with a single stable path: 53.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 127 / 528 measurements have a reverse traceroute (24.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.6

### November 2026

Reachability is low at 37.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 37.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 42.3% | 385 |
| bog05 | 32.6% | 408 |
| bvb1916 | 42.3% | 78 |

The median detour ratio $\rho = 2.95$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.94, median=2.95
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.54 | 3.00 | 385 |
| bog05 | 3.34 | 2.88 | 408 |
| bvb1916 | 9.06 | 10.72 | 78 |

Path stability is moderate: 71.8% of flows use a single AS path, with an average of 1.28 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 39
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 71.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 216 / 871 measurements have a reverse traceroute (24.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.6

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS23520**, adding a mean of **43.3 ms** per traceroute (40.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 43.3 | 55.0 | 40.4% | 91 |
| [AS6762](https://asrank.caida.org/asns/6762) | 104.4 | 110.0 | 90.6% | 65 |
| [AS12956](https://asrank.caida.org/asns/12956) | 73.8 | 82.6 | 64.7% | 63 |
| [AS3257](https://asrank.caida.org/asns/3257) | 28.2 | 33.8 | 19.6% | 32 |
| [AS174](https://asrank.caida.org/asns/174) | 0.5 | 0.0 | 0.5% | 24 |
| [AS6830](https://asrank.caida.org/asns/6830) | 0.2 | 0.0 | 0.2% | 15 |

By country, **US** contributes the most to RTT with a mean of 14.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.9 | 1.1 | 419 |
| CO | 35.2 | 38.0 | 270 |
| ES | 0.4 | 0.0 | 32 |
| PR | 20.0 | 17.4 | 28 |

### February 2025

The single largest RTT contributor is **AS23520**, adding a mean of **42.5 ms** per traceroute (39.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 42.5 | 33.1 | 39.9% | 453 |
| [AS6762](https://asrank.caida.org/asns/6762) | 103.7 | 105.8 | 88.7% | 311 |
| [AS12956](https://asrank.caida.org/asns/12956) | 61.6 | 56.1 | 56.5% | 287 |
| [AS1299](https://asrank.caida.org/asns/1299) | 13.8 | 3.2 | 13.2% | 150 |
| [AS3257](https://asrank.caida.org/asns/3257) | 18.4 | 2.3 | 13.4% | 124 |
| [AS6830](https://asrank.caida.org/asns/6830) | 0.7 | 0.0 | 0.7% | 38 |
| [AS6461](https://asrank.caida.org/asns/6461) | 17.7 | 6.6 | 11.9% | 21 |
| [AS174](https://asrank.caida.org/asns/174) | 0.0 | 0.0 | 0.0% | 10 |

By country, **US** contributes the most to RTT with a mean of 11.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.5 | 0.8 | 2,180 |
| CO | 32.2 | 18.4 | 1,432 |
| PR | 17.6 | 14.8 | 158 |
| ES | 0.5 | 0.0 | 56 |

### March 2025

The single largest RTT contributor is **AS23520**, adding a mean of **38.2 ms** per traceroute (35.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 38.2 | 30.9 | 35.0% | 510 |
| [AS6762](https://asrank.caida.org/asns/6762) | 101.0 | 100.9 | 88.6% | 370 |
| [AS12956](https://asrank.caida.org/asns/12956) | 64.6 | 56.9 | 59.5% | 303 |
| [AS1299](https://asrank.caida.org/asns/1299) | 15.9 | 22.2 | 15.3% | 223 |
| [AS3257](https://asrank.caida.org/asns/3257) | 12.3 | 0.8 | 10.0% | 173 |
| [AS1916](https://asrank.caida.org/asns/1916) | 4.2 | 0.3 | 1.6% | 17 |
| [AS174](https://asrank.caida.org/asns/174) | 5.5 | 5.4 | 3.1% | 13 |
| [AS46408](https://asrank.caida.org/asns/46408) | 30.4 | 16.4 | 16.9% | 13 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.2 | 0.2 | 0.1% | 4 |
| [AS6461](https://asrank.caida.org/asns/6461) | 5.6 | 6.6 | 2.3% | 4 |

By country, **US** contributes the most to RTT with a mean of 12.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.0 | 1.1 | 2,391 |
| CO | 31.9 | 19.2 | 1,539 |
| CW | 20.0 | 15.5 | 192 |
| BR | 28.5 | 13.2 | 86 |
| PR | 14.9 | 14.9 | 46 |
| ES | 0.2 | 0.0 | 23 |
| VC | 30.4 | 16.4 | 13 |
| us | 0.2 | 0.2 | 4 |

### April 2025

The single largest RTT contributor is **AS3257**, adding a mean of **4.1 ms** per traceroute (3.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 4.1 | 1.3 | 3.3% | 160 |
| [AS6762](https://asrank.caida.org/asns/6762) | 94.7 | 96.1 | 78.6% | 151 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.3 | 55.6 | 51.5% | 140 |
| [AS23520](https://asrank.caida.org/asns/23520) | 44.2 | 35.0 | 39.6% | 134 |
| [AS1299](https://asrank.caida.org/asns/1299) | 14.4 | 16.7 | 13.8% | 55 |
| [AS174](https://asrank.caida.org/asns/174) | 8.0 | 7.6 | 4.1% | 4 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.3 | 0.3 | 0.2% | 4 |
| [AS46408](https://asrank.caida.org/asns/46408) | 13.0 | 13.5 | 6.9% | 4 |

By country, **US** contributes the most to RTT with a mean of 7.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 7.8 | 0.3 | 1,001 |
| CO | 35.0 | 51.7 | 582 |
| CL | 2.3 | 0.3 | 68 |
| CW | 28.5 | 16.0 | 62 |
| BR | 22.9 | 13.6 | 31 |
| ES | 0.5 | 0.0 | 14 |
| VC | 13.0 | 13.5 | 4 |

### May 2025

The single largest RTT contributor is **AS3257**, adding a mean of **4.3 ms** per traceroute (3.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 4.3 | 1.4 | 3.5% | 538 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.6 | 56.1 | 51.1% | 409 |
| [AS6762](https://asrank.caida.org/asns/6762) | 87.0 | 75.1 | 70.8% | 360 |
| [AS23520](https://asrank.caida.org/asns/23520) | 46.2 | 36.7 | 42.4% | 229 |
| [AS1299](https://asrank.caida.org/asns/1299) | 22.6 | 23.5 | 22.3% | 69 |
| [AS174](https://asrank.caida.org/asns/174) | 0.7 | 0.1 | 0.6% | 52 |
| [AS1916](https://asrank.caida.org/asns/1916) | 12.1 | 0.4 | 3.5% | 18 |
| [AS6461](https://asrank.caida.org/asns/6461) | 7.4 | 3.1 | 2.5% | 17 |
| [AS2914](https://asrank.caida.org/asns/2914) | 4.9 | 0.4 | 2.0% | 17 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.7 | 0.0 | 0.3% | 17 |

By country, **US** contributes the most to RTT with a mean of 6.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 6.1 | 0.2 | 2,715 |
| CO | 35.5 | 52.7 | 1,418 |
| CL | 4.4 | 2.2 | 154 |
| BR | 28.2 | 14.1 | 135 |
| CW | 19.2 | 14.7 | 100 |
| ES | 0.3 | 0.0 | 68 |
| CH | 12.5 | 13.6 | 39 |
| us | 4.9 | 0.4 | 17 |

### June 2025

The single largest RTT contributor is **AS3257**, adding a mean of **10.0 ms** per traceroute (10.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 10.0 | 1.4 | 10.6% | 350 |
| [AS6762](https://asrank.caida.org/asns/6762) | 90.3 | 66.7 | 73.4% | 187 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.1 | 54.9 | 47.8% | 181 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.9 | 0.4 | 6.7% | 104 |
| [AS174](https://asrank.caida.org/asns/174) | 3.6 | 1.0 | 35.5% | 70 |
| [AS23520](https://asrank.caida.org/asns/23520) | 47.8 | 57.6 | 42.8% | 61 |
| [AS1299](https://asrank.caida.org/asns/1299) | 21.9 | 23.3 | 20.5% | 11 |
| [AS1916](https://asrank.caida.org/asns/1916) | 0.3 | 0.3 | 0.1% | 5 |
| [AS40786](https://asrank.caida.org/asns/40786) | 1.7 | 0.0 | 0.8% | 5 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.0 | 0.0 | 0.0% | 4 |

By country, **US** contributes the most to RTT with a mean of 13.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.4 | 0.5 | 1,737 |
| CO | 29.6 | 52.4 | 334 |
| ES | 0.2 | 0.0 | 53 |
| CW | 19.3 | 17.4 | 40 |
| BR | 25.7 | 15.6 | 32 |
| PR | 14.2 | 15.8 | 21 |
| us | 0.0 | 0.0 | 4 |

### July 2025

The single largest RTT contributor is **AS23520**, adding a mean of **41.2 ms** per traceroute (35.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 41.2 | 25.4 | 35.0% | 39 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.9 | 54.4 | 49.6% | 27 |
| [AS6762](https://asrank.caida.org/asns/6762) | 107.1 | 102.9 | 92.9% | 23 |
| [AS174](https://asrank.caida.org/asns/174) | 18.0 | 2.6 | 15.7% | 16 |
| [AS3257](https://asrank.caida.org/asns/3257) | 2.4 | 1.4 | 2.0% | 13 |
| [AS1916](https://asrank.caida.org/asns/1916) | 65.7 | 65.7 | 30.6% | 2 |
| [AS46408](https://asrank.caida.org/asns/46408) | 19.8 | 19.8 | 9.2% | 2 |

By country, **US** contributes the most to RTT with a mean of 15.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.8 | 1.2 | 180 |
| CO | 41.8 | 52.9 | 51 |
| CW | 25.2 | 14.0 | 38 |
| ES | 0.5 | 0.2 | 27 |
| BR | 40.7 | 48.6 | 8 |
| VC | 19.8 | 19.8 | 2 |
| PR | 4.6 | 4.6 | 1 |

### September 2025

The single largest RTT contributor is **AS6461**, adding a mean of **0.9 ms** per traceroute (0.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6461](https://asrank.caida.org/asns/6461) | 0.9 | 0.3 | 0.7% | 54 |
| [AS3257](https://asrank.caida.org/asns/3257) | 4.9 | 1.1 | 4.6% | 47 |
| [AS6762](https://asrank.caida.org/asns/6762) | 114.5 | 71.5 | 97.3% | 43 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.3 | 55.2 | 49.3% | 30 |
| [AS23520](https://asrank.caida.org/asns/23520) | 22.2 | 17.9 | 17.3% | 8 |
| [AS2914](https://asrank.caida.org/asns/2914) | 1.8 | 0.4 | 0.8% | 8 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.1 | 0.1 | 0.1% | 8 |
| [AS174](https://asrank.caida.org/asns/174) | 26.0 | 22.2 | 22.3% | 3 |
| [AS1916](https://asrank.caida.org/asns/1916) | 84.5 | 84.5 | 36.4% | 1 |
| [AS33576](https://asrank.caida.org/asns/33576) | 4.6 | 4.6 | 3.5% | 1 |

By country, **US** contributes the most to RTT with a mean of 15.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 15.8 | 0.3 | 341 |
| CO | 33.4 | 52.4 | 50 |
| BR | 31.9 | 26.9 | 45 |
| ES | 0.0 | 0.0 | 14 |
| CW | 17.7 | 14.2 | 8 |
| us | 1.8 | 0.4 | 8 |
| VC | 17.6 | 17.6 | 1 |

### October 2025

The single largest RTT contributor is **AS6461**, adding a mean of **4.6 ms** per traceroute (5.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6461](https://asrank.caida.org/asns/6461) | 4.6 | 0.3 | 5.5% | 82 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.3 | 0.9 | 9.2% | 67 |
| [AS6762](https://asrank.caida.org/asns/6762) | 69.8 | 64.0 | 58.6% | 62 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.3 | 56.1 | 49.1% | 52 |
| [AS174](https://asrank.caida.org/asns/174) | 11.1 | 0.3 | 9.9% | 5 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.1 | 0.0 | 0.0% | 4 |
| [AS23520](https://asrank.caida.org/asns/23520) | 16.4 | 13.2 | 15.1% | 3 |
| [AS1916](https://asrank.caida.org/asns/1916) | 58.4 | 58.4 | 27.3% | 2 |
| [AS1299](https://asrank.caida.org/asns/1299) | 25.6 | 25.6 | 24.6% | 1 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.5 | 0.5 | 0.2% | 1 |

By country, **US** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 3.5 | 0.1 | 465 |
| CO | 51.4 | 55.8 | 134 |
| BR | 23.1 | 6.7 | 42 |
| ES | 0.2 | 0.0 | 39 |
| CW | 11.2 | 11.2 | 2 |
| JM | 15.1 | 15.1 | 1 |
| us | 0.5 | 0.5 | 1 |

### November 2025

The single largest RTT contributor is **AS3257**, adding a mean of **32.1 ms** per traceroute (27.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 32.1 | 0.7 | 27.1% | 70 |
| [AS12956](https://asrank.caida.org/asns/12956) | 67.0 | 56.0 | 56.3% | 40 |
| [AS6762](https://asrank.caida.org/asns/6762) | 92.0 | 65.3 | 76.3% | 28 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.5 | 0.4 | 0.6% | 24 |

By country, **US** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.8 | 0.2 | 280 |
| CO | 48.0 | 55.0 | 82 |
| ES | 9.6 | 0.0 | 28 |

### December 2025

The single largest RTT contributor is **AS3257**, adding a mean of **75.6 ms** per traceroute (64.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 75.6 | 0.1 | 64.6% | 51 |
| [AS6762](https://asrank.caida.org/asns/6762) | 228.6 | 66.9 | 189.3% | 37 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.3 | 55.2 | 49.6% | 26 |
| [AS6461](https://asrank.caida.org/asns/6461) | 2.1 | 1.8 | 1.7% | 11 |
| [AS174](https://asrank.caida.org/asns/174) | 48.0 | 48.0 | 43.8% | 2 |
| [AS23520](https://asrank.caida.org/asns/23520) | 18.8 | 18.8 | 17.1% | 2 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.0 | 0.0 | 0.0% | 1 |
| [AS1916](https://asrank.caida.org/asns/1916) | 65.6 | 65.6 | 28.9% | 1 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.0 | 0.0 | 0.0% | 1 |

By country, **US** contributes the most to RTT with a mean of 44.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 44.6 | 0.0 | 230 |
| CO | 53.3 | 55.6 | 69 |
| ES | 0.3 | 0.0 | 22 |
| BR | 42.6 | 51.4 | 4 |
| CW | 18.8 | 18.8 | 2 |
| us | 0.0 | 0.0 | 1 |

### January 2026

The single largest RTT contributor is **AS6461**, adding a mean of **2.7 ms** per traceroute (1.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6461](https://asrank.caida.org/asns/6461) | 2.7 | 0.0 | 1.9% | 70 |
| [AS6762](https://asrank.caida.org/asns/6762) | 67.1 | 64.5 | 54.7% | 62 |
| [AS3257](https://asrank.caida.org/asns/3257) | 180.7 | 78.5 | 150.0% | 58 |
| [AS12956](https://asrank.caida.org/asns/12956) | 67.1 | 56.2 | 55.9% | 56 |
| [AS40786](https://asrank.caida.org/asns/40786) | 1.3 | 0.0 | 0.6% | 9 |
| [AS1916](https://asrank.caida.org/asns/1916) | 44.7 | 42.9 | 20.6% | 8 |
| [AS2914](https://asrank.caida.org/asns/2914) | 2.1 | 0.2 | 0.9% | 8 |
| [AS23520](https://asrank.caida.org/asns/23520) | 34.2 | 34.2 | 31.2% | 2 |
| [AS1299](https://asrank.caida.org/asns/1299) | 23.1 | 23.1 | 22.4% | 1 |

By country, **US** contributes the most to RTT with a mean of 27.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 27.1 | 0.0 | 426 |
| CO | 42.5 | 54.6 | 168 |
| BR | 27.4 | 12.9 | 46 |
| ES | 0.0 | 0.0 | 8 |
| us | 2.1 | 0.2 | 8 |
| PR | 0.6 | 0.6 | 2 |

### February 2026

The single largest RTT contributor is **AS12956**, adding a mean of **61.1 ms** per traceroute (52.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS12956](https://asrank.caida.org/asns/12956) | 61.1 | 56.3 | 52.1% | 101 |
| [AS6762](https://asrank.caida.org/asns/6762) | 72.5 | 65.4 | 61.0% | 93 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.5 | 0.0 | 1.1% | 86 |
| [AS3257](https://asrank.caida.org/asns/3257) | 275.9 | 22.7 | 230.1% | 83 |
| [AS23520](https://asrank.caida.org/asns/23520) | 31.0 | 20.1 | 24.7% | 29 |
| [AS174](https://asrank.caida.org/asns/174) | 49.4 | 53.6 | 38.3% | 16 |
| [AS1916](https://asrank.caida.org/asns/1916) | 20.0 | 6.9 | 9.2% | 13 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.3 | 0.0 | 0.2% | 11 |
| [AS2914](https://asrank.caida.org/asns/2914) | 4.9 | 1.9 | 2.3% | 11 |
| [AS46408](https://asrank.caida.org/asns/46408) | 19.8 | 20.6 | 10.9% | 5 |

By country, **US** contributes the most to RTT with a mean of 37.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 37.0 | 0.0 | 682 |
| CO | 39.7 | 53.6 | 300 |
| BR | 21.5 | 9.5 | 111 |
| CW | 22.7 | 16.8 | 27 |
| us | 4.9 | 1.9 | 11 |
| VC | 19.8 | 20.6 | 5 |
| PR | 0.0 | 0.0 | 2 |

### March 2026

The single largest RTT contributor is **AS12956**, adding a mean of **60.1 ms** per traceroute (54.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS12956](https://asrank.caida.org/asns/12956) | 60.1 | 54.8 | 54.5% | 321 |
| [AS3257](https://asrank.caida.org/asns/3257) | 81.2 | 10.8 | 69.8% | 270 |
| [AS6762](https://asrank.caida.org/asns/6762) | 72.6 | 64.9 | 63.2% | 256 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.9 | 0.4 | 1.7% | 219 |
| [AS23520](https://asrank.caida.org/asns/23520) | 32.0 | 20.7 | 27.7% | 46 |
| [AS174](https://asrank.caida.org/asns/174) | 36.0 | 53.7 | 33.3% | 19 |
| [AS46408](https://asrank.caida.org/asns/46408) | 5.2 | 2.5 | 3.5% | 14 |
| [AS2914](https://asrank.caida.org/asns/2914) | 1.4 | 0.0 | 0.6% | 8 |
| [AS1916](https://asrank.caida.org/asns/1916) | 25.6 | 4.4 | 10.3% | 8 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.1 | 0.1 | 0.1% | 8 |

By country, **US** contributes the most to RTT with a mean of 14.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.7 | 0.1 | 1,872 |
| CO | 38.0 | 53.2 | 898 |
| BR | 28.9 | 11.1 | 74 |
| VC | 1.9 | 0.0 | 38 |
| CW | 23.7 | 14.4 | 24 |
| PR | 10.4 | 0.5 | 14 |
| JM | 0.6 | 0.0 | 8 |
| us | 1.4 | 0.0 | 8 |

### April 2026

The single largest RTT contributor is **AS3257**, adding a mean of **38.2 ms** per traceroute (40.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 38.2 | 0.3 | 40.0% | 189 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.9 | 56.2 | 58.1% | 183 |
| [AS6762](https://asrank.caida.org/asns/6762) | 102.9 | 68.4 | 95.7% | 163 |
| [AS23520](https://asrank.caida.org/asns/23520) | 26.6 | 16.4 | 23.0% | 160 |
| [AS174](https://asrank.caida.org/asns/174) | 38.9 | 47.8 | 35.2% | 99 |
| [AS46408](https://asrank.caida.org/asns/46408) | 11.2 | 12.4 | 8.9% | 12 |
| [AS1916](https://asrank.caida.org/asns/1916) | 47.7 | 46.7 | 24.4% | 8 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.2 | 0.0 | 0.1% | 8 |
| [AS6461](https://asrank.caida.org/asns/6461) | 1.8 | 1.1 | 0.9% | 8 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.2 | 0.1 | 0.1% | 8 |

By country, **US** contributes the most to RTT with a mean of 16.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 16.8 | 0.3 | 1,212 |
| CO | 36.5 | 53.4 | 565 |
| CW | 19.4 | 16.0 | 80 |
| BR | 29.3 | 14.7 | 79 |
| PR | 5.3 | 0.6 | 67 |
| JM | 4.2 | 1.5 | 31 |
| VC | 11.2 | 12.4 | 12 |
| us | 0.2 | 0.0 | 8 |

### May 2026

The single largest RTT contributor is **AS23520**, adding a mean of **39.4 ms** per traceroute (35.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 39.4 | 38.9 | 35.0% | 378 |
| [AS6762](https://asrank.caida.org/asns/6762) | 73.6 | 75.0 | 66.4% | 306 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.8 | 57.0 | 59.1% | 228 |
| [AS174](https://asrank.caida.org/asns/174) | 33.5 | 47.5 | 30.8% | 108 |
| [AS46408](https://asrank.caida.org/asns/46408) | 16.1 | 10.5 | 8.6% | 24 |
| [AS2914](https://asrank.caida.org/asns/2914) | 4.7 | 0.4 | 2.4% | 19 |
| [AS6461](https://asrank.caida.org/asns/6461) | 5.3 | 2.9 | 2.7% | 19 |
| [AS40786](https://asrank.caida.org/asns/40786) | 0.2 | 0.0 | 0.1% | 19 |
| [AS3257](https://asrank.caida.org/asns/3257) | 4.3 | 2.0 | 4.3% | 17 |
| [AS1916](https://asrank.caida.org/asns/1916) | 47.5 | 41.3 | 24.0% | 12 |

By country, **US** contributes the most to RTT with a mean of 13.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.9 | 0.9 | 1,392 |
| CO | 36.1 | 53.1 | 813 |
| CW | 22.1 | 16.6 | 285 |
| BR | 28.5 | 11.9 | 224 |
| PR | 7.0 | 0.6 | 102 |
| VC | 14.9 | 9.4 | 26 |
| us | 4.7 | 0.4 | 19 |
| KN | 0.9 | 0.1 | 16 |

### June 2026

The single largest RTT contributor is **AS23520**, adding a mean of **45.6 ms** per traceroute (36.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 45.6 | 49.5 | 36.9% | 234 |
| [AS6762](https://asrank.caida.org/asns/6762) | 81.0 | 73.5 | 67.3% | 217 |
| [AS12956](https://asrank.caida.org/asns/12956) | 68.3 | 57.0 | 55.5% | 100 |
| [AS174](https://asrank.caida.org/asns/174) | 26.6 | 18.3 | 23.6% | 53 |
| [AS3257](https://asrank.caida.org/asns/3257) | 8.2 | 2.9 | 6.4% | 42 |
| [AS46408](https://asrank.caida.org/asns/46408) | 17.0 | 9.8 | 8.5% | 27 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.3 | 0.0 | 0.1% | 13 |
| [AS1916](https://asrank.caida.org/asns/1916) | 24.4 | 28.4 | 11.5% | 11 |

By country, **US** contributes the most to RTT with a mean of 14.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.8 | 0.8 | 918 |
| CO | 46.8 | 56.5 | 377 |
| BR | 20.1 | 9.1 | 236 |
| CW | 25.4 | 18.2 | 211 |
| VC | 13.9 | 9.2 | 33 |
| KN | 8.2 | 1.0 | 23 |
| PR | 10.2 | 14.3 | 9 |

### July 2026

The single largest RTT contributor is **AS6762**, adding a mean of **76.9 ms** per traceroute (62.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 76.9 | 66.0 | 62.3% | 19 |
| [AS23520](https://asrank.caida.org/asns/23520) | 48.5 | 50.7 | 38.0% | 13 |
| [AS12956](https://asrank.caida.org/asns/12956) | 51.5 | 50.8 | 47.9% | 3 |
| [AS174](https://asrank.caida.org/asns/174) | 24.6 | 24.6 | 23.4% | 2 |
| [AS46408](https://asrank.caida.org/asns/46408) | 18.0 | 18.0 | 8.1% | 1 |

By country, **US** contributes the most to RTT with a mean of 14.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.6 | 1.4 | 47 |
| CO | 54.4 | 62.6 | 25 |
| CW | 21.1 | 17.5 | 12 |
| BR | 17.3 | 9.7 | 9 |
| VC | 9.0 | 9.0 | 2 |

### August 2026

The single largest RTT contributor is **AS23520**, adding a mean of **48.7 ms** per traceroute (41.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 48.7 | 47.9 | 41.4% | 44 |
| [AS46408](https://asrank.caida.org/asns/46408) | 17.5 | 16.5 | 14.9% | 44 |
| [AS6762](https://asrank.caida.org/asns/6762) | 64.5 | 60.8 | 53.2% | 39 |
| [AS12956](https://asrank.caida.org/asns/12956) | 53.0 | 53.4 | 48.5% | 28 |
| [AS3257](https://asrank.caida.org/asns/3257) | 12.5 | 3.3 | 11.7% | 19 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.1 | 0.0 | 0.1% | 19 |
| [AS174](https://asrank.caida.org/asns/174) | 15.4 | 4.8 | 14.6% | 9 |

By country, **US** contributes the most to RTT with a mean of 12.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.6 | 0.3 | 232 |
| CW | 47.7 | 47.8 | 44 |
| VC | 17.5 | 16.5 | 44 |
| CO | 51.7 | 51.8 | 29 |

### September 2026

The single largest RTT contributor is **AS23520**, adding a mean of **37.1 ms** per traceroute (31.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 37.1 | 45.2 | 31.1% | 247 |
| [AS6762](https://asrank.caida.org/asns/6762) | 78.6 | 64.7 | 65.2% | 217 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.0 | 54.5 | 51.5% | 200 |
| [AS46408](https://asrank.caida.org/asns/46408) | 11.6 | 8.7 | 9.8% | 151 |
| [AS3257](https://asrank.caida.org/asns/3257) | 13.0 | 4.0 | 10.2% | 136 |
| [AS174](https://asrank.caida.org/asns/174) | 24.1 | 14.3 | 23.4% | 75 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.5 | 0.1 | 0.3% | 59 |
| [AS1916](https://asrank.caida.org/asns/1916) | 4.0 | 0.9 | 2.0% | 15 |
| [AS15169](https://asrank.caida.org/asns/15169) | 30.0 | 30.0 | 35.5% | 1 |

By country, **US** contributes the most to RTT with a mean of 12.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.3 | 0.7 | 1,425 |
| CO | 39.1 | 52.8 | 456 |
| VC | 8.8 | 1.1 | 311 |
| BR | 11.7 | 1.4 | 161 |
| CW | 35.2 | 43.4 | 132 |
| KN | 5.2 | 0.3 | 99 |
| VI | 13.9 | 14.2 | 36 |
| DO | 4.6 | 2.2 | 21 |

### October 2026

The single largest RTT contributor is **AS23520**, adding a mean of **29.4 ms** per traceroute (24.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 29.4 | 20.2 | 24.2% | 307 |
| [AS12956](https://asrank.caida.org/asns/12956) | 61.0 | 55.4 | 53.5% | 274 |
| [AS6762](https://asrank.caida.org/asns/6762) | 86.9 | 81.2 | 71.6% | 237 |
| [AS46408](https://asrank.caida.org/asns/46408) | 11.4 | 5.1 | 9.9% | 177 |
| [AS3257](https://asrank.caida.org/asns/3257) | 9.0 | 2.9 | 6.3% | 168 |
| [AS174](https://asrank.caida.org/asns/174) | 29.9 | 29.3 | 28.6% | 123 |
| [AS33576](https://asrank.caida.org/asns/33576) | 0.2 | 0.0 | 0.1% | 27 |
| [AS1916](https://asrank.caida.org/asns/1916) | 1.2 | 0.8 | 0.6% | 4 |

By country, **US** contributes the most to RTT with a mean of 11.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.8 | 0.9 | 1,542 |
| CO | 32.5 | 51.4 | 892 |
| VC | 6.3 | 0.2 | 678 |
| BR | 19.0 | 2.4 | 160 |
| KN | 3.3 | 0.7 | 100 |
| AG | 16.4 | 15.2 | 68 |
| CW | 17.0 | 14.2 | 25 |
| VI | 14.8 | 14.5 | 11 |

### November 2026

The single largest RTT contributor is **AS46408**, adding a mean of **11.8 ms** per traceroute (9.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS46408](https://asrank.caida.org/asns/46408) | 11.8 | 5.0 | 9.4% | 543 |
| [AS23520](https://asrank.caida.org/asns/23520) | 47.0 | 47.2 | 40.2% | 543 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.9 | 53.1 | 49.5% | 430 |
| [AS6762](https://asrank.caida.org/asns/6762) | 66.5 | 63.4 | 55.6% | 408 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.0 | 4.1 | 8.3% | 267 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.0 | 0.2 | 0.7% | 267 |
| [AS174](https://asrank.caida.org/asns/174) | 7.1 | 2.7 | 6.3% | 196 |
| [AS1916](https://asrank.caida.org/asns/1916) | 4.7 | 0.9 | 2.3% | 78 |

By country, **US** contributes the most to RTT with a mean of 13.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.2 | 0.6 | 3,450 |
| VC | 17.9 | 7.9 | 1,176 |
| PA | 52.7 | 52.7 | 254 |
| CO | 52.8 | 53.0 | 131 |
| VI | 4.9 | 2.4 | 122 |
| BR | 13.1 | 0.9 | 92 |
| AG | 3.4 | 3.0 | 15 |
| KN | 21.3 | 21.3 | 2 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| bog02 | 49.2% | 48.0% | -1.2pp |
| bog05 | 50.8% | 52.0% | +1.2pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 7.6 | 8.2 | +0.6 |
| **AS Path Length** (mean) | 2.3 | 2.3 | +0.1 |
| **Geo Distance** (mean) | 9232.0 km | 7267.8 km | -1964.2 km |
| **Countries Traversed** (mean) | 2.9 | 2.8 | -0.1 |

### IXP Crossing

- **January 2025:** 0.0% (0 / 128)
- **February 2025:** 0.0% (0 / 598)


### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 128 | 598 |
| Unique transit ASNs | 4 | 6 |
| HHI | 0.385 | 0.387 |
| Top-1 share | 71.1% | 75.8% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| 1,000–5,000 km | 0.2617 | 0.2384 | 32 | 175 |
| $>5{,}000$ km | 0.1702 | 0.1676 | 96 | 423 |
