# Belize School Traceroute Analysis Results

**Country:** Belize (BZ)  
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
| School measurements | 0 | 49 | 192 | 34 | 48 | 11,836 | 4,871 | 2,618 | 2,668 | 3,152 | 2,567 | 1,972 | 2,767 | 2,485 | 2,203 | 1,788 | 2,266 | 1,872 | 1,484 | 1,770 | 2,478 | 2,403 | 2,090 |
| …with a usable traceroute | 0 | 49 (100.0%) | 192 (100.0%) | 34 (100.0%) | 48 (100.0%) | 11,836 (100.0%) | 4,871 (100.0%) | 2,618 (100.0%) | 2,668 (100.0%) | 3,152 (100.0%) | 2,567 (100.0%) | 1,972 (100.0%) | 2,767 (100.0%) | 2,485 (100.0%) | 2,203 (100.0%) | 1,788 (100.0%) | 2,266 (100.0%) | 1,872 (100.0%) | 1,484 (100.0%) | 1,770 (100.0%) | 2,478 (100.0%) | 2,403 (100.0%) | 2,090 (100.0%) |
| Total rows | 0 | 49 | 192 | 34 | 48 | 11,836 | 4,871 | 2,618 | 2,668 | 3,152 | 2,567 | 1,972 | 2,767 | 2,485 | 2,203 | 1,788 | 2,266 | 1,872 | 1,484 | 1,770 | 2,478 | 2,403 | 2,090 |
| Unique school IPs | 0 | 1 | 1 | 1 | 2 | 142 | 98 | 132 | 152 | 184 | 211 | 220 | 332 | 272 | 235 | 171 | 197 | 213 | 111 | 205 | 260 | 186 | 222 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 202 | 308 | 584 | 457 | 543 | 451 | 338 | 283 | 193 | 365 | 464 | 316 | 362 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 650 | 128 | 93 | 20 | 42 | 6 | 24 | 4 | 11 | 51 | 14 | 26 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 0 | 49 | 192 | 34 | 48 | 11,836 | 4,871 | 2,618 | 2,668 | 3,152 | 1,733 | 667 | 892 | 708 | 382 | 295 | 447 | 380 | 245 | 520 | 502 | 295 | 304 |
| Date range | nan to nan | 2025-02-18 to 2025-02-26 | 2025-03-03 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-02 to 2025-05-28 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cmh02 | -- | -- | -- | -- | -- | -- | 31 | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cmh396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 14 | -- | 2 | 15 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.1% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% |
| mex01 | -- | 17 | 70 | 9 | 34 | 5,769 | 2,396 | 1,190 | 1,396 | 1,588 | 1,260 | 896 | 1,279 | 1,198 | 1,073 | 867 | 1,112 | 906 | 763 | 800 | 1,209 | 1,079 | 885 | -- | 34.7% | 36.5% | 26.5% | 70.8% | 48.7% | 49.2% | 45.5% | 52.3% | 50.4% | 49.1% | 45.4% | 46.2% | 48.2% | 48.7% | 48.5% | 49.1% | 48.4% | 51.4% | 45.2% | 48.8% | 44.9% | 42.3% |
| mex04 | -- | 32 | 122 | 25 | 14 | 5,522 | 2,319 | 1,261 | 1,117 | 1,487 | 1,251 | 970 | 1,324 | 1,193 | 1,108 | 905 | 1,037 | 921 | 721 | 806 | 1,153 | 1,098 | 809 | -- | 65.3% | 63.5% | 73.5% | 29.2% | 46.7% | 47.6% | 48.2% | 41.9% | 47.2% | 48.7% | 49.2% | 47.8% | 48.0% | 50.3% | 50.6% | 45.8% | 49.2% | 48.6% | 45.5% | 46.5% | 45.7% | 38.7% |
| mia02 | -- | -- | -- | -- | -- | 172 | 7 | 44 | 51 | 30 | 19 | 27 | 58 | 44 | 2 | 3 | 47 | 11 | -- | 59 | 29 | 70 | 126 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 0.1% | 1.7% | 1.9% | 1.0% | 0.7% | 1.4% | 2.1% | 1.8% | 0.1% | 0.2% | 2.1% | 0.6% | 0.0% | 3.3% | 1.2% | 2.9% | 6.0% |
| mia04 | -- | -- | -- | -- | -- | 214 | 5 | 63 | 58 | 20 | 18 | 34 | 57 | 25 | 3 | 7 | 36 | 19 | -- | 47 | 38 | 80 | 125 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 1.8% | 0.1% | 2.4% | 2.2% | 0.6% | 0.7% | 1.7% | 2.1% | 1.0% | 0.1% | 0.4% | 1.6% | 1.0% | 0.0% | 2.7% | 1.5% | 3.3% | 6.0% |
| mia05 | -- | -- | -- | -- | -- | 159 | 16 | 44 | 44 | 27 | 19 | 29 | 49 | 23 | 2 | 6 | 34 | 15 | -- | 58 | 49 | 76 | 120 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 0.3% | 1.7% | 1.6% | 0.9% | 0.7% | 1.5% | 1.8% | 0.9% | 0.1% | 0.3% | 1.5% | 0.8% | 0.0% | 3.3% | 2.0% | 3.2% | 5.7% |
| mty01 | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| ord02 | -- | -- | -- | -- | -- | -- | 37 | 4 | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.2% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ord03 | -- | -- | -- | -- | -- | -- | 42 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ord06 | -- | -- | -- | -- | -- | -- | 18 | 3 | 2 | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.1% | 0.1% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | -- | -- | 49 | 1 | 192 | 1 | 34 | 1 | 48 | 2 | 9,234 | 84 | 3,537 | 65 | 2,081 | 98 | 2,397 | 127 | 2,830 | 151 | 2,351 | 186 | 1,844 | 203 | 2,580 | 316 | 2,291 | 257 | 2,117 | 224 | 1,754 | 163 | 2,105 | 182 | 1,790 | 198 | 1,407 | 98 | 1,387 | 180 | 1,953 | 234 | 2,014 | 161 | 1,670 | 185 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 559 | 13 | -- | -- | 78 | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 479 | 1 | 147 | 1 | 57 | 2 | 102 | 1 | 80 | 1 | 57 | 1 | 34 | 1 | 29 | 1 | 25 | 1 | -- | -- | -- | -- | 33 | 1 | -- | -- | 11 | 1 | 73 | 1 | 126 | 1 | 1 | 1 | 6 | 1 |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 425 | 2 | 27 | 1 | 23 | 1 | 15 | 2 | 48 | 3 | 53 | 2 | 9 | 2 | 12 | 1 | 17 | 1 | -- | -- | 4 | 1 | -- | -- | 1 | 1 | 6 | 2 | 135 | 2 | 34 | 1 | -- | -- | 1 | 1 |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 421 | 2 | 383 | 1 | 121 | 2 | 12 | 1 | -- | -- | 3 | 1 | 6 | 1 | 3 | 1 | 18 | 2 | -- | -- | 4 | 1 | 13 | 1 | -- | -- | 10 | 2 | 27 | 4 | 36 | 2 | 36 | 1 | 27 | 1 |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 243 | 7 | 349 | 6 | 164 | 9 | -- | -- | 31 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | 33 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | 77 | 5 | 148 | 8 | 147 | 9 | 162 | 10 |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 276 | 20 | 290 | 20 | 62 | 11 | 92 | 12 | 76 | 14 | 87 | 18 | 55 | 11 | 116 | 8 | 109 | 5 | 16 | 4 | 12 | 5 | 89 | 11 | 81 | 14 | 50 | 8 | 37 | 8 | 43 | 4 | 55 | 8 | 72 | 15 |
| [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 24 | 1 | 107 | 1 | 113 | 1 | 125 | 1 |
| [AS7922](https://asrank.caida.org/asns/7922) | Comcast Cable Communications, LLC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 118 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 108 | 10 | 10 | 2 | 17 | 3 | 30 | 5 | 45 | 7 | 10 | 2 | -- | -- | 23 | 4 | 14 | 3 | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 4 | 31 | 9 | 37 | 5 | 27 | 8 |
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 91 | 3 | -- | -- | -- | -- | 8 | 2 | 15 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 1 | 27 | 1 | 6 | 1 | 8 | 1 | 4 | 1 | 3 | 1 | 19 | 1 | 14 | 1 | 26 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 1 | 15 | 1 | 2 | 1 | -- | -- | -- | -- | 16 | 1 | -- | -- | 2 | 1 | 15 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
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

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 49 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 49 |
| AS-city | 21 | 23 | 49 |
- IXP nodes in AS-city graph: **0**

### March 2025

The AS-level graph for this period contains 4 autonomous systems connected by 3 observed edges, built from 192 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 3 | 192 |
| AS-city | 26 | 36 | 192 |
- IXP nodes in AS-city graph: **0**

### April 2025

The AS-level graph for this period contains 4 autonomous systems connected by 4 observed edges, built from 27 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 4 | 4 | 27 |
| AS-city | 21 | 26 | 34 |
- IXP nodes in AS-city graph: **0**

### May 2025

The AS-level graph for this period contains 3 autonomous systems connected by 2 observed edges, built from 34 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 3 | 2 | 34 |
| AS-city | 21 | 24 | 48 |
- IXP nodes in AS-city graph: **0**

### June 2025

The AS-level graph for this period contains 22 autonomous systems connected by 41 observed edges, built from 9,471 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 41 | 9,471 |
| AS-city | 108 | 205 | 11,681 |
- IXP nodes in AS-city graph: **0**

### July 2025

The AS-level graph for this period contains 26 autonomous systems connected by 46 observed edges, built from 4,093 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 46 | 4,093 |
| AS-city | 103 | 166 | 4,864 |
- IXP nodes in AS-city graph: **0**

### August 2025

The AS-level graph for this period contains 26 autonomous systems connected by 50 observed edges, built from 2,012 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 50 | 2,012 |
| AS-city | 125 | 237 | 2,577 |
- IXP nodes in AS-city graph: **0**

### September 2025

The AS-level graph for this period contains 23 autonomous systems connected by 43 observed edges, built from 2,208 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 43 | 2,208 |
| AS-city | 98 | 175 | 2,593 |
- IXP nodes in AS-city graph: **0**

### October 2025

The AS-level graph for this period contains 20 autonomous systems connected by 39 observed edges, built from 2,544 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 39 | 2,544 |
| AS-city | 86 | 165 | 3,114 |
- IXP nodes in AS-city graph: **0**

### November 2025

The AS-level graph for this period contains 20 autonomous systems connected by 38 observed edges, built from 2,049 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 38 | 2,049 |
| AS-city | 114 | 236 | 2,542 |
- IXP nodes in AS-city graph: **0**

### December 2025

The AS-level graph for this period contains 20 autonomous systems connected by 39 observed edges, built from 1,570 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 39 | 1,570 |
| AS-city | 115 | 221 | 1,934 |
- IXP nodes in AS-city graph: **0**

### January 2026

The AS-level graph for this period contains 21 autonomous systems connected by 43 observed edges, built from 1,847 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 176 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 43 | 1,847 |
| AS-city | 176 | 362 | 2,709 |
- IXP nodes in AS-city graph: **1**

### February 2026

The AS-level graph for this period contains 21 autonomous systems connected by 35 observed edges, built from 1,631 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 170 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 35 | 1,631 |
| AS-city | 170 | 331 | 2,483 |
- IXP nodes in AS-city graph: **1**

### March 2026

The AS-level graph for this period contains 19 autonomous systems connected by 33 observed edges, built from 1,469 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 136 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 33 | 1,469 |
| AS-city | 136 | 262 | 2,143 |
- IXP nodes in AS-city graph: **1**

### April 2026

The AS-level graph for this period contains 17 autonomous systems connected by 29 observed edges, built from 1,651 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 77 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 29 | 1,651 |
| AS-city | 77 | 141 | 1,786 |
- IXP nodes in AS-city graph: **1**

### May 2026

The AS-level graph for this period contains 17 autonomous systems connected by 31 observed edges, built from 1,754 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 31 | 1,754 |
| AS-city | 73 | 155 | 2,266 |
- IXP nodes in AS-city graph: **0**

### June 2026

The AS-level graph for this period contains 12 autonomous systems connected by 16 observed edges, built from 1,117 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 16 | 1,117 |
| AS-city | 69 | 132 | 1,872 |
- IXP nodes in AS-city graph: **2**

### July 2026

The AS-level graph for this period contains 15 autonomous systems connected by 33 observed edges, built from 603 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 98 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 33 | 603 |
| AS-city | 98 | 199 | 1,484 |
- IXP nodes in AS-city graph: **2**

### August 2026

The AS-level graph for this period contains 21 autonomous systems connected by 42 observed edges, built from 1,135 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 95 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 42 | 1,135 |
| AS-city | 95 | 232 | 1,354 |
- IXP nodes in AS-city graph: **3**

### September 2026

The AS-level graph for this period contains 20 autonomous systems connected by 41 observed edges, built from 1,311 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 91 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 41 | 1,311 |
| AS-city | 91 | 208 | 2,462 |
- IXP nodes in AS-city graph: **3**

### October 2026

The AS-level graph for this period contains 16 autonomous systems connected by 24 observed edges, built from 1,149 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 63 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 24 | 1,149 |
| AS-city | 63 | 130 | 2,180 |
- IXP nodes in AS-city graph: **1**

### November 2026

The AS-level graph for this period contains 23 autonomous systems connected by 32 observed edges, built from 1,325 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 80 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 32 | 1,325 |
| AS-city | 80 | 126 | 1,353 |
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

Across all destinations this period, traceroutes traverse a mean of **15.1 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 6,084 km (median 4,308 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.1 / 13.0 | 15.1 / 13.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 6083.9 / 4307.8 | 6083.9 / 4307.8 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **15.5 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 7,324 km (median 4,472 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.5 / 13.0 | 15.5 / 13.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 7323.9 / 4471.9 | 7323.9 / 4471.9 |
| **Countries Traversed** | 2.8 / 2.0 | 2.8 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **14.0 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 5,786 km (median 4,517 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.0 / 13.0 | 14.0 / 13.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 5785.7 / 4517.1 | 5785.7 / 4517.1 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **15.6 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 8,076 km (median 9,308 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.6 / 17.0 | 15.6 / 17.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 8075.6 / 9308.4 | 8075.6 / 9308.4 |
| **Countries Traversed** | 3.8 / 4.0 | 3.8 / 4.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **16.1 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 6,528 km (median 6,393 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.1 / 16.0 | 16.1 / 16.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 6527.9 / 6392.7 | 6527.9 / 6392.7 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **16.1 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 6,425 km (median 5,464 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.1 / 16.0 | 16.1 / 16.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 6424.9 / 5464.4 | 6424.9 / 5464.4 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **15.6 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 6,324 km (median 5,161 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 15.6 / 16.0 | 15.6 / 16.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 6323.7 / 5161.4 | 6323.7 / 5161.4 |
| **Countries Traversed** | 3.6 / 4.0 | 3.6 / 4.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **18.3 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 6,348 km (median 5,421 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 18.3 / 17.0 | 18.3 / 17.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 6348.0 / 5421.4 | 6348.0 / 5421.4 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **20.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 5,709 km (median 5,129 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 20.0 / 20.0 | 20.0 / 20.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 5709.3 / 5129.0 | 5709.3 / 5129.0 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **20.2 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 6,587 km (median 5,192 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 20.2 / 20.0 | 20.2 / 20.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 6586.6 / 5191.8 | 6586.6 / 5191.8 |
| **Countries Traversed** | 3.5 / 3.0 | 3.5 / 3.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **19.1 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 8,700 km (median 7,924 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 19.1 / 19.0 | 19.1 / 19.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 8700.4 / 7924.0 | 8700.4 / 7924.0 |
| **Countries Traversed** | 3.9 / 4.0 | 3.9 / 4.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **17.5 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 9,428 km (median 4,584 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 17.5 / 17.0 | 17.5 / 17.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 9428.2 / 4584.3 | 9428.2 / 4584.3 |
| **Countries Traversed** | 2.9 / 2.0 | 2.9 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **14.8 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 7,380 km (median 4,469 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.8 / 16.0 | 14.8 / 16.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 7380.4 / 4469.3 | 7380.4 / 4469.3 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **16.0 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 6,852 km (median 4,469 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.0 / 16.0 | 16.0 / 16.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 6851.8 / 4469.3 | 6851.8 / 4469.3 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **20.2 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 7,726 km (median 5,476 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 20.2 / 17.0 | 20.2 / 17.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 7725.8 / 5476.3 | 7725.8 / 5476.3 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **18.9 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 7,111 km (median 4,832 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 18.9 / 17.0 | 18.9 / 17.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 7111.0 / 4832.1 | 7111.0 / 4832.1 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **16.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 6,344 km (median 4,516 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 16.2 / 14.0 | 16.2 / 14.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 6343.8 / 4515.6 | 6343.8 / 4515.6 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **12.2 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,591 km (median 4,432 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.2 / 14.0 | 12.2 / 14.0 |
| **AS Path Length** | 1.8 / 1.0 | 1.8 / 1.0 |
| **Geographic Distance (km)** | 5591.1 / 4432.1 | 5591.1 / 4432.1 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **14.0 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 4,615 km (median 4,496 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 14.0 / 15.0 | 14.0 / 15.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.5 / 3.0 |
| **Geographic Distance (km)** | 4615.2 / 4495.9 | 4615.2 / 4495.9 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **11.7 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 5,296 km (median 4,641 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.7 / 13.0 | 11.7 / 13.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 5296.0 / 4641.1 | 5296.0 / 4641.1 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **11.2 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 5,175 km (median 4,540 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.2 / 12.0 | 11.2 / 12.0 |
| **AS Path Length** | 2.0 / 1.0 | 2.0 / 1.0 |
| **Geographic Distance (km)** | 5174.8 / 4539.6 | 5174.8 / 4539.6 |
| **Countries Traversed** | 2.1 / 2.0 | 2.1 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **11.7 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 3,085 km (median 1,345 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.7 / 11.0 | 11.7 / 11.0 |
| **AS Path Length** | 2.5 / 3.0 | 2.5 / 3.0 |
| **Geographic Distance (km)** | 3084.9 / 1344.7 | 3084.9 / 1344.7 |
| **Countries Traversed** | 2.2 / 3.0 | 2.2 / 3.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### February 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 49 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 49)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 17 |
| mex04 | 0.0% | 0.00 | 32 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 49 | -- |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 192 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 192)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 70 |
| mex04 | 0.0% | 0.00 | 122 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 192 | -- |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 34 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 34)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 9 |
| mex04 | 0.0% | 0.00 | 25 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 34 | -- |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 48 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 48)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 34 |
| mex04 | 0.0% | 0.00 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 48 | -- |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 11,836 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 11,836)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 5,769 |
| mex04 | 0.0% | 0.00 | 5,522 |
| mia02 | 0.0% | 0.00 | 172 |
| mia04 | 0.0% | 0.00 | 214 |
| mia05 | 0.0% | 0.00 | 159 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 91 | -- |
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 9,234 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 559 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 108 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 243 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 421 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 276 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 479 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 425 | -- |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 4,871 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 4,871)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cmh02 | 0.0% | 0.00 | 31 |
| mex01 | 0.0% | 0.00 | 2,396 |
| mex04 | 0.0% | 0.00 | 2,319 |
| mia02 | 0.0% | 0.00 | 7 |
| mia04 | 0.0% | 0.00 | 5 |
| mia05 | 0.0% | 0.00 | 16 |
| ord02 | 0.0% | 0.00 | 37 |
| ord03 | 0.0% | 0.00 | 42 |
| ord06 | 0.0% | 0.00 | 18 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS7922](https://asrank.caida.org/asns/7922) | Comcast Cable Communications, LLC | 0.0% | 118 | -- |
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 3,537 | -- |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | 0.0% | 10 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 10 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 349 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 383 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 290 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 147 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 27 | -- |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2,618 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,618)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cmh02 | 0.0% | 0.00 | 5 |
| mex01 | 0.0% | 0.00 | 1,190 |
| mex04 | 0.0% | 0.00 | 1,261 |
| mia02 | 0.0% | 0.00 | 44 |
| mia04 | 0.0% | 0.00 | 63 |
| mia05 | 0.0% | 0.00 | 44 |
| mty01 | 0.0% | 0.00 | 1 |
| ord02 | 0.0% | 0.00 | 4 |
| ord03 | 0.0% | 0.00 | 3 |
| ord06 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 2,081 | -- |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | 0.0% | 15 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 78 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 17 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 164 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 121 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 62 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 57 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 23 | -- |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2,668 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,668)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 1,396 |
| mex04 | 0.0% | 0.00 | 1,117 |
| mia02 | 0.0% | 0.00 | 51 |
| mia04 | 0.0% | 0.00 | 58 |
| mia05 | 0.0% | 0.00 | 44 |
| ord06 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 8 | -- |
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 2,397 | -- |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | 0.0% | 2 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 10 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 30 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 12 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 92 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 102 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 15 | -- |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 3,152 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 3,152)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 1,588 |
| mex04 | 0.0% | 0.00 | 1,487 |
| mia02 | 0.0% | 0.00 | 30 |
| mia04 | 0.0% | 0.00 | 20 |
| mia05 | 0.0% | 0.00 | 27 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 15 | -- |
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 2,830 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 27 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 45 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 31 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 76 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 80 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 48 | -- |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 2,567 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,567)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 1,260 |
| mex04 | 0.0% | 0.00 | 1,251 |
| mia02 | 0.0% | 0.00 | 19 |
| mia04 | 0.0% | 0.00 | 18 |
| mia05 | 0.0% | 0.00 | 19 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 2,351 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 6 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 10 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 3 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 87 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 57 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 53 | -- |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 0 / 1,972 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 1,972)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cmh396982 | 0.0% | 0.00 | 14 |
| mex01 | 0.0% | 0.00 | 896 |
| mex04 | 0.0% | 0.00 | 970 |
| mia02 | 0.0% | 0.00 | 27 |
| mia04 | 0.0% | 0.00 | 34 |
| mia05 | 0.0% | 0.00 | 29 |
| ord02 | 0.0% | 0.00 | 1 |
| ord06 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 1,844 | -- |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | 0.0% | 16 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 8 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 6 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 55 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 34 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 9 | -- |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 148 / 2,767 = 5.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 5.3% of tests cross at least one IXP (148 / 2,767)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 11.6% | 0.12 | 1,279 |
| mex04 | 0.0% | 0.00 | 1,324 |
| mia02 | 0.0% | 0.00 | 58 |
| mia04 | 0.0% | 0.00 | 57 |
| mia05 | 0.0% | 0.00 | 49 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 5.7% | 2,580 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (5.7%) |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 4 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 23 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 3 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 116 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 29 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 12 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 148 | US | mex01 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 190 / 2,485 = 7.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 7.6% of tests cross at least one IXP (190 / 2,485)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cmh396982 | 0.0% | 0.00 | 2 |
| mex01 | 15.9% | 0.16 | 1,198 |
| mex04 | 0.0% | 0.00 | 1,193 |
| mia02 | 0.0% | 0.00 | 44 |
| mia04 | 0.0% | 0.00 | 25 |
| mia05 | 0.0% | 0.00 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 8.3% | 2,291 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (8.3%) |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | 0.0% | 2 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 3 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 14 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 18 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 109 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 25 | -- |
| [AS265540](https://asrank.caida.org/asns/265540) | ALTAN REDES, S.A.P.I. de C. V. | 0.0% | 6 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 17 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 190 | US | mex01 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 282 / 2,203 = 12.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 12.8% of tests cross at least one IXP (282 / 2,203)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cmh396982 | 0.0% | 0.00 | 15 |
| mex01 | 26.3% | 0.26 | 1,073 |
| mex04 | 0.0% | 0.00 | 1,108 |
| mia02 | 0.0% | 0.00 | 2 |
| mia04 | 0.0% | 0.00 | 3 |
| mia05 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 13.3% | 2,117 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (13.3%) |
| [AS8151](https://asrank.caida.org/asns/8151) | Uninet S.A. de C.V. | 0.0% | 2 | -- |
| [AS11776](https://asrank.caida.org/asns/11776) | Atlantic Broadband Finance, LLC | 0.0% | 15 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 19 | -- |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 1 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 33 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 16 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 282 | US | mex01 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 9 / 1,788 = 0.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.5% of tests cross at least one IXP (9 / 1,788)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 1.0% | 0.01 | 867 |
| mex04 | 0.0% | 0.00 | 905 |
| mia02 | 0.0% | 0.00 | 3 |
| mia04 | 0.0% | 0.00 | 7 |
| mia05 | 0.0% | 0.00 | 6 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.5% | 1,754 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (0.5%) |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 14 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 4 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 12 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 9 | US | mex01 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 2,266 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 2,266)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 0.0% | 0.00 | 1,112 |
| mex04 | 0.0% | 0.00 | 1,037 |
| mia02 | 0.0% | 0.00 | 47 |
| mia04 | 0.0% | 0.00 | 36 |
| mia05 | 0.0% | 0.00 | 34 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 0.0% | 2,105 | -- |
| [AS13999](https://asrank.caida.org/asns/13999) | Mega Cable, S.A. de C.V. | 0.0% | 26 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 13 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 89 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 33 | -- |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 34 / 1,872 = 1.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 1.8% of tests cross at least one IXP (34 / 1,872)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 3.8% | 0.04 | 906 |
| mex04 | 0.0% | 0.00 | 921 |
| mia02 | 0.0% | 0.00 | 11 |
| mia04 | 0.0% | 0.00 | 19 |
| mia05 | 0.0% | 0.00 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 1.9% | 1,790 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (1.8%), [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (0.1%) |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 81 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 33 | US | mex01 |
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 | US | mex01 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 91 / 1,484 = 6.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 6.1% of tests cross at least one IXP (91 / 1,484)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 11.9% | 0.12 | 763 |
| mex04 | 0.0% | 0.00 | 721 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 6.5% | 1,407 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (4.6%), [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (2.1%) |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 10 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 50 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 11 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 65 | US | mex01 |
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 29 | US | mex01 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 184 / 1,770 = 10.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 10.4% of tests cross at least one IXP (184 / 1,770)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 23.0% | 0.23 | 800 |
| mex04 | 0.0% | 0.00 | 806 |
| mia02 | 0.0% | 0.00 | 59 |
| mia04 | 0.0% | 0.00 | 47 |
| mia05 | 0.0% | 0.00 | 58 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 13.2% | 1,387 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (9.5%), [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (3.6%), [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (0.1%) |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 3.7% | 27 | [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (3.7%) |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 10 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 77 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 37 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 73 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 135 | -- |
| [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | 0.0% | 24 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 132 | US | mex01 |
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 51 | US | mex01 |
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 1 | US | mex01 |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 224 / 2,478 = 9.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 9.0% of tests cross at least one IXP (224 / 2,478)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 18.5% | 0.19 | 1,209 |
| mex04 | 0.0% | 0.00 | 1,153 |
| mia02 | 0.0% | 0.00 | 29 |
| mia04 | 0.0% | 0.00 | 38 |
| mia05 | 0.0% | 0.00 | 49 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 11.5% | 1,953 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (9.1%), [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (2.0%), [Any2West](https://www.peeringdb.com/search?q=Any2West) (0.4%) |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 31 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 148 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 36 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 43 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 126 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 34 | -- |
| [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | 0.0% | 107 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 177 | US | mex01 |
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 39 | US | mex01 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 8 | US | mex01 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 144 / 2,403 = 6.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 6.0% of tests cross at least one IXP (144 / 2,403)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mex01 | 13.3% | 0.13 | 1,079 |
| mex04 | 0.0% | 0.00 | 1,098 |
| mia02 | 0.0% | 0.00 | 70 |
| mia04 | 0.0% | 0.00 | 80 |
| mia05 | 0.0% | 0.00 | 76 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 7.1% | 2,014 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (7.1%) |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 37 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 147 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 36 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 55 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 1 | -- |
| [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | 0.0% | 113 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 144 | US | mex01 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 179 / 2,090 = 8.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.6% of tests cross at least one IXP (179 / 2,090)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dfw02 | 0.0% | 0.00 | 3 |
| dfw03 | 0.0% | 0.00 | 3 |
| dfw08 | 0.0% | 0.00 | 7 |
| dfw15830 | 0.0% | 0.00 | 1 |
| dfw396982 | 0.0% | 0.00 | 9 |
| mex01 | 20.2% | 0.20 | 885 |
| mex04 | 0.0% | 0.00 | 809 |
| mia02 | 0.0% | 0.00 | 126 |
| mia04 | 0.0% | 0.00 | 125 |
| mia05 | 0.0% | 0.00 | 120 |
| oma03 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | Belize Telemedia Limited | 10.7% | 1,670 | [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) (10.7%) |
| [AS28094](https://asrank.caida.org/asns/28094) | Southern Cable Network | 0.0% | 27 | -- |
| [AS262239](https://asrank.caida.org/asns/262239) | Speednet Communications Limited | 0.0% | 162 | -- |
| [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limited | 0.0% | 27 | -- |
| [AS264663](https://asrank.caida.org/asns/264663) | CENTAUR CABLE | 0.0% | 72 | -- |
| [AS264779](https://asrank.caida.org/asns/264779) | Alliance IP (Belize) Ltd | 0.0% | 6 | -- |
| [AS265727](https://asrank.caida.org/asns/265727) | Infinite Wireless & Networking | 0.0% | 1 | -- |
| [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | 0.0% | 125 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 179 | US | mex01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025


### February 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 49 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 49 |

### March 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 192 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 192 |

### April 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 34 |
| CA | 5.9% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 34 |

### May 2025

By IP geolocation, **US** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 48 |
| RU | 4.2% | 2 |
| CA | 4.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 48 |

### June 2025

By IP geolocation, **US** is the dominant transit country, appearing in 95.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.4% **DOMINANT** | 11,291 |
| GT | 20.5% | 2,431 |
| HN | 5.1% | 602 |
| JM | 1.7% | 198 |
| MX | 0.8% | 91 |
| SV | 0.2% | 27 |
| ES | 0.1% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.4% **DOMINANT** | 11,291 |
| SE | 17.3% | 2,045 |
| PA | 7.4% | 879 |
| CO | 4.3% | 513 |
| IT | 3.5% | 409 |
| NL | 1.5% | 176 |
| MX | 0.8% | 91 |
| FR | 0.4% | 51 |
| ES | 0.2% | 27 |

### July 2025

By IP geolocation, **US** is the dominant transit country, appearing in 96.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.8% **DOMINANT** | 4,715 |
| HN | 20.4% | 994 |
| GT | 13.2% | 641 |
| ES | 1.9% | 91 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.8% **DOMINANT** | 4,715 |
| SE | 20.3% | 988 |
| PA | 13.1% | 640 |
| IT | 9.1% | 445 |
| ES | 1.9% | 91 |
| NL | 0.1% | 5 |
| FR | 0.1% | 3 |

### August 2025

By IP geolocation, **US** is the dominant transit country, appearing in 93.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 93.7% **DOMINANT** | 2,452 |
| HN | 16.2% | 425 |
| GT | 13.0% | 340 |
| ES | 3.4% | 88 |
| FR | 2.1% | 55 |
| SV | 1.8% | 48 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 93.7% **DOMINANT** | 2,452 |
| SE | 14.0% | 366 |
| PA | 9.2% | 242 |
| IT | 6.1% | 161 |
| ES | 5.4% | 141 |
| NL | 1.2% | 32 |
| CO | 0.2% | 5 |

### September 2025

By IP geolocation, **US** is the dominant transit country, appearing in 94.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.1% **DOMINANT** | 2,510 |
| HN | 18.9% | 504 |
| GT | 8.9% | 238 |
| ES | 4.4% | 117 |
| MX | 0.3% | 8 |
| GB | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.2% **DOMINANT** | 2,513 |
| SE | 21.6% | 575 |
| PA | 8.2% | 219 |
| ES | 4.9% | 132 |
| IT | 2.2% | 58 |
| NL | 1.2% | 31 |
| MX | 0.3% | 8 |

### October 2025

By IP geolocation, **US** is the dominant transit country, appearing in 97.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.1% **DOMINANT** | 3,060 |
| HN | 20.2% | 637 |
| GT | 10.8% | 339 |
| ES | 2.3% | 71 |
| MX | 0.5% | 15 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.6% **DOMINANT** | 3,075 |
| SE | 19.6% | 618 |
| PA | 8.2% | 257 |
| ES | 3.9% | 123 |
| IT | 2.5% | 80 |
| MX | 0.5% | 15 |

### November 2025

By IP geolocation, **US** is the dominant transit country, appearing in 97.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.8% **DOMINANT** | 2,510 |
| HN | 15.5% | 397 |
| GT | 10.4% | 266 |
| CL | 4.5% | 116 |
| ES | 0.4% | 9 |
| DE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.8% **DOMINANT** | 2,511 |
| SE | 22.4% | 574 |
| PA | 8.1% | 207 |
| ES | 2.6% | 67 |
| IT | 2.5% | 65 |
| NL | 0.3% | 8 |

### December 2025

By IP geolocation, **US** is the dominant transit country, appearing in 94.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.4% **DOMINANT** | 1,861 |
| HN | 9.6% | 189 |
| CL | 9.5% | 188 |
| GT | 4.3% | 84 |
| SE | 0.3% | 5 |
| ES | 0.2% | 3 |
| GB | 0.2% | 3 |
| NL | 0.1% | 2 |
| CA | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.6% **DOMINANT** | 1,866 |
| SE | 18.2% | 359 |
| PA | 3.7% | 72 |
| NL | 1.7% | 34 |
| ES | 0.9% | 17 |
| IT | 0.8% | 16 |

### January 2026

By IP geolocation, **US** is the dominant transit country, appearing in 82.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 82.4% **DOMINANT** | 2,280 |
| CL | 15.3% | 424 |
| NL | 5.3% | 146 |
| ES | 1.2% | 34 |
| GT | 0.8% | 23 |
| GB | 0.1% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.1% **DOMINANT** | 2,603 |
| SE | 17.3% | 478 |
| NL | 2.1% | 59 |
| ES | 1.8% | 50 |
| IT | 0.2% | 6 |

### February 2026

By IP geolocation, **US** is the dominant transit country, appearing in 67.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 67.8% **DOMINANT** | 1,684 |
| CL | 14.6% | 363 |
| NL | 7.4% | 185 |
| HN | 2.8% | 70 |
| ES | 1.5% | 37 |
| GT | 0.4% | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 96.2% **DOMINANT** | 2,391 |
| SE | 9.1% | 225 |
| ES | 1.7% | 42 |
| NL | 0.7% | 17 |
| PA | 0.2% | 4 |

### March 2026

By IP geolocation, **US** is the dominant transit country, appearing in 72.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.5% **DOMINANT** | 1,598 |
| CL | 13.0% | 286 |
| HN | 11.2% | 246 |
| NL | 4.6% | 101 |
| GT | 1.1% | 25 |
| MX | 0.1% | 2 |
| ES | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.0% **DOMINANT** | 2,181 |
| SE | 15.2% | 335 |
| PA | 1.1% | 25 |
| MX | 0.1% | 2 |
| NL | 0.1% | 2 |
| ES | 0.0% | 1 |

### April 2026

By IP geolocation, **US** is the dominant transit country, appearing in 98.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 98.2% **DOMINANT** | 1,755 |
| CL | 13.4% | 240 |
| HN | 0.3% | 5 |
| ES | 0.2% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 99.1% **DOMINANT** | 1,772 |
| SE | 11.7% | 209 |
| ES | 0.2% | 4 |
| NL | 0.1% | 2 |
| IT | 0.1% | 1 |

### May 2026

By IP geolocation, **US** is the dominant transit country, appearing in 94.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.4% **DOMINANT** | 2,138 |
| CL | 5.6% | 128 |
| ES | 1.4% | 31 |
| GT | 0.1% | 2 |
| HN | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 94.8% **DOMINANT** | 2,149 |
| SE | 8.6% | 196 |
| ES | 1.5% | 33 |
| NL | 0.4% | 10 |
| IT | 0.0% | 1 |

### June 2026

By IP geolocation, **US** is the dominant transit country, appearing in 79.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 79.1% **DOMINANT** | 1,481 |
| CL | 7.2% | 135 |
| SV | 4.9% | 92 |
| HN | 4.6% | 87 |
| SE | 1.8% | 34 |
| SG | 0.9% | 17 |
| GT | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 97.6% **DOMINANT** | 1,827 |
| SE | 7.1% | 133 |
| HK | 1.8% | 33 |
| NL | 1.0% | 19 |
| PA | 0.1% | 1 |

### July 2026

By IP geolocation, **US** is the dominant transit country, appearing in 56.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 56.4% **DOMINANT** | 837 |
| HN | 9.0% | 134 |
| CL | 6.0% | 89 |
| SV | 5.7% | 85 |
| SG | 5.3% | 79 |
| SE | 1.0% | 15 |
| PA | 0.3% | 4 |
| GT | 0.2% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 100.0% **DOMINANT** | 1,484 |
| SE | 6.3% | 94 |
| PA | 0.3% | 4 |
| ES | 0.2% | 3 |
| HK | 0.1% | 2 |

### August 2026

By IP geolocation, **US** is the dominant transit country, appearing in 56.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 56.2% **DOMINANT** | 994 |
| HN | 11.0% | 194 |
| MX | 8.2% | 146 |
| SG | 3.9% | 69 |
| GT | 3.8% | 67 |
| SV | 3.2% | 56 |
| PA | 0.7% | 12 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.7% **DOMINANT** | 1,606 |
| SE | 13.4% | 238 |
| MX | 8.2% | 146 |
| ES | 4.4% | 77 |
| PA | 0.7% | 12 |
| GT | 0.1% | 1 |

### September 2026

By IP geolocation, **US** is the dominant transit country, appearing in 55.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 55.8% **DOMINANT** | 1,382 |
| GT | 2.5% | 63 |
| MX | 1.7% | 43 |
| ES | 0.9% | 23 |
| SV | 0.9% | 22 |
| CL | 0.8% | 19 |
| PA | 0.6% | 16 |
| HN | 0.5% | 12 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 95.3% **DOMINANT** | 2,362 |
| SE | 11.2% | 277 |
| ES | 2.7% | 67 |
| MX | 1.7% | 43 |
| PA | 0.7% | 18 |
| GT | 0.0% | 1 |

### October 2026

By IP geolocation, **US** is the dominant transit country, appearing in 52.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 52.3% **DOMINANT** | 1,256 |
| CL | 3.2% | 77 |
| ES | 2.2% | 54 |
| MX | 2.1% | 50 |
| SV | 1.7% | 40 |
| GT | 1.6% | 39 |
| PA | 0.9% | 21 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 90.6% **DOMINANT** | 2,177 |
| SE | 9.7% | 234 |
| ES | 2.4% | 58 |
| MX | 2.1% | 50 |
| PA | 0.9% | 21 |

### November 2026

By IP geolocation, **US** is the most common transit country (47.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 47.3% | 988 |
| MX | 14.0% | 293 |
| GT | 5.1% | 107 |
| PA | 0.6% | 13 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 81.1% **DOMINANT** | 1,694 |
| SE | 14.5% | 303 |
| MX | 14.0% | 293 |
| ES | 2.9% | 61 |
| PA | 2.2% | 46 |
| NL | 0.0% | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from BZ is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### February 2025

49 of 49 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 100.0% | 49 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → US | 100.0% | 49 |
| US → MX | 100.0% | 49 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 49 | 1 | BZ (100%) *(first hop)* | -- |
| MX | 49 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

192 of 192 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 100.0% | 192 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → US | 100.0% | 192 |
| US → MX | 100.0% | 192 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 192 | 1 | BZ (100%) *(first hop)* | -- |
| MX | 192 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

34 of 34 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 94.1% | 32 |
| `BZ -> US -> CA -> MX` | 5.9% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → US | 100.0% | 34 |
| US → MX | 94.1% | 32 |
| US → CA | 5.9% | 2 |
| CA → MX | 5.9% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 34 | 1 | BZ (100%) *(first hop)* | -- |
| MX | 34 | 2 | US (94%) **gated** | US |
| CA | 2 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (94%), **CA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

48 of 48 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 91.7% | 44 |
| `BZ -> US -> RU -> MX` | 4.2% | 2 |
| `BZ -> US -> CA -> MX` | 4.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → US | 100.0% | 48 |
| US → MX | 91.7% | 44 |
| US → RU | 4.2% | 2 |
| RU → MX | 4.2% | 2 |
| US → CA | 4.2% | 2 |
| CA → MX | 4.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 48 | 1 | BZ (100%) *(first hop)* | -- |
| MX | 48 | 3 | US (92%) **gated** | US |
| RU | 2 | 1 | US (100%) **gated** | US |
| CA | 2 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (92%), **RU** behind **US** (100%), **CA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

11,836 of 11,836 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 70.1% | 8,296 |
| `BZ -> GT -> US -> MX` | 18.0% | 2,127 |
| `BZ -> HN -> US -> MX` | 4.7% | 556 |
| `BZ -> US` | 3.8% | 454 |
| `BZ -> GT -> JM -> US -> MX` | 1.7% | 198 |
| `BZ -> MX -> US` | 0.8% | 91 |
| `BZ -> GT -> HN -> US -> MX` | 0.4% | 46 |
| `BZ -> US -> GT -> MX` | 0.3% | 41 |
| `BZ -> SV -> GT -> ES -> US -> MX` | 0.1% | 10 |
| `BZ -> SV -> GT -> US -> MX` | 0.1% | 9 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 95.0% | 11,244 |
| BZ → US | 74.3% | 8,797 |
| BZ → GT | 20.0% | 2,371 |
| GT → US | 18.0% | 2,136 |
| HN → US | 5.1% | 602 |
| BZ → HN | 4.7% | 556 |
| GT → JM | 1.7% | 198 |
| JM → US | 1.7% | 198 |
| BZ → MX | 0.8% | 91 |
| MX → US | 0.8% | 91 |
| GT → HN | 0.4% | 46 |
| US → GT | 0.3% | 41 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 11,836 | 7 | BZ (74%) *(first hop)* | -- |
| MX | 11,382 | 5 | US (99%) **gated** | -- |
| GT | 2,431 | 3 | BZ (98%) *(first hop)* | -- |
| HN | 602 | 2 | BZ (92%) *(first hop)* | -- |
| JM | 198 | 1 | GT (100%) **gated** | GT |
| SV | 27 | 2 | BZ (78%) *(first hop)* | -- |
| ES | 14 | 2 | GT (71%) | SV |

Gated relationships found: **MX** behind **US** (99%), **JM** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

4,871 of 4,871 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 63.9% | 3,113 |
| `BZ -> HN -> US -> MX` | 17.9% | 870 |
| `BZ -> GT -> US -> MX` | 10.6% | 517 |
| `BZ -> US` | 3.2% | 156 |
| `BZ -> GT -> HN -> US -> MX` | 2.5% | 123 |
| `BZ -> ES -> US -> MX` | 1.9% | 91 |
| `BZ -> HN -> GT -> US -> MX` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 96.8% | 4,715 |
| BZ → US | 67.1% | 3,269 |
| HN → US | 20.4% | 993 |
| BZ → HN | 17.9% | 871 |
| BZ → GT | 13.1% | 640 |
| GT → US | 10.6% | 518 |
| GT → HN | 2.5% | 123 |
| BZ → ES | 1.9% | 91 |
| ES → US | 1.9% | 91 |
| HN → GT | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 4,871 | 4 | BZ (67%) *(first hop)* | -- |
| MX | 4,715 | 1 | US (100%) **gated** | US |
| HN | 994 | 2 | BZ (88%) *(first hop)* | -- |
| GT | 641 | 2 | BZ (100%) *(first hop)* | -- |
| ES | 91 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

2,618 of 2,618 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 65.8% | 1,723 |
| `BZ -> HN -> US -> MX` | 12.3% | 322 |
| `BZ -> GT -> US -> MX` | 8.7% | 228 |
| `BZ -> US` | 6.1% | 161 |
| `BZ -> GT -> HN -> US -> MX` | 1.9% | 51 |
| `BZ -> HN -> GT -> US -> MX` | 1.5% | 38 |
| `BZ -> SV -> FR -> ES -> US -> MX` | 1.3% | 34 |
| `BZ -> US -> FR -> ES -> MX` | 0.8% | 20 |
| `BZ -> ES -> GT -> US -> MX` | 0.6% | 15 |
| `BZ -> SV -> HN -> ES -> US -> MX` | 0.3% | 9 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 92.8% | 2,430 |
| BZ → US | 72.8% | 1,906 |
| HN → US | 14.4% | 378 |
| BZ → HN | 13.8% | 360 |
| GT → US | 10.8% | 284 |
| BZ → GT | 10.8% | 282 |
| FR → ES | 2.1% | 55 |
| GT → HN | 1.9% | 51 |
| BZ → SV | 1.8% | 48 |
| ES → US | 1.8% | 48 |
| HN → GT | 1.5% | 38 |
| SV → FR | 1.3% | 34 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,618 | 5 | BZ (73%) *(first hop)* | -- |
| MX | 2,452 | 3 | US (99%) **gated** | US |
| HN | 425 | 4 | BZ (85%) *(first hop)* | -- |
| GT | 340 | 5 | BZ (83%) *(first hop)* | -- |
| ES | 88 | 4 | FR (62%) | -- |
| FR | 55 | 3 | SV (62%) | -- |
| SV | 48 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

2,668 of 2,668 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 65.9% | 1,757 |
| `BZ -> HN -> US -> MX` | 15.1% | 402 |
| `BZ -> US` | 5.5% | 147 |
| `BZ -> GT -> US -> MX` | 4.9% | 131 |
| `BZ -> ES -> US -> MX` | 4.2% | 113 |
| `BZ -> GT -> HN -> US -> MX` | 3.8% | 102 |
| `BZ -> MX -> US` | 0.3% | 8 |
| `BZ -> ES -> GT -> US -> MX` | 0.1% | 4 |
| `BZ -> MX` | 0.1% | 3 |
| `BZ -> GB -> GT -> US -> MX` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 94.1% | 2,510 |
| BZ → US | 71.4% | 1,904 |
| HN → US | 18.9% | 504 |
| BZ → HN | 15.1% | 402 |
| BZ → GT | 8.7% | 233 |
| GT → US | 5.1% | 136 |
| BZ → ES | 4.4% | 117 |
| ES → US | 4.2% | 113 |
| GT → HN | 3.8% | 102 |
| BZ → MX | 0.4% | 11 |
| MX → US | 0.3% | 8 |
| ES → GT | 0.1% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,665 | 5 | BZ (71%) *(first hop)* | -- |
| MX | 2,521 | 2 | US (100%) **gated** | -- |
| HN | 504 | 2 | BZ (80%) *(first hop)* | -- |
| GT | 238 | 3 | BZ (98%) *(first hop)* | -- |
| ES | 117 | 1 | BZ (100%) *(first hop)* | -- |
| GB | 1 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

3,152 of 3,152 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 67.8% | 2,138 |
| `BZ -> HN -> US -> MX` | 17.2% | 542 |
| `BZ -> GT -> US -> MX` | 6.8% | 215 |
| `BZ -> GT -> HN -> US -> MX` | 3.0% | 94 |
| `BZ -> US` | 2.0% | 62 |
| `BZ -> ES -> US -> MX` | 1.3% | 40 |
| `BZ -> ES -> GT -> US -> MX` | 1.0% | 30 |
| `BZ -> MX` | 0.5% | 15 |
| `BZ -> MX -> US` | 0.5% | 15 |
| `BZ -> ES -> HN -> US -> MX` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 97.1% | 3,060 |
| BZ → US | 69.8% | 2,200 |
| HN → US | 20.2% | 637 |
| BZ → HN | 17.2% | 542 |
| BZ → GT | 9.8% | 309 |
| GT → US | 7.8% | 245 |
| GT → HN | 3.0% | 94 |
| BZ → ES | 2.3% | 71 |
| ES → US | 1.3% | 40 |
| ES → GT | 1.0% | 30 |
| BZ → MX | 1.0% | 30 |
| MX → US | 0.5% | 15 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 3,137 | 5 | BZ (70%) *(first hop)* | -- |
| MX | 3,090 | 2 | US (99%) **gated** | -- |
| HN | 637 | 3 | BZ (85%) *(first hop)* | -- |
| GT | 339 | 2 | BZ (91%) *(first hop)* | -- |
| ES | 71 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

2,567 of 2,567 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 70.3% | 1,804 |
| `BZ -> HN -> US -> MX` | 12.5% | 322 |
| `BZ -> GT -> US -> MX` | 7.2% | 184 |
| `BZ -> US -> CL -> MX` | 3.7% | 94 |
| `BZ -> GT -> HN -> US -> MX` | 2.9% | 74 |
| `BZ -> US` | 2.2% | 56 |
| `BZ -> CL -> US -> MX` | 0.9% | 22 |
| `BZ -> ES -> GT -> US -> MX` | 0.3% | 8 |
| `BZ -> MX` | 0.0% | 1 |
| `BZ -> US -> DE -> MX` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 94.1% | 2,415 |
| BZ → US | 76.2% | 1,955 |
| HN → US | 15.5% | 397 |
| BZ → HN | 12.5% | 322 |
| BZ → GT | 10.1% | 258 |
| GT → US | 7.5% | 192 |
| US → CL | 3.7% | 94 |
| CL → MX | 3.7% | 94 |
| GT → HN | 2.9% | 74 |
| BZ → CL | 0.9% | 22 |
| CL → US | 0.9% | 22 |
| BZ → ES | 0.4% | 9 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,566 | 4 | BZ (76%) *(first hop)* | -- |
| MX | 2,511 | 4 | US (96%) **gated** | -- |
| HN | 397 | 3 | BZ (81%) *(first hop)* | -- |
| GT | 266 | 2 | BZ (97%) *(first hop)* | -- |
| CL | 116 | 2 | US (81%) **gated** | -- |
| ES | 9 | 1 | BZ (100%) *(first hop)* | -- |
| DE | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **MX** behind **US** (96%), **CL** behind **US** (81%), **DE** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

1,969 of 1,972 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 72.6% | 1,429 |
| `BZ -> HN -> US -> MX` | 7.7% | 152 |
| `BZ -> US -> CL -> MX` | 5.7% | 112 |
| `BZ -> US` | 5.2% | 103 |
| `BZ -> CL -> US -> MX` | 3.9% | 76 |
| `BZ -> GT -> US -> MX` | 2.3% | 46 |
| `BZ -> GT -> HN -> US -> MX` | 1.8% | 35 |
| `BZ -> MX` | 0.3% | 5 |
| `BZ -> US -> SE -> MX` | 0.2% | 3 |
| `BZ -> GT -> US -> SE -> MX` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 88.5% | 1,742 |
| BZ → US | 83.7% | 1,649 |
| HN → US | 9.6% | 189 |
| BZ → HN | 7.7% | 152 |
| US → CL | 5.7% | 112 |
| CL → MX | 5.7% | 112 |
| BZ → GT | 4.2% | 83 |
| BZ → CL | 3.9% | 76 |
| CL → US | 3.9% | 76 |
| GT → US | 2.5% | 49 |
| GT → HN | 1.8% | 35 |
| BZ → MX | 0.3% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 1,964 | 5 | BZ (84%) *(first hop)* | -- |
| MX | 1,866 | 5 | US (93%) **gated** | -- |
| HN | 189 | 3 | BZ (80%) *(first hop)* | -- |
| CL | 188 | 2 | US (60%) | -- |
| GT | 84 | 2 | BZ (99%) *(first hop)* | -- |
| SE | 5 | 1 | US (100%) **gated** | US |
| ES | 3 | 1 | BZ (100%) *(first hop)* | -- |
| GB | 3 | 2 | NL (67%) | -- |
| NL | 2 | 1 | US (100%) **gated** | US |
| CA | 1 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **MX** behind **US** (93%), **SE** behind **US** (100%), **NL** behind **US** (100%), **CA** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

2,767 of 2,767 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 65.5% | 1,812 |
| `BZ -> MX` | 11.7% | 323 |
| `BZ -> US -> CL -> MX` | 6.5% | 179 |
| `BZ -> US` | 3.9% | 109 |
| `BZ -> CL -> US -> MX` | 3.6% | 99 |
| `BZ -> CL -> US -> NL -> MX` | 2.3% | 63 |
| `BZ -> CL -> US` | 1.8% | 50 |
| `BZ -> US -> NL -> MX` | 1.8% | 50 |
| `BZ -> US -> CL -> NL -> MX` | 1.1% | 31 |
| `BZ -> ES -> US -> MX` | 0.8% | 23 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → US | 78.8% | 2,181 |
| US → MX | 70.7% | 1,957 |
| BZ → MX | 11.7% | 323 |
| BZ → CL | 7.7% | 214 |
| CL → US | 7.7% | 212 |
| US → CL | 7.6% | 210 |
| CL → MX | 6.5% | 179 |
| NL → MX | 5.2% | 144 |
| US → NL | 4.1% | 113 |
| BZ → ES | 1.2% | 34 |
| CL → NL | 1.2% | 33 |
| GT → US | 0.8% | 23 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 2,603 | 4 | US (75%) | -- |
| US | 2,444 | 6 | BZ (89%) *(first hop)* | -- |
| CL | 424 | 2 | BZ (50%) *(first hop)* | -- |
| NL | 146 | 2 | US (77%) | -- |
| ES | 34 | 1 | BZ (100%) *(first hop)* | -- |
| GT | 23 | 2 | BZ (52%) *(first hop)* | -- |
| GB | 3 | 1 | BZ (100%) *(first hop)* | -- |


### February 2026

2,485 of 2,485 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 49.7% | 1,235 |
| `BZ -> MX` | 28.5% | 707 |
| `BZ -> CL -> US -> MX` | 6.2% | 154 |
| `BZ -> CL -> US -> NL -> MX` | 5.7% | 141 |
| `BZ -> CL -> US` | 2.7% | 68 |
| `BZ -> HN -> US -> MX` | 2.7% | 67 |
| `BZ -> US -> NL -> MX` | 1.8% | 44 |
| `BZ -> ES -> US -> MX` | 1.3% | 32 |
| `BZ -> US` | 1.0% | 26 |
| `BZ -> ES -> GT -> US -> MX` | 0.2% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 60.3% | 1,499 |
| BZ → US | 52.5% | 1,305 |
| BZ → MX | 28.5% | 707 |
| BZ → CL | 14.6% | 363 |
| CL → US | 14.6% | 363 |
| US → NL | 7.4% | 185 |
| NL → MX | 7.4% | 185 |
| HN → US | 2.8% | 70 |
| BZ → HN | 2.7% | 67 |
| BZ → ES | 1.5% | 37 |
| ES → US | 1.3% | 32 |
| GT → US | 0.3% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 2,391 | 3 | US (63%) | -- |
| US | 1,778 | 5 | BZ (73%) *(first hop)* | -- |
| CL | 363 | 1 | BZ (100%) *(first hop)* | -- |
| NL | 185 | 1 | US (100%) **gated** | US |
| HN | 70 | 2 | BZ (96%) *(first hop)* | -- |
| ES | 37 | 1 | BZ (100%) *(first hop)* | -- |
| GT | 11 | 2 | BZ (55%) *(first hop)* | -- |

Gated relationships found: **NL** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

2,203 of 2,203 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 46.6% | 1,026 |
| `BZ -> MX` | 26.5% | 583 |
| `BZ -> HN -> US -> MX` | 10.3% | 227 |
| `BZ -> CL -> US -> MX` | 9.9% | 218 |
| `BZ -> CL -> US -> NL -> MX` | 2.9% | 64 |
| `BZ -> US -> NL -> MX` | 1.7% | 37 |
| `BZ -> GT -> HN -> US -> MX` | 0.9% | 19 |
| `BZ -> US` | 0.7% | 16 |
| `BZ -> GT -> US -> MX` | 0.3% | 6 |
| `BZ -> CL -> US` | 0.2% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 68.0% | 1,497 |
| BZ → US | 49.0% | 1,079 |
| BZ → MX | 26.6% | 585 |
| BZ → CL | 13.0% | 286 |
| CL → US | 13.0% | 286 |
| HN → US | 11.2% | 246 |
| BZ → HN | 10.3% | 227 |
| US → NL | 4.6% | 101 |
| NL → MX | 4.6% | 101 |
| BZ → GT | 1.1% | 25 |
| GT → HN | 0.9% | 19 |
| GT → US | 0.3% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 2,183 | 3 | US (69%) | -- |
| US | 1,620 | 6 | BZ (67%) *(first hop)* | -- |
| CL | 286 | 1 | BZ (100%) *(first hop)* | -- |
| HN | 246 | 2 | BZ (92%) *(first hop)* | -- |
| NL | 101 | 1 | US (100%) **gated** | US |
| GT | 25 | 1 | BZ (100%) *(first hop)* | -- |
| ES | 1 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **NL** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

1,788 of 1,788 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 84.6% | 1,512 |
| `BZ -> CL -> US -> MX` | 13.1% | 234 |
| `BZ -> MX` | 1.0% | 17 |
| `BZ -> US` | 0.6% | 10 |
| `BZ -> CL -> US` | 0.3% | 6 |
| `BZ -> HN -> US -> MX` | 0.3% | 5 |
| `BZ -> ES -> US -> MX` | 0.2% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 98.2% | 1,755 |
| BZ → US | 85.1% | 1,522 |
| BZ → CL | 13.4% | 240 |
| CL → US | 13.4% | 240 |
| BZ → MX | 1.0% | 17 |
| BZ → HN | 0.3% | 5 |
| HN → US | 0.3% | 5 |
| BZ → ES | 0.2% | 4 |
| ES → US | 0.2% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 1,772 | 2 | US (99%) **gated** | -- |
| US | 1,771 | 4 | BZ (86%) *(first hop)* | -- |
| CL | 240 | 1 | BZ (100%) *(first hop)* | -- |
| HN | 5 | 1 | BZ (100%) *(first hop)* | -- |
| ES | 4 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

2,266 of 2,266 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 88.4% | 2,004 |
| `BZ -> CL -> US -> MX` | 4.4% | 99 |
| `BZ -> US` | 3.9% | 88 |
| `BZ -> ES -> US -> MX` | 1.4% | 31 |
| `BZ -> CL -> US` | 1.3% | 29 |
| `BZ -> MX` | 0.5% | 11 |
| `BZ -> GT -> US -> MX` | 0.1% | 2 |
| `BZ -> HN -> US -> MX` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 94.4% | 2,138 |
| BZ → US | 92.3% | 2,092 |
| BZ → CL | 5.6% | 128 |
| CL → US | 5.6% | 128 |
| BZ → ES | 1.4% | 31 |
| ES → US | 1.4% | 31 |
| BZ → MX | 0.5% | 11 |
| BZ → GT | 0.1% | 2 |
| GT → US | 0.1% | 2 |
| BZ → HN | 0.1% | 2 |
| HN → US | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| US | 2,255 | 5 | BZ (93%) *(first hop)* | -- |
| MX | 2,149 | 2 | US (99%) **gated** | -- |
| CL | 128 | 1 | BZ (100%) *(first hop)* | -- |
| ES | 31 | 1 | BZ (100%) *(first hop)* | -- |
| GT | 2 | 1 | BZ (100%) *(first hop)* | -- |
| HN | 2 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **MX** behind **US** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

1,872 of 1,872 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 65.4% | 1,224 |
| `BZ -> MX` | 18.5% | 346 |
| `BZ -> SV -> US -> MX` | 4.9% | 92 |
| `BZ -> CL -> US -> MX` | 2.9% | 55 |
| `BZ -> HN -> US -> MX` | 1.9% | 36 |
| `BZ -> CL -> US` | 1.7% | 32 |
| `BZ -> CL -> HN -> US -> MX` | 1.2% | 22 |
| `BZ -> US -> SE -> MX` | 1.0% | 19 |
| `BZ -> CL -> HN -> US` | 0.7% | 13 |
| `BZ -> US -> SG -> MX` | 0.4% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 76.4% | 1,430 |
| BZ → US | 66.8% | 1,251 |
| BZ → MX | 18.5% | 346 |
| BZ → CL | 7.2% | 135 |
| CL → US | 5.1% | 96 |
| BZ → SV | 4.9% | 92 |
| SV → US | 4.9% | 92 |
| HN → US | 4.6% | 87 |
| BZ → HN | 2.5% | 47 |
| CL → HN | 2.1% | 39 |
| US → SE | 1.8% | 34 |
| SE → MX | 1.8% | 34 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 1,827 | 4 | US (78%) | -- |
| US | 1,526 | 4 | BZ (82%) *(first hop)* | -- |
| CL | 135 | 1 | BZ (100%) *(first hop)* | -- |
| SV | 92 | 1 | BZ (100%) *(first hop)* | -- |
| HN | 87 | 3 | BZ (54%) *(first hop)* | -- |
| SE | 34 | 1 | US (100%) **gated** | US |
| SG | 17 | 1 | US (100%) **gated** | US |
| GT | 1 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **SE** behind **US** (100%), **SG** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

1,484 of 1,484 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MX**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> MX` | 43.6% | 647 |
| `BZ -> US -> MX` | 38.9% | 577 |
| `BZ -> SV -> US -> MX` | 5.7% | 85 |
| `BZ -> HN -> US -> SG -> MX` | 2.6% | 39 |
| `BZ -> CL -> HN -> US -> MX` | 2.2% | 32 |
| `BZ -> CL -> HN -> US -> SG -> MX` | 1.8% | 26 |
| `BZ -> HN -> US -> MX` | 1.1% | 16 |
| `BZ -> US -> HN -> MX` | 0.8% | 12 |
| `BZ -> CL -> US -> MX` | 0.6% | 9 |
| `BZ -> US -> SG -> MX` | 0.5% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 49.1% | 728 |
| BZ → MX | 43.6% | 647 |
| BZ → US | 40.7% | 604 |
| HN → US | 8.1% | 120 |
| BZ → SV | 5.7% | 85 |
| SV → US | 5.7% | 85 |
| BZ → CL | 5.5% | 81 |
| US → SG | 5.3% | 79 |
| SG → MX | 5.3% | 79 |
| CL → HN | 4.3% | 64 |
| BZ → HN | 3.9% | 58 |
| CL → US | 1.3% | 20 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 1,484 | 6 | US (49%) | -- |
| US | 837 | 7 | BZ (72%) *(first hop)* | -- |
| HN | 134 | 3 | CL (48%) | -- |
| CL | 89 | 3 | BZ (91%) *(first hop)* | -- |
| SV | 85 | 1 | BZ (100%) *(first hop)* | -- |
| SG | 79 | 1 | US (100%) **gated** | US |
| SE | 15 | 3 | US (73%) | -- |
| PA | 4 | 1 | BZ (100%) *(first hop)* | -- |
| GT | 3 | 1 | BZ (100%) *(first hop)* | -- |

Gated relationships found: **SG** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

1,770 of 1,770 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 39.7% | 702 |
| `BZ -> MX` | 34.6% | 612 |
| `BZ -> MX -> US` | 8.2% | 146 |
| `BZ -> HN -> US -> MX` | 5.1% | 91 |
| `BZ -> SV -> US -> MX` | 3.1% | 55 |
| `BZ -> HN -> US -> SG -> MX` | 2.9% | 52 |
| `BZ -> HN -> GT -> US -> MX` | 2.3% | 40 |
| `BZ -> US` | 1.0% | 18 |
| `BZ -> US -> SG -> MX` | 0.9% | 16 |
| `BZ -> GT -> US -> MX` | 0.8% | 14 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 51.7% | 915 |
| BZ → MX | 42.8% | 758 |
| BZ → US | 42.2% | 747 |
| BZ → HN | 10.4% | 184 |
| MX → US | 8.2% | 146 |
| HN → US | 8.1% | 143 |
| SG → MX | 3.9% | 69 |
| US → SG | 3.8% | 68 |
| SV → US | 3.2% | 56 |
| BZ → SV | 3.1% | 55 |
| GT → US | 3.1% | 54 |
| HN → GT | 2.3% | 40 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 1,752 | 5 | US (52%) | -- |
| US | 1,158 | 6 | BZ (65%) *(first hop)* | -- |
| HN | 194 | 2 | BZ (95%) *(first hop)* | -- |
| SG | 69 | 2 | US (99%) **gated** | US |
| GT | 67 | 3 | HN (60%) | -- |
| SV | 56 | 2 | BZ (98%) *(first hop)* | -- |
| PA | 12 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **SG** behind **US** (99%), **PA** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

2,478 of 2,478 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 51.1% | 1,267 |
| `BZ -> MX` | 39.5% | 980 |
| `BZ -> US` | 2.9% | 73 |
| `BZ -> MX -> US` | 1.7% | 43 |
| `BZ -> GT -> US -> MX` | 1.4% | 34 |
| `BZ -> CL -> US -> MX` | 0.8% | 19 |
| `BZ -> GT -> PA -> US -> MX` | 0.6% | 16 |
| `BZ -> ES -> SV -> US -> MX` | 0.4% | 11 |
| `BZ -> ES -> GT -> US -> MX` | 0.4% | 11 |
| `BZ -> SV -> US -> MX` | 0.4% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| US → MX | 55.8% | 1,382 |
| BZ → US | 54.1% | 1,340 |
| BZ → MX | 41.3% | 1,023 |
| BZ → GT | 2.1% | 52 |
| GT → US | 1.8% | 45 |
| MX → US | 1.7% | 43 |
| BZ → ES | 0.9% | 23 |
| SV → US | 0.9% | 22 |
| BZ → CL | 0.8% | 19 |
| CL → US | 0.8% | 19 |
| GT → PA | 0.6% | 16 |
| PA → US | 0.6% | 16 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 2,405 | 2 | US (57%) | -- |
| US | 1,498 | 8 | BZ (89%) *(first hop)* | -- |
| GT | 63 | 2 | BZ (83%) *(first hop)* | -- |
| ES | 23 | 1 | BZ (100%) *(first hop)* | -- |
| SV | 22 | 2 | ES (50%) | -- |
| CL | 19 | 1 | BZ (100%) *(first hop)* | -- |
| PA | 16 | 1 | GT (100%) **gated** | GT |
| HN | 12 | 2 | BZ (83%) *(first hop)* | -- |

Gated relationships found: **PA** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

2,403 of 2,403 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 45.8% | 1,100 |
| `BZ -> MX` | 38.3% | 921 |
| `BZ -> US` | 7.3% | 176 |
| `BZ -> CL -> US -> MX` | 3.2% | 77 |
| `BZ -> MX -> US` | 2.1% | 50 |
| `BZ -> ES -> SV -> US -> MX` | 1.7% | 40 |
| `BZ -> GT -> PA -> US -> MX` | 0.9% | 21 |
| `BZ -> ES -> GT -> US -> MX` | 0.6% | 14 |
| `BZ -> GT -> US -> MX` | 0.2% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → US | 53.1% | 1,276 |
| US → MX | 52.3% | 1,256 |
| BZ → MX | 40.4% | 971 |
| BZ → CL | 3.2% | 77 |
| CL → US | 3.2% | 77 |
| BZ → ES | 2.2% | 54 |
| MX → US | 2.1% | 50 |
| ES → SV | 1.7% | 40 |
| SV → US | 1.7% | 40 |
| BZ → GT | 1.0% | 25 |
| GT → PA | 0.9% | 21 |
| PA → US | 0.9% | 21 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 2,227 | 2 | US (56%) | -- |
| US | 1,482 | 6 | BZ (86%) *(first hop)* | -- |
| CL | 77 | 1 | BZ (100%) *(first hop)* | -- |
| ES | 54 | 1 | BZ (100%) *(first hop)* | -- |
| SV | 40 | 1 | ES (100%) **gated** | ES |
| GT | 39 | 2 | BZ (64%) *(first hop)* | -- |
| PA | 21 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **SV** behind **ES** (100%), **PA** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

2,090 of 2,090 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BZ -> US -> MX` | 43.7% | 914 |
| `BZ -> MX` | 33.8% | 706 |
| `BZ -> MX -> US` | 14.0% | 293 |
| `BZ -> US` | 3.3% | 70 |
| `BZ -> GT -> US -> MX` | 2.9% | 61 |
| `BZ -> GT -> US` | 1.6% | 33 |
| `BZ -> GT -> PA -> US -> MX` | 0.6% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BZ → MX | 47.8% | 999 |
| US → MX | 47.3% | 988 |
| BZ → US | 47.1% | 984 |
| MX → US | 14.0% | 293 |
| BZ → GT | 5.1% | 107 |
| GT → US | 4.5% | 94 |
| GT → PA | 0.6% | 13 |
| PA → US | 0.6% | 13 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MX | 1,987 | 2 | BZ (50%) *(first hop)* | -- |
| US | 1,384 | 4 | BZ (71%) *(first hop)* | -- |
| GT | 107 | 1 | BZ (100%) *(first hop)* | -- |
| PA | 13 | 1 | GT (100%) **gated** | GT |

Gated relationships found: **PA** behind **GT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### February 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.547$, top operator AS23520 carries 65.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.547$, top operator AS23520 carries 65.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.547$, top operator AS23520 carries 65.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 49 | 100.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 17 | 34.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 49 | 0.55 | [AS23520](https://asrank.caida.org/asns/23520) (65%) |


### March 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.537$, top operator AS23520 carries 63.5% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.537$, top operator AS23520 carries 63.5% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.537$, top operator AS23520 carries 63.5% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 192 | 100.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 70 | 36.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 192 | 0.54 | [AS23520](https://asrank.caida.org/asns/23520) (64%) |


### April 2025

Chokepoint coverage: **61.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.556$, top operator AS23520 carries 66.7% of tests (7 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.556$, top operator AS23520 carries 66.7% of tests (7 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.556$, top operator AS23520 carries 66.7% of tests (7 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 21 | 61.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 9 | 26.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 34 | 0.56 | [AS23520](https://asrank.caida.org/asns/23520) (53%) |


### May 2025

Chokepoint coverage: **70.8%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS174 carries 100.0% of tests (14 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS174 carries 100.0% of tests (14 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS174 carries 100.0% of tests (14 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 34 | 70.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 48 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (71%) |


### June 2025

Chokepoint coverage: **35.0%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.307$, top operator AS174 carries 41.3% of tests (2,382 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.307$, top operator AS174 carries 41.3% of tests (2,382 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.307$, top operator AS174 carries 41.3% of tests (2,382 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 4,139 | 35.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3,905 | 33.0% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2,045 | 17.3% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,902 | 16.1% |
| 5 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 879 | 7.4% |
| 6 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 854 | 7.2% |
| 7 | [AS7195](https://asrank.caida.org/asns/7195) | EdgeUno | CO | 513 | 4.3% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 409 | 3.5% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 176 | 1.5% |
| 10 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 96 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) (Uninet S.A. de C.V.) | 91 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (42%) |
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 9,234 | 0.31 | [AS23520](https://asrank.caida.org/asns/23520) (27%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 559 | 0.48 | [AS174](https://asrank.caida.org/asns/174) (55%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 108 | 0.54 | [AS174](https://asrank.caida.org/asns/174) (67%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 243 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (55%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 421 | 0.52 | [AS174](https://asrank.caida.org/asns/174) (63%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 276 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (42%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 479 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (63%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 425 | 0.50 | [AS174](https://asrank.caida.org/asns/174) (51%) |


### July 2025

Chokepoint coverage: **33.6%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.289$, top operator AS23520 carries 32.4% of tests (904 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.289$, top operator AS23520 carries 32.4% of tests (904 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.289$, top operator AS23520 carries 32.4% of tests (904 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,635 | 33.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,217 | 25.0% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,171 | 24.0% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 988 | 20.3% |
| 5 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 640 | 13.1% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 445 | 9.1% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 91 | 1.9% |
| 8 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 78 | 1.6% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 5 | 0.1% |
| 10 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 4 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS7922](https://asrank.caida.org/asns/7922) (Comcast Cable Communicat.) | 118 | 0.00 | direct |
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 3,537 | 0.34 | [AS23520](https://asrank.caida.org/asns/23520) (36%) |
| [AS11776](https://asrank.caida.org/asns/11776) (Atlantic Broadband Finan.) | 10 | 1.00 | [AS2914](https://asrank.caida.org/asns/2914) (20%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 10 | 0.42 | [AS12956](https://asrank.caida.org/asns/12956) (50%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 349 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (53%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 383 | 0.40 | [AS6762](https://asrank.caida.org/asns/6762) (46%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 290 | 0.97 | [AS174](https://asrank.caida.org/asns/174) (53%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 147 | 0.32 | [AS12956](https://asrank.caida.org/asns/12956) (48%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 27 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (44%) |


### August 2025

Chokepoint coverage: **27.9%** of international tests traverse the single most-used transit AS (AS174), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.274$, top operator AS174 carries 36.6% of tests (621 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.274$, top operator AS174 carries 36.6% of tests (621 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.274$, top operator AS174 carries 36.6% of tests (621 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 731 | 27.9% |
| 2 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 705 | 26.9% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 485 | 18.5% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 366 | 14.0% |
| 5 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 242 | 9.2% |
| 6 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 161 | 6.1% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 141 | 5.4% |
| 8 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 40 | 1.5% |
| 9 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 35 | 1.3% |
| 10 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 32 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,081 | 0.33 | [AS174](https://asrank.caida.org/asns/174) (30%) |
| [AS11776](https://asrank.caida.org/asns/11776) (Atlantic Broadband Finan.) | 15 | 0.72 | [AS174](https://asrank.caida.org/asns/174) (33%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 78 | 0.41 | [AS2914](https://asrank.caida.org/asns/2914) (44%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 17 | 0.58 | [AS12956](https://asrank.caida.org/asns/12956) (71%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 164 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (46%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 121 | 0.43 | [AS3257](https://asrank.caida.org/asns/3257) (53%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 62 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (53%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 57 | 0.52 | [AS12956](https://asrank.caida.org/asns/12956) (60%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 23 | 0.50 | [AS3257](https://asrank.caida.org/asns/3257) (52%) |


### September 2025

Chokepoint coverage: **32.3%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.299$, top operator AS174 carries 33.8% of tests (467 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.299$, top operator AS174 carries 33.8% of tests (467 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.299$, top operator AS174 carries 33.8% of tests (467 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 861 | 32.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 745 | 27.9% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 679 | 25.4% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 575 | 21.6% |
| 5 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 219 | 8.2% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 132 | 4.9% |
| 7 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 58 | 2.2% |
| 8 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 44 | 1.6% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 31 | 1.2% |
| 10 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 26 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) (Uninet S.A. de C.V.) | 8 | 0.56 | [AS1299](https://asrank.caida.org/asns/1299) (50%) |
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,397 | 0.32 | [AS174](https://asrank.caida.org/asns/174) (28%) |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 10 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (50%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 30 | 0.51 | [AS12956](https://asrank.caida.org/asns/12956) (67%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 12 | 0.72 | [AS174](https://asrank.caida.org/asns/174) (83%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 92 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (51%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 102 | 0.50 | [AS3257](https://asrank.caida.org/asns/3257) (52%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 15 | 0.77 | [AS3257](https://asrank.caida.org/asns/3257) (87%) |


### October 2025

Chokepoint coverage: **32.3%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.310$, top operator AS174 carries 34.0% of tests (630 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.310$, top operator AS174 carries 34.0% of tests (630 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.310$, top operator AS174 carries 34.0% of tests (630 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,018 | 32.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 858 | 27.2% |
| 3 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 738 | 23.4% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 618 | 19.6% |
| 5 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 257 | 8.2% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 123 | 3.9% |
| 7 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 94 | 3.0% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 80 | 2.5% |
| 9 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 40 | 1.3% |
| 10 | [AS32098](https://asrank.caida.org/asns/32098) | Flō Networks | US | 12 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8151](https://asrank.caida.org/asns/8151) (Uninet S.A. de C.V.) | 15 | 0.53 | [AS174](https://asrank.caida.org/asns/174) (33%) |
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,830 | 0.34 | [AS23520](https://asrank.caida.org/asns/23520) (29%) |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 27 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (44%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 45 | 0.44 | [AS12956](https://asrank.caida.org/asns/12956) (53%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 31 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (55%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 76 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (51%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 80 | 0.50 | [AS3257](https://asrank.caida.org/asns/3257) (57%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 48 | 0.51 | [AS3257](https://asrank.caida.org/asns/3257) (56%) |


### November 2025

Chokepoint coverage: **40.2%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.273$, top operator AS174 carries 34.9% of tests (519 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.273$, top operator AS174 carries 34.9% of tests (519 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.273$, top operator AS174 carries 34.9% of tests (519 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,031 | 40.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 715 | 27.9% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 574 | 22.4% |
| 4 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 476 | 18.5% |
| 5 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 271 | 10.6% |
| 6 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 207 | 8.1% |
| 7 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 67 | 2.6% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 65 | 2.5% |
| 9 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 63 | 2.5% |
| 10 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 10 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,351 | 0.29 | [AS174](https://asrank.caida.org/asns/174) (29%) |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 6 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (83%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 10 | 0.50 | [AS12956](https://asrank.caida.org/asns/12956) (50%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 87 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (47%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 57 | 0.50 | [AS3257](https://asrank.caida.org/asns/3257) (53%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 53 | 0.50 | [AS6762](https://asrank.caida.org/asns/6762) (55%) |


### December 2025

Chokepoint coverage: **53.2%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.296$, top operator AS174 carries 38.9% of tests (408 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.296$, top operator AS174 carries 38.9% of tests (408 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.296$, top operator AS174 carries 38.9% of tests (408 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,050 | 53.2% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 608 | 30.8% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 359 | 18.2% |
| 4 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 249 | 12.6% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 167 | 8.5% |
| 6 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 72 | 3.7% |
| 7 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 34 | 1.7% |
| 8 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 26 | 1.3% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 17 | 0.9% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 16 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,844 | 0.30 | [AS174](https://asrank.caida.org/asns/174) (31%) |
| [AS11776](https://asrank.caida.org/asns/11776) (Atlantic Broadband Finan.) | 16 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (6%) |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 8 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (38%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 6 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (100%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 55 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (51%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 34 | 0.27 | [AS174](https://asrank.caida.org/asns/174) (32%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 9 | 0.28 | [AS3257](https://asrank.caida.org/asns/3257) (44%) |


### January 2026

Chokepoint coverage: **48.9%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.267$, top operator AS174 carries 36.8% of tests (922 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.267$, top operator AS174 carries 36.8% of tests (922 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.267$, top operator AS174 carries 36.8% of tests (922 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,352 | 48.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 681 | 24.6% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 478 | 17.3% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 173 | 6.3% |
| 5 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 130 | 4.7% |
| 6 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 74 | 2.7% |
| 7 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 59 | 2.1% |
| 8 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 50 | 1.8% |
| 9 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 34 | 1.2% |
| 10 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 31 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,580 | 0.28 | [AS174](https://asrank.caida.org/asns/174) (24%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 23 | 0.55 | [AS12956](https://asrank.caida.org/asns/12956) (65%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 116 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (37%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 29 | 0.59 | [AS12956](https://asrank.caida.org/asns/12956) (62%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 12 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (33%) |


### February 2026

Chokepoint coverage: **61.3%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.474$, top operator AS23520 carries 65.7% of tests (854 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.474$, top operator AS23520 carries 65.7% of tests (854 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.474$, top operator AS23520 carries 65.7% of tests (854 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,523 | 61.3% |
| 2 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 365 | 14.7% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 273 | 11.0% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 225 | 9.1% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 190 | 7.6% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 42 | 1.7% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 30 | 1.2% |
| 8 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 21 | 0.8% |
| 9 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 17 | 0.7% |
| 10 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 13 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,291 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (46%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 14 | 0.64 | [AS12956](https://asrank.caida.org/asns/12956) (71%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 18 | 0.51 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 109 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (17%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 25 | 0.51 | [AS12956](https://asrank.caida.org/asns/12956) (48%) |
| [AS265540](https://asrank.caida.org/asns/265540) (ALTAN REDES, S.A.P.I. de.) | 6 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (83%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 17 | 0.50 | [AS12956](https://asrank.caida.org/asns/12956) (24%) |


### March 2026

Chokepoint coverage: **61.8%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.478$, top operator AS23520 carries 65.5% of tests (735 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.478$, top operator AS23520 carries 65.5% of tests (735 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.478$, top operator AS23520 carries 65.5% of tests (735 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,361 | 61.8% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 335 | 15.2% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 282 | 12.8% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 156 | 7.1% |
| 5 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 127 | 5.8% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 51 | 2.3% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 25 | 1.1% |
| 8 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 17 | 0.8% |
| 9 | [AS32098](https://asrank.caida.org/asns/32098) | Flō Networks | US | 12 | 0.5% |
| 10 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,117 | 0.49 | [AS23520](https://asrank.caida.org/asns/23520) (45%) |
| [AS11776](https://asrank.caida.org/asns/11776) (Atlantic Broadband Finan.) | 15 | 0.00 | direct |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 19 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (63%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 33 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (9%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 16 | 0.00 | direct |


### April 2026

Chokepoint coverage: **84.6%** of international tests traverse the single most-used transit AS (AS23520), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.393$, top operator AS23520 carries 48.0% of tests (148 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.393$, top operator AS23520 carries 48.0% of tests (148 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.393$, top operator AS23520 carries 48.0% of tests (148 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,513 | 84.6% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 632 | 35.3% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 209 | 11.7% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 198 | 11.1% |
| 5 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 97 | 5.4% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 7 | 0.4% |
| 7 | [AS32098](https://asrank.caida.org/asns/32098) | Flō Networks | US | 5 | 0.3% |
| 8 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 4 | 0.2% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 4 | 0.2% |
| 10 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,754 | 0.40 | [AS23520](https://asrank.caida.org/asns/23520) (45%) |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 14 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (36%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 12 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (33%) |


### May 2026

Chokepoint coverage: **51.9%** of international tests traverse the single most-used transit AS (AS23520), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.384$, top operator AS174 carries 51.5% of tests (525 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.384$, top operator AS174 carries 51.5% of tests (525 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.384$, top operator AS174 carries 51.5% of tests (525 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 1,175 | 51.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 901 | 39.8% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 196 | 8.6% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 141 | 6.2% |
| 5 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 33 | 1.5% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 24 | 1.1% |
| 7 | [AS32098](https://asrank.caida.org/asns/32098) | Flō Networks | US | 13 | 0.6% |
| 8 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 10 | 0.4% |
| 9 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 8 | 0.4% |
| 10 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,105 | 0.41 | [AS174](https://asrank.caida.org/asns/174) (41%) |
| [AS13999](https://asrank.caida.org/asns/13999) (Mega Cable, S.A. de C.V.) | 26 | 1.00 | [AS32098](https://asrank.caida.org/asns/32098) (50%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 13 | 0.53 | [AS6453](https://asrank.caida.org/asns/6453) (62%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 89 | 0.95 | [AS174](https://asrank.caida.org/asns/174) (44%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 33 | 0.50 | [AS3257](https://asrank.caida.org/asns/3257) (52%) |


### June 2026

Chokepoint coverage: **49.0%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.383$, top operator AS23520 carries 46.9% of tests (755 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.383$, top operator AS23520 carries 46.9% of tests (755 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.383$, top operator AS23520 carries 46.9% of tests (755 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 917 | 49.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 441 | 23.6% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 133 | 7.1% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 118 | 6.3% |
| 5 | [AS134176](https://asrank.caida.org/asns/134176) | Rainbow network | HK | 33 | 1.8% |
| 6 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 19 | 1.0% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,790 | 0.38 | [AS23520](https://asrank.caida.org/asns/23520) (29%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 81 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (36%) |


### July 2026

Chokepoint coverage: **36.6%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.566$, top operator AS23520 carries 73.5% of tests (881 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.583$, top operator AS23520 carries 74.7% of tests (895 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.566$, top operator AS23520 carries 73.5% of tests (881 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 543 | 36.6% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 94 | 6.3% |
| 3 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 94 | 6.3% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 90 | 6.1% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 19 | 1.3% |
| 6 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 5 | 0.3% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 4 | 0.3% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 4 | 0.3% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 3 | 0.2% |
| 10 | [AS134176](https://asrank.caida.org/asns/134176) | Rainbow network | HK | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,407 | 0.57 | [AS23520](https://asrank.caida.org/asns/23520) (31%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 10 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (40%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 50 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (6%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 11 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (45%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 6 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (50%) |


### August 2026

Chokepoint coverage: **41.1%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.331$, top operator AS23520 carries 50.3% of tests (635 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.326$, top operator AS23520 carries 49.6% of tests (652 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.331$, top operator AS23520 carries 50.3% of tests (635 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 727 | 41.1% |
| 2 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 526 | 29.7% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 238 | 13.4% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 185 | 10.5% |
| 5 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 107 | 6.0% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 77 | 4.4% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 12 | 0.7% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 5 | 0.3% |
| 9 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 2 | 0.1% |
| 10 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,387 | 0.35 | [AS23520](https://asrank.caida.org/asns/23520) (35%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 10 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (20%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 77 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (29%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 27 | 0.74 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 37 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (46%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 73 | 0.95 | [AS23520](https://asrank.caida.org/asns/23520) (51%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 135 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (49%) |
| [AS265826](https://asrank.caida.org/asns/265826) (BROADBAND BELIZE LTD) | 24 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (46%) |


### September 2026

Chokepoint coverage: **35.4%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.410$, top operator AS23520 carries 59.8% of tests (1,167 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.404$, top operator AS23520 carries 59.2% of tests (1,187 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.410$, top operator AS23520 carries 59.8% of tests (1,167 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 877 | 35.4% |
| 2 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 388 | 15.7% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 277 | 11.2% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 224 | 9.0% |
| 5 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 145 | 5.9% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 67 | 2.7% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 18 | 0.7% |
| 8 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 14 | 0.6% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 0.1% |
| 10 | [AS14754](https://asrank.caida.org/asns/14754) | Telgua | GT | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,953 | 0.41 | [AS23520](https://asrank.caida.org/asns/23520) (33%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 31 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (48%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 148 | 0.93 | [AS23520](https://asrank.caida.org/asns/23520) (18%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 36 | 0.89 | [AS23520](https://asrank.caida.org/asns/23520) (44%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 43 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (30%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 126 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS265727](https://asrank.caida.org/asns/265727) (Infinite Wireless & Netw.) | 34 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (44%) |
| [AS265826](https://asrank.caida.org/asns/265826) (BROADBAND BELIZE LTD) | 107 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (49%) |


### October 2026

Chokepoint coverage: **37.5%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.453$, top operator AS23520 carries 64.8% of tests (1,254 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.448$, top operator AS23520 carries 64.3% of tests (1,270 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.453$, top operator AS23520 carries 64.8% of tests (1,254 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 902 | 37.5% |
| 2 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 253 | 10.5% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 234 | 9.7% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 144 | 6.0% |
| 5 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 76 | 3.2% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 58 | 2.4% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 21 | 0.9% |
| 8 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 20 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 2,014 | 0.48 | [AS23520](https://asrank.caida.org/asns/23520) (34%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 37 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (54%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 147 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (4%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 36 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (58%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 55 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (5%) |
| [AS265826](https://asrank.caida.org/asns/265826) (BROADBAND BELIZE LTD) | 113 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (51%) |


### November 2026

Chokepoint coverage: **43.3%** of international tests traverse the single most-used transit AS (AS23520), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.356$, top operator AS23520 carries 54.4% of tests (765 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.344$, top operator AS23520 carries 52.9% of tests (808 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.356$, top operator AS23520 carries 54.4% of tests (765 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23520](https://asrank.caida.org/asns/23520) | LIBERTY-NETWORKS | US | 906 | 43.3% |
| 2 | [AS265539](https://asrank.caida.org/asns/265539) | LIBERTY NETWORKS SOLUTIONS ME. | MX | 611 | 29.2% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 303 | 14.5% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 179 | 8.6% |
| 5 | [AS263824](https://asrank.caida.org/asns/263824) | Central TV and Internet Limit. | BZ | 78 | 3.7% |
| 6 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 61 | 2.9% |
| 7 | [AS52468](https://asrank.caida.org/asns/52468) | Ufinet Latam AS52468 | PA | 46 | 2.2% |
| 8 | [AS265826](https://asrank.caida.org/asns/265826) | BROADBAND BELIZE LTD | BZ | 15 | 0.7% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 7 | 0.3% |
| 10 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) (Belize Telemedia Limited) | 1,670 | 0.36 | [AS23520](https://asrank.caida.org/asns/23520) (37%) |
| [AS28094](https://asrank.caida.org/asns/28094) (Southern Cable Network) | 27 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (56%) |
| [AS262239](https://asrank.caida.org/asns/262239) (Speednet Communications .) | 162 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (27%) |
| [AS263824](https://asrank.caida.org/asns/263824) (Central TV and Internet .) | 27 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (48%) |
| [AS264663](https://asrank.caida.org/asns/264663) (CENTAUR CABLE) | 72 | 0.72 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS264779](https://asrank.caida.org/asns/264779) (Alliance IP (Belize) Ltd) | 6 | 1.00 | [AS23520](https://asrank.caida.org/asns/23520) (50%) |
| [AS265826](https://asrank.caida.org/asns/265826) (BROADBAND BELIZE LTD) | 125 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (48%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025


### February 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0677), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 32 | 4,308 | 0.0388 | 0.0478 |
| $>5{,}000$ km | 17 | 9,622 | 0.0568 | 0.0677 |

### March 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0790), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 112 | 4,472 | 0.0488 | 0.0751 |
| $>5{,}000$ km | 80 | 13,212 | 0.0447 | 0.0790 |

### April 2025


Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0795), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 25 | 4,517 | 0.0747 | 0.0795 |
| $>5{,}000$ km | 9 | 9,311 | 0.0298 | 0.0585 |

### May 2025


Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0774), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 14 | 4,517 | 0.0642 | 0.0670 |
| $>5{,}000$ km | 34 | 9,309 | 0.0558 | 0.0774 |

### June 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0927), and lowest for **6 AS hops** (mean loss 0.0042). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 17 | 0.1000 | 0.0927 | [0.0798, 0.1013] |
| 3 | 861 | 0.0093 | 0.0485 | [0.0000, 0.0745] |
| 4 | 1,368 | 0.0097 | 0.0393 | [0.0000, 0.0505] |
| 5 | 740 | 0.0195 | 0.0391 | [0.0006, 0.0522] |
| 6 | 57 | 0.0014 | 0.0042 | [0.0001, 0.0030] |
| 7 | 8 | 0.0106 | 0.0082 | [0.0052, 0.0114] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0927), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 17 | 860 | 0.1000 | 0.0927 |
| 1,000–5,000 km | 4,460 | 4,456 | 0.0079 | 0.0342 |
| $>5{,}000$ km | 7,359 | 8,834 | 0.0055 | 0.0390 |

### July 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0892), and lowest for **2 AS hops** (mean loss 0.0045). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 126 | 0.0000 | 0.0045 | [0.0000, 0.0000] |
| 3 | 229 | 0.0001 | 0.0240 | [0.0000, 0.0305] |
| 4 | 576 | 0.0116 | 0.0228 | [0.0000, 0.0332] |
| 5 | 299 | 0.0261 | 0.0296 | [0.0112, 0.0400] |
| 6 | 24 | 0.0893 | 0.0892 | [0.0670, 0.1274] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0466), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 101 | 668 | 0.0000 | 0.0057 |
| 1,000–5,000 km | 2,083 | 4,582 | 0.0273 | 0.0466 |
| $>5{,}000$ km | 2,687 | 7,274 | 0.0098 | 0.0352 |

### August 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1019), and lowest for **2 AS hops** (mean loss 0.0086). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 15 | 0.0062 | 0.0086 | [0.0013, 0.0131] |
| 3 | 169 | 0.0173 | 0.0685 | [0.0000, 0.1419] |
| 4 | 258 | 0.0063 | 0.0403 | [0.0000, 0.0421] |
| 5 | 131 | 0.0293 | 0.0615 | [0.0137, 0.0783] |
| 6 | 13 | 0.0931 | 0.1019 | [0.0622, 0.1478] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0704), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 15 | 488 | 0.0013 | 0.0050 |
| 1,000–5,000 km | 1,233 | 4,457 | 0.0330 | 0.0704 |
| $>5{,}000$ km | 1,370 | 7,757 | 0.0129 | 0.0526 |

### September 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1165), and lowest for **4 AS hops** (mean loss 0.0279). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7 | 0.0976 | 0.1165 | [0.0913, 0.1367] |
| 3 | 136 | 0.0009 | 0.0384 | [0.0000, 0.0556] |
| 4 | 269 | 0.0007 | 0.0279 | [0.0000, 0.0268] |
| 5 | 119 | 0.0011 | 0.0288 | [0.0000, 0.0269] |
| 6 | 22 | 0.0401 | 0.0606 | [0.0000, 0.1041] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0801), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 8 | 860 | 0.0770 | 0.0801 |
| 1,000–5,000 km | 1,102 | 4,517 | 0.0187 | 0.0599 |
| $>5{,}000$ km | 1,558 | 7,218 | 0.0022 | 0.0348 |

### October 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0994), and lowest for **4 AS hops** (mean loss 0.0291). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 22 | 0.0924 | 0.0994 | [0.0833, 0.1160] |
| 3 | 156 | 0.0010 | 0.0413 | [0.0000, 0.0757] |
| 4 | 220 | 0.0001 | 0.0291 | [0.0000, 0.0328] |
| 5 | 157 | 0.0032 | 0.0347 | [0.0000, 0.0254] |
| 6 | 44 | 0.0191 | 0.0535 | [0.0004, 0.0745] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0841), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 10 | 860 | 0.0760 | 0.0841 |
| 1,000–5,000 km | 1,432 | 4,581 | 0.0090 | 0.0412 |
| $>5{,}000$ km | 1,710 | 6,538 | 0.0035 | 0.0344 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0821), and lowest for **3 AS hops** (mean loss 0.0163). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0821 | 0.0821 | [0.0821, 0.0821] |
| 3 | 58 | 0.0000 | 0.0163 | [0.0000, 0.0005] |
| 4 | 428 | 0.0096 | 0.0286 | [0.0000, 0.0409] |
| 5 | 253 | 0.0105 | 0.0283 | [0.0000, 0.0393] |
| 6 | 29 | 0.0038 | 0.0463 | [0.0004, 0.0485] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0366), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,133 | 4,500 | 0.0075 | 0.0350 |
| $>5{,}000$ km | 1,434 | 7,831 | 0.0041 | 0.0366 |

### December 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1165), and lowest for **5 AS hops** (mean loss 0.0184). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 11 | 0.0417 | 0.0352 | [0.0314, 0.0438] |
| 2 | 6 | 0.1264 | 0.1165 | [0.0962, 0.1457] |
| 3 | 100 | 0.0138 | 0.0408 | [0.0000, 0.0723] |
| 4 | 434 | 0.0122 | 0.0270 | [0.0000, 0.0400] |
| 5 | 163 | 0.0106 | 0.0184 | [0.0018, 0.0243] |
| 6 | 7 | 0.0348 | 0.0536 | [0.0220, 0.0677] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0377), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 13 | 440 | 0.0420 | 0.0377 |
| 1,000–5,000 km | 421 | 4,346 | 0.0128 | 0.0334 |
| $>5{,}000$ km | 1,535 | 8,035 | 0.0052 | 0.0294 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.2561), and lowest for **6 AS hops** (mean loss 0.0136). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2 | 0.2561 | 0.2561 | [0.1929, 0.3193] |
| 3 | 254 | 0.0123 | 0.0301 | [0.0000, 0.0469] |
| 4 | 495 | 0.0122 | 0.0262 | [0.0000, 0.0361] |
| 5 | 162 | 0.0029 | 0.0274 | [0.0000, 0.0332] |
| 6 | 12 | 0.0008 | 0.0136 | [0.0000, 0.0047] |
| 7 | 66 | 0.0001 | 0.0220 | [0.0000, 0.0356] |
| 8+ | 5 | 0.0741 | 0.0807 | [0.0434, 0.1208] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0264), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,476 | 4,463 | 0.0035 | 0.0264 |
| $>5{,}000$ km | 1,197 | 11,002 | 0.0023 | 0.0250 |

### February 2026

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.0397), and lowest for **6 AS hops** (mean loss 0.0004). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 2 | 0.0397 | 0.0397 | [0.0378, 0.0416] |
| 3 | 401 | 0.0093 | 0.0282 | [0.0000, 0.0452] |
| 4 | 366 | 0.0084 | 0.0325 | [0.0000, 0.0414] |
| 5 | 267 | 0.0081 | 0.0351 | [0.0000, 0.0613] |
| 6 | 3 | 0.0002 | 0.0004 | [0.0001, 0.0005] |
| 7 | 6 | 0.0216 | 0.0362 | [0.0000, 0.0619] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0397), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2 | 442 | 0.0397 | 0.0397 |
| 1,000–5,000 km | 1,738 | 4,405 | 0.0041 | 0.0274 |
| $>5{,}000$ km | 604 | 12,638 | 0.0045 | 0.0263 |

### March 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1289), and lowest for **7 AS hops** (mean loss 0.0084). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 15 | 0.0423 | 0.0407 | [0.0373, 0.0456] |
| 2 | 1 | 0.1289 | 0.1289 | [0.1289, 0.1289] |
| 3 | 421 | 0.0127 | 0.0314 | [0.0000, 0.0425] |
| 4 | 155 | 0.0067 | 0.0223 | [0.0000, 0.0204] |
| 5 | 275 | 0.0154 | 0.0302 | [0.0000, 0.0492] |
| 7 | 16 | 0.0000 | 0.0084 | [0.0000, 0.0010] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0484), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 17 | 442 | 0.0426 | 0.0484 |
| 1,000–5,000 km | 1,518 | 4,418 | 0.0113 | 0.0315 |
| $>5{,}000$ km | 604 | 9,949 | 0.0190 | 0.0352 |

### April 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1228), and lowest for **7 AS hops** (mean loss 0.0234). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 11 | 0.1322 | 0.1228 | [0.0983, 0.1545] |
| 3 | 339 | 0.0236 | 0.0326 | [0.0000, 0.0426] |
| 4 | 94 | 0.0172 | 0.0363 | [0.0000, 0.0615] |
| 5 | 101 | 0.0290 | 0.0390 | [0.0000, 0.0557] |
| 7 | 94 | 0.0005 | 0.0234 | [0.0000, 0.0374] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0359), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 854 | 4,459 | 0.0166 | 0.0302 |
| $>5{,}000$ km | 934 | 9,276 | 0.0226 | 0.0359 |

### May 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1574), and lowest for **4 AS hops** (mean loss 0.0307). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 13 | 0.1510 | 0.1574 | [0.1258, 0.1989] |
| 3 | 237 | 0.0156 | 0.0333 | [0.0000, 0.0462] |
| 4 | 97 | 0.0130 | 0.0307 | [0.0000, 0.0527] |
| 5 | 123 | 0.0032 | 0.0318 | [0.0000, 0.0443] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0342), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,170 | 4,459 | 0.0086 | 0.0272 |
| $>5{,}000$ km | 1,096 | 9,277 | 0.0154 | 0.0342 |

### June 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0352), and lowest for **6 AS hops** (mean loss 0.0194). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 201 | 0.0074 | 0.0209 | [0.0000, 0.0313] |
| 4 | 92 | 0.0076 | 0.0247 | [0.0000, 0.0402] |
| 5 | 82 | 0.0178 | 0.0352 | [0.0000, 0.0612] |
| 6 | 26 | 0.0000 | 0.0194 | [0.0000, 0.0060] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0275), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,200 | 4,459 | 0.0111 | 0.0240 |
| $>5{,}000$ km | 663 | 10,083 | 0.0116 | 0.0275 |

### July 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.0793), and lowest for **8+ AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 211 | 0.0253 | 0.0346 | [0.0001, 0.0482] |
| 4 | 55 | 0.0193 | 0.0379 | [0.0120, 0.0281] |
| 5 | 45 | 0.0423 | 0.0521 | [0.0076, 0.0732] |
| 6 | 12 | 0.0421 | 0.0434 | [0.0129, 0.0711] |
| 7 | 6 | 0.0502 | 0.0793 | [0.0114, 0.1246] |
| 8+ | 2 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0420), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,210 | 1,188 | 0.0207 | 0.0303 |
| $>5{,}000$ km | 202 | 6,903 | 0.0234 | 0.0420 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1024), and lowest for **8+ AS hops** (mean loss 0.0187). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 356 | 0.0257 | 0.0548 | [0.0036, 0.0806] |
| 4 | 222 | 0.0959 | 0.1024 | [0.0362, 0.1710] |
| 5 | 131 | 0.0736 | 0.0858 | [0.0085, 0.1246] |
| 6 | 11 | 0.0006 | 0.0240 | [0.0000, 0.0328] |
| 7 | 14 | 0.0105 | 0.0418 | [0.0000, 0.0934] |
| 8+ | 2 | 0.0187 | 0.0187 | [0.0094, 0.0279] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0536), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,220 | 4,259 | 0.0237 | 0.0496 |
| $>5{,}000$ km | 550 | 5,774 | 0.0343 | 0.0536 |

### September 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.2338), and lowest for **3 AS hops** (mean loss 0.0331). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 440 | 0.0198 | 0.0331 | [0.0002, 0.0399] |
| 4 | 171 | 0.0639 | 0.0908 | [0.0232, 0.1579] |
| 5 | 102 | 0.0263 | 0.0503 | [0.0007, 0.0804] |
| 6 | 1 | 0.2338 | 0.2338 | [0.2338, 0.2338] |
| 7 | 1 | 0.0371 | 0.0371 | [0.0371, 0.0371] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0522), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,280 | 4,459 | 0.0143 | 0.0345 |
| $>5{,}000$ km | 1,197 | 5,772 | 0.0221 | 0.0522 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0930), and lowest for **3 AS hops** (mean loss 0.0392). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 388 | 0.0223 | 0.0392 | [0.0000, 0.0534] |
| 4 | 216 | 0.0672 | 0.0930 | [0.0168, 0.1700] |
| 5 | 164 | 0.0181 | 0.0482 | [0.0001, 0.0684] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0492), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,442 | 4,436 | 0.0132 | 0.0367 |
| $>5{,}000$ km | 961 | 5,772 | 0.0193 | 0.0492 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1334), and lowest for **5 AS hops** (mean loss 0.0549). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 384 | 0.0336 | 0.0601 | [0.0005, 0.1134] |
| 4 | 250 | 0.1525 | 0.1334 | [0.0798, 0.1860] |
| 5 | 193 | 0.0196 | 0.0549 | [0.0002, 0.0961] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0840), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,834 | 1,207 | 0.0149 | 0.0512 |
| $>5{,}000$ km | 256 | 7,460 | 0.0569 | 0.0840 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### February 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 72.9$ ms and loss $\geq 0.0407$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 72.9$ ms, loss $\geq 0.0407$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 1 | 72.9 | 77.1 | 0.0407 | 1 |

### March 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 87.9$ ms and loss $\geq 0.0484$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 87.9$ ms, loss $\geq 0.0484$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 1 | 87.9 | 72.8 | 0.0484 | 1 |

### April 2025

A notable 100.0% of schools (1 of 1) fall into the underserved category (RTT $\geq 87.9$ ms and loss $\geq 0.0726$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **1**
- Underserved (top quartile RTT + loss): **1** (100.0%)
- Thresholds: RTT $\geq 87.9$ ms, loss $\geq 0.0726$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 1 | 87.9 | 73.3 | 0.0726 | 1 |

### May 2025

A notable 50.0% of schools (1 of 2) fall into the underserved category (RTT $\geq 94.1$ ms and loss $\geq 0.0589$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **2**
- Underserved (top quartile RTT + loss): **1** (50.0%)
- Thresholds: RTT $\geq 94.1$ ms, loss $\geq 0.0589$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 2 | 92.2 | 62.8 | 0.0571 | 1 |

### June 2025

Only 7.9% of schools (10 of 127) are underserved (RTT $\geq 98.5$ ms and loss $\geq 0.0695$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **127**
- Underserved (top quartile RTT + loss): **10** (7.9%)
- Thresholds: RTT $\geq 98.5$ ms, loss $\geq 0.0695$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 77 | 90.5 | 49.7 | 0.0078 | 1 |
| [AS264663](https://asrank.caida.org/asns/264663) | 15 | 93.8 | 20.2 | 0.0607 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13 | 106.3 | 7.9 | 0.0939 | 9 |
| [AS28094](https://asrank.caida.org/asns/28094) | 8 | 98.2 | 36.1 | 0.0009 | 0 |
| [AS262239](https://asrank.caida.org/asns/262239) | 6 | 108.4 | 12.4 | 0.0023 | 0 |
| [AS8151](https://asrank.caida.org/asns/8151) | 3 | 29.9 | 18.5 | 0.0857 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 2 | 106.6 | 129.8 | 0.0190 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 2 | 94.7 | 14.2 | 0.0356 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 90.2 | 13.9 | 0.0000 | 0 |

### July 2025

Only 9.7% of schools (7 of 72) are underserved (RTT $\geq 94.8$ ms and loss $\geq 0.0909$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **72**
- Underserved (top quartile RTT + loss): **7** (9.7%)
- Thresholds: RTT $\geq 94.8$ ms, loss $\geq 0.0909$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 51 | 86.0 | 41.2 | 0.0105 | 3 |
| [AS264663](https://asrank.caida.org/asns/264663) | 9 | 93.9 | 40.2 | 0.0965 | 2 |
| [AS262239](https://asrank.caida.org/asns/262239) | 6 | 101.6 | 15.7 | 0.0538 | 2 |
| [AS7922](https://asrank.caida.org/asns/7922) | 1 | 29.9 | 14.2 | 0.0000 | 0 |
| [AS11776](https://asrank.caida.org/asns/11776) | 1 | 17.6 | 79.4 | 0.0020 | 0 |
| [AS28094](https://asrank.caida.org/asns/28094) | 1 | 84.6 | 23.2 | 0.0000 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 85.3 | 192.0 | 0.0305 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 77.6 | 13.4 | 0.0000 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 92.9 | 18.0 | 0.1035 | 0 |

### August 2025

10.5% of schools (8 of 76) are underserved (RTT $\geq 94.5$ ms and loss $\geq 0.0760$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **76**
- Underserved (top quartile RTT + loss): **8** (10.5%)
- Thresholds: RTT $\geq 94.5$ ms, loss $\geq 0.0760$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 55 | 82.4 | 37.0 | 0.0136 | 2 |
| [AS262239](https://asrank.caida.org/asns/262239) | 7 | 99.3 | 8.0 | 0.0871 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 100.0 | 17.2 | 0.0554 | 1 |
| [AS264663](https://asrank.caida.org/asns/264663) | 4 | 102.0 | 23.5 | 0.0898 | 2 |
| [AS263824](https://asrank.caida.org/asns/263824) | 2 | 78.7 | 119.3 | 0.0472 | 0 |
| [AS28094](https://asrank.caida.org/asns/28094) | 1 | 86.5 | 16.1 | 0.0001 | 0 |
| [AS11776](https://asrank.caida.org/asns/11776) | 1 | 16.6 | 44.3 | 0.0013 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 76.7 | 0.7 | 0.0000 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 96.0 | 16.9 | 0.0948 | 1 |

### September 2025

Only 6.6% of schools (6 of 91) are underserved (RTT $\geq 94.2$ ms and loss $\geq 0.0477$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **91**
- Underserved (top quartile RTT + loss): **6** (6.6%)
- Thresholds: RTT $\geq 94.2$ ms, loss $\geq 0.0477$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 79 | 90.0 | 43.6 | 0.0053 | 5 |
| [AS264663](https://asrank.caida.org/asns/264663) | 4 | 93.9 | 11.4 | 0.0703 | 0 |
| [AS28094](https://asrank.caida.org/asns/28094) | 3 | 81.5 | 39.7 | 0.0012 | 0 |
| [AS8151](https://asrank.caida.org/asns/8151) | 1 | 27.7 | 17.4 | 0.0960 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 90.8 | 16.3 | 0.1232 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 90.6 | 48.1 | 0.0613 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 82.7 | 5.4 | 0.0000 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 100.3 | 14.3 | 0.0957 | 1 |

### October 2025

Only 5.4% of schools (6 of 111) are underserved (RTT $\geq 97.5$ ms and loss $\geq 0.0540$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **111**
- Underserved (top quartile RTT + loss): **6** (5.4%)
- Thresholds: RTT $\geq 97.5$ ms, loss $\geq 0.0540$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 95 | 90.3 | 45.9 | 0.0039 | 3 |
| [AS28094](https://asrank.caida.org/asns/28094) | 5 | 97.7 | 40.0 | 0.0003 | 0 |
| [AS264663](https://asrank.caida.org/asns/264663) | 5 | 102.8 | 5.2 | 0.0662 | 3 |
| [AS265727](https://asrank.caida.org/asns/265727) | 2 | 98.9 | 10.4 | 0.0473 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 77.4 | 16.0 | 0.1182 | 0 |
| [AS8151](https://asrank.caida.org/asns/8151) | 1 | 28.0 | 19.1 | 0.0769 | 0 |
| [AS262239](https://asrank.caida.org/asns/262239) | 1 | 101.9 | 47.0 | 0.0425 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 87.7 | 17.9 | 0.0000 | 0 |

### November 2025

Only 7.2% of schools (6 of 83) are underserved (RTT $\geq 93.1$ ms and loss $\geq 0.0519$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **83**
- Underserved (top quartile RTT + loss): **6** (7.2%)
- Thresholds: RTT $\geq 93.1$ ms, loss $\geq 0.0519$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 72 | 88.2 | 58.2 | 0.0073 | 4 |
| [AS264663](https://asrank.caida.org/asns/264663) | 6 | 83.7 | 27.9 | 0.0167 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 2 | 103.1 | 9.8 | 0.0312 | 1 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 106.4 | 14.8 | 0.1130 | 1 |
| [AS28094](https://asrank.caida.org/asns/28094) | 1 | 126.6 | 45.2 | 0.0001 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 105.3 | 22.1 | 0.0000 | 0 |

### December 2025

Only 3.6% of schools (2 of 56) are underserved (RTT $\geq 91.4$ ms and loss $\geq 0.0395$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **56**
- Underserved (top quartile RTT + loss): **2** (3.6%)
- Thresholds: RTT $\geq 91.4$ ms, loss $\geq 0.0395$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 46 | 78.2 | 81.5 | 0.0024 | 2 |
| [AS264663](https://asrank.caida.org/asns/264663) | 5 | 92.9 | 31.8 | 0.0044 | 0 |
| [AS11776](https://asrank.caida.org/asns/11776) | 1 | 24.2 | 168.3 | 0.0409 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 81.1 | 15.3 | 0.1432 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 69.9 | 50.3 | 0.0411 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 80.2 | 24.9 | 0.0000 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 96.3 | 4.1 | 0.0137 | 0 |

### January 2026

Only 8.3% of schools (7 of 84) are underserved (RTT $\geq 94.3$ ms and loss $\geq 0.0265$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **84**
- Underserved (top quartile RTT + loss): **7** (8.3%)
- Thresholds: RTT $\geq 94.3$ ms, loss $\geq 0.0265$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 73 | 88.7 | 83.9 | 0.0048 | 5 |
| [AS264663](https://asrank.caida.org/asns/264663) | 6 | 92.7 | 27.1 | 0.0446 | 1 |
| [AS28094](https://asrank.caida.org/asns/28094) | 3 | 84.0 | 43.2 | 0.0002 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 76.8 | 27.4 | 0.0000 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 97.9 | 16.0 | 0.1182 | 1 |

### February 2026

12.7% of schools (8 of 63) are underserved (RTT $\geq 91.8$ ms and loss $\geq 0.0568$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **63**
- Underserved (top quartile RTT + loss): **8** (12.7%)
- Thresholds: RTT $\geq 91.8$ ms, loss $\geq 0.0568$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 53 | 82.2 | 82.7 | 0.0163 | 5 |
| [AS264663](https://asrank.caida.org/asns/264663) | 4 | 99.0 | 16.0 | 0.0458 | 2 |
| [AS28094](https://asrank.caida.org/asns/28094) | 2 | 86.4 | 40.3 | 0.0034 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 89.1 | 48.5 | 0.0430 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 81.6 | 27.1 | 0.0000 | 0 |
| [AS265540](https://asrank.caida.org/asns/265540) | 1 | 74.0 | 3.7 | 0.0012 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 97.3 | 18.7 | 0.1090 | 1 |

### March 2026

Only 8.5% of schools (6 of 71) are underserved (RTT $\geq 92.5$ ms and loss $\geq 0.0456$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **71**
- Underserved (top quartile RTT + loss): **6** (8.5%)
- Thresholds: RTT $\geq 92.5$ ms, loss $\geq 0.0456$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 66 | 81.9 | 78.1 | 0.0159 | 5 |
| [AS262239](https://asrank.caida.org/asns/262239) | 2 | 81.5 | 31.9 | 0.0507 | 0 |
| [AS11776](https://asrank.caida.org/asns/11776) | 1 | 36.9 | 157.8 | 0.0423 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 109.8 | 12.9 | 0.2024 | 1 |
| [AS264663](https://asrank.caida.org/asns/264663) | 1 | 92.3 | 184.3 | 0.0000 | 0 |

### April 2026

Only 7.8% of schools (4 of 51) are underserved (RTT $\geq 89.4$ ms and loss $\geq 0.0334$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **51**
- Underserved (top quartile RTT + loss): **4** (7.8%)
- Thresholds: RTT $\geq 89.4$ ms, loss $\geq 0.0334$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 50 | 79.6 | 84.4 | 0.0187 | 3 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1 | 105.5 | 15.1 | 0.1545 | 1 |

### May 2026

Only 8.2% of schools (6 of 73) are underserved (RTT $\geq 89.4$ ms and loss $\geq 0.0453$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **73**
- Underserved (top quartile RTT + loss): **6** (8.2%)
- Thresholds: RTT $\geq 89.4$ ms, loss $\geq 0.0453$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 63 | 86.2 | 73.1 | 0.0004 | 3 |
| [AS264663](https://asrank.caida.org/asns/264663) | 6 | 82.5 | 23.4 | 0.0341 | 0 |
| [AS13999](https://asrank.caida.org/asns/13999) | 2 | 102.6 | 12.9 | 0.1565 | 2 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 90.5 | 46.7 | 0.0561 | 1 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 83.9 | 12.2 | 0.0000 | 0 |

### June 2026

Only 7.7% of schools (4 of 52) are underserved (RTT $\geq 91.3$ ms and loss $\geq 0.0332$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **52**
- Underserved (top quartile RTT + loss): **4** (7.7%)
- Thresholds: RTT $\geq 91.3$ ms, loss $\geq 0.0332$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 46 | 85.3 | 84.7 | 0.0071 | 3 |
| [AS264663](https://asrank.caida.org/asns/264663) | 6 | 81.6 | 19.8 | 0.0306 | 1 |

### July 2026

10.8% of schools (4 of 37) are underserved (RTT $\geq 94.3$ ms and loss $\geq 0.0351$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **37**
- Underserved (top quartile RTT + loss): **4** (10.8%)
- Thresholds: RTT $\geq 94.3$ ms, loss $\geq 0.0351$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 32 | 86.8 | 82.4 | 0.0130 | 3 |
| [AS264663](https://asrank.caida.org/asns/264663) | 3 | 91.8 | 28.4 | 0.0867 | 1 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 95.3 | 4.1 | 0.0000 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 90.8 | 10.0 | 0.0000 | 0 |

### August 2026

10.7% of schools (6 of 56) are underserved (RTT $\geq 103.0$ ms and loss $\geq 0.0511$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **56**
- Underserved (top quartile RTT + loss): **6** (10.7%)
- Thresholds: RTT $\geq 103.0$ ms, loss $\geq 0.0511$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 43 | 83.4 | 65.9 | 0.0175 | 4 |
| [AS262239](https://asrank.caida.org/asns/262239) | 4 | 95.8 | 18.9 | 0.0490 | 1 |
| [AS264663](https://asrank.caida.org/asns/264663) | 3 | 78.2 | 22.4 | 0.0800 | 1 |
| [AS263824](https://asrank.caida.org/asns/263824) | 2 | 93.5 | 26.2 | 0.0338 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 2 | 93.7 | 18.4 | 0.0361 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 86.7 | 17.8 | 0.0000 | 0 |
| [AS265826](https://asrank.caida.org/asns/265826) | 1 | 87.1 | 43.6 | 0.1559 | 0 |

### September 2026

10.9% of schools (7 of 64) are underserved (RTT $\geq 89.4$ ms and loss $\geq 0.0559$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **64**
- Underserved (top quartile RTT + loss): **7** (10.9%)
- Thresholds: RTT $\geq 89.4$ ms, loss $\geq 0.0559$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 50 | 82.7 | 83.5 | 0.0201 | 3 |
| [AS262239](https://asrank.caida.org/asns/262239) | 5 | 94.5 | 18.7 | 0.0403 | 2 |
| [AS264663](https://asrank.caida.org/asns/264663) | 3 | 96.8 | 15.1 | 0.0245 | 1 |
| [AS28094](https://asrank.caida.org/asns/28094) | 2 | 88.1 | 43.2 | 0.0022 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 92.5 | 47.4 | 0.0599 | 1 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 67.8 | 0.7 | 0.0000 | 0 |
| [AS265727](https://asrank.caida.org/asns/265727) | 1 | 88.5 | 25.9 | 0.0548 | 0 |
| [AS265826](https://asrank.caida.org/asns/265826) | 1 | 85.7 | 43.8 | 0.1596 | 0 |

### October 2026

12.0% of schools (6 of 50) are underserved (RTT $\geq 91.0$ ms and loss $\geq 0.0381$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **50**
- Underserved (top quartile RTT + loss): **6** (12.0%)
- Thresholds: RTT $\geq 91.0$ ms, loss $\geq 0.0381$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 36 | 77.6 | 85.6 | 0.0172 | 1 |
| [AS262239](https://asrank.caida.org/asns/262239) | 5 | 106.2 | 30.9 | 0.0133 | 2 |
| [AS28094](https://asrank.caida.org/asns/28094) | 4 | 84.0 | 43.1 | 0.0010 | 0 |
| [AS264663](https://asrank.caida.org/asns/264663) | 3 | 98.0 | 18.6 | 0.0710 | 2 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 93.3 | 49.4 | 0.0430 | 1 |
| [AS265826](https://asrank.caida.org/asns/265826) | 1 | 85.2 | 42.9 | 0.1660 | 0 |

### November 2026

Only 3.5% of schools (2 of 57) are underserved (RTT $\geq 84.7$ ms and loss $\geq 0.0547$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **57**
- Underserved (top quartile RTT + loss): **2** (3.5%)
- Thresholds: RTT $\geq 84.7$ ms, loss $\geq 0.0547$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS10269](https://asrank.caida.org/asns/10269) | 40 | 76.6 | 70.4 | 0.0178 | 0 |
| [AS262239](https://asrank.caida.org/asns/262239) | 7 | 108.9 | 14.5 | 0.0098 | 1 |
| [AS264663](https://asrank.caida.org/asns/264663) | 5 | 74.0 | 22.3 | 0.0862 | 1 |
| [AS28094](https://asrank.caida.org/asns/28094) | 2 | 79.6 | 41.1 | 0.0020 | 0 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1 | 92.4 | 47.7 | 0.0538 | 0 |
| [AS264779](https://asrank.caida.org/asns/264779) | 1 | 79.9 | 11.9 | 0.0009 | 0 |
| [AS265826](https://asrank.caida.org/asns/265826) | 1 | 77.1 | 44.1 | 0.1629 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 2,025 of 2,090 traceroutes (96.9%) were attributed to a school, covering 40 of 41 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 219 client IPs carry 40 schools: counting IPs overstates the school count by $5.47\times$. 4 IPs (1.8%) serve more than one school (up to 2), and 20 schools (50.0%) appear on more than one IP (up to 37). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 37 schools with at least 5 attributed tests, median RTT across schools is 78 ms and 1 (2.7%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 7.5% of their tests on average, and take a median of 4 distinct AS paths over the period.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.01$ | $0.957$ | 37 | no |
| AS path length vs median RTT | $-0.66$ | $<10^{-4}$ | 37 | yes |
| Transit countries vs median RTT | $-0.35$ | $0.031$ | 37 | yes |
| Path churn vs median loss | $+0.12$ | $0.465$ | 37 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 1 distinct IXPs; 173 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [DE-CIX Dallas](https://www.peeringdb.com/search?q=DE-CIX%20Dallas) | 173 | 8.5% | 6 | Belize Telemedia Limited ([AS10269](https://asrank.caida.org/asns/10269)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `9edecd9a` | Belize Telemedia Limited ([AS10269](https://asrank.caida.org/asns/10269)) | Punta Gorda-Toledo-BZ | 5 | 125 | 0.2 | 0.079 | 0% | — | 2 | yes |
| `84dfa3b0` | Speednet Communications Limited ([AS262239](https://asrank.caida.org/asns/262239)) | Belize City-Belize-BZ | 103 | 99 | 46.5 | 0.001 | 0% | — | 1 |  |
| `007e8bc4` | CENTAUR CABLE ([AS264663](https://asrank.caida.org/asns/264663)) | Corozal-Corozal-BZ | 42 | 99 | 20.0 | 0.040 | 0% | — | 1 |  |
| `798e1f92` | Central TV and Internet Limited ([AS263824](https://asrank.caida.org/asns/263824)) | Belmopan-Cayo-BZ | 30 | 92 | 48.5 | 0.043 | 0% | — | 1 |  |
| `307a14c2` | Belize Telemedia Limited ([AS28094](https://asrank.caida.org/asns/28094)) | Belize City-Belize-BZ | 48 | 90 | 15.8 | 0.001 | 0% | — | 2 |  |
| `a8852501` | Belize Telemedia Limited ([AS10269](https://asrank.caida.org/asns/10269)) | Belmopan-Cayo-BZ | 12 | 87 | 50.2 | 0.000 | 0% | — | 1 |  |
| `a5369953` | Speednet Communications Limited ([AS262239](https://asrank.caida.org/asns/262239)) | Belize City-Belize-BZ | 73 | 86 | 16.4 | 0.049 | 0% | — | 1 |  |
| `1588e323` | Belize Telemedia Limited ([AS10269](https://asrank.caida.org/asns/10269)) | Dangriga-Stann Creek-BZ | 122 | 85 | 122.6 | 0.010 | 0% | — | 1 |  |
| `bb9b3fdf` | Belize Telemedia Limited ([AS10269](https://asrank.caida.org/asns/10269)) | Dangriga-Stann Creek-BZ | 62 | 85 | 113.2 | 0.000 | 0% | — | 1 |  |
| `d09d6cb0` | Belize Telemedia Limited ([AS10269](https://asrank.caida.org/asns/10269)) | Dangriga-Stann Creek-BZ | 28 | 83 | 49.5 | 0.000 | 0% | — | 2 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Belize Telemedia Limited | [AS10269](https://asrank.caida.org/asns/10269) | 31 | 77 | 12 | 9% ± 19% | 1 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,151 of 2,025 attributed tests (56.8%) reported a Wi-Fi link, across 21 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **3% of Wi-Fi tests (35, across 1 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.12 km from the school GIGA has registered, but 45 km at the 90th percentile and 46 km at worst, with 364 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 20 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11ac | 13 | 65% |
| Generation | 802.11n | 6 | 30% |
| Generation | 802.11ax | 1 | 5% |
| Band | 5 GHz | 12 | 60% |
| Band | 2.4 GHz | 8 | 40% |
| Security | WPA2 | 20 | 100% |

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 42.8 Mb/s — a ratio of 0.32. Only 22.7% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

22 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.33$ | $0.153$ | 20 | no |
| Signal strength vs RTT | $-0.14$ | $0.550$ | 20 | no |
| Signal strength vs loss | $-0.04$ | $0.876$ | 20 | no |
| Radio rate vs throughput | $+0.60$ | $0.005$ | 20 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 33% (2 groups, 20 schools); Wi-Fi generation explains 23% (2 groups, 19 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 5 GHz | 12 | 69.7 | 250 | -55 | 81 |
| 2.4 GHz | 8 | 27.6 | 72 | -50 | 78 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11ac | 13 | 50.2 | 200 | 79 |
| 802.11n | 6 | 27.6 | 72 | 78 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._


### February 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **32.3 ms** between the best hour (09:00, 67.5 ms) and the worst (08:00, 99.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (8 tests); quietest: 07:00 (2)
- Median RTT: best at 09:00 (67.5 ms), worst at 08:00 (99.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10 | 99.3 | 69.6 | 0.0568 |
| Tuesday | 14 | 68.3 | 82.1 | 0.0298 |
| Wednesday | 8 | 98.3 | 67.7 | 0.0448 |
| Thursday | 12 | 72.8 | 79.0 | 0.0512 |
| Friday | 5 | 67.9 | 76.9 | 0.0334 |

- Tests/day: mean=5, min=2, max=11
- IPs/day: mean=1

### March 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **44.8 ms** between the best hour (13:00, 70.8 ms) and the worst (19:00, 115.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (40 tests); quietest: 07:00 (1)
- Median RTT: best at 13:00 (70.8 ms), worst at 19:00 (115.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 36 | 97.2 | 72.8 | 0.0685 |
| Tuesday | 43 | 87.8 | 69.0 | 0.0467 |
| Wednesday | 41 | 87.6 | 58.0 | 0.0462 |
| Thursday | 38 | 87.9 | 73.3 | 0.0612 |
| Friday | 34 | 88.2 | 76.5 | 0.0290 |

- Tests/day: mean=9, min=2, max=16
- IPs/day: mean=1

### April 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **44.3 ms** between the best hour (10:00, 69.8 ms) and the worst (14:00, 114.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **10:00** (9 tests); quietest: 12:00 (1)
- Median RTT: best at 10:00 (69.8 ms), worst at 14:00 (114.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5 | 87.9 | 50.2 | 0.1271 |
| Tuesday | 8 | 72.1 | 75.5 | 0.0586 |
| Wednesday | 13 | 87.9 | 74.6 | 0.0605 |
| Thursday | 3 | 70.6 | 65.8 | 0.1281 |
| Friday | 5 | 69.8 | 70.5 | 0.0820 |

- Tests/day: mean=3, min=1, max=7
- IPs/day: mean=1

### May 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **26.9 ms** between the best hour (11:00, 69.3 ms) and the worst (14:00, 96.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (9 tests); quietest: 11:00 (2)
- Median RTT: best at 11:00 (69.3 ms), worst at 14:00 (96.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 19 | 95.9 | 63.5 | 0.0942 |
| Tuesday | 7 | 91.1 | 77.7 | 0.0748 |
| Wednesday | 4 | 82.6 | 57.9 | 0.0709 |
| Thursday | 16 | 96.0 | 70.6 | 0.0478 |
| Friday | 2 | 88.5 | 52.9 | 0.0325 |

- Tests/day: mean=5, min=2, max=9
- IPs/day: mean=1

### June 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **70.7 ms** between the best hour (01:00, 27.9 ms) and the worst (20:00, 98.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,489 tests); quietest: 03:00 (14)
- Median RTT: best at 01:00 (27.9 ms), worst at 20:00 (98.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,245 | 90.5 | 57.1 | 0.0056 |
| Tuesday | 1,975 | 90.8 | 60.6 | 0.0065 |
| Wednesday | 1,917 | 91.9 | 51.8 | 0.0056 |
| Thursday | 2,481 | 89.3 | 47.5 | 0.0066 |
| Friday | 1,797 | 90.5 | 50.8 | 0.0069 |
| Saturday | 728 | 91.1 | 82.6 | 0.0172 |
| Sunday | 693 | 90.6 | 93.7 | 0.0085 |

- Tests/day: mean=329, min=2, max=796
- IPs/day: mean=26

### July 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **33.8 ms** between the best hour (03:00, 68.7 ms) and the worst (21:00, 102.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (541 tests); quietest: 01:00 (2)
- Median RTT: best at 03:00 (68.7 ms), worst at 21:00 (102.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 986 | 83.5 | 55.1 | 0.0155 |
| Tuesday | 1,012 | 87.8 | 58.5 | 0.0178 |
| Wednesday | 786 | 89.2 | 63.2 | 0.0189 |
| Thursday | 770 | 85.3 | 61.5 | 0.0193 |
| Friday | 602 | 84.7 | 75.9 | 0.0174 |
| Saturday | 356 | 83.1 | 61.3 | 0.0052 |
| Sunday | 359 | 86.0 | 61.5 | 0.0202 |

- Tests/day: mean=125, min=1, max=372
- IPs/day: mean=13

### August 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **80.9 ms** between the best hour (23:00, 18.5 ms) and the worst (04:00, 99.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (297 tests); quietest: 01:00 (2)
- Median RTT: best at 23:00 (18.5 ms), worst at 04:00 (99.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 449 | 85.6 | 46.7 | 0.0256 |
| Tuesday | 424 | 84.6 | 37.6 | 0.0163 |
| Wednesday | 461 | 88.3 | 32.7 | 0.0183 |
| Thursday | 468 | 83.9 | 40.8 | 0.0176 |
| Friday | 394 | 87.6 | 40.8 | 0.0153 |
| Saturday | 215 | 84.0 | 93.6 | 0.0186 |
| Sunday | 207 | 84.8 | 84.6 | 0.0189 |

- Tests/day: mean=67, min=5, max=144
- IPs/day: mean=20

### September 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **91.8 ms** between the best hour (23:00, 18.4 ms) and the worst (01:00, 110.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (383 tests); quietest: 01:00 (2)
- Median RTT: best at 23:00 (18.4 ms), worst at 01:00 (110.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 445 | 87.2 | 50.9 | 0.0085 |
| Tuesday | 650 | 90.7 | 46.1 | 0.0026 |
| Wednesday | 434 | 89.6 | 49.5 | 0.0065 |
| Thursday | 504 | 88.7 | 51.2 | 0.0092 |
| Friday | 403 | 87.6 | 70.9 | 0.0071 |
| Saturday | 122 | 88.1 | 58.4 | 0.0044 |
| Sunday | 110 | 90.7 | 47.6 | 0.0213 |

- Tests/day: mean=86, min=2, max=166
- IPs/day: mean=28

### October 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **33.1 ms** between the best hour (02:00, 72.3 ms) and the worst (04:00, 105.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (475 tests); quietest: 04:00 (1)
- Median RTT: best at 02:00 (72.3 ms), worst at 04:00 (105.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 473 | 90.5 | 57.7 | 0.0107 |
| Tuesday | 561 | 86.8 | 63.4 | 0.0140 |
| Wednesday | 642 | 86.8 | 50.9 | 0.0095 |
| Thursday | 656 | 93.4 | 56.9 | 0.0030 |
| Friday | 552 | 92.3 | 54.3 | 0.0008 |
| Saturday | 133 | 78.8 | 130.9 | 0.0045 |
| Sunday | 135 | 91.4 | 111.7 | 0.0137 |

- Tests/day: mean=98, min=11, max=170
- IPs/day: mean=31

### November 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **55.0 ms** between the best hour (01:00, 45.3 ms) and the worst (21:00, 100.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (361 tests); quietest: 01:00 (2)
- Median RTT: best at 01:00 (45.3 ms), worst at 21:00 (100.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 480 | 84.8 | 72.4 | 0.0074 |
| Tuesday | 470 | 90.2 | 73.3 | 0.0038 |
| Wednesday | 372 | 88.3 | 68.1 | 0.0107 |
| Thursday | 447 | 88.8 | 63.1 | 0.0009 |
| Friday | 426 | 88.9 | 65.0 | 0.0072 |
| Saturday | 193 | 87.8 | 72.6 | 0.0093 |
| Sunday | 179 | 88.3 | 99.3 | 0.0062 |

- Tests/day: mean=83, min=5, max=134
- IPs/day: mean=28

### December 2025

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **22.8 ms** between the best hour (20:00, 69.7 ms) and the worst (05:00, 92.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (213 tests); quietest: 04:00 (2)
- Median RTT: best at 20:00 (69.7 ms), worst at 05:00 (92.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 374 | 76.8 | 72.9 | 0.0086 |
| Tuesday | 407 | 76.9 | 67.4 | 0.0079 |
| Wednesday | 342 | 81.9 | 70.6 | 0.0056 |
| Thursday | 308 | 76.2 | 77.0 | 0.0096 |
| Friday | 276 | 75.1 | 82.2 | 0.0058 |
| Saturday | 128 | 73.9 | 94.2 | 0.0029 |
| Sunday | 137 | 77.7 | 95.2 | 0.0126 |

- Tests/day: mean=60, min=1, max=143
- IPs/day: mean=20

### January 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **33.8 ms** between the best hour (02:00, 72.1 ms) and the worst (01:00, 105.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (365 tests); quietest: 22:00 (1)
- Median RTT: best at 02:00 (72.1 ms), worst at 01:00 (105.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 549 | 75.1 | 75.9 | 0.0025 |
| Tuesday | 528 | 79.4 | 78.5 | 0.0046 |
| Wednesday | 517 | 74.9 | 80.4 | 0.0007 |
| Thursday | 395 | 74.3 | 87.4 | 0.0018 |
| Friday | 477 | 74.8 | 74.6 | 0.0052 |
| Saturday | 148 | 75.4 | 136.1 | 0.0023 |
| Sunday | 153 | 88.6 | 95.1 | 0.0112 |

- Tests/day: mean=86, min=8, max=147
- IPs/day: mean=31

### February 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **41.2 ms** between the best hour (05:00, 71.9 ms) and the worst (04:00, 113.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (362 tests); quietest: 01:00 (1)
- Median RTT: best at 05:00 (71.9 ms), worst at 04:00 (113.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 486 | 86.5 | 77.1 | 0.0019 |
| Tuesday | 483 | 80.4 | 69.7 | 0.0039 |
| Wednesday | 436 | 76.9 | 80.9 | 0.0031 |
| Thursday | 447 | 87.2 | 82.2 | 0.0051 |
| Friday | 372 | 75.2 | 85.0 | 0.0011 |
| Saturday | 128 | 85.1 | 158.7 | 0.0113 |
| Sunday | 133 | 95.2 | 128.5 | 0.0197 |

- Tests/day: mean=78, min=1, max=130
- IPs/day: mean=27

### March 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **89.1 ms** between the best hour (22:00, 23.2 ms) and the worst (23:00, 112.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (301 tests); quietest: 01:00 (1)
- Median RTT: best at 22:00 (23.2 ms), worst at 23:00 (112.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 471 | 79.4 | 81.6 | 0.0145 |
| Tuesday | 437 | 81.7 | 81.2 | 0.0139 |
| Wednesday | 353 | 84.7 | 83.6 | 0.0171 |
| Thursday | 332 | 85.3 | 85.1 | 0.0123 |
| Friday | 280 | 85.5 | 82.8 | 0.0090 |
| Saturday | 147 | 79.1 | 99.3 | 0.0181 |
| Sunday | 183 | 87.2 | 113.5 | 0.0141 |

- Tests/day: mean=58, min=1, max=190
- IPs/day: mean=18

### April 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **24.8 ms** between the best hour (06:00, 71.0 ms) and the worst (23:00, 95.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (212 tests); quietest: 01:00 (1)
- Median RTT: best at 06:00 (71.0 ms), worst at 23:00 (95.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 290 | 85.2 | 83.5 | 0.0212 |
| Tuesday | 301 | 83.0 | 81.8 | 0.0159 |
| Wednesday | 379 | 80.3 | 85.6 | 0.0171 |
| Thursday | 365 | 74.4 | 84.6 | 0.0157 |
| Friday | 222 | 78.6 | 81.8 | 0.0236 |
| Saturday | 117 | 72.5 | 86.0 | 0.0250 |
| Sunday | 114 | 81.5 | 174.3 | 0.0244 |

- Tests/day: mean=58, min=4, max=109
- IPs/day: mean=18

### May 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **36.7 ms** between the best hour (03:00, 71.0 ms) and the worst (23:00, 107.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (305 tests); quietest: 04:00 (2)
- Median RTT: best at 03:00 (71.0 ms), worst at 23:00 (107.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 447 | 84.3 | 76.7 | 0.0082 |
| Tuesday | 420 | 79.0 | 74.1 | 0.0109 |
| Wednesday | 419 | 84.1 | 70.5 | 0.0069 |
| Thursday | 368 | 76.2 | 71.7 | 0.0093 |
| Friday | 296 | 73.2 | 94.9 | 0.0123 |
| Saturday | 155 | 86.4 | 153.8 | 0.0201 |
| Sunday | 161 | 86.7 | 149.6 | 0.0170 |

- Tests/day: mean=71, min=4, max=122
- IPs/day: mean=23

### June 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **26.7 ms** between the best hour (01:00, 71.0 ms) and the worst (23:00, 97.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (280 tests); quietest: 21:00 (2)
- Median RTT: best at 01:00 (71.0 ms), worst at 23:00 (97.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 433 | 75.0 | 86.2 | 0.0075 |
| Tuesday | 381 | 85.2 | 84.7 | 0.0058 |
| Wednesday | 296 | 82.7 | 87.1 | 0.0070 |
| Thursday | 220 | 86.7 | 83.5 | 0.0042 |
| Friday | 274 | 86.3 | 87.0 | 0.0078 |
| Saturday | 136 | 87.3 | 161.5 | 0.0206 |
| Sunday | 132 | 85.5 | 173.5 | 0.0259 |

- Tests/day: mean=58, min=1, max=113
- IPs/day: mean=21

### July 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **27.3 ms** between the best hour (23:00, 73.0 ms) and the worst (20:00, 100.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **00:00** (215 tests); quietest: 05:00 (2)
- Median RTT: best at 23:00 (73.0 ms), worst at 20:00 (100.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 232 | 85.0 | 98.8 | 0.0183 |
| Tuesday | 224 | 87.9 | 98.7 | 0.0259 |
| Wednesday | 279 | 85.9 | 117.5 | 0.0193 |
| Thursday | 271 | 86.3 | 85.5 | 0.0219 |
| Friday | 218 | 86.5 | 99.6 | 0.0221 |
| Saturday | 129 | 84.6 | 148.1 | 0.0231 |
| Sunday | 131 | 84.9 | 159.8 | 0.0194 |

- Tests/day: mean=44, min=4, max=79
- IPs/day: mean=13

### August 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **49.7 ms** between the best hour (07:00, 76.4 ms) and the worst (05:00, 126.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (210 tests); quietest: 04:00 (1)
- Median RTT: best at 07:00 (76.4 ms), worst at 05:00 (126.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 376 | 83.4 | 40.9 | 0.0265 |
| Tuesday | 263 | 81.5 | 46.6 | 0.0217 |
| Wednesday | 256 | 84.4 | 45.2 | 0.0244 |
| Thursday | 277 | 81.3 | 35.7 | 0.0215 |
| Friday | 267 | 87.3 | 42.0 | 0.0305 |
| Saturday | 163 | 85.4 | 60.5 | 0.0303 |
| Sunday | 168 | 83.4 | 42.7 | 0.0263 |

- Tests/day: mean=52, min=3, max=100
- IPs/day: mean=18

### September 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **43.8 ms** between the best hour (01:00, 70.2 ms) and the worst (04:00, 114.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (321 tests); quietest: 01:00 (1)
- Median RTT: best at 01:00 (70.2 ms), worst at 04:00 (114.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 343 | 77.2 | 53.0 | 0.0158 |
| Tuesday | 536 | 84.5 | 53.2 | 0.0162 |
| Wednesday | 589 | 84.5 | 62.6 | 0.0159 |
| Thursday | 351 | 82.9 | 62.1 | 0.0135 |
| Friday | 376 | 84.1 | 57.0 | 0.0141 |
| Saturday | 144 | 83.9 | 46.5 | 0.0370 |
| Sunday | 139 | 78.7 | 54.0 | 0.0267 |

- Tests/day: mean=77, min=2, max=125
- IPs/day: mean=24

### October 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **44.1 ms** between the best hour (08:00, 75.3 ms) and the worst (03:00, 119.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (301 tests); quietest: 01:00 (1)
- Median RTT: best at 08:00 (75.3 ms), worst at 03:00 (119.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 340 | 81.7 | 69.4 | 0.0145 |
| Tuesday | 387 | 77.5 | 76.7 | 0.0152 |
| Wednesday | 416 | 81.6 | 85.8 | 0.0162 |
| Thursday | 472 | 77.5 | 81.3 | 0.0139 |
| Friday | 454 | 80.8 | 56.9 | 0.0080 |
| Saturday | 195 | 80.9 | 84.8 | 0.0217 |
| Sunday | 139 | 80.3 | 87.3 | 0.0297 |

- Tests/day: mean=67, min=2, max=116
- IPs/day: mean=20

### November 2026

_Day-of-week and hour-of-day are in local time (America/Belize)._

There is a pronounced diurnal RTT swing of **111.0 ms** between the best hour (23:00, 21.3 ms) and the worst (03:00, 132.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (255 tests); quietest: 01:00 (1)
- Median RTT: best at 23:00 (21.3 ms), worst at 03:00 (132.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 458 | 75.7 | 69.2 | 0.0127 |
| Tuesday | 364 | 76.1 | 56.6 | 0.0143 |
| Wednesday | 353 | 74.8 | 62.8 | 0.0144 |
| Thursday | 292 | 78.2 | 46.7 | 0.0135 |
| Friday | 305 | 73.5 | 79.5 | 0.0151 |
| Saturday | 133 | 74.1 | 45.2 | 0.0807 |
| Sunday | 185 | 76.7 | 42.5 | 0.0576 |

- Tests/day: mean=67, min=7, max=104
- IPs/day: mean=23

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

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 17 |
| mex04 | 0.0% | 32 |

The median detour ratio $\rho = 3.87$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.46, median=3.87
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.42 | 8.64 | 17 |
| mex04 | 3.89 | 3.87 | 32 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 8 / 49 measurements have a reverse traceroute (16.3%)

### March 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 70 |
| mex04 | 0.0% | 122 |

The median detour ratio $\rho = 4.01$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.57$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.57, median=4.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 10.95 | 11.86 | 70 |
| mex04 | 4.06 | 4.01 | 122 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 192 measurements have a reverse traceroute (3.1%)

### April 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 9 |
| mex04 | 0.0% | 25 |

The median detour ratio $\rho = 4.05$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.19, median=4.05
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.42 | 8.36 | 9 |
| mex04 | 4.03 | 4.05 | 25 |

Path stability is low: only 0.0% of flows consistently use the same AS path, averaging 2.00 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2
- Mean distinct AS paths per flow: 2.00
- Flows with a single stable path: 0.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 34 measurements have a reverse traceroute (8.8%)

### May 2025

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 0.0% | 34 |
| mex04 | 0.0% | 14 |

The median detour ratio $\rho = 8.35$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.25, median=8.35
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.57 | 8.35 | 34 |
| mex04 | 4.03 | 4.05 | 14 |

Path stability is high: 100.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 100.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 48 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 25.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 25.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 27.2% | 5,769 |
| mex04 | 25.2% | 5,522 |
| mia02 | 9.9% | 172 |
| mia04 | 17.8% | 214 |
| mia05 | 22.6% | 159 |

The median detour ratio $\rho = 5.66$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.73, median=5.66
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 7.49 | 7.57 | 5,769 |
| mex04 | 4.31 | 4.08 | 5,522 |
| mia02 | 1.01 | 1.01 | 172 |
| mia04 | 1.57 | 1.01 | 214 |
| mia05 | 1.78 | 1.01 | 159 |

Path stability is high: 88.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 242
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 88.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,314 / 11,836 measurements have a reverse traceroute (11.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 4.5

### July 2025

Reachability is low at 25.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 25.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cmh02 | 100.0% | 31 |
| mex01 | 24.7% | 2,396 |
| mex04 | 23.1% | 2,319 |
| mia02 | 0.0% | 7 |
| mia04 | 0.0% | 5 |
| mia05 | 0.0% | 16 |
| ord02 | 100.0% | 37 |
| ord03 | 100.0% | 42 |
| ord06 | 100.0% | 18 |

The median detour ratio $\rho = 4.74$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.66, median=4.74
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cmh02 | 14.68 | 4.64 | 31 |
| mex01 | 6.91 | 6.25 | 2,396 |
| mex04 | 4.49 | 4.12 | 2,319 |
| mia02 | 1.01 | 1.01 | 7 |
| mia04 | 1.01 | 1.01 | 5 |
| mia05 | 1.01 | 1.01 | 16 |
| ord02 | 1.02 | 1.02 | 37 |
| ord03 | 1.01 | 1.01 | 42 |
| ord06 | 1.02 | 1.01 | 18 |

Path stability is high: 88.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 142
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 88.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 480 / 4,871 measurements have a reverse traceroute (9.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 4.7

### August 2025

Reachability is low at 22.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 22.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cmh02 | 100.0% | 5 |
| mex01 | 24.1% | 1,190 |
| mex04 | 21.7% | 1,261 |
| mia02 | 6.8% | 44 |
| mia04 | 9.5% | 63 |
| mia05 | 0.0% | 44 |
| mty01 | 100.0% | 1 |
| ord02 | 100.0% | 4 |
| ord03 | 100.0% | 3 |
| ord06 | 100.0% | 3 |

The median detour ratio $\rho = 4.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.77, median=4.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cmh02 | 124.28 | 121.14 | 5 |
| mex01 | 7.10 | 6.87 | 1,190 |
| mex04 | 4.63 | 4.02 | 1,261 |
| mia02 | 1.29 | 1.01 | 44 |
| mia04 | 1.24 | 1.01 | 63 |
| mia05 | 1.01 | 1.01 | 44 |
| mty01 | 11.97 | 11.97 | 1 |
| ord02 | 1.16 | 1.04 | 4 |
| ord03 | 1.32 | 1.16 | 3 |
| ord06 | 1.11 | 1.14 | 3 |

Path stability is high: 91.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 158
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 91.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 256 / 2,618 measurements have a reverse traceroute (9.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 4.5

### September 2025

Reachability is low at 20.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 21.1% | 1,396 |
| mex04 | 22.2% | 1,117 |
| mia02 | 3.9% | 51 |
| mia04 | 3.4% | 58 |
| mia05 | 9.1% | 44 |
| ord06 | 100.0% | 2 |

The median detour ratio $\rho = 4.70$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.53, median=4.70
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 6.64 | 6.26 | 1,396 |
| mex04 | 4.77 | 4.12 | 1,117 |
| mia02 | 1.01 | 1.01 | 51 |
| mia04 | 1.12 | 1.01 | 58 |
| mia05 | 1.01 | 1.01 | 44 |
| ord06 | 1.65 | 1.65 | 2 |

Path stability is high: 91.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 174
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 91.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 320 / 2,668 measurements have a reverse traceroute (12.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 4.3

### October 2025

Reachability is low at 19.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 19.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 18.8% | 1,588 |
| mex04 | 19.2% | 1,487 |
| mia02 | 23.3% | 30 |
| mia04 | 25.0% | 20 |
| mia05 | 11.1% | 27 |

The median detour ratio $\rho = 4.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.98, median=4.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 5.69 | 5.60 | 1,588 |
| mex04 | 4.41 | 4.05 | 1,487 |
| mia02 | 1.01 | 1.01 | 30 |
| mia04 | 1.79 | 1.01 | 20 |
| mia05 | 1.01 | 1.01 | 27 |

Path stability is high: 87.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 207
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 87.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 328 / 3,152 measurements have a reverse traceroute (10.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 4.3

### November 2025

Reachability is low at 30.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 30.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 28.6% | 1,260 |
| mex04 | 32.7% | 1,251 |
| mia02 | 0.0% | 19 |
| mia04 | 0.0% | 18 |
| mia05 | 0.0% | 19 |

The median detour ratio $\rho = 4.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.78, median=4.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 6.54 | 6.69 | 1,260 |
| mex04 | 5.23 | 4.05 | 1,251 |
| mia02 | 1.01 | 1.01 | 19 |
| mia04 | 1.01 | 1.01 | 18 |
| mia05 | 1.01 | 1.01 | 19 |

Path stability is high: 92.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 180
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 260 / 2,567 measurements have a reverse traceroute (10.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 4.4

### December 2025

Reachability is low at 36.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 36.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cmh396982 | 78.6% | 14 |
| mex01 | 32.0% | 896 |
| mex04 | 43.4% | 970 |
| mia02 | 0.0% | 27 |
| mia04 | 0.0% | 34 |
| mia05 | 0.0% | 29 |
| ord02 | 100.0% | 1 |
| ord06 | 100.0% | 1 |

The median detour ratio $\rho = 6.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.08, median=6.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cmh396982 | 71.50 | 87.52 | 14 |
| mex01 | 6.74 | 6.78 | 896 |
| mex04 | 9.07 | 7.51 | 970 |
| mia02 | 1.01 | 1.01 | 27 |
| mia04 | 1.01 | 1.01 | 34 |
| mia05 | 1.01 | 1.01 | 29 |
| ord02 | 1.02 | 1.02 | 1 |
| ord06 | 1.16 | 1.16 | 1 |

Path stability is moderate: 79.0% of flows use a single AS path, with an average of 1.24 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 124
- Mean distinct AS paths per flow: 1.24
- Flows with a single stable path: 79.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 170 / 1,972 measurements have a reverse traceroute (8.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 4.1

### January 2026

Reachability is low at 36.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 36.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 32.2% | 1,279 |
| mex04 | 40.2% | 1,324 |
| mia02 | 25.9% | 58 |
| mia04 | 38.6% | 57 |
| mia05 | 30.6% | 49 |

The median detour ratio $\rho = 4.06$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 8.25$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.25, median=4.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 9.99 | 7.16 | 1,279 |
| mex04 | 6.98 | 3.96 | 1,324 |
| mia02 | 3.88 | 1.01 | 58 |
| mia04 | 5.75 | 1.01 | 57 |
| mia05 | 5.19 | 1.01 | 49 |

Path stability is moderate: 62.6% of flows use a single AS path, with an average of 1.48 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 179
- Mean distinct AS paths per flow: 1.48
- Flows with a single stable path: 62.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 136 / 2,767 measurements have a reverse traceroute (4.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.6, reverse: 4.0

### February 2026

Reachability is low at 42.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cmh396982 | 100.0% | 2 |
| mex01 | 25.0% | 1,198 |
| mex04 | 56.6% | 1,193 |
| mia02 | 72.7% | 44 |
| mia04 | 68.0% | 25 |
| mia05 | 87.0% | 23 |

The median detour ratio $\rho = 3.85$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.44$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.44, median=3.85
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cmh396982 | 119.53 | 119.53 | 2 |
| mex01 | 7.14 | 1.11 | 1,198 |
| mex04 | 5.40 | 3.86 | 1,193 |
| mia02 | 8.14 | 10.27 | 44 |
| mia04 | 7.85 | 10.27 | 25 |
| mia05 | 9.65 | 10.35 | 23 |

Path stability is moderate: 63.2% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 133
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 63.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 2,485 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 40.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 40.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cmh396982 | 100.0% | 15 |
| mex01 | 28.7% | 1,073 |
| mex04 | 50.0% | 1,108 |
| mia02 | 100.0% | 2 |
| mia04 | 66.7% | 3 |
| mia05 | 100.0% | 2 |

The median detour ratio $\rho = 3.88$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 9.07$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.07, median=3.88
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cmh396982 | 105.52 | 106.78 | 15 |
| mex01 | 6.67 | 1.01 | 1,073 |
| mex04 | 5.10 | 3.88 | 1,108 |
| mia02 | 698.98 | 698.98 | 2 |
| mia04 | 931.71 | 1397.06 | 3 |
| mia05 | 699.98 | 699.98 | 2 |

Path stability is moderate: 67.4% of flows use a single AS path, with an average of 1.44 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 138
- Mean distinct AS paths per flow: 1.44
- Flows with a single stable path: 67.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 9 / 2,203 measurements have a reverse traceroute (0.4%)

### April 2026

Reachability is low at 35.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 33.4% | 867 |
| mex04 | 37.9% | 905 |
| mia02 | 0.0% | 3 |
| mia04 | 28.6% | 7 |
| mia05 | 66.7% | 6 |

The median detour ratio $\rho = 4.80$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.63, median=4.80
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 8.01 | 7.95 | 867 |
| mex04 | 5.34 | 3.82 | 905 |
| mia02 | 1.01 | 1.01 | 3 |
| mia04 | 3.66 | 1.01 | 7 |
| mia05 | 7.20 | 10.27 | 6 |

Path stability is moderate: 58.9% of flows use a single AS path, with an average of 1.55 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 112
- Mean distinct AS paths per flow: 1.55
- Flows with a single stable path: 58.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 139 / 1,788 measurements have a reverse traceroute (7.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 4.4

### May 2026

Reachability is low at 20.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 19.6% | 1,112 |
| mex04 | 21.5% | 1,037 |
| mia02 | 29.8% | 47 |
| mia04 | 27.8% | 36 |
| mia05 | 14.7% | 34 |

The median detour ratio $\rho = 4.19$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.11, median=4.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 7.80 | 7.95 | 1,112 |
| mex04 | 4.61 | 3.82 | 1,037 |
| mia02 | 3.80 | 1.01 | 47 |
| mia04 | 3.61 | 1.01 | 36 |
| mia05 | 2.43 | 1.03 | 34 |

Path stability is moderate: 56.3% of flows use a single AS path, with an average of 1.54 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 158
- Mean distinct AS paths per flow: 1.54
- Flows with a single stable path: 56.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 182 / 2,266 measurements have a reverse traceroute (8.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.4, reverse: 5.3

### June 2026

Reachability is low at 21.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 21.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 18.2% | 906 |
| mex04 | 20.7% | 921 |
| mia02 | 100.0% | 11 |
| mia04 | 100.0% | 19 |
| mia05 | 100.0% | 15 |

The median detour ratio $\rho = 3.93$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.47, median=3.93
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 6.22 | 8.31 | 906 |
| mex04 | 4.49 | 3.82 | 921 |
| mia02 | 10.42 | 10.27 | 11 |
| mia04 | 10.69 | 10.56 | 19 |
| mia05 | 10.58 | 10.56 | 15 |

Path stability is low: only 43.3% of flows consistently use the same AS path, averaging 1.74 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 104
- Mean distinct AS paths per flow: 1.74
- Flows with a single stable path: 43.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 224 / 1,872 measurements have a reverse traceroute (12.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 5.3

### July 2026

Reachability is low at 22.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 22.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 9.4% | 763 |
| mex04 | 35.9% | 721 |

The median detour ratio $\rho = 3.82$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.87, median=3.82
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 2.79 | 1.01 | 763 |
| mex04 | 7.07 | 4.02 | 721 |

Path stability is moderate: 54.5% of flows use a single AS path, with an average of 1.69 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 77
- Mean distinct AS paths per flow: 1.69
- Flows with a single stable path: 54.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 196 / 1,484 measurements have a reverse traceroute (13.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 1.0, reverse: 4.9

### August 2026

Reachability is low at 41.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 41.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 19.8% | 800 |
| mex04 | 56.8% | 806 |
| mia02 | 79.7% | 59 |
| mia04 | 55.3% | 47 |
| mia05 | 81.0% | 58 |

The median detour ratio $\rho = 3.96$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.07, median=3.96
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 4.54 | 2.01 | 800 |
| mex04 | 4.20 | 4.03 | 806 |
| mia02 | 1.08 | 1.09 | 59 |
| mia04 | 1.07 | 1.09 | 47 |
| mia05 | 1.09 | 1.09 | 58 |

Path stability is moderate: 70.6% of flows use a single AS path, with an average of 1.42 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 119
- Mean distinct AS paths per flow: 1.42
- Flows with a single stable path: 70.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 170 / 1,770 measurements have a reverse traceroute (9.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.5, reverse: 4.3

### September 2026

Reachability is low at 28.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 28.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 7.6% | 1,209 |
| mex04 | 51.6% | 1,153 |
| mia02 | 34.5% | 29 |
| mia04 | 13.2% | 38 |
| mia05 | 26.5% | 49 |

The median detour ratio $\rho = 4.22$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.65, median=4.22
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 5.27 | 5.08 | 1,209 |
| mex04 | 4.35 | 3.91 | 1,153 |
| mia02 | 1.05 | 1.01 | 29 |
| mia04 | 1.03 | 1.01 | 38 |
| mia05 | 1.04 | 1.01 | 49 |

Path stability is moderate: 72.2% of flows use a single AS path, with an average of 1.41 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 144
- Mean distinct AS paths per flow: 1.41
- Flows with a single stable path: 72.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 67 / 2,478 measurements have a reverse traceroute (2.7%)

### October 2026

Reachability is low at 32.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 32.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mex01 | 14.5% | 1,079 |
| mex04 | 51.7% | 1,098 |
| mia02 | 24.3% | 70 |
| mia04 | 13.8% | 80 |
| mia05 | 21.1% | 76 |

The median detour ratio $\rho = 4.14$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.56, median=4.14
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mex01 | 5.09 | 5.08 | 1,079 |
| mex04 | 4.77 | 3.90 | 1,098 |
| mia02 | 1.02 | 1.01 | 70 |
| mia04 | 1.02 | 1.01 | 80 |
| mia05 | 1.01 | 1.01 | 76 |

Path stability is moderate: 69.9% of flows use a single AS path, with an average of 1.39 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 113
- Mean distinct AS paths per flow: 1.39
- Flows with a single stable path: 69.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 149 / 2,403 measurements have a reverse traceroute (6.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.3, reverse: 4.0

### November 2026

Reachability is low at 39.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 39.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dfw02 | 0.0% | 3 |
| dfw03 | 0.0% | 3 |
| dfw08 | 0.0% | 7 |
| dfw15830 | 0.0% | 1 |
| dfw396982 | 0.0% | 9 |
| mex01 | 20.1% | 885 |
| mex04 | 54.6% | 809 |
| mia02 | 67.5% | 126 |
| mia04 | 49.6% | 125 |
| mia05 | 50.0% | 120 |
| oma03 | 0.0% | 2 |

The median detour ratio $\rho = 1.45$ indicates moderate routing inefficiency. Typical paths are about 45\% longer than the geographic optimum.

The mean is $\rho = 2.69$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.69, median=1.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dfw02 | 1.73 | 1.73 | 3 |
| dfw03 | 1.73 | 1.73 | 3 |
| dfw08 | 1.69 | 1.71 | 7 |
| dfw15830 | 1.73 | 1.73 | 1 |
| dfw396982 | 1.66 | 1.68 | 9 |
| mex01 | 2.15 | 1.02 | 885 |
| mex04 | 4.03 | 3.89 | 809 |
| mia02 | 1.03 | 1.02 | 126 |
| mia04 | 1.06 | 1.02 | 125 |
| mia05 | 1.21 | 1.03 | 120 |
| oma03 | 1.78 | 1.78 | 2 |

Path stability is moderate: 78.9% of flows use a single AS path, with an average of 1.30 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 128
- Mean distinct AS paths per flow: 1.30
- Flows with a single stable path: 78.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 214 / 2,090 measurements have a reverse traceroute (10.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 4.0

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### February 2025

The single largest RTT contributor is **AS174**, adding a mean of **54.9 ms** per traceroute (68.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 54.9 | 51.1 | 68.7% | 49 |
| [AS23520](https://asrank.caida.org/asns/23520) | 18.5 | 16.3 | 22.3% | 49 |
| [AS32098](https://asrank.caida.org/asns/32098) | 58.4 | 44.7 | 57.4% | 17 |

By country, **US** contributes the most to RTT with a mean of 8.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.3 | 2.7 | 407 |
| MX | 5.1 | 2.6 | 236 |

### March 2025

The single largest RTT contributor is **AS174**, adding a mean of **58.9 ms** per traceroute (68.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 58.9 | 53.7 | 68.6% | 192 |
| [AS23520](https://asrank.caida.org/asns/23520) | 23.2 | 17.7 | 26.6% | 192 |
| [AS32098](https://asrank.caida.org/asns/32098) | 66.4 | 57.6 | 58.3% | 70 |

By country, **US** contributes the most to RTT with a mean of 9.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.9 | 6.8 | 1,666 |
| MX | 4.3 | 1.9 | 917 |

### April 2025

The single largest RTT contributor is **AS174**, adding a mean of **68.0 ms** per traceroute (83.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 68.0 | 57.5 | 83.1% | 34 |
| [AS23520](https://asrank.caida.org/asns/23520) | 33.8 | 33.8 | 40.3% | 21 |
| [AS32098](https://asrank.caida.org/asns/32098) | 49.6 | 39.3 | 49.5% | 9 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 7.3 | 248 |
| MX | 4.5 | 2.0 | 156 |
| CA | 6.8 | 6.8 | 4 |

### May 2025

The single largest RTT contributor is **AS174**, adding a mean of **98.6 ms** per traceroute (114.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 98.6 | 58.0 | 114.2% | 48 |
| [AS32098](https://asrank.caida.org/asns/32098) | 44.3 | 39.2 | 46.5% | 34 |

By country, **US** contributes the most to RTT with a mean of 13.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 13.8 | 10.6 | 379 |
| MX | 3.6 | 1.6 | 269 |
| CA | 6.8 | 6.8 | 4 |
| RU | 0.0 | 0.0 | 2 |

### June 2025

The single largest RTT contributor is **AS174**, adding a mean of **74.3 ms** per traceroute (87.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 74.3 | 65.0 | 87.0% | 9,585 |
| [AS32098](https://asrank.caida.org/asns/32098) | 46.3 | 36.9 | 46.7% | 5,762 |
| [AS23520](https://asrank.caida.org/asns/23520) | 18.1 | 20.4 | 21.5% | 4,139 |
| [AS3257](https://asrank.caida.org/asns/3257) | 16.9 | 13.0 | 19.1% | 2,116 |
| [AS1299](https://asrank.caida.org/asns/1299) | 61.1 | 62.2 | 69.5% | 2,045 |
| [AS10269](https://asrank.caida.org/asns/10269) | 0.0 | 0.0 | 0.0% | 1,501 |
| [AS263824](https://asrank.caida.org/asns/263824) | 335.6 | 1.0 | 405.1% | 1,270 |
| [AS52468](https://asrank.caida.org/asns/52468) | 1.2 | 0.0 | 1.5% | 878 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.6 | 0.0 | 0.4% | 521 |
| [AS7195](https://asrank.caida.org/asns/7195) | 884.3 | 0.0 | 784.1% | 513 |

By country, **US** contributes the most to RTT with a mean of 9.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.9 | 4.9 | 100,242 |
| MX | 4.5 | 2.1 | 52,439 |
| BZ | 124.6 | 0.0 | 3,435 |
| GT | 144.6 | 0.5 | 3,185 |
| HN | 3.4 | 1.0 | 602 |
| JM | 0.3 | 0.3 | 198 |
| SV | 0.0 | 0.0 | 28 |
| ES | 6.2 | 0.7 | 14 |

### July 2025

The single largest RTT contributor is **AS174**, adding a mean of **69.0 ms** per traceroute (84.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 69.0 | 57.8 | 84.5% | 3,578 |
| [AS32098](https://asrank.caida.org/asns/32098) | 48.2 | 36.8 | 50.7% | 2,394 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.1 | 19.9 | 18.4% | 1,635 |
| [AS3257](https://asrank.caida.org/asns/3257) | 20.8 | 13.1 | 22.8% | 1,176 |
| [AS1299](https://asrank.caida.org/asns/1299) | 57.3 | 57.3 | 63.8% | 988 |
| [AS10269](https://asrank.caida.org/asns/10269) | 0.0 | 0.0 | 0.0% | 712 |
| [AS52468](https://asrank.caida.org/asns/52468) | 1.3 | 0.0 | 1.5% | 640 |
| [AS263824](https://asrank.caida.org/asns/263824) | 172.8 | 0.0 | 209.1% | 461 |
| [AS6762](https://asrank.caida.org/asns/6762) | 44.1 | 34.5 | 48.5% | 445 |
| [AS7922](https://asrank.caida.org/asns/7922) | 16.3 | 17.7 | 55.2% | 118 |

By country, **US** contributes the most to RTT with a mean of 9.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.3 | 4.3 | 40,722 |
| MX | 5.0 | 2.2 | 22,226 |
| BZ | 65.1 | 0.0 | 1,224 |
| HN | 1.5 | 0.9 | 999 |
| GT | 1.3 | 0.0 | 641 |
| ES | 3.4 | 0.0 | 97 |
| us | 19.1 | 19.1 | 2 |

### August 2025

The single largest RTT contributor is **AS174**, adding a mean of **69.5 ms** per traceroute (87.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 69.5 | 59.3 | 87.3% | 2,030 |
| [AS32098](https://asrank.caida.org/asns/32098) | 57.4 | 43.2 | 57.4% | 1,186 |
| [AS23520](https://asrank.caida.org/asns/23520) | 13.4 | 19.0 | 17.2% | 705 |
| [AS3257](https://asrank.caida.org/asns/3257) | 20.2 | 13.1 | 22.8% | 543 |
| [AS1299](https://asrank.caida.org/asns/1299) | 67.0 | 63.4 | 71.4% | 366 |
| [AS10269](https://asrank.caida.org/asns/10269) | 0.0 | 0.0 | 0.0% | 347 |
| [AS52468](https://asrank.caida.org/asns/52468) | 2.3 | 0.3 | 2.6% | 242 |
| [AS6762](https://asrank.caida.org/asns/6762) | 50.8 | 60.0 | 53.6% | 161 |
| [AS263824](https://asrank.caida.org/asns/263824) | 0.3 | 0.0 | 0.3% | 160 |
| [AS12956](https://asrank.caida.org/asns/12956) | 181.0 | 24.5 | 180.5% | 127 |

By country, **US** contributes the most to RTT with a mean of 9.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.2 | 3.4 | 20,840 |
| MX | 6.2 | 2.5 | 11,963 |
| BZ | 0.2 | 0.0 | 546 |
| HN | 1.3 | 1.0 | 426 |
| GT | 2.7 | 0.2 | 340 |
| ES | 0.8 | 0.1 | 89 |
| FR | 346.5 | 0.2 | 56 |
| us | 0.9 | 0.0 | 55 |

### September 2025

The single largest RTT contributor is **AS174**, adding a mean of **78.3 ms** per traceroute (95.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 78.3 | 59.2 | 95.5% | 1,904 |
| [AS32098](https://asrank.caida.org/asns/32098) | 64.2 | 38.3 | 66.9% | 1,396 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.1 | 19.4 | 17.9% | 860 |
| [AS3257](https://asrank.caida.org/asns/3257) | 25.0 | 13.1 | 29.1% | 734 |
| [AS1299](https://asrank.caida.org/asns/1299) | 63.2 | 59.5 | 66.7% | 575 |
| [AS10269](https://asrank.caida.org/asns/10269) | 0.0 | 0.0 | 0.0% | 481 |
| [AS52468](https://asrank.caida.org/asns/52468) | 4.9 | 4.7 | 5.5% | 219 |
| [AS12956](https://asrank.caida.org/asns/12956) | 29.1 | 24.9 | 33.7% | 123 |
| [AS6762](https://asrank.caida.org/asns/6762) | 67.5 | 60.6 | 63.2% | 58 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1.3 | 0.1 | 1.2% | 56 |

By country, **US** contributes the most to RTT with a mean of 10.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.0 | 2.3 | 21,485 |
| MX | 5.2 | 1.8 | 19,076 |
| HN | 1.1 | 0.8 | 769 |
| BZ | 0.6 | 0.0 | 616 |
| GT | 4.8 | 4.7 | 239 |
| ES | 4.6 | 2.7 | 134 |
| us | 0.0 | 0.0 | 3 |
| GB | 0.0 | 0.0 | 1 |

### October 2025

The single largest RTT contributor is **AS174**, adding a mean of **75.6 ms** per traceroute (90.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 75.6 | 60.8 | 90.8% | 2,370 |
| [AS32098](https://asrank.caida.org/asns/32098) | 84.7 | 46.2 | 84.6% | 1,599 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.2 | 20.7 | 19.3% | 1,018 |
| [AS3257](https://asrank.caida.org/asns/3257) | 15.8 | 12.9 | 17.5% | 758 |
| [AS1299](https://asrank.caida.org/asns/1299) | 62.9 | 59.1 | 64.4% | 618 |
| [AS10269](https://asrank.caida.org/asns/10269) | 0.0 | 0.0 | 0.0% | 469 |
| [AS52468](https://asrank.caida.org/asns/52468) | 3.9 | 4.6 | 4.4% | 256 |
| [AS12956](https://asrank.caida.org/asns/12956) | 29.6 | 26.3 | 31.4% | 122 |
| [AS263824](https://asrank.caida.org/asns/263824) | 7.6 | 0.1 | 7.7% | 92 |
| [AS6762](https://asrank.caida.org/asns/6762) | 50.9 | 56.4 | 50.7% | 79 |

By country, **US** contributes the most to RTT with a mean of 9.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.4 | 4.0 | 27,283 |
| MX | 5.0 | 1.1 | 26,083 |
| HN | 1.3 | 1.0 | 845 |
| BZ | 1.7 | 0.0 | 682 |
| GT | 4.9 | 4.6 | 338 |
| ES | 3.7 | 0.0 | 82 |
| us | 0.0 | 0.0 | 6 |

### November 2025

The single largest RTT contributor is **AS174**, adding a mean of **72.9 ms** per traceroute (89.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 72.9 | 57.5 | 89.0% | 1,983 |
| [AS32098](https://asrank.caida.org/asns/32098) | 83.9 | 46.5 | 82.3% | 1,263 |
| [AS23520](https://asrank.caida.org/asns/23520) | 17.1 | 17.4 | 21.3% | 1,030 |
| [AS10269](https://asrank.caida.org/asns/10269) | 0.9 | 0.0 | 1.0% | 697 |
| [AS1299](https://asrank.caida.org/asns/1299) | 54.7 | 55.3 | 56.1% | 573 |
| [AS3257](https://asrank.caida.org/asns/3257) | 14.5 | 13.0 | 16.3% | 493 |
| [AS265539](https://asrank.caida.org/asns/265539) | 0.5 | 0.3 | 0.7% | 271 |
| [AS52468](https://asrank.caida.org/asns/52468) | 2.4 | 2.0 | 2.7% | 207 |
| [AS12956](https://asrank.caida.org/asns/12956) | 45.8 | 51.4 | 41.7% | 67 |
| [AS263824](https://asrank.caida.org/asns/263824) | 2.5 | 0.5 | 2.2% | 66 |

By country, **US** contributes the most to RTT with a mean of 9.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.6 | 3.4 | 22,706 |
| MX | 4.4 | 1.4 | 21,201 |
| BZ | 0.4 | 0.0 | 705 |
| HN | 1.7 | 1.0 | 409 |
| GT | 7.5 | 2.3 | 267 |
| CL | 0.9 | 0.1 | 116 |
| ES | 1.6 | 0.0 | 9 |
| DE | 0.0 | 0.0 | 1 |

### December 2025

The single largest RTT contributor is **AS174**, adding a mean of **68.8 ms** per traceroute (87.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 68.8 | 57.0 | 87.8% | 1,605 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.9 | 17.1 | 19.0% | 1,049 |
| [AS32098](https://asrank.caida.org/asns/32098) | 213.2 | 42.0 | 214.6% | 898 |
| [AS10269](https://asrank.caida.org/asns/10269) | 14.0 | 0.0 | 17.1% | 685 |
| [AS1299](https://asrank.caida.org/asns/1299) | 43.8 | 46.8 | 48.0% | 359 |
| [AS265539](https://asrank.caida.org/asns/265539) | 0.6 | 0.5 | 0.7% | 249 |
| [AS3257](https://asrank.caida.org/asns/3257) | 11.7 | 12.7 | 14.3% | 201 |
| [AS52468](https://asrank.caida.org/asns/52468) | 2.4 | 2.3 | 2.8% | 72 |
| [AS6830](https://asrank.caida.org/asns/6830) | 14.9 | 16.1 | 73.7% | 34 |
| [AS263824](https://asrank.caida.org/asns/263824) | 673.4 | 221.1 | 834.0% | 32 |

By country, **US** contributes the most to RTT with a mean of 10.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.7 | 2.3 | 18,475 |
| MX | 11.2 | 1.5 | 12,538 |
| BZ | 45.4 | 0.0 | 676 |
| HN | 1.2 | 0.9 | 203 |
| CL | 1.0 | 0.2 | 188 |
| GT | 2.4 | 2.3 | 84 |
| NL | 3.7 | 0.0 | 9 |
| SE | 1.0 | 0.0 | 5 |

### January 2026

The single largest RTT contributor is **AS174**, adding a mean of **65.9 ms** per traceroute (86.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 65.9 | 58.4 | 86.3% | 2,060 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.4 | 16.4 | 19.4% | 1,352 |
| [AS32098](https://asrank.caida.org/asns/32098) | 99.4 | 42.4 | 97.3% | 1,278 |
| [AS10269](https://asrank.caida.org/asns/10269) | 55.1 | 1.2 | 234.8% | 961 |
| [AS1299](https://asrank.caida.org/asns/1299) | 46.7 | 41.2 | 53.1% | 478 |
| [AS6939](https://asrank.caida.org/asns/6939) | 25.3 | 30.7 | 21.2% | 173 |
| [AS265539](https://asrank.caida.org/asns/265539) | 1.1 | 0.7 | 1.4% | 130 |
| [AS3257](https://asrank.caida.org/asns/3257) | 16.6 | 16.5 | 33.8% | 91 |
| [AS6453](https://asrank.caida.org/asns/6453) | 23.9 | 30.6 | 19.9% | 74 |
| [AS6830](https://asrank.caida.org/asns/6830) | 20.7 | 15.9 | 49.3% | 59 |

By country, **US** contributes the most to RTT with a mean of 8.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.7 | 2.2 | 22,944 |
| MX | 7.0 | 1.7 | 16,470 |
| BZ | 62.7 | 0.0 | 867 |
| CL | 0.8 | 0.0 | 424 |
| NL | 15.0 | 23.2 | 153 |
| ES | 2.3 | 0.1 | 42 |
| GT | 3.3 | 3.0 | 23 |
| GB | 59.6 | 79.8 | 5 |

### February 2026

The single largest RTT contributor is **AS23520**, adding a mean of **14.5 ms** per traceroute (20.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 14.5 | 16.7 | 20.5% | 1,521 |
| [AS174](https://asrank.caida.org/asns/174) | 68.5 | 57.3 | 92.0% | 1,506 |
| [AS32098](https://asrank.caida.org/asns/32098) | 92.5 | 26.9 | 86.5% | 1,200 |
| [AS10269](https://asrank.caida.org/asns/10269) | 70.6 | 0.1 | 226.6% | 1,004 |
| [AS265539](https://asrank.caida.org/asns/265539) | 1.4 | 1.1 | 1.9% | 363 |
| [AS1299](https://asrank.caida.org/asns/1299) | 53.7 | 46.0 | 65.9% | 225 |
| [AS6939](https://asrank.caida.org/asns/6939) | 8.2 | 2.3 | 7.1% | 190 |
| [AS3257](https://asrank.caida.org/asns/3257) | 15.2 | 16.3 | 26.1% | 55 |
| [AS12956](https://asrank.caida.org/asns/12956) | 28.4 | 27.2 | 32.5% | 42 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1.2 | 0.1 | 1.3% | 35 |

By country, **US** contributes the most to RTT with a mean of 11.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 11.0 | 3.0 | 16,536 |
| MX | 6.0 | 1.7 | 11,597 |
| BZ | 54.7 | 0.0 | 1,297 |
| CL | 0.9 | 0.0 | 363 |
| NL | 6.2 | 0.0 | 192 |
| HN | 1.6 | 0.9 | 115 |
| ES | 3.4 | 1.1 | 52 |
| GT | 6.7 | 7.1 | 11 |

### March 2026

The single largest RTT contributor is **AS23520**, adding a mean of **16.2 ms** per traceroute (19.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS23520](https://asrank.caida.org/asns/23520) | 16.2 | 17.1 | 19.6% | 1,361 |
| [AS174](https://asrank.caida.org/asns/174) | 73.4 | 59.9 | 98.6% | 1,265 |
| [AS32098](https://asrank.caida.org/asns/32098) | 53.3 | 31.8 | 51.8% | 1,085 |
| [AS10269](https://asrank.caida.org/asns/10269) | 40.7 | 1.3 | 77.3% | 853 |
| [AS1299](https://asrank.caida.org/asns/1299) | 49.2 | 41.9 | 44.4% | 335 |
| [AS6939](https://asrank.caida.org/asns/6939) | 4.2 | 3.2 | 3.7% | 282 |
| [AS265539](https://asrank.caida.org/asns/265539) | 1.1 | 1.1 | 1.6% | 127 |
| [AS3257](https://asrank.caida.org/asns/3257) | 20.1 | 16.7 | 24.0% | 54 |
| [AS52468](https://asrank.caida.org/asns/52468) | 2.3 | 1.4 | 2.8% | 25 |
| [AS6453](https://asrank.caida.org/asns/6453) | 14.1 | 16.4 | 12.5% | 17 |

By country, **US** contributes the most to RTT with a mean of 8.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.0 | 2.0 | 18,516 |
| MX | 4.9 | 1.4 | 8,738 |
| BZ | 29.3 | 0.7 | 1,186 |
| HN | 1.0 | 0.8 | 424 |
| CL | 0.6 | 0.0 | 286 |
| NL | 1.6 | 0.0 | 103 |
| GT | 2.3 | 1.4 | 25 |
| ES | 2.6 | 2.6 | 2 |

### April 2026

The single largest RTT contributor is **AS174**, adding a mean of **69.4 ms** per traceroute (87.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 69.4 | 55.7 | 87.7% | 1,540 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.6 | 16.7 | 18.5% | 1,513 |
| [AS32098](https://asrank.caida.org/asns/32098) | 83.8 | 42.4 | 89.3% | 872 |
| [AS10269](https://asrank.caida.org/asns/10269) | 55.0 | 1.3 | 74.7% | 617 |
| [AS1299](https://asrank.caida.org/asns/1299) | 46.0 | 36.7 | 60.1% | 209 |
| [AS6939](https://asrank.caida.org/asns/6939) | 0.7 | 0.0 | 0.8% | 198 |
| [AS6453](https://asrank.caida.org/asns/6453) | 3.9 | 0.5 | 4.6% | 97 |
| [AS3257](https://asrank.caida.org/asns/3257) | 18.9 | 19.1 | 33.8% | 14 |
| [AS13999](https://asrank.caida.org/asns/13999) | 0.9 | 0.6 | 1.0% | 14 |
| [AS263824](https://asrank.caida.org/asns/263824) | 0.3 | 0.1 | 0.3% | 8 |

By country, **US** contributes the most to RTT with a mean of 8.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.9 | 4.4 | 17,004 |
| MX | 5.9 | 1.6 | 10,239 |
| BZ | 35.4 | 0.8 | 958 |
| CL | 0.4 | 0.0 | 240 |
| HN | 1.0 | 1.2 | 8 |
| ES | 4.8 | 4.9 | 8 |

### May 2026

The single largest RTT contributor is **AS174**, adding a mean of **74.0 ms** per traceroute (92.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 74.0 | 60.0 | 92.7% | 1,981 |
| [AS23520](https://asrank.caida.org/asns/23520) | 13.9 | 16.7 | 20.3% | 1,174 |
| [AS32098](https://asrank.caida.org/asns/32098) | 66.5 | 38.9 | 72.2% | 1,123 |
| [AS10269](https://asrank.caida.org/asns/10269) | 15.5 | 1.4 | 68.3% | 444 |
| [AS1299](https://asrank.caida.org/asns/1299) | 42.2 | 35.1 | 61.8% | 196 |
| [AS6939](https://asrank.caida.org/asns/6939) | 0.1 | 0.0 | 0.1% | 141 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.6 | 1.4 | 16.7% | 60 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.8 | 0.6 | 3.3% | 34 |
| [AS12956](https://asrank.caida.org/asns/12956) | 24.3 | 24.5 | 30.2% | 33 |
| [AS13999](https://asrank.caida.org/asns/13999) | 1.2 | 0.6 | 1.1% | 26 |

By country, **US** contributes the most to RTT with a mean of 10.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 10.4 | 6.8 | 17,795 |
| MX | 4.7 | 1.7 | 13,506 |
| BZ | 10.0 | 0.7 | 692 |
| CL | 0.6 | 0.0 | 128 |
| ES | 3.2 | 2.7 | 31 |
| HN | 1.2 | 1.2 | 2 |
| GT | 6.5 | 6.5 | 2 |

### June 2026

The single largest RTT contributor is **AS174**, adding a mean of **77.5 ms** per traceroute (98.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 77.5 | 67.3 | 98.1% | 1,372 |
| [AS23520](https://asrank.caida.org/asns/23520) | 15.1 | 16.9 | 21.0% | 917 |
| [AS32098](https://asrank.caida.org/asns/32098) | 42.5 | 38.7 | 44.1% | 906 |
| [AS10269](https://asrank.caida.org/asns/10269) | 47.8 | 1.1 | 53.5% | 401 |
| [AS1299](https://asrank.caida.org/asns/1299) | 45.1 | 36.6 | 66.8% | 133 |
| [AS6939](https://asrank.caida.org/asns/6939) | 6.8 | 0.0 | 5.5% | 118 |
| [AS134176](https://asrank.caida.org/asns/134176) | 1.7 | 0.5 | 1.2% | 33 |
| [AS3257](https://asrank.caida.org/asns/3257) | 1.0 | 0.4 | 4.2% | 19 |
| [AS6830](https://asrank.caida.org/asns/6830) | 3.7 | 1.3 | 16.9% | 19 |
| [AS6461](https://asrank.caida.org/asns/6461) | 2.3 | 0.9 | 9.3% | 15 |

By country, **US** contributes the most to RTT with a mean of 9.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.9 | 7.0 | 12,155 |
| MX | 4.5 | 1.8 | 9,704 |
| BZ | 28.7 | 0.4 | 668 |
| CL | 1.7 | 0.0 | 135 |
| HN | 0.7 | 0.0 | 113 |
| SV | 1.8 | 1.2 | 92 |
| SE | 18.8 | 24.7 | 47 |
| SG | 7.8 | 0.9 | 17 |

### July 2026

The single largest RTT contributor is **AS32098**, adding a mean of **44.7 ms** per traceroute (45.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 44.7 | 3.9 | 45.5% | 763 |
| [AS174](https://asrank.caida.org/asns/174) | 83.9 | 69.9 | 111.9% | 739 |
| [AS23520](https://asrank.caida.org/asns/23520) | 16.2 | 17.0 | 18.6% | 543 |
| [AS10269](https://asrank.caida.org/asns/10269) | 14.3 | 0.8 | 14.0% | 324 |
| [AS1299](https://asrank.caida.org/asns/1299) | 38.6 | 35.1 | 33.5% | 94 |
| [AS265539](https://asrank.caida.org/asns/265539) | 1.4 | 1.3 | 2.0% | 94 |
| [AS6939](https://asrank.caida.org/asns/6939) | 20.1 | 21.2 | 15.6% | 90 |
| [AS263824](https://asrank.caida.org/asns/263824) | 894.0 | 488.2 | 1126.3% | 9 |
| [AS2914](https://asrank.caida.org/asns/2914) | 11.5 | 11.4 | 9.0% | 4 |
| [AS52468](https://asrank.caida.org/asns/52468) | 0.1 | 0.0 | 0.0% | 4 |

By country, **US** contributes the most to RTT with a mean of 9.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 9.8 | 6.8 | 6,529 |
| MX | 7.0 | 1.6 | 5,915 |
| BZ | 20.5 | 0.5 | 621 |
| SG | 8.6 | 1.6 | 467 |
| HN | 2.9 | 0.0 | 152 |
| CL | 3.4 | 0.0 | 89 |
| SV | 1.1 | 1.1 | 85 |
| SE | 23.4 | 25.7 | 17 |

### August 2026

The single largest RTT contributor is **AS174**, adding a mean of **66.1 ms** per traceroute (89.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 66.1 | 52.9 | 89.2% | 870 |
| [AS32098](https://asrank.caida.org/asns/32098) | 31.5 | 8.5 | 29.1% | 800 |
| [AS23520](https://asrank.caida.org/asns/23520) | 18.6 | 16.7 | 21.4% | 727 |
| [AS10269](https://asrank.caida.org/asns/10269) | 12.7 | 1.6 | 15.9% | 654 |
| [AS265539](https://asrank.caida.org/asns/265539) | 15.8 | 17.0 | 36.8% | 526 |
| [AS1299](https://asrank.caida.org/asns/1299) | 47.8 | 40.5 | 40.1% | 238 |
| [AS6939](https://asrank.caida.org/asns/6939) | 11.6 | 10.3 | 9.3% | 185 |
| [AS263824](https://asrank.caida.org/asns/263824) | 520.0 | 0.0 | 699.4% | 120 |
| [AS12956](https://asrank.caida.org/asns/12956) | 52.3 | 49.1 | 64.1% | 77 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.4 | 0.4 | 2.0% | 57 |

By country, **US** contributes the most to RTT with a mean of 8.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.8 | 3.4 | 8,369 |
| MX | 5.3 | 1.4 | 5,673 |
| BZ | 42.9 | 0.8 | 1,656 |
| HN | 21.3 | 17.2 | 196 |
| SG | 5.1 | 7.2 | 114 |
| GT | 17.5 | 18.5 | 74 |
| SV | 19.3 | 16.0 | 56 |
| PA | 33.5 | 34.3 | 12 |

### September 2026

The single largest RTT contributor is **AS32098**, adding a mean of **21.6 ms** per traceroute (22.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS32098](https://asrank.caida.org/asns/32098) | 21.6 | 5.0 | 22.4% | 1,197 |
| [AS174](https://asrank.caida.org/asns/174) | 72.1 | 55.6 | 98.6% | 1,160 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.9 | 16.6 | 20.9% | 853 |
| [AS10269](https://asrank.caida.org/asns/10269) | 15.1 | 1.5 | 21.6% | 619 |
| [AS265539](https://asrank.caida.org/asns/265539) | 12.5 | 16.8 | 22.3% | 388 |
| [AS1299](https://asrank.caida.org/asns/1299) | 18.0 | 1.0 | 18.5% | 277 |
| [AS6939](https://asrank.caida.org/asns/6939) | 5.1 | 0.0 | 4.6% | 224 |
| [AS263824](https://asrank.caida.org/asns/263824) | 427.0 | 0.2 | 478.4% | 141 |
| [AS12956](https://asrank.caida.org/asns/12956) | 40.3 | 48.9 | 53.0% | 67 |
| [AS265826](https://asrank.caida.org/asns/265826) | 1.0 | 0.1 | 1.3% | 66 |

By country, **US** contributes the most to RTT with a mean of 8.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 8.0 | 2.6 | 11,994 |
| MX | 4.6 | 1.5 | 7,735 |
| BZ | 45.9 | 0.5 | 1,525 |
| GT | 10.4 | 12.3 | 80 |
| SV | 7.9 | 1.8 | 24 |
| ES | 1.2 | 0.0 | 24 |
| CL | 1.6 | 0.0 | 19 |
| PA | 25.7 | 32.4 | 16 |

### October 2026

The single largest RTT contributor is **AS174**, adding a mean of **70.2 ms** per traceroute (98.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 70.2 | 68.3 | 98.2% | 1,168 |
| [AS32098](https://asrank.caida.org/asns/32098) | 19.7 | 2.8 | 21.8% | 1,077 |
| [AS23520](https://asrank.caida.org/asns/23520) | 13.8 | 16.8 | 24.9% | 902 |
| [AS10269](https://asrank.caida.org/asns/10269) | 19.8 | 1.1 | 24.2% | 670 |
| [AS265539](https://asrank.caida.org/asns/265539) | 3.6 | 1.5 | 10.3% | 253 |
| [AS1299](https://asrank.caida.org/asns/1299) | 32.4 | 32.8 | 39.2% | 234 |
| [AS6939](https://asrank.caida.org/asns/6939) | 0.5 | 0.0 | 0.6% | 144 |
| [AS263824](https://asrank.caida.org/asns/263824) | 1.2 | 0.2 | 1.6% | 97 |
| [AS3257](https://asrank.caida.org/asns/3257) | 1.6 | 1.2 | 7.4% | 80 |
| [AS265826](https://asrank.caida.org/asns/265826) | 2.5 | 0.0 | 3.3% | 77 |

By country, **US** contributes the most to RTT with a mean of 7.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 7.8 | 2.7 | 12,010 |
| MX | 4.4 | 1.7 | 7,140 |
| BZ | 10.3 | 0.2 | 1,326 |
| CL | 1.1 | 0.1 | 79 |
| GT | 2.1 | 0.0 | 61 |
| ES | 1.4 | 0.0 | 55 |
| SV | 2.7 | 1.8 | 40 |
| PA | 15.3 | 14.9 | 21 |

### November 2026

The single largest RTT contributor is **AS174**, adding a mean of **54.0 ms** per traceroute (76.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS174](https://asrank.caida.org/asns/174) | 54.0 | 52.2 | 76.8% | 949 |
| [AS23520](https://asrank.caida.org/asns/23520) | 14.7 | 16.4 | 24.2% | 906 |
| [AS32098](https://asrank.caida.org/asns/32098) | 21.6 | 3.5 | 25.3% | 885 |
| [AS10269](https://asrank.caida.org/asns/10269) | 11.3 | 1.7 | 16.6% | 739 |
| [AS265539](https://asrank.caida.org/asns/265539) | 14.7 | 16.8 | 42.2% | 611 |
| [AS1299](https://asrank.caida.org/asns/1299) | 19.8 | 28.9 | 30.6% | 303 |
| [AS6939](https://asrank.caida.org/asns/6939) | 3.1 | 3.0 | 3.8% | 179 |
| [AS3257](https://asrank.caida.org/asns/3257) | 1.0 | 1.1 | 4.8% | 125 |
| [AS6461](https://asrank.caida.org/asns/6461) | 0.4 | 0.4 | 1.6% | 120 |
| [AS263824](https://asrank.caida.org/asns/263824) | 56.9 | 0.0 | 80.3% | 91 |

By country, **US** contributes the most to RTT with a mean of 7.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| US | 7.6 | 2.6 | 8,733 |
| MX | 4.8 | 1.4 | 5,536 |
| BZ | 8.3 | 0.7 | 1,820 |
| GT | 43.8 | 21.4 | 120 |
| PA | 32.7 | 33.7 | 13 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| mex01 | 0.0% | 34.7% | +34.7pp |
| mex04 | 0.0% | 65.3% | +65.3pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|

### IXP Crossing

- **January 2025:** 0.0% (0 / 0)
- **February 2025:** 0.0% (0 / 49)

