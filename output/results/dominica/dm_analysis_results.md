# Dominica School Traceroute Analysis Results

**Country:** Dominica (DM)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 187 | 318 | 169 | 408 | 265 | 120 | 135 | 614 | 647 | 507 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 187 (100.0%) | 318 (100.0%) | 169 (100.0%) | 408 (100.0%) | 265 (100.0%) | 120 (100.0%) | 135 (100.0%) | 614 (100.0%) | 647 (100.0%) | 507 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 187 | 318 | 169 | 408 | 265 | 120 | 135 | 614 | 647 | 507 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 15 | 18 | 22 | 13 | 11 | 32 | 98 | 65 | 54 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 2 | 0 | 3 | 12 | 2 | 11 | 6 | 21 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 | 55 | 0 | 20 | 0 | 0 | 0 | 0 | 1 | 22 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 65 | 170 | 112 | 53 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47 | 46 | 0 | 18 | 6 | 1 | 50 | 148 | 89 | 21 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-30 | 2026-04-02 to 2026-04-30 | 2026-05-01 to 2026-05-29 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

22 school tests (4.3%) in November 2026 are from schools GIGA lists in Dominica that geolocation places elsewhere (GD 22). They are counted here.

15 tests geolocated here were dropped because their IP is listed by more than one country in the same month.

1 tests geolocated here were dropped because GIGA lists their IP in a country with no case study yet.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **April 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-04, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **May 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-05, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **June 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-06, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **July 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-07, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **September 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-09, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **October 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-10, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **November 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-11, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **December 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-12, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

> **January 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-01, so this period is filtered with the IPs listed through 2026-02. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bog02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 48 | 158 | 74 | 180 | 66 | 26 | 63 | 259 | 299 | 249 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 25.7% | 49.7% | 43.8% | 44.1% | 24.9% | 21.7% | 46.7% | 42.2% | 46.2% | 49.1% |
| bog05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 71 | 109 | 91 | 176 | 181 | 90 | 64 | 262 | 316 | 222 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 38.0% | 34.3% | 53.8% | 43.1% | 68.3% | 75.0% | 47.4% | 42.7% | 48.8% | 43.8% |
| bvb1916 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 17 | 3 | 4 | 32 | 18 | 4 | 8 | 47 | 32 | 36 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9.1% | 0.9% | 2.4% | 7.8% | 6.8% | 3.3% | 5.9% | 7.7% | 4.9% | 7.1% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.0% | 0.0% | 0.0% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.6% | 0.0% | 0.0% |
| dfw13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 22 | 16 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11.8% | 5.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 14 | 13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7.5% | 4.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 19 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 8.0% | 6.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% |
| trn02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 20 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 4.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 95 | 5 | 251 | 9 | 130 | 10 | 329 | 6 | 214 | 9 | 49 | 8 | 19 | 6 | 330 | 11 | 364 | 9 | 401 | 19 |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 35 | 2 | 12 | 3 | 33 | 7 | 44 | 9 | 51 | 4 | 71 | 3 | 51 | 6 | 113 | 9 | 170 | 11 | 37 | 3 |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 65 | 20 | 170 | 77 | 112 | 44 | 53 | 25 |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 51 | 1 | 48 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS12350](https://asrank.caida.org/asns/12350) | VTX Services SA | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 18 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barbados) . | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 5 | 7 | 2 | 6 | 1 | 15 | 5 | -- | -- | -- | -- | -- | -- | 1 | 1 | 1 | 1 | 9 | 3 |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 4 |
| [AS6730](https://asrank.caida.org/asns/6730) | Sunrise Communications AG | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### January 2026


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### February 2026

The AS-level graph for this period contains 14 autonomous systems connected by 22 observed edges, built from 178 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 22 | 178 |
| AS-city | 67 | 128 | 187 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 14 autonomous systems connected by 21 observed edges, built from 317 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 21 | 317 |
| AS-city | 67 | 141 | 318 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 13 autonomous systems connected by 19 observed edges, built from 161 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 19 | 161 |
| AS-city | 35 | 72 | 169 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 17 autonomous systems connected by 24 observed edges, built from 400 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 55 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 24 | 400 |
| AS-city | 55 | 96 | 408 |
- IXP nodes in AS-city graph: **1**

### June 2026

The AS-level graph for this period contains 11 autonomous systems connected by 18 observed edges, built from 250 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 18 | 250 |
| AS-city | 40 | 88 | 265 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 11 autonomous systems connected by 15 observed edges, built from 99 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 47 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 15 | 99 |
| AS-city | 47 | 74 | 120 |
- IXP nodes in AS-city graph: **1**

### August 2026

The AS-level graph for this period contains 13 autonomous systems connected by 20 observed edges, built from 130 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 13 | 20 | 130 |
| AS-city | 38 | 65 | 135 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 19 autonomous systems connected by 29 observed edges, built from 590 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 29 | 590 |
| AS-city | 56 | 95 | 613 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 14 autonomous systems connected by 22 observed edges, built from 623 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 48 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 14 | 22 | 623 |
| AS-city | 48 | 80 | 645 |
- IXP nodes in AS-city graph: **1**

### November 2026

The AS-level graph for this period contains 16 autonomous systems connected by 24 observed edges, built from 505 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 46 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 24 | 505 |
| AS-city | 46 | 72 | 507 |
- IXP nodes in AS-city graph: **1**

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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### January 2026

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **12.7 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 12,104 km (median 7,791 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.7 / 12.0 | 12.7 / 12.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 12103.8 / 7791.3 | 12103.8 / 7791.3 |
| **Countries Traversed** | 3.3 / 4.0 | 3.3 / 4.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **11.5 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 8,819 km (median 7,351 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.5 / 12.0 | 11.5 / 12.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 8819.4 / 7351.0 | 8819.4 / 7351.0 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **11.9 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 7,877 km (median 5,343 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.9 / 12.0 | 11.9 / 12.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 7877.0 / 5342.9 | 7877.0 / 5342.9 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **11.6 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 6,899 km (median 5,265 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.6 / 12.0 | 11.6 / 12.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 6899.2 / 5265.1 | 6899.2 / 5265.1 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **13.3 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 8,365 km (median 7,321 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.3 / 12.0 | 13.3 / 12.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 8365.2 / 7320.9 | 8365.2 / 7320.9 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **10.2 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 6,872 km (median 4,793 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.2 / 9.0 | 10.2 / 9.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 6872.1 / 4792.7 | 6872.1 / 4792.7 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 5,431 km (median 4,778 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 9.0 | 9.4 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 5431.0 / 4778.2 | 5431.0 / 4778.2 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **9.8 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 5,478 km (median 4,778 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.8 / 9.0 | 9.8 / 9.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 5477.8 / 4778.2 | 5477.8 / 4778.2 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **9.9 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 5,728 km (median 4,778 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.9 / 9.0 | 9.9 / 9.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 5728.1 / 4778.2 | 5728.1 / 4778.2 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 6,076 km (median 4,947 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 10.0 | 11.1 / 10.0 |
| **AS Path Length** | 3.5 / 3.0 | 3.5 / 3.0 |
| **Geographic Distance (km)** | 6075.8 / 4946.9 | 6075.8 / 4946.9 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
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

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### January 2026

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### February 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 187 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 187)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 48 |
| bog05 | 0.0% | 0.00 | 71 |
| bvb1916 | 0.0% | 0.00 | 17 |
| mia02 | 0.0% | 0.00 | 22 |
| mia04 | 0.0% | 0.00 | 14 |
| mia05 | 0.0% | 0.00 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 51 | -- |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 35 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 6 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 95 | -- |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 318 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 318)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 158 |
| bog05 | 0.0% | 0.00 | 109 |
| bvb1916 | 0.0% | 0.00 | 3 |
| mia02 | 0.0% | 0.00 | 16 |
| mia04 | 0.0% | 0.00 | 13 |
| mia05 | 0.0% | 0.00 | 19 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 48 | -- |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 12 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 7 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 251 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 169 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 169)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 74 |
| bog05 | 0.0% | 0.00 | 91 |
| bvb1916 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 33 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 6 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 130 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 18 / 408 = 4.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 4.4% of tests cross at least one IXP (18 / 408)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 180 |
| bog05 | 0.0% | 0.00 | 176 |
| bvb1916 | 0.0% | 0.00 | 32 |
| trn02 | 90.0% | 0.90 | 20 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12350](https://asrank.caida.org/asns/12350) | VTX Services SA | **100.0%** | 18 | [France-IX Paris](https://www.peeringdb.com/search?q=France-IX%20Paris) (100.0%) |
| [AS6730](https://asrank.caida.org/asns/6730) | Sunrise Communications AG | 0.0% | 2 | -- |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 44 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 15 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 329 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [France-IX Paris](https://www.peeringdb.com/search?q=France-IX%20Paris) | 18 | FR | trn02 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 265 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 265)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 66 |
| bog05 | 0.0% | 0.00 | 181 |
| bvb1916 | 0.0% | 0.00 | 18 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 51 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 214 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 120 = 0.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.8% of tests cross at least one IXP (1 / 120)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 26 |
| bog05 | 0.0% | 0.00 | 90 |
| bvb1916 | 25.0% | 0.25 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 2.0% | 49 | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) (2.0%) |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 71 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 1 | BR | bvb1916 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 135 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 135)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 63 |
| bog05 | 0.0% | 0.00 | 64 |
| bvb1916 | 0.0% | 0.00 | 8 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 51 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 19 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 65 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 614 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 614)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 259 |
| bog05 | 0.0% | 0.00 | 262 |
| bvb1916 | 0.0% | 0.00 | 47 |
| dfw02 | 0.0% | 0.00 | 12 |
| dfw03 | 0.0% | 0.00 | 7 |
| dfw08 | 0.0% | 0.00 | 10 |
| dfw13 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 6 |
| dfw396982 | 0.0% | 0.00 | 6 |
| oma03 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 113 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 1 | -- |
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.0% | 330 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 170 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 647 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (1 / 647)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 299 |
| bog05 | 0.0% | 0.00 | 316 |
| bvb1916 | 3.1% | 0.03 | 32 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.3% | 364 | [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) (0.3%) |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 170 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 1 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 112 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IX.br (PTT.br) São Paulo](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20S%C3%A3o%20Paulo) | 1 | BR | bvb1916 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 1 / 507 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (1 / 507)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 249 |
| bog05 | 0.0% | 0.00 | 222 |
| bvb1916 | 2.8% | 0.03 | 36 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | SAT TELECOMMUNICATIONS LTD | 0.2% | 401 | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) (0.2%) |
| [AS11139](https://asrank.caida.org/asns/11139) | Cable & Wireless Dominica | 0.0% | 37 | -- |
| [AS14813](https://asrank.caida.org/asns/14813) | Columbus Telecommunications (Barba. | 0.0% | 9 | -- |
| [AS33582](https://asrank.caida.org/asns/33582) | Digicel St.Lucia Ltd | 0.0% | 7 | -- |
| [AS395561](https://asrank.caida.org/asns/395561) | Absolute Connections, LLC | 0.0% | 53 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 1 | BR | bvb1916 |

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


### January 2026


### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 72.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.2% **DOMINANT** | 135 |
| RO | 27.3% | 51 |
| ES | 27.3% | 51 |
| CW | 14.4% | 27 |
| BB | 3.2% | 6 |
| KN | 3.2% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 67.9% **DOMINANT** | 127 |
| IT | 38.0% | 71 |
| JM | 27.8% | 52 |
| RO | 27.3% | 51 |
| ES | 25.7% | 48 |
| SE | 4.3% | 8 |
| BB | 3.2% | 6 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 84.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 84.6% **DOMINANT** | 269 |
| RO | 15.1% | 48 |
| ES | 15.1% | 48 |
| CW | 2.8% | 9 |
| GB | 2.5% | 8 |
| BB | 2.2% | 7 |
| KN | 1.6% | 5 |
| DE | 1.3% | 4 |
| JM | 0.6% | 2 |
| PR | 0.6% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 84.6% **DOMINANT** | 269 |
| ES | 49.7% | 158 |
| JM | 48.1% | 153 |
| IT | 34.3% | 109 |
| RO | 15.1% | 48 |
| SE | 2.2% | 7 |
| BB | 1.6% | 5 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 169 |
| CW | 16.0% | 27 |
| PR | 3.0% | 5 |
| DE | 1.2% | 2 |
| GB | 1.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.3% **DOMINANT** | 161 |
| JM | 55.6% **DOMINANT** | 94 |
| IT | 53.8% **DOMINANT** | 91 |
| ES | 43.8% | 74 |
| BB | 2.4% | 4 |
| SE | 1.8% | 3 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 95.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.1% **DOMINANT** | 388 |
| CW | 8.6% | 35 |
| FR | 4.4% | 18 |
| CH | 4.4% | 18 |
| PR | 4.2% | 17 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 93.6% **DOMINANT** | 382 |
| JM | 52.0% **DOMINANT** | 212 |
| ES | 44.1% | 180 |
| IT | 43.1% | 176 |
| CH | 4.4% | 18 |
| FR | 4.4% | 18 |
| BB | 1.5% | 6 |
| SE | 1.0% | 4 |

### June 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 264 |
| PR | 5.3% | 14 |
| CW | 4.9% | 13 |
| DE | 0.8% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.0% **DOMINANT** | 249 |
| IT | 68.3% **DOMINANT** | 181 |
| JM | 64.5% **DOMINANT** | 171 |
| ES | 26.4% | 70 |

### July 2026

By IP geolocation, **US** is the dominant transit country, appearing in 97.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.5% **DOMINANT** | 117 |
| PR | 7.5% | 9 |
| ES | 4.2% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| IT | 75.0% **DOMINANT** | 90 |
| US | 73.3% **DOMINANT** | 88 |
| JM | 32.5% | 39 |
| ES | 21.7% | 26 |

### August 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 135 |
| PR | 17.0% | 23 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.3% **DOMINANT** | 130 |
| JM | 59.3% **DOMINANT** | 80 |
| ES | 48.1% | 65 |
| IT | 47.4% | 64 |
| SE | 2.2% | 3 |

### September 2026

By IP geolocation, **US** is the dominant transit country, appearing in 92.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 92.3% **DOMINANT** | 567 |
| GP | 2.8% | 17 |
| DO | 1.5% | 9 |
| VI | 1.1% | 7 |
| KN | 0.7% | 4 |
| GB | 0.5% | 3 |
| BB | 0.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 88.6% **DOMINANT** | 544 |
| IT | 42.7% | 262 |
| ES | 42.3% | 260 |
| JM | 40.9% | 251 |
| NL | 0.5% | 3 |
| BB | 0.2% | 1 |

### October 2026

By IP geolocation, **US** is the dominant transit country, appearing in 99.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.7% **DOMINANT** | 645 |
| GP | 16.1% | 104 |
| ES | 0.5% | 3 |
| JM | 0.5% | 3 |
| KN | 0.3% | 2 |
| DO | 0.3% | 2 |
| BB | 0.2% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.1% **DOMINANT** | 622 |
| IT | 48.8% | 316 |
| ES | 47.4% | 307 |
| JM | 23.5% | 152 |
| BB | 0.2% | 1 |

### November 2026

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 507 |
| PA | 31.2% | 158 |
| BB | 1.8% | 9 |
| VI | 1.2% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.6% **DOMINANT** | 505 |
| ES | 52.3% **DOMINANT** | 265 |
| JM | 49.7% | 252 |
| IT | 43.8% | 222 |
| BB | 1.8% | 9 |
| SE | 0.8% | 4 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from DM is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### February 2026

187 of 187 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 47.6% | 89 |
| `DM -> ES -> RO -> US` | 27.3% | 51 |
| `DM -> CW -> US -> CO` | 12.3% | 23 |
| `DM -> US -> BR` | 7.0% | 13 |
| `DM -> BB -> KN -> US -> CO` | 3.2% | 6 |
| `DM -> CW -> US -> BR` | 2.1% | 4 |
| `DM -> CO` | 0.5% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 63.1% | 118 |
| DM → US | 54.5% | 102 |
| DM → ES | 27.3% | 51 |
| ES → RO | 27.3% | 51 |
| RO → US | 27.3% | 51 |
| DM → CW | 14.4% | 27 |
| CW → US | 14.4% | 27 |
| US → BR | 9.1% | 17 |
| DM → BB | 3.2% | 6 |
| BB → KN | 3.2% | 6 |
| KN → US | 3.2% | 6 |
| DM → CO | 0.5% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 186 | 4 | DM (55%) *(first hop)* | -- |
| CO | 119 | 2 | US (99%) **gated** | -- |
| ES | 51 | 1 | DM (100%) *(first hop)* | -- |
| RO | 51 | 1 | ES (100%) **gated** | ES |
| CW | 27 | 1 | DM (100%) *(first hop)* | -- |
| BR | 17 | 1 | US (100%) **gated** | US |
| BB | 6 | 1 | DM (100%) *(first hop)* | -- |
| KN | 6 | 1 | BB (100%) **gated** | BB |

Gated relationships found: **CO** behind **US** (99%), **RO** behind **ES** (100%), **BR** behind **US** (100%), **KN** behind **BB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

318 of 318 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 77.4% | 246 |
| `DM -> ES -> RO -> US` | 14.2% | 45 |
| `DM -> CW -> US -> CO` | 1.9% | 6 |
| `DM -> US -> DE -> GB -> CO` | 1.3% | 4 |
| `DM -> BB -> US -> CO` | 0.9% | 3 |
| `DM -> ES -> RO -> GB -> US` | 0.9% | 3 |
| `DM -> BB -> KN -> US -> CO` | 0.6% | 2 |
| `DM -> JM -> CW -> US -> CO` | 0.6% | 2 |
| `DM -> PR -> KN -> US -> CO` | 0.6% | 2 |
| `DM -> CO` | 0.3% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 82.1% | 261 |
| DM → US | 78.9% | 251 |
| DM → ES | 15.1% | 48 |
| ES → RO | 15.1% | 48 |
| RO → US | 14.2% | 45 |
| CW → US | 2.8% | 9 |
| DM → CW | 2.2% | 7 |
| DM → BB | 2.2% | 7 |
| KN → US | 1.6% | 5 |
| GB → CO | 1.6% | 5 |
| BB → US | 1.3% | 4 |
| US → DE | 1.3% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 317 | 6 | DM (79%) *(first hop)* | -- |
| CO | 267 | 3 | US (98%) **gated** | -- |
| ES | 48 | 1 | DM (100%) *(first hop)* | -- |
| RO | 48 | 1 | ES (100%) **gated** | ES |
| CW | 9 | 2 | DM (78%) *(first hop)* | -- |
| GB | 8 | 3 | DE (50%) | -- |
| BB | 7 | 1 | DM (100%) *(first hop)* | -- |
| KN | 5 | 2 | BB (60%) | -- |
| DE | 4 | 1 | US (100%) **gated** | US |
| BR | 3 | 1 | US (100%) **gated** | US |
| JM | 2 | 1 | DM (100%) *(first hop)* | -- |
| PR | 2 | 1 | DM (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (98%), **RO** behind **ES** (100%), **DE** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

169 of 169 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 78.1% | 132 |
| `DM -> CW -> US -> CO` | 15.4% | 26 |
| `DM -> PR -> US -> CO` | 3.0% | 5 |
| `DM -> US -> BR` | 1.8% | 3 |
| `DM -> US -> DE -> GB -> CO` | 1.2% | 2 |
| `DM -> CW -> US -> BR` | 0.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 96.4% | 163 |
| DM → US | 81.1% | 137 |
| DM → CW | 16.0% | 27 |
| CW → US | 16.0% | 27 |
| DM → PR | 3.0% | 5 |
| PR → US | 3.0% | 5 |
| US → BR | 2.4% | 4 |
| US → DE | 1.2% | 2 |
| DE → GB | 1.2% | 2 |
| GB → CO | 1.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 169 | 3 | DM (81%) *(first hop)* | -- |
| CO | 165 | 2 | US (99%) **gated** | US |
| CW | 27 | 1 | DM (100%) *(first hop)* | -- |
| PR | 5 | 1 | DM (100%) *(first hop)* | -- |
| BR | 4 | 1 | US (100%) **gated** | US |
| DE | 2 | 1 | US (100%) **gated** | US |
| GB | 2 | 1 | DE (100%) **gated** | DE, US |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **DE** behind **US** (100%), **GB** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

408 of 408 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 75.5% | 308 |
| `DM -> CW -> US -> CO` | 8.6% | 35 |
| `DM -> US -> BR` | 6.9% | 28 |
| `DM -> CH -> FR -> IT` | 4.4% | 18 |
| `DM -> PR -> US -> CO` | 3.2% | 13 |
| `DM -> PR -> US -> BR` | 1.0% | 4 |
| `DM -> IT` | 0.5% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 87.3% | 356 |
| DM → US | 82.4% | 336 |
| DM → CW | 8.6% | 35 |
| CW → US | 8.6% | 35 |
| US → BR | 7.8% | 32 |
| DM → CH | 4.4% | 18 |
| CH → FR | 4.4% | 18 |
| FR → IT | 4.4% | 18 |
| DM → PR | 4.2% | 17 |
| PR → US | 4.2% | 17 |
| DM → IT | 0.5% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 388 | 3 | DM (87%) *(first hop)* | -- |
| CO | 356 | 1 | US (100%) **gated** | US |
| CW | 35 | 1 | DM (100%) *(first hop)* | -- |
| BR | 32 | 1 | US (100%) **gated** | US |
| IT | 20 | 2 | FR (90%) **gated** | -- |
| CH | 18 | 1 | DM (100%) *(first hop)* | -- |
| FR | 18 | 1 | CH (100%) **gated** | CH |
| PR | 17 | 1 | DM (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%), **IT** behind **FR** (90%), **FR** behind **CH** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

265 of 265 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 84.2% | 223 |
| `DM -> US -> BR` | 4.5% | 12 |
| `DM -> PR -> US -> CO` | 4.2% | 11 |
| `DM -> CW -> US -> CO` | 3.8% | 10 |
| `DM -> PR -> US -> BR` | 1.1% | 3 |
| `DM -> CW -> US -> BR` | 1.1% | 3 |
| `DM -> US -> DE -> CO` | 0.8% | 2 |
| `DM -> CO` | 0.4% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 92.1% | 244 |
| DM → US | 89.4% | 237 |
| US → BR | 6.8% | 18 |
| DM → PR | 5.3% | 14 |
| PR → US | 5.3% | 14 |
| DM → CW | 4.9% | 13 |
| CW → US | 4.9% | 13 |
| US → DE | 0.8% | 2 |
| DE → CO | 0.8% | 2 |
| DM → CO | 0.4% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 264 | 3 | DM (90%) *(first hop)* | -- |
| CO | 247 | 3 | US (99%) **gated** | -- |
| BR | 18 | 1 | US (100%) **gated** | US |
| PR | 14 | 1 | DM (100%) *(first hop)* | -- |
| CW | 13 | 1 | DM (100%) *(first hop)* | -- |
| DE | 2 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **DE** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

120 of 120 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 83.3% | 100 |
| `DM -> PR -> US -> CO` | 6.7% | 8 |
| `DM -> US -> ES -> CO` | 4.2% | 5 |
| `DM -> US -> BR` | 2.5% | 3 |
| `DM -> CO` | 2.5% | 3 |
| `DM -> PR -> US -> BR` | 0.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| DM → US | 90.0% | 108 |
| US → CO | 90.0% | 108 |
| DM → PR | 7.5% | 9 |
| PR → US | 7.5% | 9 |
| US → ES | 4.2% | 5 |
| ES → CO | 4.2% | 5 |
| US → BR | 3.3% | 4 |
| DM → CO | 2.5% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 117 | 2 | DM (92%) *(first hop)* | -- |
| CO | 116 | 3 | US (93%) **gated** | -- |
| PR | 9 | 1 | DM (100%) *(first hop)* | -- |
| ES | 5 | 1 | US (100%) **gated** | US |
| BR | 4 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (93%), **ES** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

135 of 135 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 78.5% | 106 |
| `DM -> PR -> US -> CO` | 15.6% | 21 |
| `DM -> US -> BR` | 4.4% | 6 |
| `DM -> PR -> US -> BR` | 1.5% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 94.1% | 127 |
| DM → US | 83.0% | 112 |
| DM → PR | 17.0% | 23 |
| PR → US | 17.0% | 23 |
| US → BR | 5.9% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 135 | 2 | DM (83%) *(first hop)* | -- |
| CO | 127 | 1 | US (100%) **gated** | US |
| PR | 23 | 1 | DM (100%) *(first hop)* | -- |
| BR | 8 | 1 | US (100%) **gated** | US |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

614 of 614 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 78.7% | 483 |
| `DM -> US -> BR` | 7.7% | 47 |
| `DM -> US` | 7.0% | 43 |
| `DM -> GP -> US -> CO` | 2.8% | 17 |
| `DM -> DO -> US -> CO` | 1.5% | 9 |
| `DM -> VI -> US -> CO` | 1.0% | 6 |
| `DM -> GB -> US` | 0.5% | 3 |
| `DM -> KN -> US -> CO` | 0.5% | 3 |
| `DM -> BB -> US -> CO` | 0.2% | 1 |
| `DM -> VI -> KN -> US -> CO` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| DM → US | 93.3% | 573 |
| US → CO | 84.7% | 520 |
| US → BR | 7.7% | 47 |
| DM → GP | 2.8% | 17 |
| GP → US | 2.8% | 17 |
| DM → DO | 1.5% | 9 |
| DO → US | 1.5% | 9 |
| DM → VI | 1.1% | 7 |
| VI → US | 1.0% | 6 |
| KN → US | 0.7% | 4 |
| DM → GB | 0.5% | 3 |
| GB → US | 0.5% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 613 | 7 | DM (93%) *(first hop)* | -- |
| CO | 521 | 2 | US (100%) **gated** | -- |
| BR | 47 | 1 | US (100%) **gated** | US |
| GP | 17 | 1 | DM (100%) *(first hop)* | -- |
| DO | 9 | 1 | DM (100%) *(first hop)* | -- |
| VI | 7 | 1 | DM (100%) *(first hop)* | -- |
| KN | 4 | 2 | DM (75%) *(first hop)* | -- |
| GB | 3 | 1 | DM (100%) *(first hop)* | -- |
| BB | 1 | 1 | DM (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (100%), **BR** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

647 of 647 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 78.1% | 505 |
| `DM -> GP -> US -> CO` | 15.0% | 97 |
| `DM -> US -> BR` | 4.3% | 28 |
| `DM -> GP -> US -> BR` | 0.6% | 4 |
| `DM -> US -> ES -> CO` | 0.5% | 3 |
| `DM -> JM -> GP -> US -> CO` | 0.5% | 3 |
| `DM -> KN -> US -> CO` | 0.3% | 2 |
| `DM -> CO` | 0.3% | 2 |
| `DM -> DO -> US -> CO` | 0.3% | 2 |
| `DM -> BB -> US -> CO` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → CO | 94.3% | 610 |
| DM → US | 82.8% | 536 |
| GP → US | 16.1% | 104 |
| DM → GP | 15.6% | 101 |
| US → BR | 4.9% | 32 |
| US → ES | 0.5% | 3 |
| ES → CO | 0.5% | 3 |
| DM → JM | 0.5% | 3 |
| JM → GP | 0.5% | 3 |
| DM → KN | 0.3% | 2 |
| KN → US | 0.3% | 2 |
| DM → CO | 0.3% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 645 | 5 | DM (83%) *(first hop)* | -- |
| CO | 615 | 3 | US (99%) **gated** | -- |
| GP | 104 | 2 | DM (97%) *(first hop)* | -- |
| BR | 32 | 1 | US (100%) **gated** | US |
| ES | 3 | 1 | US (100%) **gated** | US |
| JM | 3 | 1 | DM (100%) *(first hop)* | -- |
| KN | 2 | 1 | DM (100%) *(first hop)* | -- |
| DO | 2 | 1 | DM (100%) *(first hop)* | -- |
| BB | 1 | 1 | DM (100%) *(first hop)* | -- |

Gated relationships found: **CO** behind **US** (99%), **BR** behind **US** (100%), **ES** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

507 of 507 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `DM -> US -> CO` | 60.4% | 306 |
| `DM -> US -> PA -> CO` | 30.8% | 156 |
| `DM -> US -> BR` | 7.1% | 36 |
| `DM -> BB -> VI -> US -> CO` | 0.8% | 4 |
| `DM -> BB -> US -> CO` | 0.6% | 3 |
| `DM -> BB -> VI -> US -> PA -> CO` | 0.4% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| DM → US | 98.2% | 498 |
| US → CO | 61.7% | 313 |
| US → PA | 31.2% | 158 |
| PA → CO | 31.2% | 158 |
| US → BR | 7.1% | 36 |
| DM → BB | 1.8% | 9 |
| BB → VI | 1.2% | 6 |
| VI → US | 1.2% | 6 |
| BB → US | 0.6% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 507 | 3 | DM (98%) *(first hop)* | -- |
| CO | 471 | 2 | US (66%) | US |
| PA | 158 | 1 | US (100%) **gated** | US |
| BR | 36 | 1 | US (100%) **gated** | US |
| BB | 9 | 1 | DM (100%) *(first hop)* | -- |
| VI | 6 | 1 | BB (100%) **gated** | BB |

Gated relationships found: **PA** behind **US** (100%), **BR** behind **US** (100%), **VI** behind **BB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### February 2026

Chokepoint coverage: **27.8%** of international tests traverse the single most-used transit AS (AS33576), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.223$, top operator AS6461 carries 31.7% of tests (45 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.223$, top operator AS6461 carries 31.7% of tests (45 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.223$, top operator AS6461 carries 31.7% of tests (45 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 52 | 27.8% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 49 | 26.2% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 45 | 24.1% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 33 | 17.6% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 28 | 15.0% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 10 | 5.3% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 8 | 4.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 51 | 1.00 | [AS2914](https://asrank.caida.org/asns/2914) (29%) |
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 35 | 0.45 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS14813](https://asrank.caida.org/asns/14813) (Columbus Telecommunicati.) | 6 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (100%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 95 | 0.39 | [AS6461](https://asrank.caida.org/asns/6461) (47%) |


### March 2026

Chokepoint coverage: **48.1%** of international tests traverse the single most-used transit AS (AS33576), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.400$, top operator AS3257 carries 52.1% of tests (30 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.400$, top operator AS3257 carries 52.1% of tests (30 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.400$, top operator AS3257 carries 52.1% of tests (30 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 153 | 48.1% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 150 | 47.2% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 101 | 31.8% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 19 | 6.0% |
| 5 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 18 | 5.7% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 7 | 2.2% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 6 | 1.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 48 | 1.00 | [AS2914](https://asrank.caida.org/asns/2914) (40%) |
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 12 | 0.37 | [AS1299](https://asrank.caida.org/asns/1299) (42%) |
| [AS14813](https://asrank.caida.org/asns/14813) (Columbus Telecommunicati.) | 7 | 0.35 | [AS23520](https://asrank.caida.org/asns/23520) (43%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 251 | 0.52 | [AS3257](https://asrank.caida.org/asns/3257) (60%) |


### April 2026

Chokepoint coverage: **55.6%** of international tests traverse the single most-used transit AS (AS33576), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.366$, top operator AS3257 carries 53.4% of tests (8 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.366$, top operator AS3257 carries 53.4% of tests (8 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.366$, top operator AS3257 carries 53.4% of tests (8 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 94 | 55.6% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 87 | 51.5% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 42 | 24.9% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 32 | 18.9% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 14 | 8.3% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3 | 1.8% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 0.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 33 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (48%) |
| [AS14813](https://asrank.caida.org/asns/14813) (Columbus Telecommunicati.) | 6 | 0.62 | [AS1299](https://asrank.caida.org/asns/1299) (50%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 130 | 0.54 | [AS3257](https://asrank.caida.org/asns/3257) (66%) |


### May 2026

Chokepoint coverage: **65.0%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.428$, top operator AS3257 carries 63.0% of tests (8 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.428$, top operator AS3257 carries 63.0% of tests (8 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.428$, top operator AS3257 carries 63.0% of tests (8 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 265 | 65.0% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 212 | 52.0% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 65 | 15.9% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 52 | 12.7% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 37 | 9.1% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 24 | 5.9% |
| 7 | [AS34177](https://asrank.caida.org/asns/34177) | CELESTE | FR | 18 | 4.4% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 4 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 44 | 0.57 | [AS174](https://asrank.caida.org/asns/174) (66%) |
| [AS12350](https://asrank.caida.org/asns/12350) (VTX Services SA) | 18 | 1.00 | [AS34177](https://asrank.caida.org/asns/34177) (100%) |
| [AS14813](https://asrank.caida.org/asns/14813) (Columbus Telecommunicati.) | 15 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (27%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 329 | 0.61 | [AS3257](https://asrank.caida.org/asns/3257) (76%) |


### June 2026

Chokepoint coverage: **64.5%** of international tests traverse the single most-used transit AS (AS33576), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.344$, top operator AS6461 carries 46.0% of tests (15 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.349$, top operator AS6461 carries 46.4% of tests (17 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.344$, top operator AS6461 carries 46.0% of tests (15 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 171 | 64.5% |
| 2 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 121 | 45.7% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 92 | 34.7% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 36 | 13.6% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 18 | 6.8% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 7 | 2.6% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 4 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 51 | 0.50 | [AS23520](https://asrank.caida.org/asns/23520) (35%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 214 | 0.46 | [AS6461](https://asrank.caida.org/asns/6461) (54%) |


### July 2026

Chokepoint coverage: **41.7%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.278$, top operator AS23520 carries 39.6% of tests (24 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.270$, top operator AS6461 carries 43.9% of tests (54 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.278$, top operator AS23520 carries 39.6% of tests (24 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 50 | 41.7% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 39 | 32.5% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 30 | 25.0% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 12 | 10.0% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 8 | 6.7% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 71 | 0.64 | [AS23520](https://asrank.caida.org/asns/23520) (54%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 49 | 0.46 | [AS6461](https://asrank.caida.org/asns/6461) (59%) |


### August 2026

Chokepoint coverage: **59.3%** of international tests traverse the single most-used transit AS (AS33576), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.376$, top operator AS3257 carries 56.2% of tests (5 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.422$, top operator AS3257 carries 62.1% of tests (19 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.376$, top operator AS3257 carries 56.2% of tests (5 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 80 | 59.3% |
| 2 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 76 | 56.3% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 46 | 34.1% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 17 | 12.6% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 8 | 5.9% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3 | 2.2% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 2 | 1.5% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 2 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 51 | 0.46 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 19 | 0.37 | [AS3257](https://asrank.caida.org/asns/3257) (47%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 65 | 0.97 | [AS3257](https://asrank.caida.org/asns/3257) (98%) |


### September 2026

Chokepoint coverage: **69.5%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.460$, top operator AS3257 carries 65.9% of tests (25 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.499$, top operator AS3257 carries 68.9% of tests (51 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.467$, top operator AS3257 carries 66.4% of tests (25 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 427 | 69.5% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 251 | 40.9% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 90 | 14.7% |
| 4 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 62 | 10.1% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 51 | 8.3% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 44 | 7.2% |
| 7 | [AS1583054825](https://asrank.caida.org/asns/1583054825) |  | ?? | 3 | 0.5% |
| 8 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 1 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 113 | 0.51 | [AS174](https://asrank.caida.org/asns/174) (45%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 330 | 0.56 | [AS3257](https://asrank.caida.org/asns/3257) (72%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 170 | 0.78 | [AS3257](https://asrank.caida.org/asns/3257) (88%) |


### October 2026

Chokepoint coverage: **64.3%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.429$, top operator AS3257 carries 62.4% of tests (24 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.442$, top operator AS3257 carries 63.6% of tests (35 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.429$, top operator AS3257 carries 62.4% of tests (24 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 416 | 64.3% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 152 | 23.5% |
| 3 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 147 | 22.7% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 91 | 14.1% |
| 5 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 59 | 9.1% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 19 | 2.9% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 8 | 1.2% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 170 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (54%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 364 | 0.62 | [AS3257](https://asrank.caida.org/asns/3257) (77%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 112 | 0.93 | [AS3257](https://asrank.caida.org/asns/3257) (96%) |


### November 2026

Chokepoint coverage: **79.1%** of international tests traverse the single most-used transit AS (AS3257), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.550$, top operator AS3257 carries 72.9% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.559$, top operator AS3257 carries 73.5% of tests (6 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.550$, top operator AS3257 carries 72.9% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 401 | 79.1% |
| 2 | [AS33576](https://asrank.caida.org/asns/33576) | Digicel Group | JM | 252 | 49.7% |
| 3 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 59 | 11.6% |
| 4 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 44 | 8.7% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 27 | 5.3% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 18 | 3.6% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 16 | 3.2% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 4 | 0.8% |
| 9 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) (Cable & Wireless Dominica) | 37 | 0.65 | [AS174](https://asrank.caida.org/asns/174) (73%) |
| [AS14813](https://asrank.caida.org/asns/14813) (Columbus Telecommunicati.) | 9 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS33582](https://asrank.caida.org/asns/33582) (Digicel St.Lucia Ltd) | 7 | 1.00 | [AS3257](https://asrank.caida.org/asns/3257) (100%) |
| [AS40945](https://asrank.caida.org/asns/40945) (SAT TELECOMMUNICATIONS L.) | 401 | 0.63 | [AS3257](https://asrank.caida.org/asns/3257) (78%) |
| [AS395561](https://asrank.caida.org/asns/395561) (Absolute Connections, LLC) | 53 | 0.86 | [AS3257](https://asrank.caida.org/asns/3257) (92%) |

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


### January 2026


### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0936), and lowest for **2 AS hops** (mean loss 0.0020). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 36 | 0.0011 | 0.0020 | [0.0008, 0.0023] |
| 3 | 48 | 0.0240 | 0.0611 | [0.0012, 0.1143] |
| 4 | 39 | 0.1103 | 0.0936 | [0.0203, 0.1327] |
| 5 | 7 | 0.0244 | 0.0755 | [0.0029, 0.1522] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0826), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 42 | 4,779 | 0.0950 | 0.0826 |
| $>5{,}000$ km | 121 | 7,811 | 0.0122 | 0.0643 |

### March 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0458), and lowest for **2 AS hops** (mean loss 0.0013). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 29 | 0.0011 | 0.0013 | [0.0007, 0.0019] |
| 3 | 56 | 0.0030 | 0.0228 | [0.0005, 0.0365] |
| 4 | 77 | 0.0167 | 0.0458 | [0.0000, 0.0708] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0537), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 97 | 4,749 | 0.0142 | 0.0370 |
| $>5{,}000$ km | 217 | 7,725 | 0.0023 | 0.0537 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1428), and lowest for **3 AS hops** (mean loss 0.0729). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 41 | 0.0514 | 0.0729 | [0.0225, 0.1271] |
| 4 | 44 | 0.0712 | 0.0863 | [0.0203, 0.1402] |
| 5 | 3 | 0.1835 | 0.1428 | [0.0917, 0.2141] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0722), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 63 | 4,749 | 0.0483 | 0.0651 |
| $>5{,}000$ km | 104 | 7,321 | 0.0406 | 0.0722 |

### May 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0895), and lowest for **3 AS hops** (mean loss 0.0569). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 114 | 0.0292 | 0.0569 | [0.0001, 0.1158] |
| 4 | 119 | 0.0732 | 0.0807 | [0.0068, 0.1354] |
| 5 | 14 | 0.0878 | 0.0895 | [0.0555, 0.1369] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0834), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2 | 372 | 0.0834 | 0.0834 |
| 1,000–5,000 km | 196 | 4,749 | 0.0347 | 0.0595 |
| $>5{,}000$ km | 210 | 7,321 | 0.0189 | 0.0666 |

### June 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0956), and lowest for **5 AS hops** (mean loss 0.0624). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 38 | 0.0718 | 0.0661 | [0.0000, 0.1133] |
| 4 | 41 | 0.1066 | 0.0956 | [0.0019, 0.1406] |
| 5 | 10 | 0.0192 | 0.0624 | [0.0000, 0.1093] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0767), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 75 | 4,749 | 0.0870 | 0.0767 |
| $>5{,}000$ km | 190 | 8,383 | 0.0105 | 0.0601 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0995), and lowest for **2 AS hops** (mean loss 0.0026). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3 | 0.0028 | 0.0026 | [0.0019, 0.0035] |
| 3 | 46 | 0.0845 | 0.0900 | [0.0544, 0.1186] |
| 4 | 12 | 0.0803 | 0.0995 | [0.0665, 0.1318] |
| 5 | 1 | 0.0695 | 0.0695 | [0.0695, 0.0695] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0952), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 76 | 4,759 | 0.0857 | 0.0952 |
| $>5{,}000$ km | 44 | 9,715 | 0.0032 | 0.0367 |

### August 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1184), and lowest for **5 AS hops** (mean loss 0.0006). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 30 | 0.1588 | 0.1184 | [0.0487, 0.1712] |
| 4 | 32 | 0.1225 | 0.1024 | [0.0060, 0.1694] |
| 5 | 3 | 0.0000 | 0.0006 | [0.0000, 0.0009] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0782), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 111 | 4,753 | 0.0502 | 0.0782 |
| $>5{,}000$ km | 24 | 7,350 | 0.0032 | 0.0484 |

### September 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1151), and lowest for **2 AS hops** (mean loss 0.0515). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0515 | 0.0515 | [0.0515, 0.0515] |
| 3 | 173 | 0.0336 | 0.0672 | [0.0032, 0.0884] |
| 4 | 177 | 0.0674 | 0.0820 | [0.0021, 0.1421] |
| 5 | 9 | 0.1553 | 0.1151 | [0.0852, 0.1671] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0817), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 467 | 4,760 | 0.0453 | 0.0702 |
| $>5{,}000$ km | 147 | 7,344 | 0.0417 | 0.0817 |

### October 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1152), and lowest for **3 AS hops** (mean loss 0.0746). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 206 | 0.0339 | 0.0746 | [0.0009, 0.1210] |
| 4 | 183 | 0.0641 | 0.0927 | [0.0228, 0.1731] |
| 5 | 14 | 0.1158 | 0.1152 | [0.0009, 0.1636] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0792), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 496 | 4,773 | 0.0457 | 0.0792 |
| $>5{,}000$ km | 151 | 7,376 | 0.0186 | 0.0734 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0727), and lowest for **3 AS hops** (mean loss 0.0429). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 213 | 0.0092 | 0.0429 | [0.0000, 0.0697] |
| 4 | 209 | 0.0051 | 0.0473 | [0.0000, 0.0684] |
| 5 | 22 | 0.0308 | 0.0727 | [0.0028, 0.1464] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0541), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 290 | 4,778 | 0.0021 | 0.0383 |
| $>5{,}000$ km | 217 | 7,518 | 0.0092 | 0.0541 |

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

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### January 2026

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### February 2026

Only 0.0% of schools (0 of 5) are underserved (RTT $\geq 126.2$ ms and loss $\geq 0.0881$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 126.2$ ms, loss $\geq 0.0881$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 3 | 126.2 | 61.3 | 0.0674 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 1 | 0.2 | 24.0 | 0.0011 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 1 | 113.5 | 56.9 | 0.1158 | 0 |

### March 2026

Only 0.0% of schools (0 of 8) are underserved (RTT $\geq 137.2$ ms and loss $\geq 0.0230$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **8**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 137.2$ ms, loss $\geq 0.0230$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 5 | 127.8 | 132.7 | 0.0073 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 1 | 0.2 | 16.6 | 0.0010 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 1 | 112.5 | 63.4 | 0.1311 | 0 |
| [AS14813](https://asrank.caida.org/asns/14813) | 1 | 147.7 | 16.9 | 0.0046 | 0 |

### April 2026

Only 0.0% of schools (0 of 9) are underserved (RTT $\geq 140.6$ ms and loss $\geq 0.0616$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **9**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 140.6$ ms, loss $\geq 0.0616$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 5 | 140.6 | 89.0 | 0.0511 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 3 | 109.7 | 79.6 | 0.1252 | 0 |
| [AS14813](https://asrank.caida.org/asns/14813) | 1 | 122.5 | 12.8 | 0.0296 | 0 |

### May 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 137.7$ ms and loss $\geq 0.0875$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 137.7$ ms, loss $\geq 0.0875$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 6 | 137.7 | 65.2 | 0.0297 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 3 | 105.2 | 74.3 | 0.1462 | 0 |
| [AS12350](https://asrank.caida.org/asns/12350) | 1 | 28.8 | 18.2 | 0.0000 | 0 |
| [AS14813](https://asrank.caida.org/asns/14813) | 1 | 124.9 | 20.1 | 0.0032 | 0 |

### June 2026

14.3% of schools (1 of 7) are underserved (RTT $\geq 129.0$ ms and loss $\geq 0.0446$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **1** (14.3%)
- Thresholds: RTT $\geq 129.0$ ms, loss $\geq 0.0446$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 6 | 126.9 | 57.5 | 0.0089 | 1 |
| [AS11139](https://asrank.caida.org/asns/11139) | 1 | 106.8 | 48.9 | 0.1193 | 0 |

### July 2026

Only 0.0% of schools (0 of 7) are underserved (RTT $\geq 119.7$ ms and loss $\geq 0.0707$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **7**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 119.7$ ms, loss $\geq 0.0707$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 5 | 118.2 | 13.8 | 0.0099 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 2 | 106.2 | 58.2 | 0.1197 | 0 |

### August 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 114.8$ ms and loss $\geq 0.1477$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 114.8$ ms, loss $\geq 0.1477$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS395561](https://asrank.caida.org/asns/395561) | 5 | 110.9 | 56.0 | 0.0074 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 4 | 96.9 | 103.0 | 0.1654 | 0 |
| [AS40945](https://asrank.caida.org/asns/40945) | 2 | 115.5 | 97.0 | 0.0031 | 0 |

### September 2026

Only 6.7% of schools (1 of 15) are underserved (RTT $\geq 113.7$ ms and loss $\geq 0.1085$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **1** (6.7%)
- Thresholds: RTT $\geq 113.7$ ms, loss $\geq 0.1085$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 7 | 107.5 | 61.6 | 0.0813 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 5 | 101.9 | 97.8 | 0.1791 | 0 |
| [AS395561](https://asrank.caida.org/asns/395561) | 3 | 114.2 | 74.3 | 0.0814 | 1 |

### October 2026

Only 5.9% of schools (1 of 17) are underserved (RTT $\geq 111.4$ ms and loss $\geq 0.1763$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **17**
- Underserved (top quartile RTT + loss): **1** (5.9%)
- Thresholds: RTT $\geq 111.4$ ms, loss $\geq 0.1763$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS11139](https://asrank.caida.org/asns/11139) | 6 | 101.4 | 98.8 | 0.1805 | 0 |
| [AS40945](https://asrank.caida.org/asns/40945) | 6 | 103.2 | 57.0 | 0.0140 | 0 |
| [AS395561](https://asrank.caida.org/asns/395561) | 5 | 101.4 | 70.5 | 0.0781 | 1 |

### November 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 130.3$ ms and loss $\geq 0.0591$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 130.3$ ms, loss $\geq 0.0591$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS40945](https://asrank.caida.org/asns/40945) | 8 | 111.5 | 51.6 | 0.0028 | 0 |
| [AS11139](https://asrank.caida.org/asns/11139) | 2 | 105.3 | 61.0 | 0.0756 | 0 |
| [AS14813](https://asrank.caida.org/asns/14813) | 1 | 142.0 | 2.5 | 0.0000 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 495 of 507 traceroutes (97.6%) were attributed to a school, covering 21 of 27 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

6 tests counted here are recorded by GIGA's API under another country. GIGA's school registry places them in Dominica, so they stay.

**One IP is not one school.** 52 client IPs carry 21 schools: counting IPs overstates the school count by $2.48\times$. 10 IPs (19.2%) serve more than one school (up to 4), and 15 schools (71.4%) appear on more than one IP (up to 9). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 16 schools with at least 5 attributed tests, median RTT across schools is 110 ms and 1 (6.2%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.2% of their tests on average, and take a median of 4 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 17% of the variance in school median RTT (log scale; 2 ISPs, 14 schools), leaving 83% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| AS path length vs median RTT | $+0.70$ | $0.003$ | 16 | yes |
| Transit countries vs median RTT | $-0.20$ | $0.451$ | 16 | no |
| Path churn vs median loss | $-0.31$ | $0.241$ | 16 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 1 distinct IXPs; 1 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 1 | 0.2% | 1 | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `e497f927` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 7 | 139 | 6.4 | 0.000 | 0% | — | 4 |  |
| `a6d956a3` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 30 | 135 | 55.4 | 0.020 | 3% | [IX.br (PTT.br) Rio de Janeiro: ATM/MPLA](https://www.peeringdb.com/search?q=IX.br%20%28PTT.br%29%20Rio%20de%20Janeiro%3A%20ATM/MPLA) | 4 |  |
| `344f882e` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 19 | 126 | 63.5 | 0.068 | 0% | — | 4 | yes |
| `1c6ebb3b` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 51 | 124 | 30.6 | 0.000 | 0% | — | 4 |  |
| `3b479fc9` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Roseau-Saint George-DM | 7 | 120 | 29.5 | 0.001 | 0% | — | 3 |  |
| `5b255a4b` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 13 | 120 | 104.4 | 0.062 | 0% | — | 3 |  |
| `ec7622f3` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 78 | 117 | 167.0 | 0.004 | 0% | — | 4 |  |
| `866054a5` | Cable & Wireless Dominica ([AS11139](https://asrank.caida.org/asns/11139)) | Roseau-Saint George-DM | 45 | 110 | 31.6 | 0.067 | 0% | — | 4 |  |
| `6a7dcf21` | SAT TELECOMMUNICATIONS LTD ([AS40945](https://asrank.caida.org/asns/40945)) | Roseau-Saint George-DM | 24 | 110 | 69.9 | 0.066 | 0% | — | 3 |  |
| `c64b4e22` | Absolute Connections, LLC ([AS395561](https://asrank.caida.org/asns/395561)) | Roseau-Saint George-DM | 12 | 105 | 10.3 | 0.000 | 0% | — | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| SAT TELECOMMUNICATIONS LTD | [AS40945](https://asrank.caida.org/asns/40945) | 10 | 119 | 20 | 0% ± 1% | 1 |
| Absolute Connections, LLC | [AS395561](https://asrank.caida.org/asns/395561) | 4 | 101 | 12 | 0% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 279 of 495 attributed tests (56.4%) reported a Wi-Fi link, across 15 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **3% of Wi-Fi tests (9, across 2 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.03 km from the school GIGA has registered, but 0 km at the 90th percentile and 3 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 13 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ac | 8 | 62% |
| Generation | 802.11n | 4 | 31% |
| Generation | 802.11ax | 1 | 8% |
| Band | 5 GHz | 7 | 54% |
| Band | 2.4 GHz | 6 | 46% |
| Security | WPA2 | 13 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 200 Mb/s against a median measured 53.1 Mb/s — a ratio of 0.21. Only 12.2% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

9 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.39$ | $0.185$ | 13 | no |
| Signal strength vs RTT | $-0.52$ | $0.066$ | 13 | no |
| Signal strength vs loss | $-0.16$ | $0.594$ | 13 | no |
| Radio rate vs throughput | $+0.58$ | $0.039$ | 13 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 21% (2 groups, 13 schools); Wi-Fi generation explains 19% (2 groups, 12 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 5 GHz | 7 | 69.9 | 200 | -53 | 110 |
| 2.4 GHz | 6 | 30.1 | 140 | -57 | 122 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11ac | 8 | 66.7 | 200 | 110 |
| 802.11n | 4 | 30.1 | 144 | 122 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### February 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### March 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### April 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### May 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### June 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### July 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### August 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### September 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### October 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### November 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### December 2025

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### January 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._


### February 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **122.1 ms** between the best hour (01:00, 0.2 ms) and the worst (11:00, 122.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (25 tests); quietest: 01:00 (1)
- Median RTT: best at 01:00 (0.2 ms), worst at 11:00 (122.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 22 | 114.7 | 34.9 | 0.0060 |
| Tuesday | 23 | 117.1 | 54.7 | 0.0063 |
| Wednesday | 35 | 115.5 | 60.2 | 0.0755 |
| Thursday | 40 | 118.7 | 61.6 | 0.0432 |
| Friday | 27 | 115.4 | 57.0 | 0.0034 |
| Saturday | 21 | 114.7 | 68.5 | 0.0030 |
| Sunday | 19 | 0.3 | 68.2 | 0.0010 |

- Tests/day: mean=6, min=1, max=18
- IPs/day: mean=2

### March 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **137.8 ms** between the best hour (01:00, 0.1 ms) and the worst (11:00, 138.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (56 tests); quietest: 20:00 (1)
- Median RTT: best at 01:00 (0.1 ms), worst at 11:00 (138.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 77 | 128.3 | 67.9 | 0.0036 |
| Tuesday | 67 | 124.6 | 107.4 | 0.0142 |
| Wednesday | 41 | 127.0 | 67.3 | 0.0015 |
| Thursday | 39 | 119.7 | 135.5 | 0.0039 |
| Friday | 43 | 127.2 | 37.1 | 0.0181 |
| Saturday | 24 | 124.9 | 53.5 | 0.0010 |
| Sunday | 27 | 120.2 | 49.8 | 0.0023 |

- Tests/day: mean=10, min=1, max=32
- IPs/day: mean=4

### April 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **35.1 ms** between the best hour (15:00, 109.1 ms) and the worst (01:00, 144.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (24 tests); quietest: 01:00 (1)
- Median RTT: best at 15:00 (109.1 ms), worst at 01:00 (144.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 16 | 135.4 | 80.8 | 0.0434 |
| Tuesday | 47 | 133.7 | 80.7 | 0.0190 |
| Wednesday | 36 | 133.1 | 59.1 | 0.0872 |
| Thursday | 49 | 124.7 | 59.0 | 0.0511 |
| Friday | 5 | 116.9 | 122.7 | 0.0633 |
| Saturday | 10 | 134.0 | 122.4 | 0.0093 |
| Sunday | 6 | 119.3 | 135.6 | 0.0281 |

- Tests/day: mean=8, min=1, max=23
- IPs/day: mean=3

### May 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **139.7 ms** between the best hour (04:00, 18.5 ms) and the worst (17:00, 158.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (63 tests); quietest: 02:00 (1)
- Median RTT: best at 04:00 (18.5 ms), worst at 17:00 (158.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 43 | 130.4 | 86.9 | 0.0442 |
| Tuesday | 77 | 139.4 | 61.8 | 0.0345 |
| Wednesday | 81 | 133.0 | 62.2 | 0.0478 |
| Thursday | 88 | 128.9 | 51.4 | 0.0120 |
| Friday | 79 | 135.6 | 58.1 | 0.0330 |
| Saturday | 14 | 142.0 | 123.3 | 0.0153 |
| Sunday | 26 | 118.7 | 86.1 | 0.0487 |

- Tests/day: mean=14, min=2, max=33
- IPs/day: mean=5

### June 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **33.2 ms** between the best hour (16:00, 110.7 ms) and the worst (17:00, 143.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (53 tests); quietest: 01:00 (1)
- Median RTT: best at 16:00 (110.7 ms), worst at 17:00 (143.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 76 | 125.6 | 61.0 | 0.0204 |
| Tuesday | 43 | 125.5 | 43.9 | 0.0251 |
| Wednesday | 49 | 124.9 | 61.5 | 0.0100 |
| Thursday | 30 | 121.6 | 54.8 | 0.0935 |
| Friday | 44 | 118.4 | 64.6 | 0.0222 |
| Saturday | 12 | 117.5 | 181.8 | 0.0000 |
| Sunday | 11 | 118.1 | 147.3 | 0.0000 |

- Tests/day: mean=10, min=2, max=18
- IPs/day: mean=4

### July 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **24.9 ms** between the best hour (15:00, 102.7 ms) and the worst (14:00, 127.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (20 tests); quietest: 02:00 (1)
- Median RTT: best at 15:00 (102.7 ms), worst at 14:00 (127.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 22 | 112.7 | 23.8 | 0.0590 |
| Tuesday | 19 | 119.7 | 20.7 | 0.0604 |
| Wednesday | 23 | 120.2 | 28.7 | 0.0466 |
| Thursday | 26 | 112.8 | 42.4 | 0.0967 |
| Friday | 22 | 115.7 | 14.5 | 0.0819 |
| Saturday | 3 | 120.6 | 7.3 | 0.1058 |
| Sunday | 5 | 113.8 | 5.2 | 0.0042 |

- Tests/day: mean=5, min=1, max=10
- IPs/day: mean=2

### August 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **31.9 ms** between the best hour (16:00, 90.0 ms) and the worst (21:00, 121.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (27 tests); quietest: 18:00 (1)
- Median RTT: best at 16:00 (90.0 ms), worst at 21:00 (121.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 31 | 105.1 | 67.1 | 0.0732 |
| Tuesday | 32 | 101.5 | 59.5 | 0.0482 |
| Wednesday | 19 | 114.1 | 64.9 | 0.0125 |
| Thursday | 22 | 100.3 | 72.9 | 0.0608 |
| Friday | 25 | 111.5 | 58.3 | 0.0041 |
| Saturday | 3 | 121.1 | 3.3 | 0.0007 |
| Sunday | 3 | 109.2 | 8.9 | 0.0481 |

- Tests/day: mean=5, min=1, max=13
- IPs/day: mean=2

### September 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **93.8 ms** between the best hour (01:00, 82.2 ms) and the worst (02:00, 176.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (151 tests); quietest: 02:00 (1)
- Median RTT: best at 01:00 (82.2 ms), worst at 02:00 (176.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 104 | 109.6 | 61.1 | 0.0550 |
| Tuesday | 136 | 110.4 | 45.4 | 0.0329 |
| Wednesday | 123 | 111.2 | 73.9 | 0.0496 |
| Thursday | 102 | 103.3 | 43.4 | 0.0471 |
| Friday | 95 | 112.8 | 54.7 | 0.0387 |
| Saturday | 28 | 110.4 | 98.3 | 0.0593 |
| Sunday | 26 | 104.9 | 140.5 | 0.0648 |

- Tests/day: mean=20, min=2, max=47
- IPs/day: mean=8

### October 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **110.6 ms** between the best hour (17:00, 92.0 ms) and the worst (02:00, 202.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (130 tests); quietest: 22:00 (1)
- Median RTT: best at 17:00 (92.0 ms), worst at 02:00 (202.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 125 | 110.0 | 48.8 | 0.0589 |
| Tuesday | 140 | 112.1 | 45.6 | 0.0526 |
| Wednesday | 100 | 113.1 | 48.4 | 0.0369 |
| Thursday | 115 | 106.5 | 49.3 | 0.0349 |
| Friday | 113 | 109.7 | 70.5 | 0.0325 |
| Saturday | 33 | 103.7 | 149.7 | 0.0209 |
| Sunday | 21 | 102.1 | 79.4 | 0.0043 |

- Tests/day: mean=21, min=2, max=53
- IPs/day: mean=7

### November 2026

_Day-of-week and hour-of-day are in local time (America/Dominica)._

There is a pronounced diurnal RTT swing of **34.1 ms** between the best hour (19:00, 104.5 ms) and the worst (02:00, 138.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (81 tests); quietest: 02:00 (1)
- Median RTT: best at 19:00 (104.5 ms), worst at 02:00 (138.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 113 | 112.5 | 71.7 | 0.0043 |
| Tuesday | 74 | 114.6 | 69.2 | 0.0438 |
| Wednesday | 71 | 112.1 | 73.0 | 0.0058 |
| Thursday | 97 | 110.1 | 73.7 | 0.0119 |
| Friday | 85 | 112.6 | 62.5 | 0.0051 |
| Saturday | 37 | 111.6 | 188.1 | 0.0002 |
| Sunday | 30 | 108.9 | 192.8 | 0.0015 |

- Tests/day: mean=17, min=4, max=39
- IPs/day: mean=6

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

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 69.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 93.8% | 48 |
| bog05 | 23.9% | 71 |
| bvb1916 | 100.0% | 17 |
| mia02 | 100.0% | 22 |
| mia04 | 100.0% | 14 |
| mia05 | 100.0% | 15 |

The median detour ratio $\rho = 4.27$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 1274.56$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1274.56, median=4.27
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.86 | 2.62 | 48 |
| bog05 | 3.74 | 4.25 | 71 |
| bvb1916 | 9.07 | 8.98 | 17 |
| mia02 | 4236.12 | 3605.13 | 22 |
| mia04 | 4905.87 | 4755.80 | 14 |
| mia05 | 5060.59 | 5181.45 | 15 |

Path stability is moderate: 54.5% of flows use a single AS path, with an average of 1.64 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 11
- Mean distinct AS paths per flow: 1.64
- Flows with a single stable path: 54.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 187 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 50.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 50.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 65.2% | 158 |
| bog05 | 9.2% | 109 |
| bvb1916 | 33.3% | 3 |
| mia02 | 100.0% | 16 |
| mia04 | 100.0% | 13 |
| mia05 | 100.0% | 19 |

The median detour ratio $\rho = 4.03$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 469.08$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=469.08, median=4.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.67 | 2.62 | 158 |
| bog05 | 4.11 | 4.23 | 109 |
| bvb1916 | 10.54 | 11.11 | 3 |
| mia02 | 3076.64 | 3146.72 | 16 |
| mia04 | 3256.38 | 3250.73 | 13 |
| mia05 | 2976.26 | 2997.94 | 19 |

Path stability is low: only 33.3% of flows consistently use the same AS path, averaging 1.73 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 15
- Mean distinct AS paths per flow: 1.73
- Flows with a single stable path: 33.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 318 measurements have a reverse traceroute (1.3%)

### April 2026

Reachability is low at 52.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 52.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 71.6% | 74 |
| bog05 | 34.1% | 91 |
| bvb1916 | 100.0% | 4 |

The median detour ratio $\rho = 2.93$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.38, median=2.93
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.55 | 2.60 | 74 |
| bog05 | 4.73 | 4.00 | 91 |
| bvb1916 | 11.85 | 11.92 | 4 |

Path stability is low: only 36.8% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 19
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 36.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 34 / 169 measurements have a reverse traceroute (20.1%)

### May 2026

Reachability is low at 60.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 75.6% | 180 |
| bog05 | 36.9% | 176 |
| bvb1916 | 87.5% | 32 |
| trn02 | 90.0% | 20 |

The median detour ratio $\rho = 2.90$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.45$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.45, median=2.90
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.99 | 2.60 | 180 |
| bog05 | 4.06 | 4.00 | 176 |
| bvb1916 | 11.53 | 9.13 | 32 |
| trn02 | 9.66 | 10.57 | 20 |

Path stability is moderate: 50.0% of flows use a single AS path, with an average of 1.96 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 26
- Mean distinct AS paths per flow: 1.96
- Flows with a single stable path: 50.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 94 / 408 measurements have a reverse traceroute (23.0%)

### June 2026

Reachability is low at 33.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 33.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 75.8% | 66 |
| bog05 | 11.6% | 181 |
| bvb1916 | 100.0% | 18 |

The median detour ratio $\rho = 4.01$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.74, median=4.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.98 | 2.62 | 66 |
| bog05 | 4.76 | 4.27 | 181 |
| bvb1916 | 11.04 | 10.99 | 18 |

Path stability is low: only 44.4% of flows consistently use the same AS path, averaging 1.56 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 18
- Mean distinct AS paths per flow: 1.56
- Flows with a single stable path: 44.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 89 / 265 measurements have a reverse traceroute (33.6%)

### July 2026

Reachability is low at 51.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 51.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 34.6% | 26 |
| bog05 | 54.4% | 90 |
| bvb1916 | 100.0% | 4 |

The median detour ratio $\rho = 2.63$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.91, median=2.63
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 4.12 | 2.65 | 26 |
| bog05 | 3.60 | 2.63 | 90 |
| bvb1916 | 9.66 | 9.19 | 4 |

Path stability is low: only 45.5% of flows consistently use the same AS path, averaging 1.55 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 11
- Mean distinct AS paths per flow: 1.55
- Flows with a single stable path: 45.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 46 / 120 measurements have a reverse traceroute (38.3%)

### August 2026

Reachability is low at 48.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 48.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 38.1% | 63 |
| bog05 | 53.1% | 64 |
| bvb1916 | 87.5% | 8 |

The median detour ratio $\rho = 2.62$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.07, median=2.62
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.77 | 2.62 | 63 |
| bog05 | 2.92 | 2.59 | 64 |
| bvb1916 | 6.53 | 5.12 | 8 |

Path stability is high: 84.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 19
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 84.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 86 / 135 measurements have a reverse traceroute (63.7%)

### September 2026

Reachability is low at 58.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 64.1% | 259 |
| bog05 | 54.2% | 262 |
| bvb1916 | 55.3% | 47 |
| dfw02 | 25.0% | 12 |
| dfw03 | 57.1% | 7 |
| dfw08 | 40.0% | 10 |
| dfw13 | 100.0% | 1 |
| dfw15830 | 100.0% | 6 |
| dfw396982 | 100.0% | 6 |
| oma03 | 50.0% | 4 |

The median detour ratio $\rho = 2.61$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.00, median=2.61
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.74 | 2.62 | 259 |
| bog05 | 2.81 | 2.59 | 262 |
| bvb1916 | 6.92 | 6.18 | 47 |
| dfw02 | 1.31 | 1.31 | 12 |
| dfw03 | 1.31 | 1.31 | 7 |
| dfw08 | 1.30 | 1.30 | 10 |
| dfw13 | 1.00 | 1.00 | 1 |
| dfw15830 | 3.59 | 3.59 | 6 |
| dfw396982 | 1.00 | 1.00 | 6 |
| oma03 | 1.12 | 1.12 | 4 |

Path stability is low: only 30.6% of flows consistently use the same AS path, averaging 1.94 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 36
- Mean distinct AS paths per flow: 1.94
- Flows with a single stable path: 30.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 271 / 614 measurements have a reverse traceroute (44.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.5

### October 2026

Reachability is low at 62.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 62.9% | 299 |
| bog05 | 59.2% | 316 |
| bvb1916 | 87.5% | 32 |

The median detour ratio $\rho = 2.62$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.25, median=2.62
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 2.94 | 2.62 | 299 |
| bog05 | 2.88 | 2.59 | 316 |
| bvb1916 | 9.78 | 9.10 | 32 |

Path stability is moderate: 60.0% of flows use a single AS path, with an average of 1.40 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 35
- Mean distinct AS paths per flow: 1.40
- Flows with a single stable path: 60.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 395 / 647 measurements have a reverse traceroute (61.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 3.5

### November 2026

Reachability stands at 87.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 87.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 87.6% | 249 |
| bog05 | 87.8% | 222 |
| bvb1916 | 86.1% | 36 |

The median detour ratio $\rho = 2.71$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.46, median=2.71
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 3.22 | 2.71 | 249 |
| bog05 | 3.15 | 2.59 | 222 |
| bvb1916 | 7.09 | 4.03 | 36 |

Path stability is moderate: 60.0% of flows use a single AS path, with an average of 1.44 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 25
- Mean distinct AS paths per flow: 1.44
- Flows with a single stable path: 60.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 238 / 507 measurements have a reverse traceroute (46.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.4, reverse: 3.7

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### February 2026

The single largest RTT contributor is **AS6762**, adding a mean of **92.5 ms** per traceroute (76.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 92.5 | 94.0 | 76.3% | 71 |
| [AS3257](https://asrank.caida.org/asns/3257) | 964.7 | 100.3 | 2683.2% | 63 |
| [AS6461](https://asrank.caida.org/asns/6461) | 24.5 | 10.7 | 275.1% | 60 |
| [AS33576](https://asrank.caida.org/asns/33576) | 39.7 | 29.6 | 31.5% | 52 |
| [AS9009](https://asrank.caida.org/asns/9009) | 103.4 | 6.2 | 50847.1% | 51 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.6 | 56.2 | 48.1% | 48 |
| [AS40945](https://asrank.caida.org/asns/40945) | 8.1 | 0.0 | 5.1% | 46 |
| [AS23520](https://asrank.caida.org/asns/23520) | 11.4 | 0.1 | 8.1% | 33 |
| [AS174](https://asrank.caida.org/asns/174) | 10.7 | 1.0 | 480.7% | 32 |
| [AS2914](https://asrank.caida.org/asns/2914) | 1.7 | 0.3 | 63.5% | 28 |

By country, **US** contributes the most to RTT with a mean of 58.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 58.2 | 0.0 | 1,243 |
| CO | 41.6 | 54.9 | 174 |
| DM | 4.6 | 0.0 | 115 |
| ES | 0.0 | 0.0 | 96 |
| BR | 31.0 | 21.1 | 72 |
| RO | 0.6 | 0.0 | 51 |
| CW | 9.1 | 0.0 | 27 |
| us | 3.3 | 0.2 | 13 |

### March 2026

The single largest RTT contributor is **AS3257**, adding a mean of **89.7 ms** per traceroute (3110.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 89.7 | 66.5 | 3110.8% | 161 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.0 | 55.2 | 45.3% | 157 |
| [AS33576](https://asrank.caida.org/asns/33576) | 53.8 | 57.0 | 41.2% | 153 |
| [AS6461](https://asrank.caida.org/asns/6461) | 26.4 | 16.5 | 360.7% | 120 |
| [AS6762](https://asrank.caida.org/asns/6762) | 86.8 | 90.8 | 68.9% | 109 |
| [AS40945](https://asrank.caida.org/asns/40945) | 4.8 | 0.0 | 3.8% | 98 |
| [AS9009](https://asrank.caida.org/asns/9009) | 40.4 | 2.8 | 17283.6% | 47 |
| [AS174](https://asrank.caida.org/asns/174) | 4.0 | 1.2 | 910.3% | 22 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.4 | 0.3 | 127.9% | 19 |
| [AS23520](https://asrank.caida.org/asns/23520) | 22.8 | 13.5 | 18.7% | 18 |

By country, **US** contributes the most to RTT with a mean of 16.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 16.4 | 0.5 | 1,885 |
| CO | 38.4 | 53.1 | 426 |
| DM | 4.0 | 0.0 | 131 |
| ES | 0.0 | 0.0 | 47 |
| RO | 0.4 | 0.0 | 47 |
| BR | 35.4 | 61.4 | 11 |
| CW | 7.3 | 0.0 | 9 |
| GB | 2.4 | 0.2 | 8 |

### April 2026

The single largest RTT contributor is **AS33576**, adding a mean of **52.1 ms** per traceroute (37.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS33576](https://asrank.caida.org/asns/33576) | 52.1 | 49.5 | 37.2% | 94 |
| [AS6762](https://asrank.caida.org/asns/6762) | 86.7 | 91.2 | 68.6% | 91 |
| [AS3257](https://asrank.caida.org/asns/3257) | 62.3 | 27.3 | 47.0% | 87 |
| [AS12956](https://asrank.caida.org/asns/12956) | 61.5 | 56.3 | 45.5% | 74 |
| [AS40945](https://asrank.caida.org/asns/40945) | 12.2 | 0.0 | 7.9% | 57 |
| [AS6461](https://asrank.caida.org/asns/6461) | 34.6 | 39.6 | 25.8% | 42 |
| [AS23520](https://asrank.caida.org/asns/23520) | 8.5 | 0.0 | 6.3% | 32 |
| [AS11139](https://asrank.caida.org/asns/11139) | 8.0 | 3.4 | 5.2% | 27 |
| [AS174](https://asrank.caida.org/asns/174) | 44.1 | 57.2 | 41.6% | 14 |
| [AS14813](https://asrank.caida.org/asns/14813) | 0.0 | 0.0 | 0.0% | 4 |

By country, **US** contributes the most to RTT with a mean of 14.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 14.9 | 0.2 | 1,016 |
| CO | 40.5 | 54.0 | 244 |
| DM | 6.8 | 0.0 | 133 |
| CW | 2.9 | 0.0 | 27 |
| BR | 38.5 | 44.9 | 14 |
| PR | 7.2 | 3.1 | 8 |
| DE | 6.2 | 1.8 | 3 |
| GB | 0.0 | 0.0 | 2 |

### May 2026

The single largest RTT contributor is **AS3257**, adding a mean of **34.9 ms** per traceroute (25.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 34.9 | 13.4 | 25.3% | 265 |
| [AS33576](https://asrank.caida.org/asns/33576) | 51.9 | 49.3 | 37.0% | 212 |
| [AS40945](https://asrank.caida.org/asns/40945) | 12.0 | 0.0 | 7.2% | 188 |
| [AS12956](https://asrank.caida.org/asns/12956) | 62.4 | 56.6 | 46.0% | 180 |
| [AS6762](https://asrank.caida.org/asns/6762) | 81.7 | 81.5 | 63.9% | 176 |
| [AS6461](https://asrank.caida.org/asns/6461) | 38.0 | 36.0 | 26.2% | 65 |
| [AS23520](https://asrank.caida.org/asns/23520) | 13.4 | 0.0 | 10.7% | 52 |
| [AS174](https://asrank.caida.org/asns/174) | 46.3 | 58.8 | 44.2% | 37 |
| [AS11139](https://asrank.caida.org/asns/11139) | 2.8 | 2.0 | 2.6% | 35 |
| [AS2914](https://asrank.caida.org/asns/2914) | 2.6 | 0.2 | 1.2% | 24 |

By country, **US** contributes the most to RTT with a mean of 13.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.7 | 0.4 | 2,134 |
| CO | 38.2 | 53.8 | 556 |
| DM | 8.3 | 0.0 | 282 |
| BR | 28.8 | 12.5 | 165 |
| CH | 0.4 | 0.0 | 116 |
| FR | 3.5 | 1.1 | 74 |
| CW | 0.1 | 0.0 | 35 |
| IT | 11.8 | 14.8 | 24 |

### June 2026

The single largest RTT contributor is **AS6762**, adding a mean of **83.1 ms** per traceroute (67.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 83.1 | 85.2 | 67.9% | 181 |
| [AS33576](https://asrank.caida.org/asns/33576) | 39.2 | 30.9 | 29.6% | 171 |
| [AS6461](https://asrank.caida.org/asns/6461) | 37.3 | 37.5 | 29.1% | 121 |
| [AS3257](https://asrank.caida.org/asns/3257) | 28.0 | 9.6 | 20.2% | 92 |
| [AS12956](https://asrank.caida.org/asns/12956) | 60.7 | 56.6 | 45.3% | 70 |
| [AS40945](https://asrank.caida.org/asns/40945) | 7.8 | 3.7 | 4.6% | 53 |
| [AS11139](https://asrank.caida.org/asns/11139) | 1.6 | 0.4 | 1.4% | 36 |
| [AS23520](https://asrank.caida.org/asns/23520) | 10.1 | 0.2 | 6.3% | 36 |
| [AS174](https://asrank.caida.org/asns/174) | 35.9 | 56.3 | 32.5% | 18 |
| [AS2914](https://asrank.caida.org/asns/2914) | 0.4 | 0.0 | 0.2% | 7 |

By country, **US** contributes the most to RTT with a mean of 8.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.4 | 0.0 | 2,168 |
| CO | 48.8 | 56.9 | 318 |
| DM | 4.0 | 0.0 | 131 |
| BR | 24.1 | 9.6 | 96 |
| PR | 8.0 | 0.9 | 15 |
| CW | 12.5 | 1.7 | 13 |
| us | 0.4 | 0.0 | 7 |
| DE | 2.1 | 2.1 | 2 |

### July 2026

The single largest RTT contributor is **AS6762**, adding a mean of **95.4 ms** per traceroute (81.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS6762](https://asrank.caida.org/asns/6762) | 95.4 | 92.9 | 81.4% | 90 |
| [AS11139](https://asrank.caida.org/asns/11139) | 7.6 | 1.5 | 6.2% | 50 |
| [AS23520](https://asrank.caida.org/asns/23520) | 5.4 | 0.0 | 3.3% | 50 |
| [AS33576](https://asrank.caida.org/asns/33576) | 37.1 | 34.6 | 30.0% | 39 |
| [AS6461](https://asrank.caida.org/asns/6461) | 34.1 | 36.3 | 27.2% | 30 |
| [AS12956](https://asrank.caida.org/asns/12956) | 54.9 | 53.9 | 54.0% | 26 |
| [AS174](https://asrank.caida.org/asns/174) | 48.6 | 61.0 | 45.5% | 12 |
| [AS40945](https://asrank.caida.org/asns/40945) | 26.6 | 24.0 | 17.2% | 12 |
| [AS3257](https://asrank.caida.org/asns/3257) | 26.2 | 31.1 | 23.9% | 8 |
| [AS1916](https://asrank.caida.org/asns/1916) | 14.5 | 14.5 | 7.3% | 2 |

By country, **US** contributes the most to RTT with a mean of 10.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.8 | 0.7 | 576 |
| DM | 5.4 | 0.0 | 165 |
| CO | 51.5 | 58.8 | 137 |
| BR | 25.7 | 8.5 | 20 |
| PR | 8.5 | 4.9 | 9 |
| ES | 19.6 | 31.4 | 5 |

### August 2026

The single largest RTT contributor is **AS33576**, adding a mean of **0.7 ms** per traceroute (0.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS33576](https://asrank.caida.org/asns/33576) | 0.7 | 0.0 | 0.6% | 80 |
| [AS3257](https://asrank.caida.org/asns/3257) | 8.5 | 2.8 | 7.5% | 76 |
| [AS12956](https://asrank.caida.org/asns/12956) | 54.1 | 52.3 | 51.5% | 65 |
| [AS6762](https://asrank.caida.org/asns/6762) | 64.9 | 63.2 | 58.9% | 64 |
| [AS23520](https://asrank.caida.org/asns/23520) | 45.5 | 40.9 | 43.4% | 46 |
| [AS11139](https://asrank.caida.org/asns/11139) | 5.3 | 4.3 | 5.1% | 46 |
| [AS40945](https://asrank.caida.org/asns/40945) | 27.5 | 24.7 | 23.2% | 19 |
| [AS174](https://asrank.caida.org/asns/174) | 10.5 | 4.3 | 9.5% | 17 |
| [AS1916](https://asrank.caida.org/asns/1916) | 2.7 | 0.9 | 1.4% | 8 |
| [AS6461](https://asrank.caida.org/asns/6461) | 38.2 | 42.1 | 30.1% | 8 |

By country, **US** contributes the most to RTT with a mean of 11.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.5 | 0.5 | 568 |
| DM | 12.5 | 2.0 | 162 |
| CO | 48.6 | 51.2 | 58 |
| PR | 14.8 | 8.0 | 23 |
| BR | 0.7 | 0.6 | 4 |
| us | 0.0 | 0.0 | 2 |

### September 2026

The single largest RTT contributor is **AS3257**, adding a mean of **15.9 ms** per traceroute (15.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 15.9 | 4.2 | 15.0% | 427 |
| [AS40945](https://asrank.caida.org/asns/40945) | 26.5 | 23.9 | 24.7% | 270 |
| [AS6762](https://asrank.caida.org/asns/6762) | 74.1 | 65.6 | 66.8% | 262 |
| [AS12956](https://asrank.caida.org/asns/12956) | 58.7 | 54.6 | 56.0% | 260 |
| [AS33576](https://asrank.caida.org/asns/33576) | 15.5 | 0.5 | 15.4% | 251 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.5 | 0.2 | 14.8% | 90 |
| [AS11139](https://asrank.caida.org/asns/11139) | 5.4 | 1.5 | 4.8% | 89 |
| [AS6461](https://asrank.caida.org/asns/6461) | 37.7 | 35.9 | 34.5% | 62 |
| [AS174](https://asrank.caida.org/asns/174) | 37.5 | 54.4 | 37.2% | 57 |
| [AS2914](https://asrank.caida.org/asns/2914) | 42.0 | 2.3 | 23.6% | 44 |

By country, **US** contributes the most to RTT with a mean of 10.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.1 | 0.3 | 2,624 |
| CO | 38.4 | 52.5 | 674 |
| DM | 13.3 | 0.9 | 635 |
| BR | 33.3 | 48.2 | 85 |
| us | 2.2 | 0.1 | 44 |
| GP | 2.1 | 0.0 | 17 |
| DO | 9.4 | 9.0 | 9 |
| VI | 10.0 | 9.2 | 7 |

### October 2026

The single largest RTT contributor is **AS3257**, adding a mean of **23.6 ms** per traceroute (21.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 23.6 | 28.3 | 21.4% | 416 |
| [AS6762](https://asrank.caida.org/asns/6762) | 76.8 | 66.5 | 68.2% | 316 |
| [AS12956](https://asrank.caida.org/asns/12956) | 59.8 | 54.8 | 55.0% | 307 |
| [AS40945](https://asrank.caida.org/asns/40945) | 23.4 | 2.3 | 16.0% | 256 |
| [AS33576](https://asrank.caida.org/asns/33576) | 35.8 | 35.7 | 31.9% | 152 |
| [AS23520](https://asrank.caida.org/asns/23520) | 9.0 | 0.0 | 8.0% | 147 |
| [AS11139](https://asrank.caida.org/asns/11139) | 4.3 | 1.4 | 3.9% | 146 |
| [AS174](https://asrank.caida.org/asns/174) | 49.2 | 55.8 | 47.0% | 91 |
| [AS6461](https://asrank.caida.org/asns/6461) | 72.1 | 70.6 | 54.8% | 59 |
| [AS2914](https://asrank.caida.org/asns/2914) | 45.7 | 11.4 | 23.6% | 19 |

By country, **US** contributes the most to RTT with a mean of 12.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 12.6 | 1.1 | 2,487 |
| CO | 35.4 | 52.6 | 1,035 |
| DM | 10.8 | 0.0 | 642 |
| BR | 22.0 | 9.4 | 158 |
| GP | 3.4 | 0.0 | 104 |
| us | 10.1 | 2.0 | 19 |
| JM | 0.0 | 0.0 | 3 |
| ES | 0.0 | 0.0 | 3 |

### November 2026

The single largest RTT contributor is **AS3257**, adding a mean of **16.1 ms** per traceroute (13.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS3257](https://asrank.caida.org/asns/3257) | 16.1 | 4.7 | 13.7% | 401 |
| [AS40945](https://asrank.caida.org/asns/40945) | 53.8 | 36.0 | 45.0% | 400 |
| [AS12956](https://asrank.caida.org/asns/12956) | 57.0 | 53.8 | 50.2% | 265 |
| [AS33576](https://asrank.caida.org/asns/33576) | 1.6 | 0.0 | 1.3% | 252 |
| [AS6762](https://asrank.caida.org/asns/6762) | 65.8 | 63.8 | 59.5% | 222 |
| [AS6461](https://asrank.caida.org/asns/6461) | 40.4 | 38.5 | 32.4% | 59 |
| [AS23520](https://asrank.caida.org/asns/23520) | 50.0 | 55.1 | 44.9% | 44 |
| [AS1916](https://asrank.caida.org/asns/1916) | 3.1 | 0.9 | 1.5% | 36 |
| [AS11139](https://asrank.caida.org/asns/11139) | 6.4 | 3.8 | 5.9% | 35 |
| [AS174](https://asrank.caida.org/asns/174) | 4.8 | 3.5 | 4.4% | 27 |

By country, **US** contributes the most to RTT with a mean of 11.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.2 | 0.4 | 2,375 |
| DM | 31.0 | 27.0 | 754 |
| PA | 52.6 | 53.0 | 158 |
| CO | 52.1 | 53.1 | 80 |
| BR | 17.3 | 0.5 | 34 |
| us | 1.7 | 0.1 | 18 |
| BB | 23.7 | 12.4 | 9 |
| VI | 5.2 | 1.9 | 6 |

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

