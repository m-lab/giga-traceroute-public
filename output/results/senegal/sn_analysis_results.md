# Senegal School Traceroute Analysis Results

**Country:** Senegal (SN)  
**Analysis date:** 2026-12-04  
**Periods:** October 2026, November 2026
---

## How to Read This Report

- **Direction.** Every path is a traceroute from an M-Lab server towards the school. Routing is often asymmetric, so these findings need not hold for traffic leaving the school.
- **Source ASN.** The AS announcing the school's IP — in practice the ISP holding the connectivity contract.
- **Loss is not reachability.** Loss is end-to-end from the NDT transfer; reachability is whether traceroute probes arrived. A transfer can show zero loss while its traceroute stops short.
- **Thresholds are relative.** "Underserved", "high" and "low" are cut from this country's own distribution, so they do not compare across countries.

---

## Dataset Overview

Coverage of the measurement dataset: school IPs that contributed tests, M-Lab destination servers selected by NDT clients, and source ASNs. These figures set the context for downstream analyses. Interpret a period with very few tests or schools cautiously.

| Metric | October 2026 | November 2026 |
|---|---|---|
| School measurements | 668 | 376 |
| …with a usable traceroute | 668 (100.0%) | 376 (100.0%) |
| Total rows | 668 | 376 |
| Unique school IPs | 69 | 65 |
| …over IPv6 | 9 | 10 |
| …not run by the Giga Meter app | 2 | 3 |
| Date range | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | October 2026 Tests | November 2026 Tests | October 2026 % | November 2026 % |
|---|---|---|---|---|
| lis01 | 5 | 8 | 0.7% | 2.1% |
| lis02 | 14 | 14 | 2.1% | 3.7% |
| lis03 | 9 | 6 | 1.3% | 1.6% |
| los02 | 640 | 348 | 95.8% | 92.6% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|
| [AS8346](https://asrank.caida.org/asns/8346) | SONATEL-AS Autonomous System | 404 | 58 | 352 | 60 |
| [AS328148](https://asrank.caida.org/asns/328148) | Agence De l'Informatique de l'Etat | 239 | 3 | 15 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | 12 | 2 | -- | -- |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 9 | 2 | -- | -- |
| [AS198949](https://asrank.caida.org/asns/198949) | SECURITYDAM LTD | -- | -- | 5 | 1 |
| [AS37649](https://asrank.caida.org/asns/37649) | Tigo Senegal | 4 | 4 | 2 | 2 |
| [AS37196](https://asrank.caida.org/asns/37196) | Sudatel Senegal | -- | -- | 2 | 1 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### October 2026

The AS-level graph for this period contains 21 autonomous systems connected by 42 observed edges, built from 668 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 74 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 42 | 668 |
| AS-city | 74 | 145 | 668 |
- IXP nodes in AS-city graph: **3**

### November 2026

The AS-level graph for this period contains 18 autonomous systems connected by 31 observed edges, built from 375 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 65 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 31 | 375 |
| AS-city | 65 | 99 | 376 |
- IXP nodes in AS-city graph: **2**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### October 2026

Across all destinations this period, traceroutes traverse a mean of **12.6 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 12,811 km (median 9,524 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.6 / 12.0 | 12.6 / 12.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 12810.7 / 9523.6 | 12810.7 / 9523.6 |
| **Countries Traversed** | 4.2 / 4.0 | 4.2 / 4.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **14.1 IP hops** and cross **3.9 autonomous systems** on average. The mean geographic path distance is 11,400 km (median 9,460 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.1 / 14.0 | 14.1 / 14.0 |
| **AS Path Length** | 3.9 / 4.0 | 3.9 / 4.0 |
| **Geographic Distance (km)** | 11399.6 / 9459.5 | 11399.6 / 9459.5 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### October 2026

With a crossing rate of $f_{\text{IXP}} = 250 / 668 = 37.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 37.4% of tests cross at least one IXP (250 / 668)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis01 | 0.0% | 0.00 | 5 |
| lis02 | 0.0% | 0.00 | 14 |
| lis03 | 44.4% | 0.44 | 9 |
| los02 | 38.4% | 0.74 | 640 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | **100.0%** | 9 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (100.0%) |
| [AS328148](https://asrank.caida.org/asns/328148) | Agence De l'Informatique de l'Etat | **97.1%** | 239 | [DE-CIX Lisbon](https://www.peeringdb.com/search?q=DE-CIX%20Lisbon) (97.1%), [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (95.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **75.0%** | 12 | [DE-CIX Lisbon](https://www.peeringdb.com/search?q=DE-CIX%20Lisbon) (75.0%) |
| [AS8346](https://asrank.caida.org/asns/8346) | SONATEL-AS Autonomous System | 0.0% | 404 | -- |
| [AS37649](https://asrank.caida.org/asns/37649) | Tigo Senegal | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Lisbon](https://www.peeringdb.com/search?q=DE-CIX%20Lisbon) | 241 | PT | lis03, los02 |
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 228 | NG | los02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 9 | NL | los02 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 17 / 376 = 4.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 4.5% of tests cross at least one IXP (17 / 376)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lis01 | 0.0% | 0.00 | 8 |
| lis02 | 0.0% | 0.00 | 14 |
| lis03 | 50.0% | 0.50 | 6 |
| los02 | 4.0% | 0.07 | 348 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37196](https://asrank.caida.org/asns/37196) | Sudatel Senegal | **100.0%** | 2 | [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (100.0%) |
| [AS198949](https://asrank.caida.org/asns/198949) | SECURITYDAM LTD | **100.0%** | 5 | [DE-CIX Lisbon](https://www.peeringdb.com/search?q=DE-CIX%20Lisbon) (100.0%), [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (100.0%) |
| [AS328148](https://asrank.caida.org/asns/328148) | Agence De l'Informatique de l'Etat | **66.7%** | 15 | [DE-CIX Lisbon](https://www.peeringdb.com/search?q=DE-CIX%20Lisbon) (66.7%), [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) (46.7%) |
| [AS8346](https://asrank.caida.org/asns/8346) | SONATEL-AS Autonomous System | 0.0% | 352 | -- |
| [AS37649](https://asrank.caida.org/asns/37649) | Tigo Senegal | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Lisbon](https://www.peeringdb.com/search?q=DE-CIX%20Lisbon) | 15 | PT | lis03, los02 |
| [IXPN Lagos](https://www.peeringdb.com/search?q=IXPN%20Lagos) | 14 | NG | los02 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### October 2026

By IP geolocation, **PT** is the dominant transit country, appearing in 65.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| PT | 65.9% **DOMINANT** | 440 |
| FR | 61.7% **DOMINANT** | 412 |
| GB | 59.9% **DOMINANT** | 400 |
| ZA | 21.9% | 146 |
| NL | 19.0% | 127 |
| DE | 17.7% | 118 |
| ES | 5.7% | 38 |
| US | 1.6% | 11 |
| GH | 1.3% | 9 |
| CV | 0.7% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 61.7% **DOMINANT** | 412 |
| US | 49.4% | 330 |
| GH | 36.4% | 243 |
| CV | 34.7% | 232 |
| FR | 19.0% | 127 |
| IT | 14.7% | 98 |
| EU | 2.1% | 14 |
| SE | 1.8% | 12 |
| GB | 0.9% | 6 |
| ES | 0.9% | 6 |

### November 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 89.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 89.6% **DOMINANT** | 337 |
| PT | 62.2% **DOMINANT** | 234 |
| FR | 39.6% | 149 |
| ZA | 9.8% | 37 |
| CV | 4.0% | 15 |
| ES | 2.7% | 10 |
| GH | 0.5% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 88.8% **DOMINANT** | 334 |
| US | 62.2% **DOMINANT** | 234 |
| IT | 35.4% | 133 |
| GH | 4.5% | 17 |
| CV | 4.0% | 15 |
| EU | 3.7% | 14 |
| FR | 0.8% | 3 |
| GB | 0.8% | 3 |
| ES | 0.8% | 3 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from SN is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### October 2026

668 of 668 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SN -> PT -> FR -> NG` | 30.7% | 205 |
| `SN -> PT -> GB -> NG` | 18.7% | 125 |
| `SN -> FR -> DE -> NL -> GB -> NG` | 15.1% | 101 |
| `SN -> PT -> FR -> ZA -> GB -> NG` | 11.4% | 76 |
| `SN -> ZA -> NG` | 3.0% | 20 |
| `SN -> DE -> NL -> GB -> NG` | 2.5% | 17 |
| `SN -> FR -> ZA -> GB -> NG` | 2.1% | 14 |
| `SN -> GB -> ES -> ZA -> NG` | 2.1% | 14 |
| `SN -> PT -> NG` | 1.8% | 12 |
| `SN -> GB -> NG` | 1.6% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SN → PT | 65.0% | 434 |
| GB → NG | 54.0% | 361 |
| PT → FR | 42.7% | 285 |
| FR → NG | 31.6% | 211 |
| NL → GB | 19.0% | 127 |
| PT → GB | 18.7% | 125 |
| SN → FR | 18.0% | 120 |
| DE → NL | 17.7% | 118 |
| FR → DE | 15.1% | 101 |
| FR → ZA | 13.5% | 90 |
| ZA → GB | 13.5% | 90 |
| ZA → NG | 8.4% | 56 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 640 | 4 | GB (56%) | -- |
| PT | 468 | 4 | SN (93%) *(first hop)* | -- |
| FR | 412 | 3 | PT (69%) | -- |
| GB | 400 | 6 | NL (32%) | -- |
| ZA | 146 | 5 | FR (62%) | -- |
| NL | 127 | 2 | DE (93%) **gated** | -- |
| DE | 118 | 2 | FR (86%) **gated** | -- |
| ES | 38 | 5 | GB (66%) | -- |
| US | 11 | 1 | SN (100%) *(first hop)* | -- |
| GH | 9 | 2 | US (89%) **gated** | -- |
| CV | 5 | 1 | SN (100%) *(first hop)* | -- |

Gated relationships found: **NL** behind **DE** (93%), **DE** behind **FR** (86%), **GH** behind **US** (89%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

376 of 376 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `SN -> PT -> GB -> NG` | 41.5% | 156 |
| `SN -> FR -> GB -> NG` | 14.1% | 53 |
| `SN -> GB -> NG` | 12.0% | 45 |
| `SN -> PT -> FR -> GB -> NG` | 11.4% | 43 |
| `SN -> PT -> FR -> ZA -> GB -> NG` | 6.1% | 23 |
| `SN -> FR -> ZA -> GB -> NG` | 2.9% | 11 |
| `SN -> PT` | 2.9% | 11 |
| `SN -> CV -> PT -> FR -> NG` | 2.9% | 11 |
| `SN -> ES -> PT` | 2.4% | 9 |
| `SN -> FR -> PT` | 1.1% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| GB → NG | 88.0% | 331 |
| SN → PT | 62.0% | 233 |
| PT → GB | 41.5% | 156 |
| FR → GB | 25.5% | 96 |
| PT → FR | 20.5% | 77 |
| SN → FR | 18.4% | 69 |
| SN → GB | 12.8% | 48 |
| FR → ZA | 9.8% | 37 |
| ZA → GB | 9.0% | 34 |
| SN → CV | 4.0% | 15 |
| CV → PT | 3.2% | 12 |
| FR → NG | 2.9% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NG | 348 | 5 | GB (95%) **gated** | -- |
| GB | 337 | 5 | PT (46%) | -- |
| PT | 262 | 5 | SN (89%) *(first hop)* | -- |
| FR | 149 | 3 | PT (52%) | -- |
| ZA | 37 | 1 | FR (100%) **gated** | FR |
| CV | 15 | 1 | SN (100%) *(first hop)* | -- |
| ES | 10 | 2 | SN (90%) *(first hop)* | -- |
| GH | 2 | 1 | SN (100%) *(first hop)* | -- |

Gated relationships found: **NG** behind **GB** (95%), **ZA** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### October 2026

Chokepoint coverage: **61.7%** of international tests traverse the single most-used transit AS (AS16637), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.502$, top operator AS16637 carries 62.0% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.502$, top operator AS16637 carries 62.0% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.502$, top operator AS16637 carries 62.0% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 412 | 61.7% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 267 | 40.0% |
| 3 | [AS37613](https://asrank.caida.org/asns/37613) | DOLPHIN TELECOMMUNICATION LIM. | GH | 243 | 36.4% |
| 4 | [AS37517](https://asrank.caida.org/asns/37517) | CV Telecom | CV | 232 | 34.7% |
| 5 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 127 | 19.0% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 98 | 14.7% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 18 | 2.7% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 12 | 1.8% |
| 9 | [AS6389](https://asrank.caida.org/asns/6389) | AT&T Enterprises | US | 11 | 1.6% |
| 10 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 11 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8346](https://asrank.caida.org/asns/8346) (SONATEL-AS Autonomous Sy.) | 404 | 0.93 | [AS16637](https://asrank.caida.org/asns/16637) (96%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 9 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 12 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS328148](https://asrank.caida.org/asns/328148) (Agence De l'Informatique.) | 239 | 0.91 | [AS37613](https://asrank.caida.org/asns/37613) (95%) |


### November 2026

Chokepoint coverage: **88.8%** of international tests traverse the single most-used transit AS (AS16637), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.800$, top operator AS16637 carries 89.3% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.800$, top operator AS16637 carries 89.3% of tests (2 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.800$, top operator AS16637 carries 89.3% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 334 | 88.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 162 | 43.1% |
| 3 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 133 | 35.4% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 33 | 8.8% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 22 | 5.9% |
| 6 | [AS37613](https://asrank.caida.org/asns/37613) | DOLPHIN TELECOMMUNICATION LIM. | GH | 17 | 4.5% |
| 7 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 15 | 4.0% |
| 8 | [AS37517](https://asrank.caida.org/asns/37517) | CV Telecom | CV | 15 | 4.0% |
| 9 | [AS5511](https://asrank.caida.org/asns/5511) | Orange | FR | 3 | 0.8% |
| 10 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 3 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8346](https://asrank.caida.org/asns/8346) (SONATEL-AS Autonomous Sy.) | 352 | 0.90 | [AS16637](https://asrank.caida.org/asns/16637) (94%) |
| [AS198949](https://asrank.caida.org/asns/198949) (SECURITYDAM LTD) | 5 | 1.00 | [AS37613](https://asrank.caida.org/asns/37613) (100%) |
| [AS328148](https://asrank.caida.org/asns/328148) (Agence De l'Informatique.) | 15 | 0.38 | [AS37613](https://asrank.caida.org/asns/37613) (47%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### October 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.2486), and lowest for **3 AS hops** (mean loss 0.0472). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3 | 0.0949 | 0.1125 | [0.0474, 0.1688] |
| 3 | 23 | 0.0000 | 0.0472 | [0.0000, 0.0891] |
| 4 | 258 | 0.0758 | 0.1194 | [0.0000, 0.2343] |
| 5 | 129 | 0.0707 | 0.0986 | [0.0000, 0.1820] |
| 6 | 1 | 0.2486 | 0.2486 | [0.2486, 0.2486] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0747), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 16 | 3,312 | 0.0031 | 0.0489 |
| $>5{,}000$ km | 635 | 9,524 | 0.0014 | 0.0747 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0762), and lowest for **2 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 3 | 19 | 0.0080 | 0.0221 | [0.0010, 0.0190] |
| 4 | 321 | 0.0351 | 0.0762 | [0.0000, 0.1359] |
| 5 | 11 | 0.0076 | 0.0708 | [0.0033, 0.1018] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0726), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 25 | 3,815 | 0.0070 | 0.0261 |
| $>5{,}000$ km | 351 | 9,494 | 0.0198 | 0.0726 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### October 2026

15.0% of schools (3 of 20) are underserved (RTT $\geq 190.3$ ms and loss $\geq 0.2280$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **20**
- Underserved (top quartile RTT + loss): **3** (15.0%)
- Thresholds: RTT $\geq 190.3$ ms, loss $\geq 0.2280$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8346](https://asrank.caida.org/asns/8346) | 15 | 187.6 | 25.7 | 0.1442 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2 | 103.2 | 93.7 | 0.0419 | 0 |
| [AS328148](https://asrank.caida.org/asns/328148) | 2 | 181.0 | 30.7 | 0.0010 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 162.8 | 112.5 | 0.0000 | 0 |

### November 2026

Only 6.7% of schools (1 of 15) are underserved (RTT $\geq 196.9$ ms and loss $\geq 0.0728$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **15**
- Underserved (top quartile RTT + loss): **1** (6.7%)
- Thresholds: RTT $\geq 196.9$ ms, loss $\geq 0.0728$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS8346](https://asrank.caida.org/asns/8346) | 14 | 191.1 | 25.1 | 0.0361 | 1 |
| [AS328148](https://asrank.caida.org/asns/328148) | 1 | 163.6 | 10.1 | 0.0014 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 174 of 376 traceroutes (46.3%) were attributed to a school, covering 2 of 2 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 26 client IPs carry 2 schools: counting IPs overstates the school count by $13.00\times$. 0 IPs (0.0%) serve more than one school (up to 1), and 2 schools (100.0%) appear on more than one IP (up to 18). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 2 schools with at least 5 attributed tests, median RTT across schools is 191 ms and 0 (0.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.0% of their tests on average, and take a median of 6 distinct AS paths over the period.

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `2964d576` | SONATEL-AS Autonomous System ([AS8346](https://asrank.caida.org/asns/8346)) | Thiès-Thiès-SN | 54 | 194 | 18.4 | 0.001 | 0% | — | 4 |  |
| `9e71f9e6` | SONATEL-AS Autonomous System ([AS8346](https://asrank.caida.org/asns/8346)) | Dakar-Dakar-SN | 120 | 188 | 29.9 | 0.008 | 0% | — | 4 |  |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 122 of 174 attributed tests (70.1%) reported a Wi-Fi link, across 2 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** the client was a median 0.08 km from the school GIGA has registered, but 0 km at the 90th percentile and 0 km at worst, with 0 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 2 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 2 | 100% |
| Band | 2.4 GHz | 2 | 100% |
| Security | WPA2 | 2 | 100% |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Dakar)._

There is a pronounced diurnal RTT swing of **40.2 ms** between the best hour (17:00, 179.3 ms) and the worst (02:00, 219.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (117 tests); quietest: 02:00 (1)
- Median RTT: best at 17:00 (179.3 ms), worst at 02:00 (219.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 105 | 181.4 | 40.9 | 0.0007 |
| Tuesday | 131 | 187.2 | 11.1 | 0.0486 |
| Wednesday | 117 | 184.5 | 32.1 | 0.0008 |
| Thursday | 120 | 185.0 | 37.5 | 0.0010 |
| Friday | 110 | 185.5 | 37.8 | 0.0010 |
| Saturday | 61 | 189.7 | 31.4 | 0.0836 |
| Sunday | 24 | 187.8 | 27.0 | 0.2138 |

- Tests/day: mean=22, min=5, max=39
- IPs/day: mean=6

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Dakar)._

There is a pronounced diurnal RTT swing of **116.8 ms** between the best hour (06:00, 113.2 ms) and the worst (18:00, 230.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (60 tests); quietest: 01:00 (1)
- Median RTT: best at 06:00 (113.2 ms), worst at 18:00 (230.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 73 | 186.9 | 21.8 | 0.0127 |
| Tuesday | 56 | 192.1 | 23.7 | 0.0178 |
| Wednesday | 60 | 190.8 | 30.1 | 0.0075 |
| Thursday | 59 | 186.5 | 25.6 | 0.0123 |
| Friday | 55 | 190.8 | 23.8 | 0.0044 |
| Saturday | 49 | 185.7 | 29.2 | 0.0819 |
| Sunday | 24 | 184.6 | 27.8 | 0.0629 |

- Tests/day: mean=13, min=2, max=31
- IPs/day: mean=5

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### October 2026

Reachability is low at 62.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis01 | 60.0% | 5 |
| lis02 | 64.3% | 14 |
| lis03 | 55.6% | 9 |
| los02 | 62.0% | 640 |

The median detour ratio $\rho = 3.91$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.26, median=3.91
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis01 | 1.71 | 1.40 | 5 |
| lis02 | 1.50 | 1.66 | 14 |
| lis03 | 1.94 | 2.18 | 9 |
| los02 | 5.42 | 3.94 | 640 |

Path stability is moderate: 67.9% of flows use a single AS path, with an average of 1.43 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 28
- Mean distinct AS paths per flow: 1.43
- Flows with a single stable path: 67.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 225 / 668 measurements have a reverse traceroute (33.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 4.3, reverse: 4.1

### November 2026

Reachability stands at 93.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lis01 | 87.5% | 8 |
| lis02 | 71.4% | 14 |
| lis03 | 50.0% | 6 |
| los02 | 95.4% | 348 |

The median detour ratio $\rho = 3.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.59, median=3.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lis01 | 1.39 | 1.37 | 8 |
| lis02 | 1.07 | 1.03 | 14 |
| lis03 | 2.24 | 2.34 | 6 |
| los02 | 4.84 | 3.91 | 348 |

Path stability is high: 87.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 31
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 87.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 205 / 376 measurements have a reverse traceroute (54.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 4.0, reverse: 4.0

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### October 2026

The single largest RTT contributor is **AS29465**, adding a mean of **10.0 ms** per traceroute (5.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS29465](https://asrank.caida.org/asns/29465) | 10.0 | 1.3 | 5.1% | 613 |
| [AS16637](https://asrank.caida.org/asns/16637) | 49.9 | 35.2 | 25.6% | 412 |
| [AS8346](https://asrank.caida.org/asns/8346) | 15.2 | 13.0 | 8.5% | 403 |
| [AS174](https://asrank.caida.org/asns/174) | 26.3 | 22.9 | 15.0% | 267 |
| [AS37613](https://asrank.caida.org/asns/37613) | 163.9 | 173.0 | 92.8% | 243 |
| [AS37517](https://asrank.caida.org/asns/37517) | 20.4 | 8.4 | 11.8% | 232 |
| [AS5511](https://asrank.caida.org/asns/5511) | 57.7 | 61.0 | 32.4% | 127 |
| [AS6762](https://asrank.caida.org/asns/6762) | 95.3 | 60.1 | 33.5% | 98 |
| [AS3356](https://asrank.caida.org/asns/3356) | 12.7 | 4.3 | 13.3% | 23 |
| [AS6453](https://asrank.caida.org/asns/6453) | 39.0 | 36.9 | 39.7% | 20 |

By country, **NG** contributes the most to RTT with a mean of 21.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NG | 21.7 | 0.9 | 1,661 |
| SN | 5.3 | 0.1 | 1,460 |
| GB | 13.2 | 0.6 | 1,120 |
| PT | 33.9 | 26.7 | 784 |
| FR | 23.7 | 0.0 | 541 |
| DE | 8.6 | 0.0 | 353 |
| NL | 9.0 | 5.3 | 162 |
| ZA | 12.8 | 11.4 | 161 |

### November 2026

The single largest RTT contributor is **AS8346**, adding a mean of **31.0 ms** per traceroute (18.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8346](https://asrank.caida.org/asns/8346) | 31.0 | 16.8 | 18.2% | 352 |
| [AS16637](https://asrank.caida.org/asns/16637) | 153.2 | 155.5 | 79.5% | 334 |
| [AS174](https://asrank.caida.org/asns/174) | 38.0 | 37.2 | 22.0% | 162 |
| [AS6762](https://asrank.caida.org/asns/6762) | 50.4 | 48.0 | 29.4% | 133 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.3 | 6.0 | 3.8% | 33 |
| [AS3356](https://asrank.caida.org/asns/3356) | 10.8 | 7.7 | 10.2% | 30 |
| [AS6453](https://asrank.caida.org/asns/6453) | 79.3 | 35.7 | 62.5% | 21 |
| [AS37613](https://asrank.caida.org/asns/37613) | 92.8 | 108.4 | 58.1% | 17 |
| [AS37517](https://asrank.caida.org/asns/37517) | 68.0 | 79.4 | 42.7% | 15 |
| [AS29465](https://asrank.caida.org/asns/29465) | 0.1 | 0.0 | 0.0% | 14 |

By country, **SN** contributes the most to RTT with a mean of 12.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| SN | 12.1 | 4.4 | 1,652 |
| GB | 28.5 | 16.0 | 722 |
| PT | 11.2 | 7.7 | 417 |
| FR | 8.8 | 4.4 | 358 |
| NG | 100.1 | 105.7 | 311 |
| ZA | 0.1 | 0.0 | 37 |
| ES | 3.6 | 1.7 | 23 |
| CV | 13.3 | 7.7 | 15 |

---

## Comparative Analysis

### Server Selection

| Server | October 2026 % | November 2026 % | Change |
|---|---|---|---|
| lis01 | 0.7% | 2.1% | +1.4pp |
| lis02 | 2.1% | 3.7% | +1.6pp |
| lis03 | 1.3% | 1.6% | +0.2pp |
| los02 | 95.8% | 92.6% | -3.3pp |

### Path Metrics (Overall)

| Metric | October 2026 | November 2026 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 12.6 | 14.1 | +1.5 |
| **AS Path Length** (mean) | 3.8 | 3.9 | +0.1 |
| **Geo Distance** (mean) | 12810.7 km | 11399.6 km | -1411.0 km |
| **Countries Traversed** (mean) | 4.2 | 4.1 | -0.1 |

### IXP Crossing

- **October 2026:** 37.4% (250 / 668)
- **November 2026:** 4.5% (17 / 376)

| IXP | October 2026 Hops | November 2026 Hops | Countries |
|---|---|---|---|
| AMS-IX | 9 | -- | NL |
| DE-CIX_Lisbon | 241 | 15 | PT |
| IXPN_Lagos | 228 | 14 | NG |

### Transit Concentration

| Metric | October 2026 | November 2026 |
|---|---|---|
| International tests | 668 | 376 |
| Unique transit ASNs | 15 | 11 |
| HHI | 0.177 | 0.288 |
| Top-1 share | 61.7% | 88.8% |

### Loss Rate by Distance

| Distance | October 2026 Median Loss | November 2026 Median Loss | October 2026 n | November 2026 n |
|---|---|---|---|---|
| 1,000–5,000 km | 0.0031 | 0.0070 | 16 | 25 |
| $>5{,}000$ km | 0.0014 | 0.0198 | 635 | 351 |
