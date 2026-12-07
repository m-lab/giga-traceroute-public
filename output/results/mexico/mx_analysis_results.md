# Mexico School Traceroute Analysis Results

**Country:** Mexico (MX)  
**Analysis date:** 2026-12-04  
**Periods:** June 2026, July 2026, August 2026, September 2026, October 2026, November 2026
---

## How to Read This Report

- **Direction.** Every path is a traceroute from an M-Lab server towards the school. Routing is often asymmetric, so these findings need not hold for traffic leaving the school.
- **Source ASN.** The AS announcing the school's IP — in practice the ISP holding the connectivity contract.
- **Loss is not reachability.** Loss is end-to-end from the NDT transfer; reachability is whether traceroute probes arrived. A transfer can show zero loss while its traceroute stops short.
- **Thresholds are relative.** "Underserved", "high" and "low" are cut from this country's own distribution, so they do not compare across countries.

---

## Dataset Overview

Coverage of the measurement dataset: school IPs that contributed tests, M-Lab destination servers selected by NDT clients, and source ASNs. These figures set the context for downstream analyses. Interpret a period with very few tests or schools cautiously.

| Metric | June 2026 | July 2026 | August 2026 | September 2026 | October 2026 | November 2026 |
|---|---|---|---|---|---|---|
| School measurements | 116 | 232 | 945 | 1,680 | 2,027 | 2,397 |
| …with a usable traceroute | 116 (100.0%) | 232 (100.0%) | 945 (100.0%) | 1,680 (100.0%) | 2,027 (100.0%) | 2,397 (100.0%) |
| Total rows | 116 | 232 | 945 | 1,680 | 2,027 | 2,397 |
| Unique school IPs | 3 | 40 | 101 | 269 | 397 | 446 |
| …over IPv6 | 0 | 77 | 98 | 407 | 622 | 709 |
| …from IPs listed by several countries | 21 | 1 | 6 | 4 | 0 | 0 |
| …not run by the Giga Meter app | 8 | 75 | 638 | 821 | 857 | 837 |
| Date range | 2026-06-01 to 2026-06-29 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dfw02 | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mex01 | 57 | 104 | 463 | 869 | 976 | 1,156 | 49.1% | 44.8% | 49.0% | 51.7% | 48.1% | 48.2% |
| mex04 | 59 | 127 | 482 | 805 | 1,036 | 1,224 | 50.9% | 54.7% | 51.0% | 47.9% | 51.1% | 51.1% |
| mia02 | -- | -- | -- | 1 | 3 | -- | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% | 0.0% |
| mia04 | -- | -- | -- | 1 | 3 | -- | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% | 0.0% |
| mia05 | -- | -- | -- | 3 | 5 | -- | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% | 0.0% |
| mty01 | -- | 1 | -- | 1 | 4 | 15 | 0.0% | 0.4% | 0.0% | 0.1% | 0.2% | 0.6% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | 73 | 19 | 196 | 35 | 631 | 145 | 573 | 180 | 630 | 192 |
| [AS265605](https://asrank.caida.org/asns/265605) | VELOCOM SA DE CV | -- | -- | -- | -- | 33 | 3 | 419 | 6 | 500 | 11 | 519 | 12 |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | -- | -- | -- | -- | 308 | 4 | 107 | 9 | 62 | 12 | 41 | 12 |
| [AS28383](https://asrank.caida.org/asns/28383) | Instituto Jalisciense de Tecnologias de. | -- | -- | 56 | 3 | 122 | 7 | 121 | 12 | 209 | 17 | 305 | 21 |
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | -- | -- | 34 | 10 | 99 | 15 | 96 | 48 | 251 | 101 | 253 | 102 |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 21 | 1 | 1 | 1 | 63 | 23 | 58 | 33 | 99 | 51 | 192 | 73 |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 95 | 2 | 68 | 7 | 96 | 7 | 170 | 7 | 151 | 10 | 94 | 5 |
| [AS265515](https://asrank.caida.org/asns/265515) | TELEVERA RED S. A. P. I. DE C.V. | -- | -- | -- | -- | -- | -- | -- | -- | 46 | 2 | 128 | 2 |
| [AS270186](https://asrank.caida.org/asns/270186) | Jorge Luis Torres Fernandez | -- | -- | -- | -- | -- | -- | -- | -- | 44 | 1 | 91 | 1 |
| [AS28453](https://asrank.caida.org/asns/28453) | GK TELECOMUNICACIONES SA DE CV | -- | -- | -- | -- | -- | -- | 46 | 1 | 34 | 1 | 34 | 2 |
| [AS273271](https://asrank.caida.org/asns/273271) | MGD SOLTEC SA DE CV | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 1 | 38 | 4 |
| [AS28403](https://asrank.caida.org/asns/28403) | RadioMovil Dipsa, S.A. de C.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 20 | 9 |
| [AS22884](https://asrank.caida.org/asns/22884) | TOTAL PLAY TELECOMUNICACIONES SA DE CV | -- | -- | -- | -- | 6 | 1 | 7 | 2 | 19 | 2 | 10 | 2 |
| [AS28447](https://asrank.caida.org/asns/28447) | ONFIBER SA DE CV | -- | -- | -- | -- | -- | -- | 5 | 2 | 12 | 2 | 17 | 2 |
| [AS262916](https://asrank.caida.org/asns/262916) | Mega Cable, S.A. de C.V. | -- | -- | -- | -- | 10 | 2 | 15 | 2 | 13 | 1 | 15 | 1 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### June 2026

The AS-level graph for this period contains 6 autonomous systems connected by 6 observed edges, built from 81 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 6 | 6 | 81 |
| AS-city | 31 | 54 | 116 |
- IXP nodes in AS-city graph: **0**

### July 2026

The AS-level graph for this period contains 15 autonomous systems connected by 23 observed edges, built from 152 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 23 | 152 |
| AS-city | 89 | 145 | 232 |
- IXP nodes in AS-city graph: **0**

### August 2026

The AS-level graph for this period contains 25 autonomous systems connected by 35 observed edges, built from 538 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 35 | 538 |
| AS-city | 109 | 204 | 698 |
- IXP nodes in AS-city graph: **0**

### September 2026

The AS-level graph for this period contains 27 autonomous systems connected by 45 observed edges, built from 934 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 45 | 934 |
| AS-city | 123 | 240 | 1,680 |
- IXP nodes in AS-city graph: **0**

### October 2026

The AS-level graph for this period contains 37 autonomous systems connected by 62 observed edges, built from 1,094 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 62 | 1,094 |
| AS-city | 136 | 260 | 1,879 |
- IXP nodes in AS-city graph: **0**

### November 2026

The AS-level graph for this period contains 33 autonomous systems connected by 50 observed edges, built from 1,423 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 149 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 50 | 1,423 |
| AS-city | 149 | 260 | 1,622 |
- IXP nodes in AS-city graph: **1**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### June 2026

Across all destinations this period, traceroutes traverse a mean of **14.9 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 17,682 km (median 27,546 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.9 / 14.0 | 14.9 / 14.0 |
| **AS Path Length** | 3.0 / 4.0 | 3.0 / 4.0 |
| **Geographic Distance (km)** | 17682.1 / 27546.2 | 17682.1 / 27546.2 |
| **Countries Traversed** | 3.5 / 4.0 | 3.5 / 4.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **13.4 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 10,338 km (median 5,849 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.4 / 14.0 | 13.4 / 14.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 10338.0 / 5848.6 | 10338.0 / 5848.6 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **10.9 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 2,861 km (median 2,432 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.9 / 12.0 | 10.9 / 12.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 2860.9 / 2431.9 | 2860.9 / 2431.9 |
| **Countries Traversed** | 1.7 / 1.0 | 1.7 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 5,081 km (median 4,608 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 10.0 | 10.6 / 10.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 5081.1 / 4608.3 | 5081.1 / 4608.3 |
| **Countries Traversed** | 1.7 / 1.0 | 1.7 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **10.0 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 4,522 km (median 4,374 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.0 / 10.0 | 10.0 / 10.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 4522.0 / 4374.2 | 4522.0 / 4374.2 |
| **Countries Traversed** | 1.8 / 1.0 | 1.8 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **10.4 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 2,969 km (median 874 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.4 / 10.0 | 10.4 / 10.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 2969.4 / 873.5 | 2969.4 / 873.5 |
| **Countries Traversed** | 1.8 / 1.0 | 1.8 / 1.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### June 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 116 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 116)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 57 |
| mex04 | 0.0% | 0.00 | 59 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 21 | -- |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 0.0% | 95 | -- |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 232 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 232)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 104 |
| mex04 | 0.0% | 0.00 | 127 |
| mty01 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 34 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 1 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 73 | -- |
| [AS28383](https://asrank.caida.org/asns/28383) | Instituto Jalisciense de Tecnologi. | 0.0% | 56 | -- |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 0.0% | 68 | -- |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 945 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 945)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 463 |
| mex04 | 0.0% | 0.00 | 482 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 99 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 63 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 196 | -- |
| [AS22884](https://asrank.caida.org/asns/22884) | TOTAL PLAY TELECOMUNICACIONES SA D. | 0.0% | 6 | -- |
| [AS28383](https://asrank.caida.org/asns/28383) | Instituto Jalisciense de Tecnologi. | 0.0% | 122 | -- |
| [AS262916](https://asrank.caida.org/asns/262916) | Mega Cable, S.A. de C.V. | 0.0% | 10 | -- |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | 0.0% | 308 | -- |
| [AS265605](https://asrank.caida.org/asns/265605) | VELOCOM SA DE CV | 0.0% | 33 | -- |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 0.0% | 96 | -- |
| [AS270161](https://asrank.caida.org/asns/270161) | Television Internacional, S.A. de . | 0.0% | 2 | -- |
| [AS273250](https://asrank.caida.org/asns/273250) | SOLUCIONES DE TECNOLOGIA JAH SA DE. | 0.0% | 10 | -- |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 1,680 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,680)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 869 |
| mex04 | 0.0% | 0.00 | 805 |
| mia02 | 0.0% | 0.00 | 1 |
| mia04 | 0.0% | 0.00 | 1 |
| mia05 | 0.0% | 0.00 | 3 |
| mty01 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 96 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 58 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 631 | -- |
| [AS22884](https://asrank.caida.org/asns/22884) | TOTAL PLAY TELECOMUNICACIONES SA D. | 0.0% | 7 | -- |
| [AS28383](https://asrank.caida.org/asns/28383) | Instituto Jalisciense de Tecnologi. | 0.0% | 121 | -- |
| [AS28447](https://asrank.caida.org/asns/28447) | ONFIBER SA DE CV | 0.0% | 5 | -- |
| [AS28453](https://asrank.caida.org/asns/28453) | GK TELECOMUNICACIONES SA DE CV | 0.0% | 46 | -- |
| [AS262916](https://asrank.caida.org/asns/262916) | Mega Cable, S.A. de C.V. | 0.0% | 15 | -- |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | 0.0% | 107 | -- |
| [AS265605](https://asrank.caida.org/asns/265605) | VELOCOM SA DE CV | 0.0% | 419 | -- |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 0.0% | 170 | -- |
| [AS273250](https://asrank.caida.org/asns/273250) | SOLUCIONES DE TECNOLOGIA JAH SA DE. | 0.0% | 5 | -- |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 2,027 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,027)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 976 |
| mex04 | 0.0% | 0.00 | 1,036 |
| mia02 | 0.0% | 0.00 | 3 |
| mia04 | 0.0% | 0.00 | 3 |
| mia05 | 0.0% | 0.00 | 5 |
| mty01 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 251 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 99 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 573 | -- |
| [AS22884](https://asrank.caida.org/asns/22884) | TOTAL PLAY TELECOMUNICACIONES SA D. | 0.0% | 19 | -- |
| [AS28383](https://asrank.caida.org/asns/28383) | Instituto Jalisciense de Tecnologi. | 0.0% | 209 | -- |
| [AS28447](https://asrank.caida.org/asns/28447) | ONFIBER SA DE CV | 0.0% | 12 | -- |
| [AS28453](https://asrank.caida.org/asns/28453) | GK TELECOMUNICACIONES SA DE CV | 0.0% | 34 | -- |
| [AS262916](https://asrank.caida.org/asns/262916) | Mega Cable, S.A. de C.V. | 0.0% | 13 | -- |
| [AS265515](https://asrank.caida.org/asns/265515) | TELEVERA RED S. A. P. I. DE C.V. | 0.0% | 46 | -- |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | 0.0% | 62 | -- |
| [AS265605](https://asrank.caida.org/asns/265605) | VELOCOM SA DE CV | 0.0% | 500 | -- |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 0.0% | 151 | -- |
| [AS270161](https://asrank.caida.org/asns/270161) | Television Internacional, S.A. de . | 0.0% | 4 | -- |
| [AS270186](https://asrank.caida.org/asns/270186) | Jorge Luis Torres Fernandez | 0.0% | 44 | -- |
| [AS273250](https://asrank.caida.org/asns/273250) | SOLUCIONES DE TECNOLOGIA JAH SA DE. | 0.0% | 4 | -- |
| [AS273271](https://asrank.caida.org/asns/273271) | MGD SOLTEC SA DE CV | 0.0% | 6 | -- |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 5 / 2,397 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (5 / 2,397)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dfw02 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 1 |
| mex01 | 0.4% | 0.00 | 1,156 |
| mex04 | 0.0% | 0.00 | 1,224 |
| mty01 | 0.0% | 0.00 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS28403](https://asrank.caida.org/asns/28403) | RadioMovil Dipsa, S.A. de C.V. | 25.0% | 20 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (25.0%) |
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 253 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 192 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 630 | -- |
| [AS22884](https://asrank.caida.org/asns/22884) | TOTAL PLAY TELECOMUNICACIONES SA D. | 0.0% | 10 | -- |
| [AS28383](https://asrank.caida.org/asns/28383) | Instituto Jalisciense de Tecnologi. | 0.0% | 305 | -- |
| [AS28447](https://asrank.caida.org/asns/28447) | ONFIBER SA DE CV | 0.0% | 17 | -- |
| [AS28453](https://asrank.caida.org/asns/28453) | GK TELECOMUNICACIONES SA DE CV | 0.0% | 34 | -- |
| [AS262916](https://asrank.caida.org/asns/262916) | Mega Cable, S.A. de C.V. | 0.0% | 15 | -- |
| [AS265515](https://asrank.caida.org/asns/265515) | TELEVERA RED S. A. P. I. DE C.V. | 0.0% | 128 | -- |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | 0.0% | 41 | -- |
| [AS265605](https://asrank.caida.org/asns/265605) | VELOCOM SA DE CV | 0.0% | 519 | -- |
| [AS265622](https://asrank.caida.org/asns/265622) | WISTARIP S DE RL DE CV | 0.0% | 94 | -- |
| [AS270161](https://asrank.caida.org/asns/270161) | Television Internacional, S.A. de . | 0.0% | 10 | -- |
| [AS270186](https://asrank.caida.org/asns/270186) | Jorge Luis Torres Fernandez | 0.0% | 91 | -- |
| [AS273271](https://asrank.caida.org/asns/273271) | MGD SOLTEC SA DE CV | 0.0% | 38 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 5 | US | mex01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### June 2026


**Local paths crossing foreign countries:** 81 / 116 (69.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### July 2026


**Local paths crossing foreign countries:** 155 / 232 (66.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### August 2026


**Local paths crossing foreign countries:** 395 / 945 (41.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### September 2026


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 60.0% **DOMINANT** | 3 |

**Local paths crossing foreign countries:** 623 / 1,675 (37.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### October 2026


**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 45.5% | 5 |

**Local paths crossing foreign countries:** 907 / 2,016 (45.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2026

By IP geolocation, **BR** is the most common transit country (50.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| BR | 50.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CO | 50.0% | 1 |
| NL | 50.0% | 1 |
| SE | 50.0% | 1 |

**Local paths crossing foreign countries:** 1,035 / 2,395 (43.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from MX is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### September 2026

5 of 5 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MX -> US` | 100.0% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MX → US | 100.0% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 5 | 1 | MX (100%) *(first hop)* | -- |


### October 2026

11 of 11 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MX -> US` | 100.0% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MX → US | 100.0% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 11 | 1 | MX (100%) *(first hop)* | -- |


### November 2026

2 of 2 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `MX -> BR -> US` | 50.0% | 1 |
| `MX -> US` | 50.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| MX → BR | 50.0% | 1 |
| BR → US | 50.0% | 1 |
| MX → US | 50.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2 | 2 | BR (50%) | -- |
| BR | 1 | 1 | MX (100%) *(first hop)* | -- |


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### September 2026

Chokepoint coverage: **60.0%** of international tests traverse the single most-used transit AS (AS1299), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.625$, top operator AS1299 carries 75.0% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.625$, top operator AS1299 carries 75.0% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.625$, top operator AS1299 carries 75.0% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3 | 60.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 20.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) (Uninet S.A. de C.V.) | 5 | 0.62 | [AS1299](https://asrank.caida.org/asns/1299) (60%) |


### October 2026

Chokepoint coverage: **45.5%** of international tests traverse the single most-used transit AS (AS1299), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.531$, top operator AS1299 carries 62.5% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.531$, top operator AS1299 carries 62.5% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.531$, top operator AS1299 carries 62.5% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 5 | 45.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 27.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) (Uninet S.A. de C.V.) | 11 | 0.53 | [AS1299](https://asrank.caida.org/asns/1299) (45%) |


### November 2026

Chokepoint coverage: **50.0%** of international tests traverse the single most-used transit AS (AS52320), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.500$, top operator AS52320 carries 50.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.500$, top operator AS52320 carries 50.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.500$, top operator AS52320 carries 50.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS52320](https://asrank.caida.org/asns/52320) | Vtal 52320 | CO | 1 | 50.0% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 50.0% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 50.0% |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1835), and lowest for **4 AS hops** (mean loss 0.0084). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7 | 0.1639 | 0.1729 | [0.1488, 0.1990] |
| 3 | 8 | 0.1786 | 0.1835 | [0.1188, 0.2573] |
| 4 | 51 | 0.0006 | 0.0084 | [0.0000, 0.0033] |
| 5 | 15 | 0.0128 | 0.0311 | [0.0067, 0.0452] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1592), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 29 | 456 | 0.0003 | 0.0054 |
| 1,000–5,000 km | 9 | 1,144 | 0.1389 | 0.1592 |
| $>5{,}000$ km | 63 | 27,546 | 0.0009 | 0.0405 |

### July 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0607), and lowest for **2 AS hops** (mean loss 0.0238). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 37 | 0.0107 | 0.0238 | [0.0037, 0.0250] |
| 3 | 41 | 0.0226 | 0.0607 | [0.0024, 0.0765] |
| 4 | 41 | 0.0035 | 0.0367 | [0.0002, 0.0639] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0515), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 76 | 456 | 0.0053 | 0.0515 |
| 1,000–5,000 km | 35 | 2,842 | 0.0187 | 0.0378 |
| $>5{,}000$ km | 103 | 7,152 | 0.0110 | 0.0387 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0554), and lowest for **5 AS hops** (mean loss 0.0203). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 142 | 0.0080 | 0.0352 | [0.0007, 0.0431] |
| 3 | 135 | 0.0078 | 0.0348 | [0.0003, 0.0518] |
| 4 | 20 | 0.0194 | 0.0554 | [0.0021, 0.0766] |
| 5 | 1 | 0.0203 | 0.0203 | [0.0203, 0.0203] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0804), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6 | 16 | 0.0181 | 0.0344 |
| 200–1,000 km | 427 | 513 | 0.0437 | 0.0804 |
| 1,000–5,000 km | 379 | 3,123 | 0.0193 | 0.0702 |
| $>5{,}000$ km | 123 | 5,177 | 0.0174 | 0.0732 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0787), and lowest for **5 AS hops** (mean loss 0.0045). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 341 | 0.0062 | 0.0320 | [0.0009, 0.0292] |
| 3 | 399 | 0.0360 | 0.0753 | [0.0038, 0.1110] |
| 4 | 43 | 0.0295 | 0.0787 | [0.0017, 0.0956] |
| 5 | 1 | 0.0045 | 0.0045 | [0.0045, 0.0045] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0769), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 375 | 629 | 0.0325 | 0.0769 |
| 1,000–5,000 km | 694 | 4,094 | 0.0181 | 0.0766 |
| $>5{,}000$ km | 561 | 5,075 | 0.0119 | 0.0562 |

### October 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0746), and lowest for **4 AS hops** (mean loss 0.0324). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 416 | 0.0107 | 0.0504 | [0.0011, 0.0736] |
| 3 | 221 | 0.0201 | 0.0630 | [0.0033, 0.1057] |
| 4 | 148 | 0.0090 | 0.0324 | [0.0012, 0.0360] |
| 5 | 17 | 0.0710 | 0.0746 | [0.0244, 0.1200] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0832), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 11 | 16 | 0.0521 | 0.0640 |
| 200–1,000 km | 482 | 565 | 0.0769 | 0.0832 |
| 1,000–5,000 km | 828 | 3,552 | 0.0074 | 0.0555 |
| $>5{,}000$ km | 675 | 5,896 | 0.0044 | 0.0330 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.3163), and lowest for **2 AS hops** (mean loss 0.0360). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 647 | 0.0092 | 0.0360 | [0.0010, 0.0390] |
| 3 | 355 | 0.0127 | 0.0479 | [0.0011, 0.0716] |
| 4 | 9 | 0.1046 | 0.1219 | [0.0136, 0.2274] |
| 5 | 1 | 0.3163 | 0.3163 | [0.3163, 0.3163] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0702), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 112 | 16 | 0.0154 | 0.0652 |
| 200–1,000 km | 1,194 | 479 | 0.0546 | 0.0702 |
| 1,000–5,000 km | 690 | 3,790 | 0.0026 | 0.0250 |
| $>5{,}000$ km | 379 | 5,787 | 0.0035 | 0.0198 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### June 2026

A notable 33.3% of schools (1 of 3) fall into the underserved category (RTT $\geq 56.7$ ms and loss $\geq 0.0771$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **1** (33.3%)
- Thresholds: RTT $\geq 56.7$ ms, loss $\geq 0.0771$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS265622](https://asrank.caida.org/asns/265622) | 2 | 11.8 | 53.5 | 0.0006 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 101.1 | 14.9 | 0.1530 | 1 |

### July 2026

Only 0.0% of schools (0 of 11) are underserved (RTT $\geq 58.8$ ms and loss $\geq 0.0547$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **11**
- Underserved (top quartile RTT + loss): **0** (0.0%)
- Thresholds: RTT $\geq 58.8$ ms, loss $\geq 0.0547$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 49.7 | 29.4 | 0.0523 | 0 |
| [AS8151](https://asrank.caida.org/asns/8151) | 3 | 46.7 | 9.3 | 0.0270 | 0 |
| [AS28383](https://asrank.caida.org/asns/28383) | 2 | 61.1 | 19.5 | 0.0106 | 0 |
| [AS265622](https://asrank.caida.org/asns/265622) | 2 | 15.5 | 49.0 | 0.0366 | 0 |

### August 2026

15.6% of schools (5 of 32) are underserved (RTT $\geq 70.3$ ms and loss $\geq 0.0977$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **32**
- Underserved (top quartile RTT + loss): **5** (15.6%)
- Thresholds: RTT $\geq 70.3$ ms, loss $\geq 0.0977$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 8 | 41.7 | 8.7 | 0.0328 | 0 |
| [AS28383](https://asrank.caida.org/asns/28383) | 6 | 61.4 | 24.3 | 0.0111 | 0 |
| [AS265540](https://asrank.caida.org/asns/265540) | 4 | 77.0 | 2.5 | 0.1445 | 4 |
| [AS8151](https://asrank.caida.org/asns/8151) | 3 | 46.4 | 15.4 | 0.0354 | 0 |
| [AS265622](https://asrank.caida.org/asns/265622) | 3 | 14.4 | 45.9 | 0.0006 | 0 |
| [AS265605](https://asrank.caida.org/asns/265605) | 3 | 26.1 | 29.2 | 0.0338 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 2 | 86.5 | 26.3 | 0.0769 | 1 |
| [AS22884](https://asrank.caida.org/asns/22884) | 1 | 69.3 | 59.3 | 0.0078 | 0 |
| [AS262916](https://asrank.caida.org/asns/262916) | 1 | 62.0 | 37.3 | 0.0034 | 0 |
| [AS273250](https://asrank.caida.org/asns/273250) | 1 | 41.5 | 10.4 | 0.1224 | 0 |

### September 2026

Only 7.8% of schools (4 of 51) are underserved (RTT $\geq 67.9$ ms and loss $\geq 0.1185$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **51**
- Underserved (top quartile RTT + loss): **4** (7.8%)
- Thresholds: RTT $\geq 67.9$ ms, loss $\geq 0.1185$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 16 | 44.2 | 7.3 | 0.0761 | 0 |
| [AS28383](https://asrank.caida.org/asns/28383) | 9 | 61.5 | 8.2 | 0.0052 | 0 |
| [AS265540](https://asrank.caida.org/asns/265540) | 8 | 81.9 | 5.1 | 0.0703 | 3 |
| [AS265622](https://asrank.caida.org/asns/265622) | 6 | 46.3 | 52.6 | 0.0677 | 0 |
| [AS265605](https://asrank.caida.org/asns/265605) | 6 | 62.9 | 32.3 | 0.1150 | 0 |
| [AS8151](https://asrank.caida.org/asns/8151) | 3 | 65.8 | 26.8 | 0.0007 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 121.5 | 13.7 | 0.1896 | 1 |
| [AS28453](https://asrank.caida.org/asns/28453) | 1 | 43.0 | 7.6 | 0.0449 | 0 |
| [AS262916](https://asrank.caida.org/asns/262916) | 1 | 67.6 | 42.6 | 0.0049 | 0 |

### October 2026

Only 5.9% of schools (4 of 68) are underserved (RTT $\geq 67.2$ ms and loss $\geq 0.0735$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **68**
- Underserved (top quartile RTT + loss): **4** (5.9%)
- Thresholds: RTT $\geq 67.2$ ms, loss $\geq 0.0735$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 13 | 42.0 | 17.1 | 0.0165 | 1 |
| [AS8151](https://asrank.caida.org/asns/8151) | 11 | 56.4 | 19.7 | 0.0006 | 0 |
| [AS265605](https://asrank.caida.org/asns/265605) | 11 | 58.6 | 34.5 | 0.1054 | 1 |
| [AS28383](https://asrank.caida.org/asns/28383) | 9 | 62.4 | 19.2 | 0.0089 | 1 |
| [AS265540](https://asrank.caida.org/asns/265540) | 8 | 103.2 | 8.6 | 0.0002 | 1 |
| [AS265622](https://asrank.caida.org/asns/265622) | 7 | 25.4 | 26.7 | 0.0843 | 0 |
| [AS265515](https://asrank.caida.org/asns/265515) | 2 | 63.9 | 7.0 | 0.0000 | 0 |
| [AS28447](https://asrank.caida.org/asns/28447) | 1 | 65.2 | 86.6 | 0.0061 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 72.0 | 21.4 | 0.0000 | 0 |
| [AS22884](https://asrank.caida.org/asns/22884) | 1 | 70.5 | 59.6 | 0.0146 | 0 |
| [AS28453](https://asrank.caida.org/asns/28453) | 1 | 19.3 | 8.9 | 0.0706 | 0 |
| [AS262916](https://asrank.caida.org/asns/262916) | 1 | 53.0 | 35.8 | 0.0064 | 0 |
| [AS270186](https://asrank.caida.org/asns/270186) | 1 | 19.4 | 25.5 | 0.0924 | 0 |
| [AS273271](https://asrank.caida.org/asns/273271) | 1 | 16.8 | 5.0 | 0.1539 | 0 |

### November 2026

Only 4.8% of schools (4 of 83) are underserved (RTT $\geq 63.0$ ms and loss $\geq 0.0810$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **83**
- Underserved (top quartile RTT + loss): **4** (4.8%)
- Thresholds: RTT $\geq 63.0$ ms, loss $\geq 0.0810$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 20 | 43.5 | 5.6 | 0.0233 | 2 |
| [AS28383](https://asrank.caida.org/asns/28383) | 13 | 54.4 | 16.3 | 0.0026 | 1 |
| [AS8151](https://asrank.caida.org/asns/8151) | 12 | 42.4 | 25.7 | 0.0001 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 9 | 46.6 | 199.0 | 0.0571 | 1 |
| [AS265605](https://asrank.caida.org/asns/265605) | 9 | 28.2 | 57.2 | 0.0803 | 0 |
| [AS265540](https://asrank.caida.org/asns/265540) | 4 | 105.1 | 11.2 | 0.0000 | 0 |
| [AS265622](https://asrank.caida.org/asns/265622) | 4 | 50.7 | 27.0 | 0.0434 | 0 |
| [AS273271](https://asrank.caida.org/asns/273271) | 2 | 32.9 | 45.4 | 0.0840 | 0 |
| [AS265515](https://asrank.caida.org/asns/265515) | 2 | 62.1 | 9.6 | 0.0000 | 0 |
| [AS28447](https://asrank.caida.org/asns/28447) | 2 | 31.5 | 91.7 | 0.0004 | 0 |
| [AS28453](https://asrank.caida.org/asns/28453) | 2 | 43.8 | 8.4 | 0.0874 | 0 |
| [AS28403](https://asrank.caida.org/asns/28403) | 1 | 87.2 | 13.8 | 0.0013 | 0 |
| [AS22884](https://asrank.caida.org/asns/22884) | 1 | 44.3 | 70.9 | 0.0284 | 0 |
| [AS262916](https://asrank.caida.org/asns/262916) | 1 | 49.0 | 42.7 | 0.0056 | 0 |
| [AS270186](https://asrank.caida.org/asns/270186) | 1 | 39.4 | 21.2 | 0.0936 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 1,461 of 2,397 traceroutes (61.0%) were attributed to a school, covering 40 of 40 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 417 client IPs carry 40 schools: counting IPs overstates the school count by $10.43\times$. 4 IPs (1.0%) serve more than one school (up to 3), and 31 schools (77.5%) appear on more than one IP (up to 59). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 34 schools with at least 5 attributed tests, median RTT across schools is 40 ms and 4 (11.8%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.3% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 5% of the variance in school median RTT (log scale; 4 ISPs, 24 schools), leaving 95% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.16$ | $0.363$ | 34 | no |
| AS path length vs median RTT | $-0.26$ | $0.132$ | 34 | no |
| Transit countries vs median RTT | $+0.13$ | $0.456$ | 34 | no |
| Path churn vs median loss | $+0.07$ | $0.699$ | 34 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 1 distinct IXPs; 5 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 5 | 0.3% | 2 |  ([AS28403](https://asrank.caida.org/asns/28403)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `6a0d3c47` | ALTAN REDES, S.A.P.I. de C. V. ([AS265540](https://asrank.caida.org/asns/265540)) | Cancún-Quintana Roo-MX | 15 | 147 | 10.2 | 0.000 | 0% | — | 1 |  |
| `59d5ec94` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Mexico City-Distrito Federal-MX | 6 | 99 | 22.7 | 0.005 | 0% | — | 2 |  |
| `04e108b0` | Mega Cable, S.A. de C.V. ([AS13999](https://asrank.caida.org/asns/13999)) | Guadalajara-Jalisco-MX | 18 | 81 | 67.5 | 0.000 | 0% | — | 2 |  |
| `199a832e` | Instituto Jalisciense de Tecnologias de la Informacion A.C. ([AS28383](https://asrank.caida.org/asns/28383)) | Autlan-Jalisco-MX | 108 | 63 | 14.4 | 0.070 | 0% | — | 3 | yes |
| `fe1af3ce` | Instituto Jalisciense de Tecnologias de la Informacion A.C. ([AS270186](https://asrank.caida.org/asns/270186)) | Apatzingán-Michoacán-MX | 66 | 58 | 8.2 | 0.079 | 2% | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 | yes |
| `d9fe6f89` | RadioMovil Dipsa, S.A. de C.V. ([AS265605](https://asrank.caida.org/asns/265605)) | La Barca-Jalisco-MX | 151 | 55 | 74.6 | 0.102 | 0% | — | 1 | yes |
| `f2ed731a` | WISTARIP S DE RL DE CV ([AS265622](https://asrank.caida.org/asns/265622)) | Guadalajara-Jalisco-MX | 39 | 52 | 53.2 | 0.086 | 0% | — | 1 | yes |
| `2c581df3` | WISTARIP S DE RL DE CV ([AS265622](https://asrank.caida.org/asns/265622)) | Guadalajara-Jalisco-MX | 33 | 51 | 31.2 | 0.000 | 0% | — | 1 |  |
| `0f2e7f2e` | RadioMovil Dipsa, S.A. de C.V. ([AS265605](https://asrank.caida.org/asns/265605)) | Guadalajara-Jalisco-MX | 58 | 50 | 36.7 | 0.001 | 0% | — | 2 |  |
| `a2ef5150` | MGD SOLTEC SA DE CV ([AS273271](https://asrank.caida.org/asns/273271)) | Guadalajara-Jalisco-MX | 19 | 50 | 83.1 | 0.090 | 0% | — | 1 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 11 | 40 | 2 | 1% ± 2% | 0 |
| Uninet S.A. de C.V. | [AS8151](https://asrank.caida.org/asns/8151) | 6 | 37 | 16 | 0% ± 0% | 0 |
| RadioMovil Dipsa, S.A. de C.V. | [AS265605](https://asrank.caida.org/asns/265605) | 4 | 37 | 29 | 0% ± 0% | 1 |
| Mega Cable, S.A. de C.V. | [AS13999](https://asrank.caida.org/asns/13999) | 3 | 42 | 33 | 0% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,087 of 1,461 attributed tests (74.4%) reported a Wi-Fi link, across 29 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **6% of Wi-Fi tests (70, across 4 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.05 km from the school GIGA has registered, but 8 km at the 90th percentile and 153 km at worst, with 104 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 26 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Band | 2.4 GHz | 14 | 54% |
| Band | 5 GHz | 12 | 46% |

**Where throughput variation lives.** Of the spread in school median throughput, band explains 6% (2 groups, 26 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 14 | 29.1 | nan | nan | 44 |
| 5 GHz | 12 | 36.6 | nan | nan | 39 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### June 2026

_Day-of-week and hour-of-day are in local time (America/Mexico_City)._

There is a pronounced diurnal RTT swing of **108.5 ms** between the best hour (23:00, 0.0 ms) and the worst (15:00, 108.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (18 tests); quietest: 23:00 (1)
- Median RTT: best at 23:00 (0.0 ms), worst at 15:00 (108.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 22 | 38.1 | 45.8 | 0.0004 |
| Tuesday | 19 | 66.5 | 40.6 | 0.0005 |
| Wednesday | 31 | 67.5 | 61.0 | 0.0042 |
| Thursday | 24 | 11.5 | 143.2 | 0.0088 |
| Friday | 20 | 38.3 | 43.2 | 0.0011 |

- Tests/day: mean=6, min=1, max=18
- IPs/day: mean=2

### July 2026

_Day-of-week and hour-of-day are in local time (America/Mexico_City)._

There is a pronounced diurnal RTT swing of **49.3 ms** between the best hour (14:00, 35.2 ms) and the worst (22:00, 84.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (40 tests); quietest: 21:00 (3)
- Median RTT: best at 14:00 (35.2 ms), worst at 22:00 (84.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 15 | 45.5 | 39.0 | 0.0023 |
| Tuesday | 32 | 63.4 | 32.3 | 0.0130 |
| Wednesday | 48 | 53.6 | 12.0 | 0.0080 |
| Thursday | 78 | 51.1 | 54.5 | 0.0105 |
| Friday | 42 | 49.0 | 27.1 | 0.0252 |
| Saturday | 9 | 60.8 | 2.7 | 0.0612 |
| Sunday | 8 | 46.9 | 8.3 | 0.0152 |

- Tests/day: mean=7, min=1, max=29
- IPs/day: mean=3

### August 2026

_Day-of-week and hour-of-day are in local time (America/Mexico_City)._

There is a pronounced diurnal RTT swing of **145.8 ms** between the best hour (23:00, 48.0 ms) and the worst (03:00, 193.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (89 tests); quietest: 04:00 (1)
- Median RTT: best at 23:00 (48.0 ms), worst at 03:00 (193.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 184 | 59.8 | 18.2 | 0.0142 |
| Tuesday | 164 | 61.4 | 8.4 | 0.0279 |
| Wednesday | 133 | 65.5 | 10.1 | 0.0198 |
| Thursday | 124 | 61.8 | 12.9 | 0.0185 |
| Friday | 140 | 66.4 | 4.6 | 0.0352 |
| Saturday | 106 | 65.1 | 5.5 | 0.0898 |
| Sunday | 94 | 64.6 | 3.7 | 0.0407 |

- Tests/day: mean=24, min=6, max=47
- IPs/day: mean=10

### September 2026

_Day-of-week and hour-of-day are in local time (America/Mexico_City)._

There is a pronounced diurnal RTT swing of **44.2 ms** between the best hour (03:00, 23.8 ms) and the worst (20:00, 68.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (149 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (23.8 ms), worst at 20:00 (68.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 318 | 47.8 | 21.0 | 0.0151 |
| Tuesday | 354 | 51.8 | 20.3 | 0.0138 |
| Wednesday | 236 | 45.4 | 29.7 | 0.0069 |
| Thursday | 285 | 51.9 | 21.8 | 0.0141 |
| Friday | 258 | 55.0 | 22.9 | 0.0161 |
| Saturday | 132 | 46.8 | 6.5 | 0.0923 |
| Sunday | 97 | 50.6 | 10.7 | 0.0426 |

- Tests/day: mean=44, min=4, max=94
- IPs/day: mean=17

### October 2026

_Day-of-week and hour-of-day are in local time (America/Mexico_City)._

There is a pronounced diurnal RTT swing of **43.3 ms** between the best hour (05:00, 23.4 ms) and the worst (01:00, 66.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (209 tests); quietest: 03:00 (1)
- Median RTT: best at 05:00 (23.4 ms), worst at 01:00 (66.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 318 | 48.6 | 27.5 | 0.0093 |
| Tuesday | 352 | 40.0 | 31.0 | 0.0107 |
| Wednesday | 310 | 53.5 | 35.3 | 0.0053 |
| Thursday | 414 | 51.9 | 26.7 | 0.0059 |
| Friday | 360 | 52.9 | 22.1 | 0.0077 |
| Saturday | 174 | 55.3 | 17.7 | 0.0649 |
| Sunday | 99 | 58.8 | 14.5 | 0.0218 |

- Tests/day: mean=52, min=5, max=106
- IPs/day: mean=22

### November 2026

_Day-of-week and hour-of-day are in local time (America/Mexico_City)._

There is a pronounced diurnal RTT swing of **52.4 ms** between the best hour (03:00, 23.0 ms) and the worst (02:00, 75.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (243 tests); quietest: 03:00 (4)
- Median RTT: best at 03:00 (23.0 ms), worst at 02:00 (75.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 371 | 47.0 | 28.0 | 0.0067 |
| Tuesday | 438 | 41.8 | 29.4 | 0.0088 |
| Wednesday | 492 | 43.8 | 29.2 | 0.0157 |
| Thursday | 425 | 45.4 | 27.7 | 0.0161 |
| Friday | 316 | 55.5 | 22.4 | 0.0082 |
| Saturday | 138 | 55.1 | 16.8 | 0.0122 |
| Sunday | 217 | 60.1 | 16.3 | 0.0092 |

- Tests/day: mean=63, min=2, max=148
- IPs/day: mean=24

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### June 2026

Reachability is low at 69.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 38.6% | 57 |
| mex04 | 100.0% | 59 |

The median detour ratio $\rho = 61.83$ is substantially above 1.0, indicating that typical school traffic travels roughly 61.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=38.71, median=61.83
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 22.32 | 1.02 | 57 |
| mex04 | 54.53 | 61.83 | 59 |

Path stability is moderate: 66.7% of flows use a single AS path, with an average of 1.33 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.33
- Flows with a single stable path: 66.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17 / 116 measurements have a reverse traceroute (14.7%)

### July 2026

Reachability is low at 51.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 51.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 33.7% | 104 |
| mex04 | 65.4% | 127 |
| mty01 | 100.0% | 1 |

The median detour ratio $\rho = 14.61$ is substantially above 1.0, indicating that typical school traffic travels roughly 14.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 818.50$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=818.50, median=14.61
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 305.61 | 1.12 | 104 |
| mex04 | 1244.65 | 47.74 | 127 |
| mty01 | 37.61 | 37.61 | 1 |

Path stability is high: 85.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.20. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 20
- Mean distinct AS paths per flow: 1.20
- Flows with a single stable path: 85.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7 / 232 measurements have a reverse traceroute (3.0%)

### August 2026

Reachability is low at 31.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 31.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 16.4% | 463 |
| mex04 | 46.1% | 482 |

The median detour ratio $\rho = 4.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 128.63$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=128.63, median=4.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 104.41 | 1.02 | 463 |
| mex04 | 151.90 | 6.70 | 482 |

Path stability is moderate: 78.3% of flows use a single AS path, with an average of 1.25 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 60
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 78.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 34 / 945 measurements have a reverse traceroute (3.6%)

### September 2026

Reachability is low at 46.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 46.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 18.4% | 869 |
| mex04 | 76.8% | 805 |
| mia02 | 100.0% | 1 |
| mia04 | 100.0% | 1 |
| mia05 | 100.0% | 3 |
| mty01 | 100.0% | 1 |

The median detour ratio $\rho = 11.19$ is substantially above 1.0, indicating that typical school traffic travels roughly 11.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 449.41$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=449.41, median=11.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 369.04 | 12.60 | 869 |
| mex04 | 539.51 | 7.35 | 805 |
| mia02 | 1.02 | 1.02 | 1 |
| mia04 | 1.02 | 1.02 | 1 |
| mia05 | 4.43 | 4.21 | 3 |
| mty01 | 1.10 | 1.10 | 1 |

Path stability is high: 81.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.24. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 112
- Mean distinct AS paths per flow: 1.24
- Flows with a single stable path: 81.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 1,680 measurements have a reverse traceroute (0.2%)

### October 2026

Reachability is low at 39.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 39.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 18.0% | 976 |
| mex04 | 59.2% | 1,036 |
| mia02 | 100.0% | 3 |
| mia04 | 100.0% | 3 |
| mia05 | 100.0% | 5 |
| mty01 | 50.0% | 4 |

The median detour ratio $\rho = 10.75$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 332.43$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=332.43, median=10.75
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 270.22 | 10.99 | 976 |
| mex04 | 395.80 | 7.36 | 1,036 |
| mia02 | 1.02 | 1.02 | 3 |
| mia04 | 4.14 | 4.14 | 3 |
| mia05 | 4.06 | 4.06 | 5 |
| mty01 | 3.63 | 2.96 | 4 |

Path stability is moderate: 71.9% of flows use a single AS path, with an average of 1.36 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 146
- Mean distinct AS paths per flow: 1.36
- Flows with a single stable path: 71.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 44 / 2,027 measurements have a reverse traceroute (2.2%)

### November 2026

Reachability is low at 42.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dfw02 | 100.0% | 1 |
| dfw15830 | 100.0% | 1 |
| mex01 | 23.8% | 1,156 |
| mex04 | 59.1% | 1,224 |
| mty01 | 80.0% | 15 |

The median detour ratio $\rho = 2.64$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 251.77$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=251.77, median=2.64
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dfw02 | 13.98 | 13.98 | 1 |
| dfw15830 | 1.22 | 1.22 | 1 |
| mex01 | 143.61 | 1.03 | 1,156 |
| mex04 | 357.29 | 6.98 | 1,224 |
| mty01 | 10.58 | 7.00 | 15 |

Path stability is high: 94.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 168
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 69 / 2,397 measurements have a reverse traceroute (2.9%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### June 2026

The single largest RTT contributor is **AS174**, adding a mean of **17.7 ms** per traceroute (48.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 17.7 | 5.5 | 48.3% | 73 |
| [AS18229](https://asrank.caida.org/asns/18229) | 0.9 | 0.9 | 6.3% | 65 |
| [AS265622](https://asrank.caida.org/asns/265622) | 0.0 | 0.0 | 0.0% | 65 |
| [AS32098](https://asrank.caida.org/asns/32098) | 38.9 | 38.7 | 49.7% | 65 |
| [AS270158](https://asrank.caida.org/asns/270158) | 31.4 | 4.8 | 271.2% | 65 |
| [AS13999](https://asrank.caida.org/asns/13999) | 0.0 | 0.0 | 0.0% | 15 |

By country, **MX** contributes the most to RTT with a mean of 5.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 5.0 | 0.2 | 933 |
| US | 8.0 | 9.3 | 144 |
| IT | 0.0 | 0.0 | 65 |
| BR | 0.9 | 0.9 | 65 |

### July 2026

The single largest RTT contributor is **AS32098**, adding a mean of **2082.7 ms** per traceroute (4551.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 2082.7 | 22.5 | 4551.4% | 137 |
| [AS174](https://asrank.caida.org/asns/174) | 32.1 | 25.2 | 53.9% | 127 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3235.1 | 0.0 | 1997.6% | 72 |
| [AS18229](https://asrank.caida.org/asns/18229) | 1.3 | 1.0 | 8.7% | 42 |
| [AS270158](https://asrank.caida.org/asns/270158) | 146.5 | 4.8 | 1141.4% | 40 |
| [AS265622](https://asrank.caida.org/asns/265622) | 0.0 | 0.0 | 0.0% | 39 |
| [AS3257](https://asrank.caida.org/asns/3257) | 34.5 | 32.5 | 44.8% | 29 |
| [AS1299](https://asrank.caida.org/asns/1299) | 317.1 | 104.2 | 647.1% | 14 |
| [AS7195](https://asrank.caida.org/asns/7195) | 510.3 | 0.3 | 1449.5% | 11 |
| [AS52320](https://asrank.caida.org/asns/52320) | 83.3 | 82.7 | 49.1% | 10 |

By country, **MX** contributes the most to RTT with a mean of 19.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 19.3 | 0.9 | 1,388 |
| US | 359.6 | 0.2 | 877 |
| SG | 6.6 | 2.7 | 118 |
| BR | 3741.0 | 0.9 | 53 |
| IT | 0.3 | 0.3 | 45 |
| CO | 0.1 | 0.0 | 10 |

### August 2026

The single largest RTT contributor is **AS32098**, adding a mean of **29.9 ms** per traceroute (57.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 29.9 | 9.3 | 57.9% | 544 |
| [AS174](https://asrank.caida.org/asns/174) | 29.1 | 24.3 | 52.8% | 480 |
| [AS14593](https://asrank.caida.org/asns/14593) | 6301.9 | 8.3 | 12125.0% | 174 |
| [AS6453](https://asrank.caida.org/asns/6453) | 13.7 | 13.9 | 19.9% | 149 |
| [AS3257](https://asrank.caida.org/asns/3257) | 31.0 | 22.7 | 40.2% | 62 |
| [AS270158](https://asrank.caida.org/asns/270158) | 282.9 | 362.6 | 2245.5% | 54 |
| [AS8151](https://asrank.caida.org/asns/8151) | 16.1 | 4.1 | 22.2% | 52 |
| [AS265622](https://asrank.caida.org/asns/265622) | 0.1 | 0.1 | 0.6% | 47 |
| [AS7195](https://asrank.caida.org/asns/7195) | 0.9 | 0.1 | 1.3% | 42 |
| [AS1299](https://asrank.caida.org/asns/1299) | 13.3 | 14.8 | 24.3% | 21 |

By country, **MX** contributes the most to RTT with a mean of 38.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 38.7 | 1.2 | 4,668 |
| US | 385.3 | 0.6 | 1,945 |
| BR | 22.5 | 9.6 | 50 |
| SG | 2.4 | 0.8 | 4 |
| CO | 59.1 | 59.1 | 1 |

### September 2026

The single largest RTT contributor is **AS32098**, adding a mean of **703.6 ms** per traceroute (1790.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 703.6 | 6.0 | 1790.5% | 949 |
| [AS174](https://asrank.caida.org/asns/174) | 30.4 | 24.6 | 65.7% | 805 |
| [AS14593](https://asrank.caida.org/asns/14593) | 8256.3 | 10.9 | 16178.7% | 450 |
| [AS265605](https://asrank.caida.org/asns/265605) | 9.6 | 14.0 | 40.8% | 186 |
| [AS7195](https://asrank.caida.org/asns/7195) | 1548.6 | 0.1 | 3365.0% | 119 |
| [AS1299](https://asrank.caida.org/asns/1299) | 1686.5 | 14.8 | 3477.7% | 112 |
| [AS270158](https://asrank.caida.org/asns/270158) | 252.6 | 359.2 | 2057.7% | 92 |
| [AS265622](https://asrank.caida.org/asns/265622) | 0.1 | 0.0 | 0.6% | 81 |
| [AS52320](https://asrank.caida.org/asns/52320) | 71.5 | 59.6 | 40.8% | 61 |
| [AS3257](https://asrank.caida.org/asns/3257) | 31.3 | 23.0 | 43.4% | 55 |

By country, **MX** contributes the most to RTT with a mean of 122.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 122.5 | 1.2 | 7,658 |
| US | 751.8 | 0.5 | 4,059 |
| BR | 16.0 | 0.6 | 70 |
| IT | 0.5 | 0.5 | 33 |
| GT | 8.6 | 8.4 | 4 |
| SG | 0.4 | 0.0 | 3 |

### October 2026

The single largest RTT contributor is **AS32098**, adding a mean of **1265.6 ms** per traceroute (3663.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 1265.6 | 8.1 | 3663.5% | 1,156 |
| [AS174](https://asrank.caida.org/asns/174) | 39.5 | 28.8 | 87.0% | 1,041 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1197.5 | 0.0 | 2117.1% | 417 |
| [AS265605](https://asrank.caida.org/asns/265605) | 1.0 | 0.0 | 3.6% | 230 |
| [AS3257](https://asrank.caida.org/asns/3257) | 29.2 | 28.2 | 41.5% | 122 |
| [AS394684](https://asrank.caida.org/asns/394684) | 4555.9 | 12.1 | 8211.5% | 122 |
| [AS270158](https://asrank.caida.org/asns/270158) | 4.6 | 4.6 | 33.4% | 111 |
| [AS7195](https://asrank.caida.org/asns/7195) | 4717.6 | 0.1 | 12167.4% | 90 |
| [AS32934](https://asrank.caida.org/asns/32934) | 0.7 | 0.0 | 1.5% | 72 |
| [AS3549](https://asrank.caida.org/asns/3549) | 16.1 | 0.0 | 51.3% | 70 |

By country, **MX** contributes the most to RTT with a mean of 108.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 108.4 | 1.3 | 9,133 |
| US | 295.5 | 0.4 | 7,077 |
| IT | 0.4 | 0.5 | 68 |
| BR | 795.9 | 28.6 | 41 |
| GT | 5.7 | 0.0 | 12 |

### November 2026

The single largest RTT contributor is **AS32098**, adding a mean of **19.8 ms** per traceroute (47.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 19.8 | 8.9 | 47.9% | 1,433 |
| [AS174](https://asrank.caida.org/asns/174) | 31.6 | 25.3 | 71.8% | 1,226 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13914.8 | 36.5 | 34074.9% | 512 |
| [AS265605](https://asrank.caida.org/asns/265605) | 9.9 | 12.9 | 40.8% | 275 |
| [AS7195](https://asrank.caida.org/asns/7195) | 0.2 | 0.0 | 0.4% | 240 |
| [AS8151](https://asrank.caida.org/asns/8151) | 277.4 | 8.0 | 694.0% | 177 |
| [AS3257](https://asrank.caida.org/asns/3257) | 23.5 | 22.7 | 31.6% | 153 |
| [AS270158](https://asrank.caida.org/asns/270158) | 66.0 | 4.5 | 500.9% | 119 |
| [AS13999](https://asrank.caida.org/asns/13999) | 4.9 | 0.3 | 6.9% | 72 |
| [AS52320](https://asrank.caida.org/asns/52320) | 60.0 | 59.9 | 31.4% | 67 |

By country, **MX** contributes the most to RTT with a mean of 40.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| MX | 40.8 | 1.2 | 10,490 |
| US | 961.5 | 1.9 | 4,355 |
| BR | 21.6 | 4.2 | 161 |
| CO | 59.7 | 59.5 | 12 |

---

## Comparative Analysis

### Server Selection

| Server | June 2026 % | July 2026 % | Change |
|---|---|---|---|
| mex01 | 49.1% | 44.8% | -4.3pp |
| mex04 | 50.9% | 54.7% | +3.9pp |
| mty01 | 0.0% | 0.4% | +0.4pp |

### Path Metrics (Overall)

| Metric | June 2026 | July 2026 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 14.9 | 13.4 | -1.5 |
| **AS Path Length** (mean) | 3.0 | 2.3 | -0.7 |
| **Geo Distance** (mean) | 17682.1 km | 10338.0 km | -7344.1 km |
| **Countries Traversed** (mean) | 3.5 | 3.1 | -0.4 |

### IXP Crossing

- **June 2026:** 0.0% (0 / 116)
- **July 2026:** 0.0% (0 / 232)


### Loss Rate by Distance

| Distance | June 2026 Median Loss | July 2026 Median Loss | June 2026 n | July 2026 n |
|---|---|---|---|---|
| 200–1,000 km | 0.0003 | 0.0053 | 29 | 76 |
| 1,000–5,000 km | 0.1389 | 0.0187 | 9 | 35 |
| $>5{,}000$ km | 0.0009 | 0.0110 | 63 | 103 |
