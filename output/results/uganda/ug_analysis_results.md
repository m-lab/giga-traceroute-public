# Uganda School Traceroute Analysis Results

**Country:** Uganda (UG)  
**Analysis date:** 2026-12-04  
**Periods:** September 2026, October 2026, November 2026
---

## How to Read This Report

- **Direction.** Every path is a traceroute from an M-Lab server towards the school. Routing is often asymmetric, so these findings need not hold for traffic leaving the school.
- **Source ASN.** The AS announcing the school's IP — in practice the ISP holding the connectivity contract.
- **Loss is not reachability.** Loss is end-to-end from the NDT transfer; reachability is whether traceroute probes arrived. A transfer can show zero loss while its traceroute stops short.
- **Thresholds are relative.** "Underserved", "high" and "low" are cut from this country's own distribution, so they do not compare across countries.

---

## Dataset Overview

Coverage of the measurement dataset: school IPs that contributed tests, M-Lab destination servers selected by NDT clients, and source ASNs. These figures set the context for downstream analyses. Interpret a period with very few tests or schools cautiously.

| Metric | September 2026 | October 2026 | November 2026 |
|---|---|---|---|
| School measurements | 61 | 1,163 | 571 |
| …with a usable traceroute | 61 (100.0%) | 1,163 (100.0%) | 571 (100.0%) |
| Total rows | 61 | 1,163 | 571 |
| Unique school IPs | 23 | 303 | 166 |
| …over IPv6 | 28 | 486 | 255 |
| …not run by the Giga Meter app | 2 | 53 | 11 |
| Date range | 2026-09-11 to 2026-09-28 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | September 2026 Tests | October 2026 Tests | November 2026 Tests | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|
| nbo01 | 56 | 1,078 | 551 | 91.8% | 92.7% | 96.5% |
| tnr01 | 5 | 85 | 20 | 8.2% | 7.3% | 3.5% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | Research and Education Network for Ugan. | 58 | 21 | 1,094 | 282 | 552 | 152 |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | -- | -- | 41 | 18 | 16 | 13 |
| [AS20294](https://asrank.caida.org/asns/20294) | MTN Uganda | -- | -- | 28 | 3 | 3 | 1 |
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | 3 | 2 | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### September 2026

The AS-level graph for this period contains 8 autonomous systems connected by 9 observed edges, built from 61 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 29 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 8 | 9 | 61 |
| AS-city | 29 | 42 | 61 |
- IXP nodes in AS-city graph: **2**

### October 2026

The AS-level graph for this period contains 10 autonomous systems connected by 16 observed edges, built from 1,156 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 53 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 16 | 1,156 |
| AS-city | 53 | 101 | 1,156 |
- IXP nodes in AS-city graph: **4**

### November 2026

The AS-level graph for this period contains 10 autonomous systems connected by 13 observed edges, built from 570 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 46 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 10 | 13 | 570 |
| AS-city | 46 | 74 | 570 |
- IXP nodes in AS-city graph: **4**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### September 2026

Across all destinations this period, traceroutes traverse a mean of **13.0 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 6,754 km (median 8,160 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.0 / 13.0 | 13.0 / 13.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 6753.7 / 8160.0 | 6753.7 / 8160.0 |
| **Countries Traversed** | 4.2 / 5.0 | 4.2 / 5.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **14.8 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 7,894 km (median 2,705 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.8 / 13.0 | 14.8 / 13.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 7893.9 / 2704.5 | 7893.9 / 2704.5 |
| **Countries Traversed** | 4.1 / 2.0 | 4.1 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **15.9 IP hops** and cross **3.4 autonomous systems** on average. The mean geographic path distance is 6,805 km (median 649 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.9 / 14.0 | 15.9 / 14.0 |
| **AS Path Length** | 3.4 / 3.0 | 3.4 / 3.0 |
| **Geographic Distance (km)** | 6805.2 / 648.6 | 6805.2 / 648.6 |
| **Countries Traversed** | 3.6 / 2.0 | 3.6 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 58 / 61 = 95.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 95.1% of tests cross at least one IXP (58 / 61)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 94.6% | 0.95 | 56 |
| tnr01 | 100.0% | 1.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37075](https://asrank.caida.org/asns/37075) | Airtel Uganda Limited | **100.0%** | 3 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS327687](https://asrank.caida.org/asns/327687) | Research and Education Network for. | **94.8%** | 58 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (86.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 53 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 5 | ZA | tnr01 |

### October 2026

With a crossing rate of $f_{\text{IXP}} = 635 / 1,163 = 54.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 54.6% of tests cross at least one IXP (635 / 1,163)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 51.7% | 0.89 | 1,078 |
| tnr01 | 91.8% | 0.92 | 85 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS20294](https://asrank.caida.org/asns/20294) | MTN Uganda | **100.0%** | 28 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (85.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.3%) |
| [AS327687](https://asrank.caida.org/asns/327687) | Research and Education Network for. | **54.2%** | 1,094 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (47.4%), [UIXP](https://www.peeringdb.com/search?q=UIXP) (36.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.8%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 34.1% | 41 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (34.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 543 | KE | nbo01 |
| [UIXP](https://www.peeringdb.com/search?q=UIXP) | 398 | UG | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 78 | ZA | tnr01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 14 | NL | nbo01 |

### November 2026

With a crossing rate of $f_{\text{IXP}} = 301 / 571 = 52.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 52.7% of tests cross at least one IXP (301 / 571)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 51.2% | 0.91 | 551 |
| tnr01 | 95.0% | 0.95 | 20 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS20294](https://asrank.caida.org/asns/20294) | MTN Uganda | **100.0%** | 3 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS327687](https://asrank.caida.org/asns/327687) | Research and Education Network for. | **53.6%** | 552 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (50.2%), [UIXP](https://www.peeringdb.com/search?q=UIXP) (40.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.4%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 12.5% | 16 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (12.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 280 | KE | nbo01 |
| [UIXP](https://www.peeringdb.com/search?q=UIXP) | 222 | UG | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 19 | ZA | tnr01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 2 | NL | nbo01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### September 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 54.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 54.1% **DOMINANT** | 33 |
| TZ | 24.6% | 15 |
| KE | 8.2% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 90.2% **DOMINANT** | 55 |
| GB | 4.9% | 3 |

### October 2026

By IP geolocation, **ZA** is the most common transit country (32.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 32.7% | 380 |
| MU | 24.6% | 286 |
| KE | 6.4% | 74 |
| US | 4.1% | 48 |
| NL | 2.9% | 34 |
| DE | 1.5% | 18 |
| TZ | 1.5% | 17 |
| GB | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 81.9% **DOMINANT** | 953 |
| MU | 46.4% | 540 |
| MW | 2.9% | 34 |
| US | 2.9% | 34 |
| ZA | 2.4% | 28 |

### November 2026

By IP geolocation, **MU** is the most common transit country (42.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 42.4% | 242 |
| ZA | 3.3% | 19 |
| KE | 3.3% | 19 |
| NL | 2.6% | 15 |
| US | 1.1% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 86.2% **DOMINANT** | 492 |
| MU | 49.4% | 282 |
| MW | 2.6% | 15 |
| US | 2.6% | 15 |
| ZA | 0.5% | 3 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from UG is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### September 2026

61 of 61 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **KE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `UG -> ZA -> KE` | 45.9% | 28 |
| `UG -> KE` | 23.0% | 14 |
| `UG -> TZ -> KE` | 23.0% | 14 |
| `UG -> KE -> ZA -> MG` | 6.6% | 4 |
| `UG -> TZ -> KE -> ZA -> MG` | 1.6% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| UG → ZA | 45.9% | 28 |
| ZA → KE | 45.9% | 28 |
| UG → KE | 29.5% | 18 |
| UG → TZ | 24.6% | 15 |
| TZ → KE | 24.6% | 15 |
| KE → ZA | 8.2% | 5 |
| ZA → MG | 8.2% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 61 | 3 | ZA (46%) | -- |
| ZA | 33 | 2 | UG (85%) *(first hop)* | -- |
| TZ | 15 | 1 | UG (100%) *(first hop)* | -- |
| MG | 5 | 1 | ZA (100%) **gated** | KE, ZA |

Gated relationships found: **MG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

1,163 of 1,163 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `UG -> KE` | 49.0% | 570 |
| `UG -> ZA -> KE` | 15.5% | 180 |
| `UG -> MU -> KE` | 13.8% | 160 |
| `UG -> ZA -> MU -> KE` | 10.4% | 121 |
| `UG -> KE -> ZA -> US -> MG` | 3.4% | 39 |
| `UG -> KE -> ZA -> MG` | 2.2% | 26 |
| `UG -> NL -> KE` | 1.6% | 19 |
| `UG -> NL -> DE -> KE` | 1.2% | 14 |
| `UG -> TZ -> KE` | 0.7% | 8 |
| `UG -> MG` | 0.6% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| UG → KE | 54.6% | 635 |
| UG → ZA | 26.2% | 305 |
| MU → KE | 24.2% | 281 |
| ZA → KE | 15.6% | 181 |
| UG → MU | 14.2% | 165 |
| ZA → MU | 10.4% | 121 |
| KE → ZA | 6.4% | 74 |
| ZA → US | 4.1% | 48 |
| US → MG | 4.1% | 48 |
| UG → NL | 2.9% | 34 |
| ZA → MG | 2.6% | 30 |
| NL → KE | 1.6% | 19 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 1,152 | 7 | UG (55%) *(first hop)* | -- |
| ZA | 380 | 3 | UG (80%) *(first hop)* | -- |
| MU | 286 | 2 | UG (58%) *(first hop)* | -- |
| MG | 85 | 3 | US (56%) | -- |
| US | 48 | 1 | ZA (100%) **gated** | ZA |
| NL | 34 | 1 | UG (100%) *(first hop)* | -- |
| DE | 18 | 2 | NL (78%) | -- |
| TZ | 17 | 1 | UG (100%) *(first hop)* | -- |
| GB | 1 | 1 | NL (100%) **gated** | NL |

Gated relationships found: **US** behind **ZA** (100%), **GB** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

571 of 571 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `UG -> KE` | 51.5% | 294 |
| `UG -> MU -> KE` | 42.4% | 242 |
| `UG -> NL -> KE` | 2.6% | 15 |
| `UG -> KE -> ZA -> MG` | 2.3% | 13 |
| `UG -> KE -> ZA -> US -> MG` | 1.1% | 6 |
| `UG -> MG` | 0.2% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| UG → KE | 54.8% | 313 |
| UG → MU | 42.4% | 242 |
| MU → KE | 42.4% | 242 |
| KE → ZA | 3.3% | 19 |
| UG → NL | 2.6% | 15 |
| NL → KE | 2.6% | 15 |
| ZA → MG | 2.3% | 13 |
| ZA → US | 1.1% | 6 |
| US → MG | 1.1% | 6 |
| UG → MG | 0.2% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| KE | 570 | 3 | UG (55%) *(first hop)* | -- |
| MU | 242 | 1 | UG (100%) *(first hop)* | -- |
| MG | 20 | 3 | ZA (65%) | -- |
| ZA | 19 | 1 | KE (100%) **gated** | KE |
| NL | 15 | 1 | UG (100%) *(first hop)* | -- |
| US | 6 | 1 | ZA (100%) **gated** | KE, ZA |

Gated relationships found: **ZA** behind **KE** (100%), **US** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### September 2026

Chokepoint coverage: **90.2%** of international tests traverse the single most-used transit AS (AS37100), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.818$, top operator AS37100 carries 90.2% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.818$, top operator AS37100 carries 90.2% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.818$, top operator AS37100 carries 90.2% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 55 | 90.2% |
| 2 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya | KE | 3 | 4.9% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 3 | 4.9% |
| 4 | [AS36977](https://asrank.caida.org/asns/36977) | Airtel Uganda Limited | UG | 1 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) (Research and Education N.) | 58 | 0.90 | [AS37100](https://asrank.caida.org/asns/37100) (95%) |


### October 2026

Chokepoint coverage: **81.9%** of international tests traverse the single most-used transit AS (AS30844), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.449$, top operator AS30844 carries 47.9% of tests (7 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.449$, top operator AS30844 carries 47.9% of tests (7 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.449$, top operator AS30844 carries 47.9% of tests (7 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 953 | 81.9% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 540 | 46.4% |
| 3 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 34 | 2.9% |
| 4 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 28 | 2.4% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 20 | 1.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 41 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (83%) |
| [AS20294](https://asrank.caida.org/asns/20294) (MTN Uganda) | 28 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS327687](https://asrank.caida.org/asns/327687) (Research and Education N.) | 1,094 | 0.50 | [AS30844](https://asrank.caida.org/asns/30844) (51%) |


### November 2026

Chokepoint coverage: **86.2%** of international tests traverse the single most-used transit AS (AS30844), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.470$, top operator AS37100 carries 49.5% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.470$, top operator AS37100 carries 49.5% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.470$, top operator AS37100 carries 49.5% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 492 | 86.2% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 282 | 49.4% |
| 3 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 15 | 2.6% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 13 | 2.3% |
| 5 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 3 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 16 | 1.00 | [AS36944](https://asrank.caida.org/asns/36944) (94%) |
| [AS327687](https://asrank.caida.org/asns/327687) (Research and Education N.) | 552 | 0.50 | [AS37100](https://asrank.caida.org/asns/37100) (51%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### September 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0450), and lowest for **3 AS hops** (mean loss 0.0450). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 60 | 0.0237 | 0.0450 | [0.0005, 0.0764] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0586), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 6 | 554 | 0.0509 | 0.0586 |
| 1,000–5,000 km | 22 | 1,799 | 0.0332 | 0.0413 |
| $>5{,}000$ km | 33 | 11,858 | 0.0144 | 0.0437 |

### October 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2535), and lowest for **4 AS hops** (mean loss 0.1554). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 718 | 0.2655 | 0.2535 | [0.1645, 0.3597] |
| 4 | 412 | 0.1540 | 0.1554 | [0.0467, 0.2446] |
| 5 | 2 | 0.2147 | 0.2147 | [0.1804, 0.2490] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.2701), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 552 | 555 | 0.2807 | 0.2701 |
| 1,000–5,000 km | 33 | 1,671 | 0.0029 | 0.0636 |
| $>5{,}000$ km | 531 | 13,829 | 0.1665 | 0.1627 |

### November 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.2184), and lowest for **4 AS hops** (mean loss 0.1451). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 335 | 0.2171 | 0.2184 | [0.1399, 0.2960] |
| 4 | 235 | 0.1449 | 0.1451 | [0.0759, 0.2172] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.2295), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 287 | 556 | 0.2323 | 0.2295 |
| 1,000–5,000 km | 8 | 1,559 | 0.1689 | 0.1771 |
| $>5{,}000$ km | 276 | 13,889 | 0.1441 | 0.1449 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### September 2026

Only 0.0% of schools (0 of 3) are underserved (RTT $\geq 93.2$ ms and loss $\geq 0.0486$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 93.2$ ms, loss $\geq 0.0486$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | 3 | 40.8 | 13.6 | 0.0291 | 0 |

### October 2026

Only 6.2% of schools (1 of 16) are underserved (RTT $\geq 147.8$ ms and loss $\geq 0.2392$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **16**
- Underserved (top quartile RTT + loss): **1** (6.2%)
- Thresholds: RTT $\geq 147.8$ ms, loss $\geq 0.2392$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | 14 | 105.6 | 20.9 | 0.1822 | 1 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 298.0 | 22.3 | 0.0000 | 0 |
| [AS20294](https://asrank.caida.org/asns/20294) | 1 | 40.0 | 7.3 | 0.0025 | 0 |

### November 2026

10.0% of schools (1 of 10) are underserved (RTT $\geq 150.1$ ms and loss $\geq 0.2370$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **10**
- Underserved (top quartile RTT + loss): **1** (10.0%)
- Thresholds: RTT $\geq 150.1$ ms, loss $\geq 0.2370$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | 10 | 144.9 | 7.0 | 0.1865 | 1 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 539 of 571 traceroutes (94.4%) were attributed to a school, covering 4 of 4 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 156 client IPs carry 4 schools: counting IPs overstates the school count by $39.00\times$. 0 IPs (0.0%) serve more than one school (up to 1), and 3 schools (75.0%) appear on more than one IP (up to 134). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 4 schools with at least 5 attributed tests, median RTT across schools is 124 ms and 0 (0.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 51.6% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Which exchanges.** School traffic crossed 3 distinct IXPs; 283 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 265 | 49.2% | 3 | Research and Education Network for Uganda ([AS327687](https://asrank.caida.org/asns/327687)) |
| [UIXP](https://www.peeringdb.com/search?q=UIXP) | 215 | 39.9% | 1 | Research and Education Network for Uganda ([AS327687](https://asrank.caida.org/asns/327687)) |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 18 | 3.3% | 2 | Research and Education Network for Uganda ([AS327687](https://asrank.caida.org/asns/327687)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `bd949ad5` | Cloudflare, Inc. ([AS13335](https://asrank.caida.org/asns/13335)) | Kampala-Kampala-UG | 9 | 337 | 44.0 | 0.000 | 0% | — | 4 |  |
| `3dddf291` | Research and Education Network for Uganda ([AS327687](https://asrank.caida.org/asns/327687)) | Iganga-Luuka-UG | 234 | 150 | 21.1 | 0.154 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 |  |
| `0217780c` | Research and Education Network for Uganda ([AS327687](https://asrank.caida.org/asns/327687)) | Kalangala-Kalangala-UG | 32 | 97 | 58.9 | 0.130 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3 |  |
| `598ad02f` | Research and Education Network for Uganda ([AS327687](https://asrank.caida.org/asns/327687)) | Kampala-Kampala-UG | 264 | 10 | 3.7 | 0.244 | 6% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Research and Education Network for Uganda | [AS327687](https://asrank.caida.org/asns/327687) | 3 | 97 | 70 | 69% ± 44% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 356 of 539 attributed tests (66.0%) reported a Wi-Fi link, across 3 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.07 km from the school GIGA has registered, but 0 km at the 90th percentile and 0 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 3 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ax | 2 | 67% |
| Generation | 802.11n | 1 | 33% |
| Band | 5 GHz | 2 | 67% |
| Band | 2.4 GHz | 1 | 33% |
| Security | WPA2 | 2 | 67% |
| Security | WPA3 | 1 | 33% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 300 Mb/s against a median measured 4.9 Mb/s — a ratio of 0.02. Only 0.0% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

3 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Kampala)._

There is a pronounced diurnal RTT swing of **118.0 ms** between the best hour (00:00, 29.4 ms) and the worst (15:00, 147.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (8 tests); quietest: 18:00 (1)
- Median RTT: best at 00:00 (29.4 ms), worst at 15:00 (147.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7 | 143.3 | 64.9 | 0.0336 |
| Tuesday | 8 | 44.0 | 9.1 | 0.0197 |
| Wednesday | 16 | 145.0 | 16.1 | 0.0007 |
| Thursday | 14 | 142.6 | 49.5 | 0.0409 |
| Friday | 9 | 40.8 | 13.6 | 0.0004 |
| Saturday | 2 | 29.4 | 16.4 | 0.0462 |
| Sunday | 5 | 29.4 | 5.8 | 0.0409 |

- Tests/day: mean=6, min=1, max=9
- IPs/day: mean=3

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Kampala)._

There is a pronounced diurnal RTT swing of **137.5 ms** between the best hour (06:00, 9.5 ms) and the worst (19:00, 147.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (136 tests); quietest: 01:00 (1)
- Median RTT: best at 06:00 (9.5 ms), worst at 19:00 (147.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 170 | 98.8 | 7.5 | 0.2314 |
| Tuesday | 169 | 109.0 | 7.8 | 0.2027 |
| Wednesday | 150 | 125.8 | 13.0 | 0.1845 |
| Thursday | 209 | 15.8 | 3.9 | 0.2627 |
| Friday | 234 | 104.1 | 5.5 | 0.2339 |
| Saturday | 157 | 13.5 | 5.3 | 0.2280 |
| Sunday | 74 | 145.3 | 19.9 | 0.2123 |

- Tests/day: mean=32, min=1, max=65
- IPs/day: mean=11

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Kampala)._

There is a pronounced diurnal RTT swing of **337.1 ms** between the best hour (00:00, 9.4 ms) and the worst (06:00, 346.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (80 tests); quietest: 02:00 (1)
- Median RTT: best at 00:00 (9.4 ms), worst at 06:00 (346.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 112 | 145.3 | 13.3 | 0.1475 |
| Tuesday | 86 | 126.1 | 5.4 | 0.2002 |
| Wednesday | 100 | 77.4 | 12.2 | 0.1724 |
| Thursday | 113 | 144.0 | 10.3 | 0.2258 |
| Friday | 97 | 11.2 | 5.7 | 0.2033 |
| Saturday | 45 | 11.7 | 4.9 | 0.1575 |
| Sunday | 18 | 147.0 | 35.3 | 0.1804 |

- Tests/day: mean=19, min=1, max=60
- IPs/day: mean=7

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### September 2026

Reachability is high at 98.4%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 98.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 98.2% | 56 |
| tnr01 | 100.0% | 5 |

The median detour ratio $\rho = 3.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 12.06$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.06, median=3.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 12.88 | 12.91 | 56 |
| tnr01 | 2.90 | 3.05 | 5 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 61 measurements have a reverse traceroute (6.6%)

### October 2026

Reachability is high at 97.3%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 97.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 98.1% | 1,078 |
| tnr01 | 88.2% | 85 |

The median detour ratio $\rho = 2.64$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 13.96$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.96, median=2.64
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 14.41 | 1.27 | 1,078 |
| tnr01 | 8.28 | 12.82 | 85 |

Path stability is high: 93.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 66
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 93.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 44 / 1,163 measurements have a reverse traceroute (3.8%)

### November 2026

Reachability is high at 99.8%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 99.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 100.0% | 551 |
| tnr01 | 95.0% | 20 |

The median detour ratio $\rho = 1.21$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 13.72$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.72, median=1.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 14.13 | 1.21 | 551 |
| tnr01 | 2.50 | 2.48 | 20 |

Path stability is high: 93.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 29
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 11 / 571 measurements have a reverse traceroute (1.9%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### September 2026

The single largest RTT contributor is **AS327687**, adding a mean of **21.9 ms** per traceroute (41.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | 21.9 | 10.0 | 41.9% | 58 |
| [AS36914](https://asrank.caida.org/asns/36914) | 1.4 | 0.4 | 2.6% | 56 |
| [AS37100](https://asrank.caida.org/asns/37100) | 93.9 | 115.2 | 93.7% | 55 |
| [AS37054](https://asrank.caida.org/asns/37054) | 44.4 | 41.6 | 39.3% | 5 |
| [AS30844](https://asrank.caida.org/asns/30844) | 7.9 | 7.5 | 31.1% | 3 |
| [AS36926](https://asrank.caida.org/asns/36926) | 5.2 | 0.3 | 17.7% | 3 |
| [AS37075](https://asrank.caida.org/asns/37075) | 27.8 | 27.8 | 76.7% | 2 |
| [AS36977](https://asrank.caida.org/asns/36977) | 26.0 | 26.0 | 90.0% | 1 |

By country, **UG** contributes the most to RTT with a mean of 5.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| UG | 5.4 | 0.3 | 293 |
| KE | 18.2 | 0.4 | 243 |
| ZA | 7.3 | 0.0 | 81 |
| MG | 5.2 | 0.4 | 22 |
| TZ | 9.1 | 8.8 | 15 |

### October 2026

The single largest RTT contributor is **AS327687**, adding a mean of **39.2 ms** per traceroute (70.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | 39.2 | 13.1 | 70.4% | 1,080 |
| [AS36914](https://asrank.caida.org/asns/36914) | 7.1 | 0.8 | 14.7% | 1,069 |
| [AS30844](https://asrank.caida.org/asns/30844) | 29.8 | 9.6 | 72.1% | 944 |
| [AS37100](https://asrank.caida.org/asns/37100) | 226.2 | 226.1 | 146.8% | 539 |
| [AS37054](https://asrank.caida.org/asns/37054) | 45.8 | 47.4 | 39.5% | 85 |
| [AS13335](https://asrank.caida.org/asns/13335) | 99.7 | 147.8 | 31.9% | 34 |
| [AS36944](https://asrank.caida.org/asns/36944) | 17.3 | 18.8 | 5.6% | 34 |
| [AS16637](https://asrank.caida.org/asns/16637) | 34.9 | 17.3 | 69.2% | 28 |
| [AS3257](https://asrank.caida.org/asns/3257) | 32.1 | 17.3 | 10.0% | 20 |
| [AS20294](https://asrank.caida.org/asns/20294) | 9.5 | 9.5 | 27.6% | 9 |

By country, **UG** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| UG | 11.9 | 0.2 | 7,831 |
| KE | 17.9 | 0.4 | 5,241 |
| ZA | 6.9 | 0.9 | 1,111 |
| MU | 10.3 | 0.0 | 592 |
| MG | 5.7 | 0.4 | 348 |
| NL | 29.1 | 1.1 | 163 |
| US | 32.8 | 30.0 | 48 |
| DE | 2.3 | 0.0 | 18 |

### November 2026

The single largest RTT contributor is **AS327687**, adding a mean of **52.3 ms** per traceroute (79.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS327687](https://asrank.caida.org/asns/327687) | 52.3 | 16.8 | 79.0% | 552 |
| [AS36914](https://asrank.caida.org/asns/36914) | 1.4 | 0.4 | 4.5% | 551 |
| [AS30844](https://asrank.caida.org/asns/30844) | 61.9 | 43.5 | 104.7% | 492 |
| [AS37100](https://asrank.caida.org/asns/37100) | 139.6 | 150.6 | 105.6% | 282 |
| [AS37054](https://asrank.caida.org/asns/37054) | 44.0 | 46.1 | 40.1% | 20 |
| [AS13335](https://asrank.caida.org/asns/13335) | 169.3 | 180.3 | 50.9% | 15 |
| [AS36944](https://asrank.caida.org/asns/36944) | 140.6 | 154.2 | 42.1% | 15 |
| [AS3257](https://asrank.caida.org/asns/3257) | 26.8 | 24.0 | 8.1% | 13 |
| [AS16637](https://asrank.caida.org/asns/16637) | 5.8 | 5.7 | 13.5% | 3 |
| [AS20294](https://asrank.caida.org/asns/20294) | 12.0 | 17.4 | 28.0% | 3 |

By country, **UG** contributes the most to RTT with a mean of 12.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| UG | 12.9 | 0.2 | 4,645 |
| KE | 18.7 | 0.4 | 2,054 |
| MU | 2.8 | 0.7 | 707 |
| ZA | 19.9 | 5.3 | 92 |
| NL | 32.6 | 1.0 | 88 |
| MG | 3.0 | 0.4 | 64 |
| US | 0.1 | 0.0 | 6 |

---

## Comparative Analysis

### Server Selection

| Server | September 2026 % | October 2026 % | Change |
|---|---|---|---|
| nbo01 | 91.8% | 92.7% | +0.9pp |
| tnr01 | 8.2% | 7.3% | -0.9pp |

### Path Metrics (Overall)

| Metric | September 2026 | October 2026 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 13.0 | 14.8 | +1.8 |
| **AS Path Length** (mean) | 3.0 | 3.3 | +0.3 |
| **Geo Distance** (mean) | 6753.7 km | 7893.9 km | +1140.2 km |
| **Countries Traversed** (mean) | 4.2 | 4.1 | -0.1 |

### IXP Crossing

- **September 2026:** 95.1% (58 / 61)
- **October 2026:** 54.6% (635 / 1,163)

| IXP | September 2026 Hops | October 2026 Hops | Countries |
|---|---|---|---|
| AMS-IX | -- | 14 | NL |
| KIXP_-_Nairobi | 53 | 543 | KE |
| NAPAfrica_IX_Johannesburg | 5 | 78 | ZA |
| UIXP | -- | 398 | UG |

### Transit Concentration

| Metric | September 2026 | October 2026 |
|---|---|---|
| International tests | 61 | 1,163 |
| Unique transit ASNs | 4 | 5 |
| HHI | 0.792 | 0.485 |
| Top-1 share | 90.2% | 81.9% |

### Loss Rate by Distance

| Distance | September 2026 Median Loss | October 2026 Median Loss | September 2026 n | October 2026 n |
|---|---|---|---|---|
| 200–1,000 km | 0.0509 | 0.2807 | 6 | 552 |
| 1,000–5,000 km | 0.0332 | 0.0029 | 22 | 33 |
| $>5{,}000$ km | 0.0144 | 0.1665 | 33 | 531 |
