# Mozambique School Traceroute Analysis Results

**Country:** Mozambique (MZ)  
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
| School measurements | 1,528 | 5,710 |
| …with a usable traceroute | 1,528 (100.0%) | 5,710 (100.0%) |
| Total rows | 1,528 | 5,710 |
| Unique school IPs | 316 | 1,132 |
| …over IPv6 | 221 | 866 |
| …not run by the Giga Meter app | 567 | 2,594 |
| Date range | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | October 2026 Tests | November 2026 Tests | October 2026 % | November 2026 % |
|---|---|---|---|---|
| cpt01 | -- | 148 | 0.0% | 2.6% |
| dfw03 | -- | 1 | 0.0% | 0.0% |
| jnb01 | 84 | 3,223 | 5.5% | 56.4% |
| jnb03 | 14 | 438 | 0.9% | 7.7% |
| mpm02 | 1,420 | 1,756 | 92.9% | 30.8% |
| nbo01 | -- | 15 | 0.0% | 0.3% |
| tnr01 | 10 | 129 | 0.7% | 2.3% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | 569 | 131 | 3,132 | 582 |
| [AS37223](https://asrank.caida.org/asns/37223) | VM  S.A | 390 | 79 | 1,159 | 283 |
| [AS30619](https://asrank.caida.org/asns/30619) | Telecomunicacoes de Mocambique (TDM) | 334 | 37 | 778 | 79 |
| [AS37342](https://asrank.caida.org/asns/37342) | Movitel, SA | 200 | 63 | 511 | 182 |
| [AS25139](https://asrank.caida.org/asns/25139) | TVCABO - Comunicacoes Multimedia, Lda. | 26 | 5 | 110 | 5 |
| [AS36865](https://asrank.caida.org/asns/36865) | Teledata Mozambique | 9 | 1 | 20 | 1 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### October 2026

The AS-level graph for this period contains 20 autonomous systems connected by 39 observed edges, built from 1,124 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 81 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 39 | 1,124 |
| AS-city | 81 | 136 | 1,173 |
- IXP nodes in AS-city graph: **7**

### November 2026

The AS-level graph for this period contains 23 autonomous systems connected by 50 observed edges, built from 5,356 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 136 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 50 | 5,356 |
| AS-city | 136 | 206 | 5,356 |
- IXP nodes in AS-city graph: **8**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### October 2026

Across all destinations this period, traceroutes traverse a mean of **6.4 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 4,612 km (median 469 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.4 / 6.0 | 6.4 / 6.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 4612.2 / 469.3 | 4612.2 / 469.3 |
| **Countries Traversed** | 1.7 / 1.0 | 1.7 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **8.6 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 1,319 km (median 476 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.6 / 9.0 | 8.6 / 9.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 1318.8 / 476.4 | 1318.8 / 476.4 |
| **Countries Traversed** | 1.6 / 1.0 | 1.6 / 1.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### October 2026

With a crossing rate of $f_{\text{IXP}} = 1,069 / 1,528 = 70.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 70.0% of tests cross at least one IXP (1,069 / 1,528)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 97.6% | 0.98 | 84 |
| jnb03 | 0.0% | 0.00 | 14 |
| mpm02 | 68.9% | 0.69 | 1,420 |
| tnr01 | 80.0% | 0.80 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36865](https://asrank.caida.org/asns/36865) | Teledata Mozambique | **100.0%** | 9 | [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (77.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (22.2%) |
| [AS37342](https://asrank.caida.org/asns/37342) | Movitel, SA | **99.0%** | 200 | [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (62.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (29.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.0%) |
| [AS30619](https://asrank.caida.org/asns/30619) | Telecomunicacoes de Mocambique (TD. | **98.8%** | 334 | [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (91.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (7.2%) |
| [AS25139](https://asrank.caida.org/asns/25139) | TVCABO - Comunicacoes Multimedia, . | **92.3%** | 26 | [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (92.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.3%** | 569 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (69.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (17.8%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.2%) |
| [AS37223](https://asrank.caida.org/asns/37223) | VM  S.A | 2.8% | 390 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [MOZIX](https://www.peeringdb.com/search?q=MOZIX) | 462 | MZ | mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 414 | ZA | jnb01, mpm02, tnr01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 101 | DE | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 84 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 5 | ZA | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2 | ZA | jnb01 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 1 | FR | mpm02 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 4,874 / 5,710 = 85.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 85.4% of tests cross at least one IXP (4,874 / 5,710)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 148 |
| dfw03 | 0.0% | 0.00 | 1 |
| jnb01 | 100.0% | 1.00 | 3,223 |
| jnb03 | 0.0% | 0.00 | 438 |
| mpm02 | 77.4% | 0.77 | 1,756 |
| nbo01 | 93.3% | 0.93 | 15 |
| tnr01 | 100.0% | 1.00 | 129 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36865](https://asrank.caida.org/asns/36865) | Teledata Mozambique | **100.0%** | 20 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (55.0%), [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (30.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.0%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (5.0%) |
| [AS30619](https://asrank.caida.org/asns/30619) | Telecomunicacoes de Mocambique (TD. | **93.4%** | 778 | [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (42.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (38.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (12.2%) |
| [AS37342](https://asrank.caida.org/asns/37342) | Movitel, SA | **91.2%** | 511 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.6%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (36.8%), [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (13.9%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.2%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **91.1%** | 3,132 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.9%) |
| [AS25139](https://asrank.caida.org/asns/25139) | TVCABO - Comunicacoes Multimedia, . | **89.1%** | 110 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (60.0%), [MOZIX](https://www.peeringdb.com/search?q=MOZIX) (16.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (12.7%) |
| [AS37223](https://asrank.caida.org/asns/37223) | VM  S.A | **61.3%** | 1,159 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (59.4%), [CINX](https://www.peeringdb.com/search?q=CINX) (1.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3,694 | ZA | cpt01, jnb01, mpm02, nbo01, tnr01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 564 | ZA | cpt01, jnb01, mpm02 |
| [MOZIX](https://www.peeringdb.com/search?q=MOZIX) | 428 | MZ | mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 155 | DE | mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 22 | ZA | cpt01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6 | ZA | mpm02 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | nbo01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### October 2026

By IP geolocation, **KE** is the most common transit country (15.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| KE | 15.7% | 17 |
| US | 13.9% | 15 |
| ZA | 9.3% | 10 |
| CN | 1.9% | 2 |
| GB | 1.9% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 57.4% **DOMINANT** | 62 |
| US | 36.1% | 39 |
| HK | 3.7% | 4 |

**Local paths crossing foreign countries:** 555 / 1,420 (39.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2026

By IP geolocation, **ZA** is the most common transit country (3.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 3.6% | 141 |
| US | 0.5% | 19 |
| GB | 0.1% | 4 |
| NL | 0.1% | 2 |
| ES | 0.0% | 1 |
| FR | 0.0% | 1 |
| PT | 0.0% | 1 |
| KE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 62.8% **DOMINANT** | 2,483 |
| US | 59.6% **DOMINANT** | 2,358 |
| ZA | 0.5% | 21 |
| GB | 0.3% | 10 |
| MW | 0.1% | 2 |
| SE | 0.0% | 1 |
| HK | 0.0% | 1 |

**Local paths crossing foreign countries:** 985 / 1,756 (56.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from MZ is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### October 2026

108 of 108 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MZ -> ZA` | 63.0% | 68 |
| `MZ -> KE -> ZA` | 13.9% | 15 |
| `MZ -> US -> ZA` | 12.0% | 13 |
| `MZ -> ZA -> MG` | 5.6% | 6 |
| `MZ -> CN -> KE -> ZA` | 1.9% | 2 |
| `MZ -> ZA -> US -> MG` | 1.9% | 2 |
| `MZ -> GB -> ZA -> MG` | 1.9% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MZ → ZA | 70.4% | 76 |
| KE → ZA | 15.7% | 17 |
| MZ → KE | 13.9% | 15 |
| MZ → US | 12.0% | 13 |
| US → ZA | 12.0% | 13 |
| ZA → MG | 7.4% | 8 |
| MZ → CN | 1.9% | 2 |
| CN → KE | 1.9% | 2 |
| ZA → US | 1.9% | 2 |
| US → MG | 1.9% | 2 |
| MZ → GB | 1.9% | 2 |
| GB → ZA | 1.9% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 108 | 4 | MZ (70%) *(first hop)* | -- |
| KE | 17 | 2 | MZ (88%) *(first hop)* | -- |
| US | 15 | 2 | MZ (87%) *(first hop)* | -- |
| MG | 10 | 2 | ZA (80%) **gated** | ZA |
| CN | 2 | 1 | MZ (100%) *(first hop)* | -- |
| GB | 2 | 1 | MZ (100%) *(first hop)* | -- |

Gated relationships found: **MG** behind **ZA** (80%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

3,954 of 3,954 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MZ -> ZA` | 96.3% | 3,808 |
| `MZ -> ZA -> MG` | 2.8% | 111 |
| `MZ -> ZA -> US -> MG` | 0.5% | 18 |
| `MZ -> ZA -> KE` | 0.2% | 9 |
| `MZ -> KE` | 0.1% | 4 |
| `MZ -> ZA -> GB -> NL -> KE` | 0.1% | 2 |
| `MZ -> ZA -> KE -> GB -> PT -> ES -> FR -> US` | 0.0% | 1 |
| `MZ -> GB -> US -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MZ → ZA | 99.9% | 3,949 |
| ZA → MG | 2.8% | 111 |
| ZA → US | 0.5% | 18 |
| US → MG | 0.5% | 18 |
| ZA → KE | 0.3% | 10 |
| MZ → KE | 0.1% | 4 |
| ZA → GB | 0.1% | 2 |
| GB → NL | 0.1% | 2 |
| NL → KE | 0.1% | 2 |
| KE → GB | 0.0% | 1 |
| GB → PT | 0.0% | 1 |
| PT → ES | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,950 | 2 | MZ (100%) *(first hop)* | -- |
| MG | 129 | 2 | ZA (86%) **gated** | ZA |
| US | 20 | 3 | ZA (90%) **gated** | -- |
| KE | 16 | 3 | ZA (62%) | -- |
| GB | 4 | 3 | ZA (50%) | -- |
| NL | 2 | 1 | GB (100%) **gated** | GB, ZA |
| PT | 1 | 1 | GB (100%) **gated** | GB, KE, ZA |
| ES | 1 | 1 | PT (100%) **gated** | GB, KE, PT, ZA |
| FR | 1 | 1 | ES (100%) **gated** | ES, GB, KE, PT, ZA |

Gated relationships found: **MG** behind **ZA** (86%), **US** behind **ZA** (90%), **NL** behind **GB** (100%), **PT** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### October 2026

Chokepoint coverage: **50.9%** of international tests traverse the single most-used transit AS (AS37662), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.481$, top operator AS37662 carries 67.1% of tests (26 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.505$, top operator AS37662 carries 68.8% of tests (28 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.505$, top operator AS37662 carries 68.8% of tests (28 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 55 | 50.9% |
| 2 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 12 | 11.1% |
| 3 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 7 | 6.5% |
| 4 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 4 | 3.7% |
| 5 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 2 | 1.9% |
| 6 | [AS37697](https://asrank.caida.org/asns/37697) | Webmasters | MZ | 2 | 1.9% |
| 7 | [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecom SA | ZA | 2 | 1.9% |
| 8 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 2 | 1.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 38 | 0.87 | [AS37662](https://asrank.caida.org/asns/37662) (68%) |
| [AS30619](https://asrank.caida.org/asns/30619) (Telecomunicacoes de Moca.) | 27 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS37223](https://asrank.caida.org/asns/37223) (VM  S.A) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (92%) |
| [AS37342](https://asrank.caida.org/asns/37342) (Movitel, SA) | 26 | 0.47 | [AS37100](https://asrank.caida.org/asns/37100) (27%) |


### November 2026

Chokepoint coverage: **61.8%** of international tests traverse the single most-used transit AS (AS37662), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.605$, top operator AS37662 carries 73.8% of tests (661 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.605$, top operator AS37662 carries 73.8% of tests (663 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.605$, top operator AS37662 carries 73.8% of tests (661 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 2,442 | 61.8% |
| 2 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 808 | 20.4% |
| 3 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 442 | 11.2% |
| 4 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 41 | 1.0% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 10 | 0.3% |
| 6 | [AS36944](https://asrank.caida.org/asns/36944) | UbuntuNet | MW | 2 | 0.1% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.0% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1 | 0.0% |
| 9 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,189 | 0.99 | [AS37662](https://asrank.caida.org/asns/37662) (86%) |
| [AS25139](https://asrank.caida.org/asns/25139) (TVCABO - Comunicacoes Mu.) | 92 | 0.82 | [AS37662](https://asrank.caida.org/asns/37662) (90%) |
| [AS30619](https://asrank.caida.org/asns/30619) (Telecomunicacoes de Moca.) | 445 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS36865](https://asrank.caida.org/asns/36865) (Teledata Mozambique) | 14 | 0.87 | [AS37662](https://asrank.caida.org/asns/37662) (93%) |
| [AS37223](https://asrank.caida.org/asns/37223) (VM  S.A) | 816 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS37342](https://asrank.caida.org/asns/37342) (Movitel, SA) | 398 | 0.94 | [AS37100](https://asrank.caida.org/asns/37100) (8%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### October 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0600), and lowest for **2 AS hops** (mean loss 0.0346). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 377 | 0.0002 | 0.0457 | [0.0000, 0.0655] |
| 2 | 484 | 0.0014 | 0.0346 | [0.0000, 0.0298] |
| 3 | 87 | 0.0047 | 0.0600 | [0.0002, 0.0803] |
| 4 | 251 | 0.0258 | 0.0591 | [0.0025, 0.0984] |
| 5 | 97 | 0.0108 | 0.0439 | [0.0006, 0.0631] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1056), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 719 | 5 | 0.0002 | 0.0250 |
| 50–200 km | 38 | 164 | 0.0116 | 0.0487 |
| 200–1,000 km | 438 | 932 | 0.0198 | 0.0533 |
| 1,000–5,000 km | 168 | 1,158 | 0.0765 | 0.1056 |
| $>5{,}000$ km | 39 | 17,940 | 0.0146 | 0.0539 |

### November 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0579), and lowest for **5 AS hops** (mean loss 0.0313). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 343 | 0.0002 | 0.0410 | [0.0000, 0.0615] |
| 2 | 1,003 | 0.0029 | 0.0557 | [0.0000, 0.0698] |
| 3 | 2,272 | 0.0233 | 0.0579 | [0.0035, 0.0871] |
| 4 | 835 | 0.0279 | 0.0560 | [0.0044, 0.0880] |
| 5 | 155 | 0.0082 | 0.0313 | [0.0001, 0.0415] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0739), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 736 | 5 | 0.0003 | 0.0350 |
| 50–200 km | 53 | 164 | 0.0304 | 0.0501 |
| 200–1,000 km | 3,972 | 476 | 0.0121 | 0.0454 |
| 1,000–5,000 km | 770 | 1,902 | 0.0357 | 0.0739 |
| $>5{,}000$ km | 176 | 19,507 | 0.0161 | 0.0573 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### October 2026

Only 7.0% of schools (5 of 71) are underserved (RTT $\geq 80.8$ ms and loss $\geq 0.0268$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **71**
- Underserved (top quartile RTT + loss): **5** (7.0%)
- Thresholds: RTT $\geq 80.8$ ms, loss $\geq 0.0268$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 25 | 40.4 | 14.2 | 0.0251 | 3 |
| [AS30619](https://asrank.caida.org/asns/30619) | 17 | 49.8 | 3.4 | 0.0028 | 1 |
| [AS37223](https://asrank.caida.org/asns/37223) | 16 | 22.2 | 7.3 | 0.0000 | 0 |
| [AS37342](https://asrank.caida.org/asns/37342) | 10 | 22.8 | 7.5 | 0.0007 | 1 |
| [AS25139](https://asrank.caida.org/asns/25139) | 2 | 3.2 | 78.7 | 0.0722 | 0 |
| [AS36865](https://asrank.caida.org/asns/36865) | 1 | 23.3 | 9.6 | 0.0032 | 0 |

### November 2026

Only 2.9% of schools (7 of 239) are underserved (RTT $\geq 49.4$ ms and loss $\geq 0.0429$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **239**
- Underserved (top quartile RTT + loss): **7** (2.9%)
- Thresholds: RTT $\geq 49.4$ ms, loss $\geq 0.0429$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 120 | 32.6 | 21.5 | 0.0223 | 3 |
| [AS37223](https://asrank.caida.org/asns/37223) | 48 | 33.5 | 6.4 | 0.0001 | 1 |
| [AS30619](https://asrank.caida.org/asns/30619) | 39 | 58.1 | 1.8 | 0.0013 | 1 |
| [AS37342](https://asrank.caida.org/asns/37342) | 27 | 34.0 | 4.6 | 0.1249 | 2 |
| [AS25139](https://asrank.caida.org/asns/25139) | 4 | 22.5 | 12.7 | 0.0588 | 0 |
| [AS36865](https://asrank.caida.org/asns/36865) | 1 | 35.7 | 4.5 | 0.0658 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 2,714 of 5,710 traceroutes (47.5%) were attributed to a school, covering 95 of 95 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 1027 client IPs carry 95 schools: counting IPs overstates the school count by $10.81\times$. 23 IPs (2.2%) serve more than one school (up to 3), and 76 schools (80.0%) appear on more than one IP (up to 115). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 73 schools with at least 5 attributed tests, median RTT across schools is 32 ms and 4 (5.5%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 82.3% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 6% of the variance in school median RTT (log scale; 4 ISPs, 72 schools), leaving 94% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.28$ | $0.018$ | 73 | yes |
| AS path length vs median RTT | $-0.09$ | $0.428$ | 73 | no |
| Transit countries vs median RTT | $-0.05$ | $0.679$ | 73 | no |
| Path churn vs median loss | $+0.02$ | $0.870$ | 73 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 7 distinct IXPs; 2,187 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,658 | 61.1% | 79 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), VM  S.A ([AS37223](https://asrank.caida.org/asns/37223)) |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 267 | 9.8% | 35 | Movitel, SA ([AS37342](https://asrank.caida.org/asns/37342)), TVCABO - Comunicacoes Multimedia, Lda. ([AS25139](https://asrank.caida.org/asns/25139)) |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 150 | 5.5% | 13 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [MOZIX](https://www.peeringdb.com/search?q=MOZIX) | 84 | 3.1% | 15 | Movitel, SA ([AS37342](https://asrank.caida.org/asns/37342)), Telecomunicacoes de Mocambique (TDM) ([AS30619](https://asrank.caida.org/asns/30619)) |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 19 | 0.7% | 12 | VM  S.A ([AS37223](https://asrank.caida.org/asns/37223)) |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6 | 0.2% | 2 | Movitel, SA ([AS37342](https://asrank.caida.org/asns/37342)) |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3 | 0.1% | 1 | Movitel, SA ([AS37342](https://asrank.caida.org/asns/37342)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `d95c3f8b` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Maputo-Maputo-MZ | 37 | 212 | 8.3 | 0.001 | 89% | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 5 |  |
| `49b49dc2` | VM  S.A ([AS37223](https://asrank.caida.org/asns/37223)) | Matola-Maputo-MZ | 23 | 191 | 0.2 | 0.000 | 9% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 |  |
| `c8583048` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Maputo-Maputo-MZ | 15 | 95 | 1.7 | 0.001 | 93% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 |  |
| `40fc64cd` | Movitel, SA ([AS37342](https://asrank.caida.org/asns/37342)) | Nampula-Nampula-MZ | 30 | 95 | 4.2 | 0.243 | 100% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 | yes |
| `92dd1094` | VM  S.A ([AS37223](https://asrank.caida.org/asns/37223)) | Maputo-Maputo-MZ | 11 | 85 | 1.4 | 0.000 | 100% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `96232c89` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Maputo-Maputo-MZ | 69 | 76 | 0.4 | 0.021 | 88% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 |  |
| `89c0c10e` | Movitel, SA ([AS37342](https://asrank.caida.org/asns/37342)) | Tete-Tete-MZ | 8 | 70 | 3.8 | 0.000 | 100% | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 2 |  |
| `bbb84c5a` | VM  S.A ([AS37223](https://asrank.caida.org/asns/37223)) | Maputo-Maputo-MZ | 36 | 69 | 6.7 | 0.000 | 89% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `13abf954` | Telecomunicacoes de Mocambique (TDM) ([AS30619](https://asrank.caida.org/asns/30619)) | Maputo-Maputo-MZ | 9 | 65 | 2.9 | 0.003 | 89% | [MOZIX](https://www.peeringdb.com/search?q=MOZIX) | 2 |  |
| `7d37b3f6` | VM  S.A ([AS37223](https://asrank.caida.org/asns/37223)) | Maputo-Maputo-MZ | 34 | 62 | 5.5 | 0.082 | 91% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | yes |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 34 | 28 | 7 | 87% ± 7% | 1 |
| VM  S.A | [AS37223](https://asrank.caida.org/asns/37223) | 22 | 45 | 29 | 67% ± 30% | 2 |
| Movitel, SA | [AS37342](https://asrank.caida.org/asns/37342) | 13 | 35 | 13 | 93% ± 8% | 1 |
| Telecomunicacoes de Mocambique (TDM) | [AS30619](https://asrank.caida.org/asns/30619) | 3 | 49 | 13 | 90% ± 1% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,995 of 2,714 attributed tests (73.5%) reported a Wi-Fi link, across 69 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **14% of Wi-Fi tests (271, across 28 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.04 km from the school GIGA has registered, but 3 km at the 90th percentile and 47 km at worst, with 62 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 54 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 30 | 68% |
| Generation | 802.11ac | 13 | 30% |
| Generation | 802.11ax | 1 | 2% |
| Band | 2.4 GHz | 38 | 70% |
| Band | 5 GHz | 16 | 30% |
| Security | WPA2 | 28 | 64% |
| Security | Open | 16 | 36% |

16 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 150 Mb/s against a median measured 14.7 Mb/s — a ratio of 0.07. Only 5.8% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

4 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.04$ | $0.804$ | 44 | no |
| Signal strength vs RTT | $+0.24$ | $0.118$ | 44 | no |
| Signal strength vs loss | $-0.15$ | $0.342$ | 44 | no |
| Radio rate vs throughput | $+0.53$ | $2.3\times 10^{-4}$ | 44 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 40% (2 groups, 54 schools); Wi-Fi generation explains 44% (2 groups, 43 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 38 | 4.3 | 120 | -56 | 39 |
| 5 GHz | 16 | 43.2 | 433 | -57 | 28 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 30 | 4.4 | 120 | 38 |
| 802.11ac | 13 | 41.1 | 433 | 32 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Maputo)._

There is a pronounced diurnal RTT swing of **179.5 ms** between the best hour (04:00, 13.5 ms) and the worst (21:00, 193.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (151 tests); quietest: 03:00 (4)
- Median RTT: best at 04:00 (13.5 ms), worst at 21:00 (193.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 252 | 33.0 | 5.5 | 0.0108 |
| Tuesday | 267 | 36.3 | 8.8 | 0.0038 |
| Wednesday | 292 | 33.4 | 5.9 | 0.0020 |
| Thursday | 312 | 48.9 | 4.7 | 0.0039 |
| Friday | 232 | 41.7 | 6.5 | 0.0032 |
| Saturday | 85 | 40.2 | 7.0 | 0.0009 |
| Sunday | 88 | 35.9 | 5.3 | 0.0120 |

- Tests/day: mean=39, min=2, max=187
- IPs/day: mean=14

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Maputo)._

There is a pronounced diurnal RTT swing of **25.0 ms** between the best hour (04:00, 24.1 ms) and the worst (23:00, 49.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (555 tests); quietest: 04:00 (23)
- Median RTT: best at 04:00 (24.1 ms), worst at 23:00 (49.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,074 | 34.0 | 11.1 | 0.0176 |
| Tuesday | 892 | 34.8 | 12.6 | 0.0091 |
| Wednesday | 1,016 | 35.2 | 8.9 | 0.0104 |
| Thursday | 988 | 34.8 | 8.4 | 0.0099 |
| Friday | 822 | 33.2 | 12.0 | 0.0068 |
| Saturday | 408 | 35.4 | 9.0 | 0.0134 |
| Sunday | 510 | 34.9 | 12.2 | 0.0133 |

- Tests/day: mean=150, min=2, max=313
- IPs/day: mean=59

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### October 2026

Reachability stands at 84.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 84.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 58.3% | 84 |
| jnb03 | 64.3% | 14 |
| mpm02 | 86.5% | 1,420 |
| tnr01 | 90.0% | 10 |

The median detour ratio $\rho = 1.01$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 769.90$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=769.90, median=1.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 13.35 | 2.29 | 84 |
| jnb03 | 20.50 | 1.68 | 14 |
| mpm02 | 827.41 | 1.01 | 1,420 |
| tnr01 | 7.40 | 1.54 | 10 |

Path stability is moderate: 77.2% of flows use a single AS path, with an average of 1.26 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 145
- Mean distinct AS paths per flow: 1.26
- Flows with a single stable path: 77.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 22 / 1,528 measurements have a reverse traceroute (1.4%)

### November 2026

Reachability stands at 80.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 80.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 70.9% | 148 |
| dfw03 | 100.0% | 1 |
| jnb01 | 73.3% | 3,223 |
| jnb03 | 72.1% | 438 |
| mpm02 | 96.1% | 1,756 |
| nbo01 | 93.3% | 15 |
| tnr01 | 96.1% | 129 |

The median detour ratio $\rho = 1.10$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 134.38$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=134.38, median=1.10
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 2.43 | 2.67 | 148 |
| dfw03 | 1.45 | 1.45 | 1 |
| jnb01 | 1.42 | 1.10 | 3,223 |
| jnb03 | 1.28 | 1.10 | 438 |
| mpm02 | 433.63 | 179.58 | 1,756 |
| nbo01 | 2.43 | 1.60 | 15 |
| tnr01 | 2.50 | 1.54 | 129 |

Path stability is high: 90.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 519
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 351 / 5,710 measurements have a reverse traceroute (6.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.7

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### October 2026

The single largest RTT contributor is **AS37223**, adding a mean of **10.4 ms** per traceroute (11.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS37223](https://asrank.caida.org/asns/37223) | 10.4 | 1.7 | 11.0% | 1,273 |
| [AS36994](https://asrank.caida.org/asns/36994) | 22.8 | 8.9 | 23.0% | 567 |
| [AS37662](https://asrank.caida.org/asns/37662) | 11177.8 | 51.2 | 26109.6% | 460 |
| [AS14593](https://asrank.caida.org/asns/14593) | 220.5 | 0.0 | 312.2% | 372 |
| [AS30619](https://asrank.caida.org/asns/30619) | 3.5 | 1.8 | 8.7% | 305 |
| [AS37342](https://asrank.caida.org/asns/37342) | 7.2 | 1.5 | 38.6% | 200 |
| [AS2018](https://asrank.caida.org/asns/2018) | 10.7 | 9.2 | 25.3% | 84 |
| [AS30844](https://asrank.caida.org/asns/30844) | 0.5 | 0.1 | 0.2% | 68 |
| [AS36937](https://asrank.caida.org/asns/36937) | 9005.1 | 44.7 | 4265.7% | 67 |
| [AS6939](https://asrank.caida.org/asns/6939) | 32.1 | 28.6 | 14.8% | 34 |

By country, **MZ** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MZ | 5.2 | 1.3 | 2,882 |
| ZA | 2069.0 | 0.5 | 2,831 |
| US | 0.8 | 0.0 | 192 |
| DE | 26.4 | 18.9 | 157 |
| PT | 4.9 | 6.4 | 63 |
| MG | 7.9 | 0.7 | 43 |
| ES | 10.5 | 7.3 | 37 |
| FR | 3.2 | 2.3 | 35 |

### November 2026

The single largest RTT contributor is **AS2018**, adding a mean of **7.2 ms** per traceroute (19.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 7.2 | 2.1 | 19.0% | 3,371 |
| [AS37662](https://asrank.caida.org/asns/37662) | 14.8 | 7.1 | 30.8% | 3,336 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13395.0 | 972.1 | 38666.5% | 3,016 |
| [AS36994](https://asrank.caida.org/asns/36994) | 19.7 | 7.5 | 21.8% | 1,793 |
| [AS37342](https://asrank.caida.org/asns/37342) | 25.2 | 16.7 | 77.2% | 511 |
| [AS23058](https://asrank.caida.org/asns/23058) | 13.5 | 0.0 | 6.9% | 442 |
| [AS30619](https://asrank.caida.org/asns/30619) | 9.4 | 1.5 | 22.7% | 435 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2.4 | 1.5 | 7.5% | 289 |
| [AS37223](https://asrank.caida.org/asns/37223) | 4.8 | 0.0 | 9.9% | 269 |
| [AS6939](https://asrank.caida.org/asns/6939) | 48.2 | 46.8 | 22.3% | 153 |

By country, **ZA** contributes the most to RTT with a mean of 1118.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 1118.1 | 0.5 | 23,348 |
| MZ | 6.9 | 0.1 | 4,161 |
| MG | 3.6 | 0.4 | 477 |
| DE | 86.2 | 151.2 | 307 |
| PT | 10.1 | 8.2 | 307 |
| ES | 2.9 | 2.4 | 154 |
| FR | 9.7 | 9.0 | 154 |
| KE | 24.3 | 0.4 | 85 |

---

## Comparative Analysis

### Server Selection

| Server | October 2026 % | November 2026 % | Change |
|---|---|---|---|
| cpt01 | 0.0% | 2.6% | +2.6pp |
| dfw03 | 0.0% | 0.0% | +0.0pp |
| jnb01 | 5.5% | 56.4% | +50.9pp |
| jnb03 | 0.9% | 7.7% | +6.8pp |
| mpm02 | 92.9% | 30.8% | -62.2pp |
| nbo01 | 0.0% | 0.3% | +0.3pp |
| tnr01 | 0.7% | 2.3% | +1.6pp |

### Path Metrics (Overall)

| Metric | October 2026 | November 2026 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 6.4 | 8.6 | +2.2 |
| **AS Path Length** (mean) | 2.4 | 2.8 | +0.4 |
| **Geo Distance** (mean) | 4612.2 km | 1318.8 km | -3293.3 km |
| **Countries Traversed** (mean) | 1.7 | 1.6 | -0.1 |

### IXP Crossing

- **October 2026:** 70.0% (1,069 / 1,528)
- **November 2026:** 85.4% (4,874 / 5,710)

| IXP | October 2026 Hops | November 2026 Hops | Countries |
|---|---|---|---|
| CINX | -- | 22 | ZA |
| DE-CIX_Frankfurt | 101 | 155 | DE |
| DE-CIX_Marseille | 1 | -- | FR |
| JINX | 2 | -- | ZA |
| KIXP_-_Nairobi | -- | 4 | KE |
| LINX_LON1 | -- | 1 | GB |
| MOZIX | 462 | 428 | MZ |
| NAPAfrica_IX_Cape_Town | 5 | 6 | ZA |
| NAPAfrica_IX_Durban | 84 | 564 | ZA |
| NAPAfrica_IX_Johannesburg | 414 | 3,694 | ZA |

### Transit Concentration

| Metric | October 2026 | November 2026 |
|---|---|---|
| International tests | 108 | 3,954 |
| Unique transit ASNs | 8 | 9 |
| HHI | 0.439 | 0.485 |
| Top-1 share | 50.9% | 61.8% |

### Loss Rate by Distance

| Distance | October 2026 Median Loss | November 2026 Median Loss | October 2026 n | November 2026 n |
|---|---|---|---|---|
| $<50$ km | 0.0002 | 0.0003 | 719 | 736 |
| 50–200 km | 0.0116 | 0.0304 | 38 | 53 |
| 200–1,000 km | 0.0198 | 0.0121 | 438 | 3,972 |
| 1,000–5,000 km | 0.0765 | 0.0357 | 168 | 770 |
| $>5{,}000$ km | 0.0146 | 0.0161 | 39 | 176 |
