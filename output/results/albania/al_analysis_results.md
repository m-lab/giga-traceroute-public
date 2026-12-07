# Albania School Traceroute Analysis Results

**Country:** Albania (AL)  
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
| School measurements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,444 | 24,301 | 42,900 | 28,791 | 19,714 | 14,732 | 40,405 | 52,105 | 44,065 |
| …with a usable traceroute | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,444 (100.0%) | 24,301 (100.0%) | 42,900 (100.0%) | 28,791 (100.0%) | 19,714 (100.0%) | 14,732 (100.0%) | 40,405 (100.0%) | 52,105 (100.0%) | 44,065 (100.0%) |
| Total rows | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,444 | 24,301 | 42,900 | 28,791 | 19,714 | 14,732 | 40,405 | 52,105 | 44,065 |
| Unique school IPs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 204 | 1,294 | 2,906 | 3,583 | 2,704 | 2,288 | 5,159 | 5,844 | 5,358 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 | 306 | 526 | 979 | 517 | 936 | 3,330 | 4,207 | 3,636 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1,739 | 0 | 0 | 1 | 0 | 2 | 2 |
| …not run by the Giga Meter app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 167 | 1,427 | 5,152 | 3,458 | 4,932 | 4,776 | 5,543 | 4,849 | 4,428 |
| Date range | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | nan to nan | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

2 school tests (0.0%) in November 2026 are from schools GIGA lists in Albania that geolocation places elsewhere (NL 2). They are counted here.

> **January 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-01, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **February 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-02, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **March 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-03, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **April 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-04, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **May 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-05, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **June 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-06, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **July 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-07, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **August 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-08, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **September 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-09, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **October 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-10, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **November 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-11, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **December 2025 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2025-12, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **January 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-01, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

> **February 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-02, so this period is filtered with the IPs listed through 2026-03. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 104 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 67 | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 72 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ath03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | 7 | 9 | 28 | 27 | 10 | 10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.1% | 0.0% | 0.0% |
| bcn01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| beg01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 56 | 89 | 42 | 52 | 165 | 184 | 111 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.3% | 0.2% | 0.4% | 0.4% | 0.4% | 0.3% |
| ber03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 14 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| chs396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cmh396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 60 | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| den02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| den05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 23 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 17 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 23 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 21 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 25 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| fog202870 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 89 | 196 | 437 | 536 | 414 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 1.3% | 1.1% | 1.0% | 0.9% |
| lax06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 98 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% |
| lga05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 113 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% |
| lga06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 88 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% |
| lga08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 96 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 120 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 82 | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 89 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil09 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 59 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| par05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| prg05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 96 | 424 | 888 | 625 | 304 | 269 | 714 | 937 | 895 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2.2% | 1.7% | 2.1% | 2.2% | 1.5% | 1.8% | 1.8% | 1.8% | 2.0% |
| sof02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 111 | 457 | 909 | 682 | 339 | 248 | 686 | 901 | 843 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2.5% | 1.9% | 2.1% | 2.4% | 1.7% | 1.7% | 1.7% | 1.7% | 1.9% |
| tgd01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4,237 | 23,420 | 39,302 | 27,388 | 18,931 | 13,935 | 38,374 | 49,518 | 41,275 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 95.3% | 96.4% | 91.6% | 95.1% | 96.0% | 94.6% | 95.0% | 95.0% | 93.7% |
| yul03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 258 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yul06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 269 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yul08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 50 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yyz06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| zrh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 483 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 1.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3,790 | 112 | 16,726 | 438 | 20,839 | 581 | 10,567 | 600 | 4,074 | 352 | 2,956 | 291 | 11,846 | 744 | 18,161 | 834 | 16,613 | 764 |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 32 | 7 | 775 | 77 | 2,885 | 295 | 3,803 | 410 | 3,515 | 376 | 2,230 | 263 | 5,138 | 476 | 6,113 | 535 | 4,670 | 469 |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union SH. P. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 848 | 63 | 2,140 | 146 | 1,769 | 174 | 964 | 134 | 439 | 94 | 2,245 | 168 | 2,972 | 178 | 2,411 | 177 |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 662 | 100 | 735 | 96 | 348 | 76 | 692 | 293 | 2,434 | 861 | 2,966 | 957 | 2,512 | 779 |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 84 | 23 | 364 | 96 | 1,376 | 304 | 1,537 | 423 | 1,405 | 349 | 1,050 | 214 | 2,371 | 477 | 2,687 | 530 | 1,938 | 437 |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 117 | 3 | 1,306 | 51 | 2,649 | 99 | 1,252 | 52 | 1,414 | 69 | 897 | 76 | 1,572 | 123 | 1,609 | 98 | 1,202 | 93 |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 169 | 13 | 631 | 74 | 1,484 | 153 | 1,030 | 191 | 1,728 | 231 | 1,601 | 224 | 1,963 | 240 | 1,732 | 233 | 1,563 | 217 |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 188 | 59 | 781 | 203 | 1,041 | 305 | 982 | 239 | 598 | 143 | 1,573 | 409 | 1,737 | 441 | 1,411 | 420 |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 144 | 29 | 880 | 175 | 1,418 | 241 | 943 | 292 | 702 | 198 | 373 | 102 | 1,054 | 257 | 1,200 | 322 | 1,167 | 336 |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | 5 | 142 | 19 | -- | -- | -- | -- | 244 | 23 | 816 | 206 | 1,325 | 270 | 1,112 | 376 |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 812 | 36 | 1,323 | 65 | 402 | 40 | -- | -- | -- | -- | 406 | 42 | 777 | 55 | 740 | 46 |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 390 | 37 | 939 | 69 | 443 | 90 | -- | -- | 252 | 30 | 873 | 39 | 1,138 | 38 | 892 | 40 |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1,080 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 179 | 12 | 521 | 29 | 607 | 31 | 385 | 28 | 306 | 21 | 779 | 38 | 1,058 | 39 | 749 | 36 |
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 55 | 10 | 290 | 50 | 509 | 92 | 439 | 79 | 157 | 40 | 822 | 105 | 860 | 114 | 651 | 95 |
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


| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 0 | 0 | 0 |
| AS-city | 0 | 0 | 0 |
- IXP nodes in AS-city graph: **0**

### March 2026

The AS-level graph for this period contains 21 autonomous systems connected by 30 observed edges, built from 4,424 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 30 | 4,424 |
| AS-city | 117 | 175 | 4,444 |
- IXP nodes in AS-city graph: **0**

### April 2026

The AS-level graph for this period contains 49 autonomous systems connected by 85 observed edges, built from 24,071 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
No IXP nodes were detected in the AS-city graph for this period, which may indicate that school traffic does not pass through recognisable exchange points or that geolocation data is limited.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 49 | 85 | 24,071 |
| AS-city | 168 | 274 | 24,123 |
- IXP nodes in AS-city graph: **0**

### May 2026

The AS-level graph for this period contains 77 autonomous systems connected by 157 observed edges, built from 41,607 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 320 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 77 | 157 | 41,607 |
| AS-city | 320 | 593 | 42,769 |
- IXP nodes in AS-city graph: **4**

### June 2026

The AS-level graph for this period contains 61 autonomous systems connected by 147 observed edges, built from 27,415 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 245 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 61 | 147 | 27,415 |
| AS-city | 245 | 531 | 28,791 |
- IXP nodes in AS-city graph: **1**

### July 2026

The AS-level graph for this period contains 61 autonomous systems connected by 154 observed edges, built from 18,595 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 458 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 61 | 154 | 18,595 |
| AS-city | 458 | 915 | 18,956 |
- IXP nodes in AS-city graph: **2**

### August 2026

The AS-level graph for this period contains 71 autonomous systems connected by 159 observed edges, built from 14,405 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 375 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 71 | 159 | 14,405 |
| AS-city | 375 | 709 | 14,441 |
- IXP nodes in AS-city graph: **4**

### September 2026

The AS-level graph for this period contains 77 autonomous systems connected by 216 observed edges, built from 39,049 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 391 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 77 | 216 | 39,049 |
| AS-city | 391 | 970 | 39,131 |
- IXP nodes in AS-city graph: **4**

### October 2026

The AS-level graph for this period contains 84 autonomous systems connected by 231 observed edges, built from 49,752 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 437 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 84 | 231 | 49,752 |
| AS-city | 437 | 1,014 | 49,881 |
- IXP nodes in AS-city graph: **4**

### November 2026

The AS-level graph for this period contains 83 autonomous systems connected by 219 observed edges, built from 43,505 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 493 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 83 | 219 | 43,505 |
| AS-city | 493 | 989 | 43,541 |
- IXP nodes in AS-city graph: **5**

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

| Metric | Overall |
|---|---|
| **IP Hops** | -- |
| **AS Path Length** | -- |
| **Geographic Distance (km)** | -- |
| **Countries Traversed** | -- |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **13.9 IP hops** and cross **3.7 autonomous systems** on average. The mean geographic path distance is 2,647 km (median 1,571 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.9 / 13.0 | 13.9 / 13.0 |
| **AS Path Length** | 3.7 / 4.0 | 3.7 / 4.0 |
| **Geographic Distance (km)** | 2646.8 / 1571.3 | 2646.8 / 1571.3 |
| **Countries Traversed** | 5.0 / 4.0 | 5.0 / 4.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **12.4 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 1,661 km (median 1,283 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.4 / 13.0 | 12.4 / 13.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 1661.4 / 1283.3 | 1661.4 / 1283.3 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **11.8 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 1,864 km (median 1,393 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.8 / 13.0 | 11.8 / 13.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 1863.6 / 1392.6 | 1863.6 / 1392.6 |
| **Countries Traversed** | 4.0 / 4.0 | 4.0 / 4.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **11.8 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 1,588 km (median 1,284 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.8 / 12.0 | 11.8 / 12.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 1588.0 / 1283.7 | 1588.0 / 1283.7 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **11.5 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 1,534 km (median 1,284 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.5 / 12.0 | 11.5 / 12.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 1533.6 / 1283.7 | 1533.6 / 1283.7 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **12.3 IP hops** and cross **3.9 autonomous systems** on average. The mean geographic path distance is 1,564 km (median 1,361 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.3 / 13.0 | 12.3 / 13.0 |
| **AS Path Length** | 3.9 / 4.0 | 3.9 / 4.0 |
| **Geographic Distance (km)** | 1564.0 / 1360.5 | 1564.0 / 1360.5 |
| **Countries Traversed** | 4.2 / 4.0 | 4.2 / 4.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **12.0 IP hops** and cross **3.7 autonomous systems** on average. The mean geographic path distance is 1,711 km (median 1,330 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.0 / 13.0 | 12.0 / 13.0 |
| **AS Path Length** | 3.7 / 4.0 | 3.7 / 4.0 |
| **Geographic Distance (km)** | 1710.6 / 1330.4 | 1710.6 / 1330.4 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **11.9 IP hops** and cross **3.6 autonomous systems** on average. The mean geographic path distance is 1,570 km (median 1,312 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.9 / 12.0 | 11.9 / 12.0 |
| **AS Path Length** | 3.6 / 4.0 | 3.6 / 4.0 |
| **Geographic Distance (km)** | 1570.3 / 1311.7 | 1570.3 / 1311.7 |
| **Countries Traversed** | 4.1 / 4.0 | 4.1 / 4.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **12.5 IP hops** and cross **3.9 autonomous systems** on average. The mean geographic path distance is 1,846 km (median 1,330 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.5 / 13.0 | 12.5 / 13.0 |
| **AS Path Length** | 3.9 / 4.0 | 3.9 / 4.0 |
| **Geographic Distance (km)** | 1845.9 / 1330.2 | 1845.9 / 1330.2 |
| **Countries Traversed** | 4.2 / 4.0 | 4.2 / 4.0 |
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

**Overall:** 0.0% of tests cross at least one IXP (0 / 0)


### March 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 4,444 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 4,444)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| sof01 | 0.0% | 0.00 | 96 |
| sof02 | 0.0% | 0.00 | 111 |
| tgd01 | 0.0% | 0.00 | 4,237 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 169 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 117 | -- |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 3,790 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 39 | -- |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 32 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 22 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 84 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 144 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 25 | -- |
| [AS215773](https://asrank.caida.org/asns/215773) | TX RX SHPK | 0.0% | 22 | -- |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 0 / 24,301 = 0.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.0% of tests cross at least one IXP (0 / 24,301)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| sof01 | 0.0% | 0.00 | 424 |
| sof02 | 0.0% | 0.00 | 457 |
| tgd01 | 0.0% | 0.00 | 23,420 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 3 | -- |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 631 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 1,306 | -- |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 16,726 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 107 | -- |
| [AS39611](https://asrank.caida.org/asns/39611) | VIVO Communications Sh p k | 0.0% | 10 | -- |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 775 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 93 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 364 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 880 | -- |
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 0.0% | 55 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 188 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 4 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 107 | -- |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 848 | -- |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 0.0% | 109 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 390 | -- |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | 0.0% | 812 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 71 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 1 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 76 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 79 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 89 | -- |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 0.0% | 2 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 179 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 240 | -- |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | 0.0% | 15 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 40 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 44 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 7 | -- |
| [AS215773](https://asrank.caida.org/asns/215773) | TX RX SHPK | 0.0% | 14 | -- |
| [AS215910](https://asrank.caida.org/asns/215910) | Edma Net SHPK | 0.0% | 22 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 12 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 2 | -- |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 92 / 42,900 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (92 / 42,900)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 104 |
| ams11 | 0.0% | 0.00 | 4 |
| ams15830 | 100.0% | 1.00 | 67 |
| ams396982 | 0.0% | 0.00 | 72 |
| ath03 | 0.0% | 0.00 | 6 |
| beg01 | 44.6% | 0.54 | 56 |
| chs396982 | 0.0% | 0.00 | 1 |
| cmh396982 | 0.0% | 0.00 | 60 |
| mia02 | 0.0% | 0.00 | 120 |
| mia04 | 0.0% | 0.00 | 82 |
| mia05 | 0.0% | 0.00 | 89 |
| mil05 | 0.0% | 0.00 | 6 |
| mil06 | 0.0% | 0.00 | 6 |
| mil07 | 0.0% | 0.00 | 5 |
| mil09 | 0.0% | 0.00 | 2 |
| oma02 | 0.0% | 0.00 | 1 |
| oma396982 | 0.0% | 0.00 | 59 |
| sof01 | 0.0% | 0.00 | 888 |
| sof02 | 0.0% | 0.00 | 909 |
| tgd01 | 0.0% | 0.00 | 39,302 |
| yul03 | 0.0% | 0.00 | 258 |
| yul06 | 0.0% | 0.00 | 269 |
| yul08 | 0.0% | 0.00 | 50 |
| yyz06 | 0.0% | 0.00 | 1 |
| zrh02 | 0.0% | 0.00 | 483 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 27.1% | 247 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (17.0%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (10.1%) |
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 5.9% | 290 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.9%) |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 1.9% | 157 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.9%) |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.6% | 781 | [VIX](https://www.peeringdb.com/search?q=VIX) (0.6%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.6%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 1,080 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 12 | -- |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,484 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 2,649 | -- |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 20,839 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 175 | -- |
| [AS39611](https://asrank.caida.org/asns/39611) | VIVO Communications Sh p k | 0.0% | 19 | -- |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 2,885 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 105 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 1,376 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 1,418 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 25 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 156 | -- |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 2,140 | -- |
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 0.0% | 126 | -- |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 0.0% | 214 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 939 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 12 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 10 | -- |
| [AS204894](https://asrank.caida.org/asns/204894) | Extreme Live Gaming Ltd | 0.0% | 10 | -- |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | 0.0% | 1,323 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 127 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 17 | -- |
| [AS206088](https://asrank.caida.org/asns/206088) | Myrteza Qarri trading as Shqiponja. | 0.0% | 7 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 282 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 311 | -- |
| [AS208172](https://asrank.caida.org/asns/208172) | Proton AG | 0.0% | 412 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 466 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 662 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 521 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 624 | -- |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | 0.0% | 142 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 19 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 5 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 171 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 96 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 122 | -- |
| [AS215773](https://asrank.caida.org/asns/215773) | TX RX SHPK | 0.0% | 63 | -- |
| [AS215910](https://asrank.caida.org/asns/215910) | Edma Net SHPK | 0.0% | 235 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 24 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 122 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 42 | NL | ams15830 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 25 | NL | ams15830 |
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 25 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 5 | AT | beg01 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 41 / 28,791 = 0.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.1% of tests cross at least one IXP (41 / 28,791)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 7 |
| beg01 | 46.1% | 0.46 | 89 |
| sof01 | 0.0% | 0.00 | 625 |
| sof02 | 0.0% | 0.00 | 682 |
| tgd01 | 0.0% | 0.00 | 27,388 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 5.1% | 509 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.1%) |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 3.7% | 402 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 10 | -- |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,030 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 1,252 | -- |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 10,567 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 31 | -- |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 3,803 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 146 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 1,537 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 943 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 1,041 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 44 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 107 | -- |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 1,769 | -- |
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 0.0% | 43 | -- |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 0.0% | 316 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 443 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 45 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 63 | -- |
| [AS204816](https://asrank.caida.org/asns/204816) | John Hadrill | 0.0% | 24 | -- |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | 0.0% | 402 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 70 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 41 | -- |
| [AS206088](https://asrank.caida.org/asns/206088) | Myrteza Qarri trading as Shqiponja. | 0.0% | 14 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 379 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 278 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 638 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 735 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 607 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 504 | -- |
| [AS211147](https://asrank.caida.org/asns/211147) | INTERFIBER Sh.p.k | 0.0% | 37 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 38 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 6 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 122 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 157 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 414 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 40 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 184 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 41 | RS | beg01 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 26 / 19,714 = 0.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.1% of tests cross at least one IXP (26 / 19,714)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 9 |
| beg01 | 38.1% | 0.38 | 42 |
| fog202870 | 11.2% | 0.11 | 89 |
| sof01 | 0.0% | 0.00 | 304 |
| sof02 | 0.0% | 0.00 | 339 |
| tgd01 | 0.0% | 0.00 | 18,931 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 2.5% | 439 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.5%) |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 2.5% | 202 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.5%) |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 2.0% | 491 | [Milan Internet Exchange](https://www.peeringdb.com/search?q=Milan%20Internet%20Exchange) (2.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 3 | -- |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,728 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 1,414 | -- |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 4,074 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 84 | -- |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 3,515 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 172 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 1,405 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 702 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 982 | -- |
| [AS60304](https://asrank.caida.org/asns/60304) | Starnet Sh.p.k. | 0.0% | 11 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 85 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 157 | -- |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 964 | -- |
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 0.0% | 90 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 37 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 11 | -- |
| [AS204816](https://asrank.caida.org/asns/204816) | John Hadrill | 0.0% | 40 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 144 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 67 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 221 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 364 | -- |
| [AS209240](https://asrank.caida.org/asns/209240) | ISA.NET Sh.p.k. | 0.0% | 43 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 460 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 348 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 385 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 372 | -- |
| [AS211147](https://asrank.caida.org/asns/211147) | INTERFIBER Sh.p.k | 0.0% | 47 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 19 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 240 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 82 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 154 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 25 | -- |
| [AS215025](https://asrank.caida.org/asns/215025) | NET.COM SHPK | 0.0% | 14 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 43 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 80 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 16 | RS | beg01 |
| [Milan Internet Exchange](https://www.peeringdb.com/search?q=Milan%20Internet%20Exchange) | 10 | IT | fog202870 |

### August 2026

The low crossing rate ($f_{\text{IXP}} = 23 / 14,732 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (23 / 14,732)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 28 |
| bcn01 | 100.0% | 1.00 | 1 |
| beg01 | 42.3% | 0.44 | 52 |
| fog202870 | 0.0% | 0.00 | 196 |
| lax06 | 0.0% | 0.00 | 1 |
| par05 | 0.0% | 0.00 | 1 |
| prg05 | 0.0% | 0.00 | 1 |
| sof01 | 0.0% | 0.00 | 269 |
| sof02 | 0.0% | 0.00 | 248 |
| tgd01 | 0.0% | 0.00 | 13,935 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 8.3% | 157 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (8.3%) |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 2.9% | 103 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.9%) |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.4% | 241 | [CATNIX](https://www.peeringdb.com/search?q=CATNIX) (0.4%) |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.2% | 2,230 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.2%) |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 2,956 | [VIX](https://www.peeringdb.com/search?q=VIX) (0.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.0%) |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,601 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 897 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 55 | -- |
| [AS39611](https://asrank.caida.org/asns/39611) | VIVO Communications Sh p k | 0.0% | 25 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 86 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 1,050 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 373 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 598 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 21 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 73 | -- |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 439 | -- |
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 0.0% | 59 | -- |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 0.0% | 220 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 252 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 16 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 13 | -- |
| [AS204894](https://asrank.caida.org/asns/204894) | Extreme Live Gaming Ltd | 0.0% | 18 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 38 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 101 | -- |
| [AS205923](https://asrank.caida.org/asns/205923) | Yug-Invest Ltd. | 0.0% | 1 | -- |
| [AS206088](https://asrank.caida.org/asns/206088) | Myrteza Qarri trading as Shqiponja. | 0.0% | 10 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 142 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 231 | -- |
| [AS209240](https://asrank.caida.org/asns/209240) | ISA.NET Sh.p.k. | 0.0% | 49 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 347 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 692 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 306 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 318 | -- |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | 0.0% | 244 | -- |
| [AS211147](https://asrank.caida.org/asns/211147) | INTERFIBER Sh.p.k | 0.0% | 87 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 73 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 56 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 80 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 39 | -- |
| [AS212766](https://asrank.caida.org/asns/212766) | NetSysCom sh.p.k | 0.0% | 17 | -- |
| [AS215025](https://asrank.caida.org/asns/215025) | NET.COM SHPK | 0.0% | 5 | -- |
| [AS215910](https://asrank.caida.org/asns/215910) | Edma Net SHPK | 0.0% | 62 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 49 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 273 | -- |
| [AS216325](https://asrank.caida.org/asns/216325) | NETWORKALBANIA Sh.p.k | 0.0% | 29 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 17 | RS | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 5 | BG | beg01 |
| [CATNIX](https://www.peeringdb.com/search?q=CATNIX) | 1 | ES | bcn01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1 | AT | beg01 |

### September 2026

The low crossing rate ($f_{\text{IXP}} = 107 / 40,405 = 0.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.3% of tests cross at least one IXP (107 / 40,405)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams15830 | 0.0% | 0.00 | 2 |
| ath03 | 0.0% | 0.00 | 27 |
| beg01 | 52.7% | 0.66 | 165 |
| fog202870 | 4.6% | 0.05 | 437 |
| sof01 | 0.0% | 0.00 | 714 |
| sof02 | 0.0% | 0.00 | 686 |
| tgd01 | 0.0% | 0.00 | 38,374 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 6.2% | 822 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (6.2%) |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 4.3% | 370 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (4.3%) |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 2.8% | 467 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.8%) |
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 2.1% | 96 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (2.1%) |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.2% | 11,846 | [VIX](https://www.peeringdb.com/search?q=VIX) (0.2%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.2%) |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.1% | 2,245 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (0.1%) |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 5,138 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.0%) |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,963 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 1,572 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 50 | -- |
| [AS39611](https://asrank.caida.org/asns/39611) | VIVO Communications Sh p k | 0.0% | 162 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 184 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 2,371 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 1,054 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 1,573 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 61 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 209 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 873 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 53 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 92 | -- |
| [AS202558](https://asrank.caida.org/asns/202558) | Marian Cristi Scumpu trading as Fa. | 0.0% | 2 | -- |
| [AS204816](https://asrank.caida.org/asns/204816) | John Hadrill | 0.0% | 12 | -- |
| [AS204894](https://asrank.caida.org/asns/204894) | Extreme Live Gaming Ltd | 0.0% | 86 | -- |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | 0.0% | 406 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 132 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 86 | -- |
| [AS205923](https://asrank.caida.org/asns/205923) | Yug-Invest Ltd. | 0.0% | 17 | -- |
| [AS206088](https://asrank.caida.org/asns/206088) | Myrteza Qarri trading as Shqiponja. | 0.0% | 23 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 409 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 346 | -- |
| [AS209240](https://asrank.caida.org/asns/209240) | ISA.NET Sh.p.k. | 0.0% | 98 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 774 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 2,434 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 779 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 835 | -- |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | 0.0% | 816 | -- |
| [AS211147](https://asrank.caida.org/asns/211147) | INTERFIBER Sh.p.k | 0.0% | 54 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 128 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 149 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 73 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 285 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 175 | -- |
| [AS215773](https://asrank.caida.org/asns/215773) | TX RX SHPK | 0.0% | 171 | -- |
| [AS215910](https://asrank.caida.org/asns/215910) | Edma Net SHPK | 0.0% | 338 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 39 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 509 | -- |
| [AS216325](https://asrank.caida.org/asns/216325) | NETWORKALBANIA Sh.p.k | 0.0% | 28 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 86 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 22 | AT | beg01 |
| [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) | 20 | AL, IT | fog202870 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 1 | BG | beg01 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 97 / 52,105 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (97 / 52,105)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 10 |
| beg01 | 44.0% | 0.48 | 184 |
| ber03 | 0.0% | 0.00 | 14 |
| dfw02 | 0.0% | 0.00 | 3 |
| dfw08 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 1 |
| fog202870 | 3.0% | 0.03 | 536 |
| sof01 | 0.0% | 0.00 | 937 |
| sof02 | 0.0% | 0.00 | 901 |
| tgd01 | 0.0% | 0.00 | 49,518 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 5.7% | 476 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.7%) |
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 5.0% | 860 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.0%) |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 2.5% | 486 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (2.5%) |
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 1.9% | 156 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (1.9%) |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.0% | 6,113 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.0%) |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.0% | 18,161 | [VIX](https://www.peeringdb.com/search?q=VIX) (0.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.0%) |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 2,972 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (0.0%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 27 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 12 | -- |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,732 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 1,609 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 25 | -- |
| [AS39611](https://asrank.caida.org/asns/39611) | VIVO Communications Sh p k | 0.0% | 303 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 133 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 2,687 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 1,200 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 1,737 | -- |
| [AS57961](https://asrank.caida.org/asns/57961) | Qendra Nderuniversitare e Sherbime. | 0.0% | 2 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 68 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 241 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 1,138 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 61 | -- |
| [AS202080](https://asrank.caida.org/asns/202080) | RNC ltd | 0.0% | 65 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 88 | -- |
| [AS202558](https://asrank.caida.org/asns/202558) | Marian Cristi Scumpu trading as Fa. | 0.0% | 4 | -- |
| [AS204816](https://asrank.caida.org/asns/204816) | John Hadrill | 0.0% | 24 | -- |
| [AS204894](https://asrank.caida.org/asns/204894) | Extreme Live Gaming Ltd | 0.0% | 96 | -- |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | 0.0% | 777 | -- |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.0% | 261 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 78 | -- |
| [AS205923](https://asrank.caida.org/asns/205923) | Yug-Invest Ltd. | 0.0% | 2 | -- |
| [AS206088](https://asrank.caida.org/asns/206088) | Myrteza Qarri trading as Shqiponja. | 0.0% | 7 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 507 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 392 | -- |
| [AS209240](https://asrank.caida.org/asns/209240) | ISA.NET Sh.p.k. | 0.0% | 84 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 716 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 2,966 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 1,058 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 686 | -- |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | 0.0% | 1,325 | -- |
| [AS211147](https://asrank.caida.org/asns/211147) | INTERFIBER Sh.p.k | 0.0% | 57 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 122 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 123 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 135 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 222 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 549 | -- |
| [AS212752](https://asrank.caida.org/asns/212752) | Business Strategic Solution SHPK | 0.0% | 27 | -- |
| [AS212766](https://asrank.caida.org/asns/212766) | NetSysCom sh.p.k | 0.0% | 19 | -- |
| [AS215773](https://asrank.caida.org/asns/215773) | TX RX SHPK | 0.0% | 198 | -- |
| [AS215910](https://asrank.caida.org/asns/215910) | Edma Net SHPK | 0.0% | 468 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 36 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 610 | -- |
| [AS216325](https://asrank.caida.org/asns/216325) | NETWORKALBANIA Sh.p.k | 0.0% | 204 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 78 | RS | beg01 |
| [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) | 16 | AL, IT | fog202870 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 8 | AT | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 3 | BG | beg01 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 71 / 44,065 = 0.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 0.2% of tests cross at least one IXP (71 / 44,065)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 10 |
| beg01 | 52.3% | 0.62 | 111 |
| cmh396982 | 0.0% | 0.00 | 1 |
| den02 | 0.0% | 0.00 | 1 |
| den05 | 0.0% | 0.00 | 1 |
| dfw02 | 0.0% | 0.00 | 23 |
| dfw03 | 0.0% | 0.00 | 17 |
| dfw08 | 0.0% | 0.00 | 23 |
| dfw15830 | 0.0% | 0.00 | 21 |
| dfw396982 | 0.0% | 0.00 | 25 |
| fog202870 | 2.7% | 0.03 | 414 |
| lga04 | 0.0% | 0.00 | 98 |
| lga05 | 0.0% | 0.00 | 113 |
| lga06 | 0.0% | 0.00 | 88 |
| lga08 | 0.0% | 0.00 | 96 |
| mia04 | 0.0% | 0.00 | 3 |
| oma03 | 0.0% | 0.00 | 7 |
| sof01 | 0.2% | 0.00 | 895 |
| sof02 | 0.0% | 0.00 | 843 |
| tgd01 | 0.0% | 0.00 | 41,275 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS198890](https://asrank.caida.org/asns/198890) | Netway Broadband LTD | 5.1% | 78 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (5.1%) |
| [AS57070](https://asrank.caida.org/asns/57070) | ITCOM Shpk | 4.5% | 651 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.5%) |
| [AS209302](https://asrank.caida.org/asns/209302) | Bujar Shimaj | 3.2% | 410 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.2%) |
| [AS199276](https://asrank.caida.org/asns/199276) | Tele.Co.Albania SHPK | 1.7% | 405 | [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) (1.7%) |
| [AS205244](https://asrank.caida.org/asns/205244) | Artur Imeraj trading as FIRST.COM | 0.8% | 250 | [ANIX](https://www.peeringdb.com/search?q=ANIX) (0.8%) |
| [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | 0.1% | 4,670 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.1%) |
| [AS35047](https://asrank.caida.org/asns/35047) | Abissnet sh.a. | 0.1% | 16,613 | [VIX](https://www.peeringdb.com/search?q=VIX) (0.1%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.1%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 1 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 3 | -- |
| [AS21183](https://asrank.caida.org/asns/21183) | ABCOM Shpk | 0.0% | 1,563 | -- |
| [AS29238](https://asrank.caida.org/asns/29238) | Nisatel LTD | 0.0% | 1,202 | -- |
| [AS35444](https://asrank.caida.org/asns/35444) | ADA Holding - ADA AIR sh.p.k. | 0.0% | 37 | -- |
| [AS39611](https://asrank.caida.org/asns/39611) | VIVO Communications Sh p k | 0.0% | 184 | -- |
| [AS47394](https://asrank.caida.org/asns/47394) | Albanian Satellite Communications . | 0.0% | 96 | -- |
| [AS50616](https://asrank.caida.org/asns/50616) | Telekom Albania SH.A | 0.0% | 1,938 | -- |
| [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | 0.0% | 1,167 | -- |
| [AS57388](https://asrank.caida.org/asns/57388) | I.B.C shpk | 0.0% | 1,411 | -- |
| [AS60352](https://asrank.caida.org/asns/60352) | S E L C O M SHPK | 0.0% | 55 | -- |
| [AS60471](https://asrank.caida.org/asns/60471) | Mobitel Communication Sh.p.k | 0.0% | 138 | -- |
| [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications Union . | 0.0% | 2,411 | -- |
| [AS201249](https://asrank.caida.org/asns/201249) | IPRO Sh.p.k. | 0.0% | 892 | -- |
| [AS201967](https://asrank.caida.org/asns/201967) | AXA technology services | 0.0% | 50 | -- |
| [AS202080](https://asrank.caida.org/asns/202080) | RNC ltd | 0.0% | 36 | -- |
| [AS202433](https://asrank.caida.org/asns/202433) | Acenet sh.p.k. | 0.0% | 83 | -- |
| [AS202558](https://asrank.caida.org/asns/202558) | Marian Cristi Scumpu trading as Fa. | 0.0% | 7 | -- |
| [AS204816](https://asrank.caida.org/asns/204816) | John Hadrill | 0.0% | 2 | -- |
| [AS204894](https://asrank.caida.org/asns/204894) | Extreme Live Gaming Ltd | 0.0% | 75 | -- |
| [AS205110](https://asrank.caida.org/asns/205110) | NEXT-TV SHPK | 0.0% | 740 | -- |
| [AS205278](https://asrank.caida.org/asns/205278) | Meshnet ltd. | 0.0% | 65 | -- |
| [AS206088](https://asrank.caida.org/asns/206088) | Myrteza Qarri trading as Shqiponja. | 0.0% | 6 | -- |
| [AS207502](https://asrank.caida.org/asns/207502) | SPEED LINE SHPK | 0.0% | 425 | -- |
| [AS207876](https://asrank.caida.org/asns/207876) | Roland Delia trading as NEWAVE | 0.0% | 266 | -- |
| [AS209240](https://asrank.caida.org/asns/209240) | ISA.NET Sh.p.k. | 0.0% | 65 | -- |
| [AS209277](https://asrank.caida.org/asns/209277) | APT CABLE SHPK | 0.0% | 582 | -- |
| [AS209442](https://asrank.caida.org/asns/209442) | FASTNET ALBANIA Sh.p.k | 0.0% | 2,512 | -- |
| [AS209839](https://asrank.caida.org/asns/209839) | Luva Group Sh.p.k. | 0.0% | 749 | -- |
| [AS210003](https://asrank.caida.org/asns/210003) | SKY ELBASAN sh.p.k | 0.0% | 624 | -- |
| [AS210125](https://asrank.caida.org/asns/210125) | PRIAM NET Sh.p.k. | 0.0% | 1,112 | -- |
| [AS211147](https://asrank.caida.org/asns/211147) | INTERFIBER Sh.p.k | 0.0% | 49 | -- |
| [AS211210](https://asrank.caida.org/asns/211210) | KORABI-NET SHPK | 0.0% | 127 | -- |
| [AS211356](https://asrank.caida.org/asns/211356) | MyTv-Alb SH.P.K. | 0.0% | 135 | -- |
| [AS211385](https://asrank.caida.org/asns/211385) | NEXT-TV SHPK | 0.0% | 102 | -- |
| [AS211458](https://asrank.caida.org/asns/211458) | IH-NETWORK SHPK | 0.0% | 167 | -- |
| [AS212637](https://asrank.caida.org/asns/212637) | LightNet Sh.p.k. | 0.0% | 430 | -- |
| [AS212752](https://asrank.caida.org/asns/212752) | Business Strategic Solution SHPK | 0.0% | 23 | -- |
| [AS215773](https://asrank.caida.org/asns/215773) | TX RX SHPK | 0.0% | 115 | -- |
| [AS215883](https://asrank.caida.org/asns/215883) | FastLink SHPK | 0.0% | 8 | -- |
| [AS215910](https://asrank.caida.org/asns/215910) | Edma Net SHPK | 0.0% | 566 | -- |
| [AS216046](https://asrank.caida.org/asns/216046) | Tele.Co.Albania SHPK | 0.0% | 16 | -- |
| [AS216312](https://asrank.caida.org/asns/216312) | Gezim Cerri | 0.0% | 526 | -- |
| [AS216325](https://asrank.caida.org/asns/216325) | NETWORKALBANIA Sh.p.k | 0.0% | 227 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 53 | RS | beg01 |
| [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) | 11 | IT | fog202870 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 11 | AT | beg01 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 5 | BG | beg01 |
| [ANIX](https://www.peeringdb.com/search?q=ANIX) | 2 | AL | sof01 |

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


### March 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 95.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 95.3% **DOMINANT** | 4,237 |
| RS | 61.7% **DOMINANT** | 2,743 |
| IT | 38.3% | 1,704 |
| AT | 37.5% | 1,666 |
| DE | 34.5% | 1,534 |
| BG | 20.3% | 900 |
| SE | 17.4% | 775 |
| GR | 8.7% | 386 |
| ES | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 95.3% **DOMINANT** | 4,237 |
| US | 63.2% **DOMINANT** | 2,810 |
| SE | 37.4% | 1,664 |
| EU | 9.7% | 433 |
| IT | 0.2% | 10 |

### April 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 95.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 95.0% **DOMINANT** | 23,076 |
| RS | 90.6% **DOMINANT** | 22,009 |
| BG | 19.6% | 4,772 |
| IT | 13.5% | 3,281 |
| AT | 7.0% | 1,689 |
| DE | 3.5% | 841 |
| SE | 2.0% | 487 |
| HU | 1.0% | 248 |
| SK | 1.0% | 245 |
| SI | 0.4% | 101 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 95.0% **DOMINANT** | 23,076 |
| US | 92.6% **DOMINANT** | 22,512 |
| EU | 16.9% | 4,108 |
| SE | 5.7% | 1,394 |
| SI | 0.4% | 101 |
| DE | 0.3% | 68 |
| RS | 0.2% | 57 |
| IT | 0.2% | 57 |
| GR | 0.0% | 9 |
| MK | 0.0% | 2 |

### May 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 88.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 88.4% **DOMINANT** | 37,903 |
| RS | 80.6% **DOMINANT** | 34,575 |
| BG | 24.2% | 10,381 |
| IT | 14.4% | 6,181 |
| AT | 7.7% | 3,313 |
| DE | 3.4% | 1,455 |
| SE | 3.2% | 1,373 |
| MK | 1.1% | 474 |
| RO | 1.1% | 466 |
| GR | 1.1% | 459 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 88.4% **DOMINANT** | 37,903 |
| US | 86.2% **DOMINANT** | 36,995 |
| EU | 17.9% | 7,662 |
| SE | 8.8% | 3,791 |
| RO | 2.5% | 1,080 |
| IT | 1.2% | 503 |
| RS | 1.0% | 427 |
| MK | 0.9% | 385 |
| CH | 0.7% | 292 |
| DE | 0.6% | 237 |

### June 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 89.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 89.5% **DOMINANT** | 25,755 |
| RS | 71.6% **DOMINANT** | 20,618 |
| BG | 23.2% | 6,689 |
| IT | 17.2% | 4,948 |
| AT | 16.6% | 4,776 |
| DE | 7.8% | 2,242 |
| MK | 2.3% | 668 |
| SI | 0.9% | 255 |
| SK | 0.7% | 193 |
| HU | 0.7% | 188 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 89.5% **DOMINANT** | 25,755 |
| US | 74.5% **DOMINANT** | 21,454 |
| SE | 16.6% | 4,786 |
| EU | 13.7% | 3,945 |
| RS | 3.0% | 868 |
| IT | 2.9% | 829 |
| MK | 1.7% | 478 |
| SI | 0.9% | 255 |
| GB | 0.6% | 159 |
| DE | 0.4% | 113 |

### July 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 88.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 88.1% **DOMINANT** | 17,369 |
| RS | 68.0% **DOMINANT** | 13,403 |
| BG | 30.0% | 5,905 |
| AT | 16.9% | 3,323 |
| IT | 14.3% | 2,816 |
| DE | 5.7% | 1,121 |
| SI | 3.2% | 628 |
| MK | 2.2% | 428 |
| HU | 1.5% | 299 |
| SK | 0.9% | 178 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 88.1% **DOMINANT** | 17,369 |
| US | 74.0% **DOMINANT** | 14,584 |
| EU | 18.8% | 3,699 |
| SE | 15.1% | 2,979 |
| IT | 3.4% | 675 |
| SI | 3.2% | 627 |
| RS | 3.2% | 625 |
| MK | 1.4% | 274 |
| GB | 0.5% | 104 |
| DE | 0.2% | 40 |

### August 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 86.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 86.9% **DOMINANT** | 12,797 |
| RS | 67.6% **DOMINANT** | 9,958 |
| BG | 33.7% | 4,959 |
| IT | 12.6% | 1,852 |
| AT | 11.8% | 1,744 |
| MK | 5.8% | 858 |
| DE | 4.9% | 718 |
| GR | 1.4% | 211 |
| SG | 0.9% | 139 |
| SI | 0.9% | 136 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 86.9% **DOMINANT** | 12,796 |
| US | 71.9% **DOMINANT** | 10,598 |
| EU | 20.5% | 3,020 |
| SE | 17.4% | 2,569 |
| MK | 5.3% | 780 |
| IT | 1.7% | 255 |
| RS | 1.7% | 244 |
| GB | 0.9% | 139 |
| SI | 0.9% | 136 |
| DE | 0.9% | 133 |

### September 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 89.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 89.1% **DOMINANT** | 35,996 |
| RS | 68.7% **DOMINANT** | 27,768 |
| BG | 24.3% | 9,824 |
| IT | 13.2% | 5,326 |
| MK | 6.3% | 2,526 |
| DE | 4.8% | 1,934 |
| SE | 4.8% | 1,921 |
| RO | 2.5% | 1,008 |
| AT | 1.8% | 725 |
| SI | 0.8% | 315 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 89.1% **DOMINANT** | 35,988 |
| US | 72.3% **DOMINANT** | 29,220 |
| SE | 18.2% | 7,373 |
| EU | 13.9% | 5,615 |
| MK | 5.6% | 2,244 |
| RS | 3.0% | 1,225 |
| IT | 2.7% | 1,080 |
| SI | 0.8% | 315 |
| GB | 0.6% | 244 |
| DE | 0.4% | 158 |

### October 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 89.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 89.8% **DOMINANT** | 46,794 |
| RS | 70.2% **DOMINANT** | 36,566 |
| BG | 23.6% | 12,322 |
| IT | 12.2% | 6,351 |
| DE | 7.5% | 3,902 |
| MK | 5.2% | 2,717 |
| AT | 3.5% | 1,816 |
| HU | 1.9% | 991 |
| SK | 1.7% | 911 |
| GR | 0.9% | 483 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 89.8% **DOMINANT** | 46,790 |
| US | 75.0% **DOMINANT** | 39,097 |
| SE | 17.4% | 9,079 |
| EU | 12.4% | 6,452 |
| MK | 4.8% | 2,492 |
| RS | 2.3% | 1,174 |
| IT | 1.2% | 621 |
| SI | 0.6% | 338 |
| GB | 0.3% | 165 |
| ME | 0.2% | 92 |

### November 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 88.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 88.5% **DOMINANT** | 38,985 |
| RS | 63.2% **DOMINANT** | 27,856 |
| DE | 22.2% | 9,785 |
| BG | 15.1% | 6,633 |
| AT | 14.0% | 6,166 |
| IT | 9.7% | 4,264 |
| MK | 6.3% | 2,777 |
| GB | 0.7% | 289 |
| GR | 0.6% | 262 |
| HU | 0.6% | 255 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 88.4% **DOMINANT** | 38,969 |
| US | 66.7% **DOMINANT** | 29,407 |
| SE | 13.8% | 6,059 |
| EU | 12.5% | 5,519 |
| DE | 12.2% | 5,386 |
| MK | 5.9% | 2,612 |
| RS | 2.3% | 1,017 |
| IT | 0.6% | 266 |
| SI | 0.4% | 185 |
| GB | 0.3% | 153 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from AL is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### March 2026

4,444 of 4,444 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 42.1% | 1,869 |
| `AL -> IT -> DE -> AT -> HR -> ME` | 17.5% | 778 |
| `AL -> SE -> IT -> DE -> AT -> HR -> ME` | 13.6% | 606 |
| `AL -> GR -> BG -> RS -> HR -> ME` | 8.2% | 365 |
| `AL -> BG -> RS -> HR -> ME` | 7.0% | 313 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 2.6% | 114 |
| `AL -> SE -> IT -> DE -> AT -> BG` | 1.8% | 80 |
| `AL -> SE -> BG -> AT -> HR -> ME` | 1.4% | 63 |
| `AL -> IT -> DE -> AT -> BG` | 1.3% | 58 |
| `AL -> RS -> BG` | 1.2% | 55 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 95.3% | 4,237 |
| RS → HR | 60.5% | 2,688 |
| AL → RS | 43.3% | 1,924 |
| DE → AT | 34.5% | 1,532 |
| AT → HR | 34.3% | 1,525 |
| IT → DE | 34.3% | 1,524 |
| AL → IT | 22.3% | 992 |
| BG → RS | 17.9% | 794 |
| AL → SE | 17.4% | 775 |
| SE → IT | 16.0% | 712 |
| AL → GR | 8.7% | 386 |
| GR → BG | 8.5% | 376 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| HR | 4,237 | 4 | RS (63%) | -- |
| ME | 4,237 | 1 | HR (100%) **gated** | HR |
| RS | 2,743 | 3 | AL (70%) *(first hop)* | -- |
| IT | 1,704 | 2 | AL (58%) *(first hop)* | -- |
| AT | 1,666 | 4 | DE (92%) **gated** | -- |
| DE | 1,534 | 3 | IT (99%) **gated** | -- |
| BG | 1,107 | 7 | GR (34%) | -- |
| SE | 775 | 1 | AL (100%) *(first hop)* | -- |
| GR | 386 | 1 | AL (100%) *(first hop)* | -- |
| ES | 1 | 1 | GR (100%) **gated** | GR |

Gated relationships found: **ME** behind **HR** (100%), **AT** behind **DE** (92%), **DE** behind **IT** (99%), **ES** behind **GR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

24,301 of 24,301 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 71.2% | 17,311 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 10.0% | 2,433 |
| `AL -> BG -> RS -> HR -> ME` | 6.3% | 1,543 |
| `AL -> SE -> BG -> AT -> HR -> ME` | 2.0% | 475 |
| `AL -> IT -> DE -> AT -> BG` | 1.7% | 422 |
| `AL -> RS -> BG` | 1.6% | 398 |
| `AL -> ME` | 1.4% | 344 |
| `AL -> RS -> HU -> SK -> AT -> HR -> ME` | 1.0% | 241 |
| `AL -> BG -> AT -> HR -> ME` | 0.8% | 191 |
| `AL -> HR -> ME` | 0.8% | 190 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 95.0% | 23,076 |
| RS → HR | 87.9% | 21,367 |
| AL → RS | 73.9% | 17,953 |
| BG → RS | 16.7% | 4,048 |
| AL → IT | 13.5% | 3,280 |
| IT → BG | 10.1% | 2,457 |
| AL → BG | 7.4% | 1,803 |
| AT → HR | 4.9% | 1,197 |
| IT → DE | 3.0% | 720 |
| BG → AT | 2.7% | 668 |
| DE → AT | 2.7% | 651 |
| AL → SE | 2.0% | 487 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 23,420 | 2 | HR (99%) **gated** | -- |
| HR | 23,076 | 9 | RS (93%) **gated** | -- |
| RS | 22,009 | 3 | AL (82%) *(first hop)* | -- |
| BG | 5,653 | 9 | IT (43%) | -- |
| IT | 3,281 | 2 | AL (100%) *(first hop)* | -- |
| AT | 1,689 | 8 | BG (40%) | -- |
| DE | 841 | 6 | IT (86%) **gated** | -- |
| SE | 487 | 1 | AL (100%) *(first hop)* | -- |
| HU | 248 | 4 | RS (98%) **gated** | -- |
| SK | 245 | 2 | HU (100%) **gated** | -- |
| SI | 101 | 1 | AL (100%) *(first hop)* | -- |
| GR | 87 | 1 | AL (100%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (99%), **HR** behind **RS** (93%), **DE** behind **IT** (86%), **HU** behind **RS** (98%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

42,900 of 42,900 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 60.9% | 26,109 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 9.0% | 3,874 |
| `AL -> BG -> RS -> HR -> ME` | 7.1% | 3,036 |
| `AL -> ME` | 3.3% | 1,427 |
| `AL -> SE -> BG -> AT -> HR -> ME` | 2.9% | 1,234 |
| `AL -> BG -> AT -> HR -> ME` | 1.8% | 780 |
| `AL -> RS -> BG` | 1.4% | 589 |
| `AL -> IT -> DE -> AT -> BG` | 1.1% | 468 |
| `AL -> GR -> BG -> RS -> HR -> ME` | 0.9% | 386 |
| `AL -> CZ -> US` | 0.9% | 375 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 88.3% | 37,872 |
| RS → HR | 79.2% | 33,975 |
| AL → RS | 62.3% | 26,707 |
| BG → RS | 17.8% | 7,647 |
| AL → IT | 14.4% | 6,176 |
| IT → BG | 10.2% | 4,392 |
| AL → BG | 9.6% | 4,122 |
| AT → HR | 6.0% | 2,577 |
| BG → AT | 5.4% | 2,326 |
| AL → ME | 3.4% | 1,465 |
| AL → SE | 3.2% | 1,373 |
| SE → BG | 3.1% | 1,343 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 39,340 | 3 | HR (96%) **gated** | -- |
| HR | 37,903 | 10 | RS (90%) **gated** | -- |
| RS | 34,631 | 9 | AL (77%) *(first hop)* | -- |
| BG | 12,178 | 9 | IT (36%) | -- |
| IT | 6,200 | 7 | AL (100%) *(first hop)* | -- |
| AT | 3,313 | 11 | BG (70%) | -- |
| DE | 1,455 | 6 | IT (82%) **gated** | -- |
| SE | 1,373 | 1 | AL (100%) *(first hop)* | -- |
| CA | 578 | 2 | ES (53%) | -- |
| CH | 502 | 2 | AL (72%) *(first hop)* | -- |
| US | 479 | 3 | CZ (78%) | -- |
| MK | 474 | 1 | AL (100%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (96%), **HR** behind **RS** (90%), **DE** behind **IT** (82%), **ES** behind **RO** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

28,791 of 28,791 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 56.1% | 16,144 |
| `AL -> BG -> AT -> HR -> ME` | 7.6% | 2,176 |
| `AL -> BG -> RS -> HR -> ME` | 6.4% | 1,829 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 6.3% | 1,819 |
| `AL -> ME` | 5.9% | 1,688 |
| `AL -> IT -> DE -> AT -> HR -> ME` | 5.0% | 1,433 |
| `AL -> RS -> BG` | 1.4% | 401 |
| `AL -> MK -> BG -> AT -> HR -> ME` | 1.4% | 390 |
| `AL -> IT -> DE -> HR -> ME` | 1.1% | 313 |
| `AL -> BG` | 0.9% | 254 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 89.3% | 25,700 |
| RS → HR | 70.0% | 20,167 |
| AL → RS | 57.6% | 16,584 |
| AL → IT | 17.0% | 4,895 |
| AL → BG | 14.9% | 4,304 |
| AT → HR | 14.7% | 4,245 |
| BG → RS | 13.4% | 3,853 |
| BG → AT | 9.1% | 2,609 |
| IT → BG | 7.8% | 2,259 |
| IT → DE | 7.1% | 2,031 |
| DE → AT | 6.2% | 1,776 |
| AL → ME | 6.1% | 1,766 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 27,466 | 2 | HR (94%) **gated** | -- |
| HR | 25,755 | 10 | RS (78%) | -- |
| RS | 20,707 | 10 | AL (80%) *(first hop)* | -- |
| BG | 7,996 | 12 | AL (54%) *(first hop)* | -- |
| IT | 4,948 | 4 | AL (99%) *(first hop)* | -- |
| AT | 4,776 | 11 | BG (55%) | -- |
| DE | 2,242 | 8 | IT (91%) **gated** | -- |
| MK | 668 | 2 | AL (100%) *(first hop)* | -- |
| SI | 255 | 1 | AL (100%) *(first hop)* | -- |
| SK | 193 | 3 | PL (69%) | -- |
| HU | 188 | 6 | AT (60%) | -- |
| PL | 134 | 1 | IT (100%) **gated** | IT |

Gated relationships found: **ME** behind **HR** (94%), **DE** behind **IT** (91%), **PL** behind **IT** (100%), **SE** behind **IT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

19,714 of 19,714 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 46.9% | 9,248 |
| `AL -> BG -> RS -> HR -> ME` | 10.5% | 2,069 |
| `AL -> BG -> AT -> HR -> ME` | 9.4% | 1,847 |
| `AL -> ME` | 7.9% | 1,563 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 6.3% | 1,247 |
| `AL -> SI -> HR -> ME` | 3.0% | 588 |
| `AL -> IT -> DE -> AT -> HR -> ME` | 2.3% | 461 |
| `AL -> IT -> DE -> HR -> ME` | 1.3% | 261 |
| `AL -> IT -> HR -> ME` | 1.0% | 202 |
| `AL -> MK -> BG -> AT -> HR -> ME` | 1.0% | 197 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 87.9% | 17,333 |
| RS → HR | 66.2% | 13,055 |
| AL → RS | 48.5% | 9,554 |
| AL → BG | 21.8% | 4,304 |
| BG → RS | 18.3% | 3,608 |
| AT → HR | 15.1% | 2,972 |
| AL → IT | 14.4% | 2,834 |
| BG → AT | 11.0% | 2,159 |
| AL → ME | 8.1% | 1,602 |
| IT → BG | 7.0% | 1,384 |
| IT → DE | 4.6% | 906 |
| DE → AT | 3.7% | 725 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 18,970 | 3 | HR (91%) **gated** | -- |
| HR | 17,369 | 10 | RS (75%) | -- |
| RS | 13,445 | 10 | AL (71%) *(first hop)* | -- |
| BG | 6,548 | 9 | AL (66%) *(first hop)* | -- |
| AT | 3,323 | 11 | BG (65%) | -- |
| IT | 2,905 | 5 | AL (98%) *(first hop)* | -- |
| DE | 1,121 | 8 | IT (81%) **gated** | -- |
| SI | 628 | 1 | AL (100%) *(first hop)* | -- |
| MK | 428 | 1 | AL (100%) *(first hop)* | -- |
| HU | 299 | 5 | RS (44%) | -- |
| SK | 178 | 6 | HU (72%) | -- |
| ES | 121 | 1 | IT (100%) **gated** | IT |

Gated relationships found: **ME** behind **HR** (91%), **DE** behind **IT** (81%), **ES** behind **IT** (100%), **PL** behind **IT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

14,732 of 14,732 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 43.7% | 6,444 |
| `AL -> BG -> RS -> HR -> ME` | 10.9% | 1,612 |
| `AL -> ME` | 8.1% | 1,190 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 7.2% | 1,065 |
| `AL -> BG -> AT -> HR -> ME` | 7.2% | 1,057 |
| `AL -> BG -> HR -> ME` | 4.0% | 583 |
| `AL -> MK -> HR -> ME` | 1.9% | 279 |
| `AL -> IT -> DE -> HR -> ME` | 1.8% | 261 |
| `AL -> GR -> BG -> RS -> HR -> ME` | 1.3% | 198 |
| `AL -> MK -> BG -> AT -> HR -> ME` | 1.1% | 163 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 86.5% | 12,744 |
| RS → HR | 66.2% | 9,753 |
| AL → RS | 45.0% | 6,628 |
| AL → BG | 23.2% | 3,422 |
| BG → RS | 20.2% | 2,978 |
| AL → IT | 13.5% | 1,982 |
| AT → HR | 9.8% | 1,448 |
| BG → AT | 8.5% | 1,251 |
| AL → ME | 8.4% | 1,240 |
| IT → BG | 7.6% | 1,113 |
| AL → MK | 5.8% | 856 |
| BG → HR | 4.8% | 713 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 13,985 | 3 | HR (91%) **gated** | -- |
| HR | 12,797 | 12 | RS (76%) | -- |
| RS | 10,010 | 10 | AL (66%) *(first hop)* | -- |
| BG | 5,476 | 11 | AL (62%) *(first hop)* | -- |
| IT | 2,048 | 9 | AL (97%) *(first hop)* | -- |
| AT | 1,744 | 12 | BG (72%) | -- |
| MK | 858 | 2 | AL (100%) *(first hop)* | -- |
| DE | 718 | 10 | IT (77%) | -- |
| GR | 239 | 6 | AL (85%) *(first hop)* | -- |
| SG | 139 | 1 | AL (100%) *(first hop)* | -- |
| SI | 136 | 3 | AL (99%) *(first hop)* | -- |
| RO | 115 | 4 | DE (65%) | -- |

Gated relationships found: **ME** behind **HR** (91%), **CZ** behind **DE** (100%), **US** behind **FR** (100%), **ES** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

40,405 of 40,405 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 52.9% | 21,375 |
| `AL -> BG -> HR -> ME` | 6.5% | 2,627 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 6.3% | 2,547 |
| `AL -> ME` | 6.2% | 2,500 |
| `AL -> BG -> RS -> HR -> ME` | 6.2% | 2,489 |
| `AL -> MK -> HR -> ME` | 2.0% | 827 |
| `AL -> IT -> DE -> HR -> ME` | 2.0% | 806 |
| `AL -> BG -> HR -> SE -> ME` | 1.8% | 717 |
| `AL -> HR -> ME` | 1.4% | 569 |
| `AL -> MK -> BG -> HR -> ME` | 1.3% | 527 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 84.4% | 34,097 |
| RS → HR | 67.2% | 27,153 |
| AL → RS | 54.2% | 21,901 |
| AL → BG | 15.7% | 6,329 |
| AL → IT | 13.8% | 5,580 |
| BG → RS | 13.8% | 5,579 |
| BG → HR | 10.1% | 4,070 |
| IT → BG | 6.7% | 2,710 |
| AL → ME | 6.6% | 2,684 |
| AL → MK | 6.1% | 2,478 |
| HR → SE | 4.5% | 1,800 |
| SE → ME | 4.4% | 1,774 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 38,560 | 5 | HR (88%) **gated** | -- |
| HR | 35,996 | 12 | RS (75%) | -- |
| RS | 27,933 | 10 | AL (78%) *(first hop)* | -- |
| BG | 11,224 | 15 | AL (56%) *(first hop)* | -- |
| IT | 5,763 | 9 | AL (97%) *(first hop)* | -- |
| MK | 2,526 | 3 | AL (98%) *(first hop)* | -- |
| DE | 1,934 | 12 | IT (89%) **gated** | -- |
| SE | 1,921 | 5 | HR (94%) **gated** | -- |
| RO | 1,008 | 4 | DE (53%) | -- |
| AT | 725 | 12 | AL (22%) *(first hop)* | -- |
| SI | 315 | 2 | AL (93%) *(first hop)* | -- |
| HU | 267 | 9 | RS (40%) | -- |

Gated relationships found: **ME** behind **HR** (88%), **DE** behind **IT** (89%), **SE** behind **HR** (94%), **ES** behind **IT** (83%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

52,105 of 52,105 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 54.4% | 28,324 |
| `AL -> BG -> HR -> ME` | 7.6% | 3,978 |
| `AL -> IT -> BG -> RS -> HR -> ME` | 6.1% | 3,173 |
| `AL -> ME` | 5.5% | 2,844 |
| `AL -> BG -> RS -> HR -> ME` | 4.6% | 2,395 |
| `AL -> IT -> DE -> HR -> ME` | 3.5% | 1,840 |
| `AL -> MK -> HR -> ME` | 3.1% | 1,638 |
| `AL -> HR -> ME` | 1.7% | 882 |
| `AL -> RS -> HU -> SK -> AT -> HR -> ME` | 1.6% | 810 |
| `AL -> BG -> DE -> HR -> ME` | 1.5% | 761 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 89.6% | 46,676 |
| RS → HR | 67.2% | 35,008 |
| AL → RS | 57.2% | 29,826 |
| AL → BG | 15.1% | 7,868 |
| AL → IT | 12.9% | 6,705 |
| BG → RS | 12.6% | 6,549 |
| BG → HR | 8.7% | 4,509 |
| IT → BG | 6.4% | 3,359 |
| AL → ME | 5.8% | 3,014 |
| DE → HR | 5.5% | 2,880 |
| AL → MK | 5.1% | 2,680 |
| IT → DE | 5.1% | 2,655 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 49,690 | 2 | HR (94%) **gated** | -- |
| HR | 46,794 | 11 | RS (75%) | -- |
| RS | 36,750 | 11 | AL (81%) *(first hop)* | -- |
| BG | 14,160 | 14 | AL (56%) *(first hop)* | -- |
| IT | 6,887 | 12 | AL (97%) *(first hop)* | -- |
| DE | 3,916 | 13 | IT (68%) | -- |
| MK | 2,717 | 2 | AL (99%) *(first hop)* | -- |
| AT | 1,816 | 11 | SK (45%) | -- |
| HU | 991 | 7 | RS (84%) **gated** | -- |
| SK | 911 | 6 | HU (90%) **gated** | -- |
| GR | 493 | 5 | AL (91%) *(first hop)* | -- |
| SI | 338 | 2 | AL (98%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (94%), **HU** behind **RS** (84%), **SK** behind **HU** (90%), **TR** behind **DE** (83%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

44,065 of 44,065 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `AL -> RS -> HR -> ME` | 58.6% | 25,835 |
| `AL -> IT -> DE -> AT -> HR -> ME` | 5.6% | 2,479 |
| `AL -> ME` | 5.4% | 2,382 |
| `AL -> BG -> DE -> HR -> ME` | 5.2% | 2,307 |
| `AL -> MK -> HR -> ME` | 2.8% | 1,218 |
| `AL -> BG -> AT -> DE -> HR -> ME` | 2.7% | 1,201 |
| `AL -> MK -> BG -> DE -> HR -> ME` | 2.4% | 1,048 |
| `AL -> BG -> HR -> ME` | 2.4% | 1,046 |
| `AL -> AT -> DE -> HR -> ME` | 2.2% | 975 |
| `AL -> IT -> AT -> DE -> HR -> ME` | 1.5% | 660 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| HR → ME | 88.3% | 38,893 |
| RS → HR | 61.0% | 26,878 |
| AL → RS | 60.7% | 26,734 |
| DE → HR | 14.6% | 6,447 |
| AL → BG | 11.9% | 5,243 |
| AL → IT | 10.3% | 4,543 |
| AT → DE | 7.7% | 3,377 |
| BG → DE | 7.6% | 3,358 |
| IT → DE | 6.7% | 2,952 |
| AL → MK | 6.2% | 2,728 |
| AT → HR | 5.8% | 2,550 |
| DE → AT | 5.7% | 2,524 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ME | 41,366 | 2 | HR (94%) **gated** | -- |
| HR | 38,985 | 11 | RS (69%) | -- |
| RS | 27,967 | 10 | AL (96%) *(first hop)* | -- |
| DE | 9,785 | 8 | AT (35%) | -- |
| BG | 8,371 | 13 | AL (63%) *(first hop)* | -- |
| AT | 6,166 | 13 | DE (41%) | -- |
| IT | 4,678 | 10 | AL (97%) *(first hop)* | -- |
| MK | 2,777 | 3 | AL (98%) *(first hop)* | -- |
| US | 520 | 12 | GB (43%) | -- |
| GB | 289 | 6 | NL (60%) | -- |
| GR | 272 | 3 | AL (85%) *(first hop)* | -- |
| HU | 255 | 8 | RS (53%) | -- |

Gated relationships found: **ME** behind **HR** (94%), **SE** behind **DE** (84%), **SK** behind **HU** (86%), **RO** behind **BG** (92%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### March 2026

Chokepoint coverage: **95.3%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.956$, top operator AS5391 carries 97.8% of tests (111 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.956$, top operator AS5391 carries 97.8% of tests (111 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.956$, top operator AS5391 carries 97.8% of tests (111 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 4,237 | 95.3% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,763 | 62.2% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,553 | 34.9% |
| 4 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 433 | 9.7% |
| 5 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 31 | 0.7% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 27 | 0.6% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 17 | 0.4% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 17 | 0.4% |
| 9 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 10 | 0.2% |
| 10 | [AS207876](https://asrank.caida.org/asns/207876) | Newwave | AL | 7 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 169 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 117 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 3,790 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 39 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 32 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 22 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 84 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 144 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 25 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215773](https://asrank.caida.org/asns/215773) (TX RX SHPK) | 22 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |


### April 2026

Chokepoint coverage: **95.0%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.960$, top operator AS5391 carries 98.0% of tests (751 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.964$, top operator AS5391 carries 98.2% of tests (797 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.964$, top operator AS5391 carries 98.2% of tests (797 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 23,076 | 95.0% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 22,170 | 91.2% |
| 3 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 4,108 | 16.9% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 937 | 3.9% |
| 5 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 451 | 1.9% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 261 | 1.1% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 252 | 1.0% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 139 | 0.6% |
| 9 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 101 | 0.4% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 77 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 631 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 1,306 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 16,726 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 107 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS39611](https://asrank.caida.org/asns/39611) (VIVO Communications Sh p.) | 10 | 0.00 | direct |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 775 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 93 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 364 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 880 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 55 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 188 | 0.00 | direct |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 107 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (7%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 848 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 109 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 390 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS205110](https://asrank.caida.org/asns/205110) (NEXT-TV SHPK) | 812 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 71 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 76 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 79 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 89 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 179 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 240 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS210125](https://asrank.caida.org/asns/210125) (PriamNET) | 15 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 40 | 1.00 | [AS57388](https://asrank.caida.org/asns/57388) (92%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 44 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 7 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215773](https://asrank.caida.org/asns/215773) (TX RX SHPK) | 14 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215910](https://asrank.caida.org/asns/215910) (Edmond Manja trading as .) | 22 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 12 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |


### May 2026

Chokepoint coverage: **88.4%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.902$, top operator AS5391 carries 94.9% of tests (2,996 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.912$, top operator AS5391 carries 95.5% of tests (3,227 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.912$, top operator AS5391 carries 95.5% of tests (3,223 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 37,903 | 88.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 34,450 | 80.3% |
| 3 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 7,552 | 17.6% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2,882 | 6.7% |
| 5 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 1,031 | 2.4% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 957 | 2.2% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 863 | 2.0% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 647 | 1.5% |
| 9 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 503 | 1.2% |
| 10 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 447 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 1,080 | 0.66 | [AS3257](https://asrank.caida.org/asns/3257) (24%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 12 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,484 | 0.74 | [AS5391](https://asrank.caida.org/asns/5391) (67%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 2,649 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 20,839 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 175 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS39611](https://asrank.caida.org/asns/39611) (VIVO Communications Sh p.) | 19 | 0.00 | direct |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 2,885 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 105 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 247 | 0.52 | [AS174](https://asrank.caida.org/asns/174) (42%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 1,376 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 1,418 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 290 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 781 | 0.64 | [AS5391](https://asrank.caida.org/asns/5391) (12%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 25 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 156 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (1%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 2,140 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 126 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 214 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 939 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 12 | 0.00 | direct |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 10 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS204894](https://asrank.caida.org/asns/204894) (Extreme Live Gaming Ltd) | 10 | 0.00 | direct |
| [AS205110](https://asrank.caida.org/asns/205110) (NEXT-TV SHPK) | 1,323 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 127 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 17 | 1.00 | [AS57388](https://asrank.caida.org/asns/57388) (6%) |
| [AS206088](https://asrank.caida.org/asns/206088) (Myrteza Qarri trading as.) | 7 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 282 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 311 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS208172](https://asrank.caida.org/asns/208172) (Proton AG) | 412 | 0.54 | [AS1299](https://asrank.caida.org/asns/1299) (22%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 466 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 157 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 662 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 521 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 624 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS210125](https://asrank.caida.org/asns/210125) (PriamNET) | 142 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 19 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 5 | 1.00 | [AS57388](https://asrank.caida.org/asns/57388) (100%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 171 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 96 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 122 | 1.00 | [AS50973](https://asrank.caida.org/asns/50973) (54%) |
| [AS215773](https://asrank.caida.org/asns/215773) (TX RX SHPK) | 63 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215910](https://asrank.caida.org/asns/215910) (Edmond Manja trading as .) | 235 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 24 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 122 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |


### June 2026

Chokepoint coverage: **89.5%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.910$, top operator AS5391 carries 95.4% of tests (1,844 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.927$, top operator AS5391 carries 96.3% of tests (2,096 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.926$, top operator AS5391 carries 96.2% of tests (2,072 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 25,755 | 89.5% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 20,297 | 70.5% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 4,104 | 14.3% |
| 4 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 3,945 | 13.7% |
| 5 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 1,021 | 3.5% |
| 6 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 953 | 3.3% |
| 7 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 909 | 3.2% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 829 | 2.9% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 763 | 2.7% |
| 10 | [AS6821](https://asrank.caida.org/asns/6821) | Makedonski Telekom | MK | 376 | 1.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 10 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,030 | 0.69 | [AS5391](https://asrank.caida.org/asns/5391) (70%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 1,252 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 10,567 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 31 | 0.48 | [AS5391](https://asrank.caida.org/asns/5391) (65%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 3,803 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 146 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 1,537 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 943 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 509 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 1,041 | 0.50 | [AS5391](https://asrank.caida.org/asns/5391) (12%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 44 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 107 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (1%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 1,769 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 43 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (91%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 316 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 443 | 0.86 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 45 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (2%) |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 63 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS204816](https://asrank.caida.org/asns/204816) (John Hadrill) | 24 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS205110](https://asrank.caida.org/asns/205110) (NEXT-TV SHPK) | 402 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 70 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 41 | 1.00 | [AS57388](https://asrank.caida.org/asns/57388) (5%) |
| [AS206088](https://asrank.caida.org/asns/206088) (Myrteza Qarri trading as.) | 14 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 379 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 278 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 638 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 402 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 735 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 607 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 504 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS211147](https://asrank.caida.org/asns/211147) (INTERFIBER Sh.p.k) | 37 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 38 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 6 | 0.00 | direct |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 122 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 157 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 414 | 0.64 | [AS50973](https://asrank.caida.org/asns/50973) (23%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 40 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 184 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |


### July 2026

Chokepoint coverage: **88.1%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.926$, top operator AS5391 carries 96.2% of tests (1,694 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.940$, top operator AS5391 carries 97.0% of tests (1,829 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.938$, top operator AS5391 carries 96.9% of tests (1,808 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 17,369 | 88.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 13,137 | 66.6% |
| 3 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 3,699 | 18.8% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2,640 | 13.4% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,182 | 6.0% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 1,108 | 5.6% |
| 7 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 887 | 4.5% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 677 | 3.4% |
| 9 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 641 | 3.3% |
| 10 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 627 | 3.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,728 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (83%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 1,414 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 4,074 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 84 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 3,515 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 172 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 1,405 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 702 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 439 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 982 | 0.27 | [AS5391](https://asrank.caida.org/asns/5391) (1%) |
| [AS60304](https://asrank.caida.org/asns/60304) (Starnet Sh.p.k.) | 11 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 85 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 157 | 0.54 | [AS5391](https://asrank.caida.org/asns/5391) (4%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 964 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 90 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 491 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 37 | 0.00 | direct |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 11 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS204816](https://asrank.caida.org/asns/204816) (John Hadrill) | 40 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 144 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 67 | 1.00 | [AS57388](https://asrank.caida.org/asns/57388) (6%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 221 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 364 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS209240](https://asrank.caida.org/asns/209240) (Isa.Net) | 43 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 460 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 202 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 348 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 385 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 372 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS211147](https://asrank.caida.org/asns/211147) (INTERFIBER Sh.p.k) | 47 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 19 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 240 | 0.47 | [AS57388](https://asrank.caida.org/asns/57388) (35%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 82 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 154 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 25 | 1.00 | [AS50973](https://asrank.caida.org/asns/50973) (12%) |
| [AS215025](https://asrank.caida.org/asns/215025) (NET.COM SHPK) | 14 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 43 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 80 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |


### August 2026

Chokepoint coverage: **86.9%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.877$, top operator AS5391 carries 93.6% of tests (1,109 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.916$, top operator AS5391 carries 95.7% of tests (1,400 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.911$, top operator AS5391 carries 95.4% of tests (1,363 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 12,796 | 86.9% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 9,612 | 65.2% |
| 3 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 3,018 | 20.5% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2,321 | 15.8% |
| 5 | [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | AL | 1,623 | 11.0% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 933 | 6.3% |
| 7 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 853 | 5.8% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 787 | 5.3% |
| 9 | [AS6821](https://asrank.caida.org/asns/6821) | Makedonski Telekom | MK | 686 | 4.7% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 368 | 2.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,601 | 0.73 | [AS5391](https://asrank.caida.org/asns/5391) (84%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 897 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 2,956 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 55 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS39611](https://asrank.caida.org/asns/39611) (VIVO Communications Sh p.) | 25 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 2,230 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 86 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 1,050 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 373 | 0.87 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 157 | 0.85 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 598 | 0.30 | [AS1299](https://asrank.caida.org/asns/1299) (2%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 21 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 73 | 0.56 | [AS1299](https://asrank.caida.org/asns/1299) (3%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 439 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 59 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 220 | 0.85 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 252 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 16 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (12%) |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 13 | 0.86 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS204894](https://asrank.caida.org/asns/204894) (Extreme Live Gaming Ltd) | 18 | 0.00 | direct |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 38 | 0.76 | [AS5391](https://asrank.caida.org/asns/5391) (87%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 101 | 0.52 | [AS57388](https://asrank.caida.org/asns/57388) (18%) |
| [AS206088](https://asrank.caida.org/asns/206088) (Myrteza Qarri trading as.) | 10 | 0.82 | [AS5391](https://asrank.caida.org/asns/5391) (90%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 142 | 0.86 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 231 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS209240](https://asrank.caida.org/asns/209240) (Isa.Net) | 49 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 347 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 103 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 692 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 306 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 318 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS210125](https://asrank.caida.org/asns/210125) (PriamNET) | 244 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS211147](https://asrank.caida.org/asns/211147) (INTERFIBER Sh.p.k) | 87 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 73 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 241 | 0.81 | [AS1299](https://asrank.caida.org/asns/1299) (7%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 56 | 0.84 | [AS5391](https://asrank.caida.org/asns/5391) (91%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 80 | 0.86 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 39 | 0.59 | [AS50973](https://asrank.caida.org/asns/50973) (74%) |
| [AS212766](https://asrank.caida.org/asns/212766) (Netsyscom sh.p.k) | 17 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS215025](https://asrank.caida.org/asns/215025) (NET.COM SHPK) | 5 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215910](https://asrank.caida.org/asns/215910) (Edmond Manja trading as .) | 62 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 49 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 273 | 0.87 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS216325](https://asrank.caida.org/asns/216325) (NETWORKALBANIA Sh.p.k) | 29 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |


### September 2026

Chokepoint coverage: **89.1%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.904$, top operator AS5391 carries 95.1% of tests (2,652 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.921$, top operator AS5391 carries 96.0% of tests (3,005 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.921$, top operator AS5391 carries 95.9% of tests (2,996 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 35,988 | 89.1% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 26,609 | 65.9% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 6,687 | 16.5% |
| 4 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 5,615 | 13.9% |
| 5 | [AS6821](https://asrank.caida.org/asns/6821) | Makedonski Telekom | MK | 2,144 | 5.3% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 1,809 | 4.5% |
| 7 | [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | AL | 1,706 | 4.2% |
| 8 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 1,656 | 4.1% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,643 | 4.1% |
| 10 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 1,289 | 3.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,963 | 0.72 | [AS5391](https://asrank.caida.org/asns/5391) (78%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 1,572 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 11,846 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 50 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS39611](https://asrank.caida.org/asns/39611) (VIVO Communications Sh p.) | 162 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 5,138 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 184 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 2,371 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 1,054 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 822 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 1,573 | 0.25 | [AS6939](https://asrank.caida.org/asns/6939) (2%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 61 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 209 | 0.32 | [AS174](https://asrank.caida.org/asns/174) (3%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 2,245 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 96 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 370 | 0.84 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 873 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 53 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (4%) |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 92 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS204816](https://asrank.caida.org/asns/204816) (John Hadrill) | 12 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS204894](https://asrank.caida.org/asns/204894) (Extreme Live Gaming Ltd) | 86 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (5%) |
| [AS205110](https://asrank.caida.org/asns/205110) (NEXT-TV SHPK) | 406 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 132 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 86 | 0.76 | [AS57388](https://asrank.caida.org/asns/57388) (22%) |
| [AS205923](https://asrank.caida.org/asns/205923) (Yug-Invest Ltd.) | 17 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS206088](https://asrank.caida.org/asns/206088) (Myrteza Qarri trading as.) | 23 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 409 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 346 | 0.87 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS209240](https://asrank.caida.org/asns/209240) (Isa.Net) | 98 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 774 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 467 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 2,434 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 779 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 835 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS210125](https://asrank.caida.org/asns/210125) (PriamNET) | 816 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS211147](https://asrank.caida.org/asns/211147) (INTERFIBER Sh.p.k) | 54 | 0.86 | [AS5391](https://asrank.caida.org/asns/5391) (89%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 128 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 149 | 0.50 | [AS5391](https://asrank.caida.org/asns/5391) (17%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 73 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 285 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 175 | 0.66 | [AS50973](https://asrank.caida.org/asns/50973) (42%) |
| [AS215773](https://asrank.caida.org/asns/215773) (TX RX SHPK) | 171 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS215910](https://asrank.caida.org/asns/215910) (Edmond Manja trading as .) | 338 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 39 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 509 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS216325](https://asrank.caida.org/asns/216325) (NETWORKALBANIA Sh.p.k) | 28 | 0.76 | [AS5391](https://asrank.caida.org/asns/5391) (86%) |


### October 2026

Chokepoint coverage: **89.8%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.912$, top operator AS5391 carries 95.5% of tests (3,205 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.925$, top operator AS5391 carries 96.2% of tests (3,555 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.925$, top operator AS5391 carries 96.2% of tests (3,548 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 46,790 | 89.8% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 35,792 | 68.7% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 8,178 | 15.7% |
| 4 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 6,452 | 12.4% |
| 5 | [AS6821](https://asrank.caida.org/asns/6821) | Makedonski Telekom | MK | 2,390 | 4.6% |
| 6 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 1,910 | 3.7% |
| 7 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 1,784 | 3.4% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,663 | 3.2% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,551 | 3.0% |
| 10 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 1,243 | 2.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 27 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 12 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,732 | 0.69 | [AS5391](https://asrank.caida.org/asns/5391) (68%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 1,609 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 18,161 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 25 | 0.85 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS39611](https://asrank.caida.org/asns/39611) (VIVO Communications Sh p.) | 303 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 6,113 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 133 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 2,687 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 1,200 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 860 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 1,737 | 0.35 | [AS5511](https://asrank.caida.org/asns/5511) (2%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 68 | 0.86 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 241 | 0.49 | [AS6939](https://asrank.caida.org/asns/6939) (4%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 2,972 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 156 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 486 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 1,138 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 61 | 0.33 | [AS174](https://asrank.caida.org/asns/174) (2%) |
| [AS202080](https://asrank.caida.org/asns/202080) (RNC ltd) | 65 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 88 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS204816](https://asrank.caida.org/asns/204816) (John Hadrill) | 24 | 0.85 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS204894](https://asrank.caida.org/asns/204894) (Extreme Live Gaming Ltd) | 96 | 0.52 | [AS9002](https://asrank.caida.org/asns/9002) (3%) |
| [AS205110](https://asrank.caida.org/asns/205110) (NEXT-TV SHPK) | 777 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 261 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 78 | 0.57 | [AS57388](https://asrank.caida.org/asns/57388) (12%) |
| [AS206088](https://asrank.caida.org/asns/206088) (Myrteza Qarri trading as.) | 7 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 507 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 392 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS209240](https://asrank.caida.org/asns/209240) (Isa.Net) | 84 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 716 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 476 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 2,966 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 1,058 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 686 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS210125](https://asrank.caida.org/asns/210125) (PriamNET) | 1,325 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS211147](https://asrank.caida.org/asns/211147) (INTERFIBER Sh.p.k) | 57 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 122 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 123 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 135 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 222 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 549 | 0.53 | [AS5391](https://asrank.caida.org/asns/5391) (44%) |
| [AS212752](https://asrank.caida.org/asns/212752) (Business Strategic Solut.) | 27 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS212766](https://asrank.caida.org/asns/212766) (Netsyscom sh.p.k) | 19 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS215773](https://asrank.caida.org/asns/215773) (TX RX SHPK) | 198 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS215910](https://asrank.caida.org/asns/215910) (Edmond Manja trading as .) | 468 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 36 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 610 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS216325](https://asrank.caida.org/asns/216325) (NETWORKALBANIA Sh.p.k) | 204 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |


### November 2026

Chokepoint coverage: **88.4%** of international tests traverse the single most-used transit AS (AS5391), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.872$, top operator AS5391 carries 93.4% of tests (2,378 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.903$, top operator AS5391 carries 95.0% of tests (3,108 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.903$, top operator AS5391 carries 95.0% of tests (3,104 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 38,969 | 88.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 26,664 | 60.5% |
| 3 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 5,519 | 12.5% |
| 4 | [AS3320](https://asrank.caida.org/asns/3320) | Deutsche Telekom | DE | 5,297 | 12.0% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 5,215 | 11.8% |
| 6 | [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania Sh.A. | AL | 3,396 | 7.7% |
| 7 | [AS6821](https://asrank.caida.org/asns/6821) | Makedonski Telekom | MK | 2,510 | 5.7% |
| 8 | [AS198279](https://asrank.caida.org/asns/198279) | Albanian Telecommunications U. | AL | 1,893 | 4.3% |
| 9 | [AS42313](https://asrank.caida.org/asns/42313) | Albtelecom Sh.a. | AL | 1,890 | 4.3% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,862 | 4.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS21183](https://asrank.caida.org/asns/21183) (ABCOM Shpk) | 1,563 | 0.55 | [AS5391](https://asrank.caida.org/asns/5391) (69%) |
| [AS29238](https://asrank.caida.org/asns/29238) (Nisatel LTD) | 1,202 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS35047](https://asrank.caida.org/asns/35047) (Abissnet sh.a.) | 16,613 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS35444](https://asrank.caida.org/asns/35444) (ADA Holding - ADA AIR sh.) | 37 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS39611](https://asrank.caida.org/asns/39611) (VIVO Communications Sh p.) | 184 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS42313](https://asrank.caida.org/asns/42313) (Albtelecom Sh.a.) | 4,670 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS47394](https://asrank.caida.org/asns/47394) (Albanian Satellite Commu.) | 96 | 0.82 | [AS5391](https://asrank.caida.org/asns/5391) (91%) |
| [AS50616](https://asrank.caida.org/asns/50616) (Telekom Albania SH.A) | 1,938 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS50973](https://asrank.caida.org/asns/50973) (Vodafone Albania Sh.A.) | 1,167 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS57070](https://asrank.caida.org/asns/57070) (ITCOM Shpk) | 651 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS57388](https://asrank.caida.org/asns/57388) (I.B.C shpk) | 1,411 | 0.33 | [AS5511](https://asrank.caida.org/asns/5511) (1%) |
| [AS60352](https://asrank.caida.org/asns/60352) (S E L C O M SHPK) | 55 | 0.69 | [AS5391](https://asrank.caida.org/asns/5391) (80%) |
| [AS60471](https://asrank.caida.org/asns/60471) (Mobitel Communication Sh.) | 138 | 0.56 | [AS174](https://asrank.caida.org/asns/174) (1%) |
| [AS198279](https://asrank.caida.org/asns/198279) (Albanian Telecommunicati.) | 2,411 | 0.81 | [AS5391](https://asrank.caida.org/asns/5391) (86%) |
| [AS198890](https://asrank.caida.org/asns/198890) (Netway Broadband LTD) | 78 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (90%) |
| [AS199276](https://asrank.caida.org/asns/199276) (Tele.Co.Albania SHPK) | 405 | 0.80 | [AS5391](https://asrank.caida.org/asns/5391) (89%) |
| [AS201249](https://asrank.caida.org/asns/201249) (IPRO Sh.p.k.) | 892 | 0.76 | [AS5391](https://asrank.caida.org/asns/5391) (86%) |
| [AS201967](https://asrank.caida.org/asns/201967) (AXA technology services) | 50 | 0.29 | [AS1299](https://asrank.caida.org/asns/1299) (8%) |
| [AS202080](https://asrank.caida.org/asns/202080) (RNC ltd) | 36 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS202433](https://asrank.caida.org/asns/202433) (Acenet sh.p.k.) | 83 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS202558](https://asrank.caida.org/asns/202558) (Marian Cristi Scumpu tra.) | 7 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS204894](https://asrank.caida.org/asns/204894) (Extreme Live Gaming Ltd) | 75 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (3%) |
| [AS205110](https://asrank.caida.org/asns/205110) (NEXT-TV SHPK) | 740 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS205244](https://asrank.caida.org/asns/205244) (Artur Imeraj trading as .) | 250 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS205278](https://asrank.caida.org/asns/205278) (Meshnet ltd.) | 65 | 0.58 | [AS57388](https://asrank.caida.org/asns/57388) (26%) |
| [AS206088](https://asrank.caida.org/asns/206088) (Myrteza Qarri trading as.) | 6 | 0.72 | [AS5391](https://asrank.caida.org/asns/5391) (83%) |
| [AS207502](https://asrank.caida.org/asns/207502) (SPEED LINE SHPK) | 425 | 0.72 | [AS5391](https://asrank.caida.org/asns/5391) (84%) |
| [AS207876](https://asrank.caida.org/asns/207876) (Newwave) | 266 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS209240](https://asrank.caida.org/asns/209240) (Isa.Net) | 65 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS209277](https://asrank.caida.org/asns/209277) (APT CABLE SHPK) | 582 | 0.83 | [AS5391](https://asrank.caida.org/asns/5391) (91%) |
| [AS209302](https://asrank.caida.org/asns/209302) (Bujar Shimaj) | 410 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS209442](https://asrank.caida.org/asns/209442) (FASTNET ALBANIA Sh.p.k) | 2,512 | 0.87 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS209839](https://asrank.caida.org/asns/209839) (Luva Group Sh.p.k.) | 749 | 0.85 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS210003](https://asrank.caida.org/asns/210003) (SKY ELBASAN sh.p.k) | 624 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS210125](https://asrank.caida.org/asns/210125) (PriamNET) | 1,112 | 0.91 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS211147](https://asrank.caida.org/asns/211147) (INTERFIBER Sh.p.k) | 49 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS211210](https://asrank.caida.org/asns/211210) (KORABI-NET SHPK) | 127 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |
| [AS211356](https://asrank.caida.org/asns/211356) (MyTv-Alb SH.P.K.) | 135 | 0.74 | [AS5391](https://asrank.caida.org/asns/5391) (20%) |
| [AS211385](https://asrank.caida.org/asns/211385) (NEXT-TV SHPK) | 102 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS211458](https://asrank.caida.org/asns/211458) (IH-NETWORK SHPK) | 167 | 0.94 | [AS5391](https://asrank.caida.org/asns/5391) (97%) |
| [AS212637](https://asrank.caida.org/asns/212637) (Lightnet Sh.p.k.) | 430 | 0.46 | [AS50973](https://asrank.caida.org/asns/50973) (53%) |
| [AS212752](https://asrank.caida.org/asns/212752) (Business Strategic Solut.) | 23 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215773](https://asrank.caida.org/asns/215773) (TX RX SHPK) | 115 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS215883](https://asrank.caida.org/asns/215883) (FastLink SHPK) | 8 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS215910](https://asrank.caida.org/asns/215910) (Edmond Manja trading as .) | 566 | 0.95 | [AS5391](https://asrank.caida.org/asns/5391) (92%) |
| [AS216046](https://asrank.caida.org/asns/216046) (Tele.Co.Albania SHPK) | 16 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS216312](https://asrank.caida.org/asns/216312) (Gezim Cerri) | 526 | 0.90 | [AS5391](https://asrank.caida.org/asns/5391) (95%) |
| [AS216325](https://asrank.caida.org/asns/216325) (NETWORKALBANIA Sh.p.k) | 227 | 0.89 | [AS5391](https://asrank.caida.org/asns/5391) (94%) |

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


### March 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1038), and lowest for **5 AS hops** (mean loss 0.0030). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 91 | 0.0773 | 0.1038 | [0.0455, 0.1637] |
| 3 | 73 | 0.0450 | 0.0657 | [0.0122, 0.1067] |
| 4 | 2,906 | 0.0725 | 0.0890 | [0.0283, 0.1440] |
| 5 | 6 | 0.0000 | 0.0030 | [0.0000, 0.0000] |
| 6 | 7 | 0.0170 | 0.0237 | [0.0165, 0.0189] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0930), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 55 | 740 | 0.0405 | 0.0616 |
| 1,000–5,000 km | 3,613 | 1,349 | 0.0658 | 0.0853 |
| $>5{,}000$ km | 776 | 6,347 | 0.0782 | 0.0930 |

### April 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.1180), and lowest for **3 AS hops** (mean loss 0.0537). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 521 | 0.0585 | 0.0743 | [0.0014, 0.1187] |
| 3 | 392 | 0.0303 | 0.0537 | [0.0033, 0.0955] |
| 4 | 13,934 | 0.0566 | 0.0748 | [0.0157, 0.1242] |
| 5 | 158 | 0.0772 | 0.0782 | [0.0116, 0.1155] |
| 6 | 140 | 0.0986 | 0.1069 | [0.0752, 0.1224] |
| 7 | 2 | 0.1180 | 0.1180 | [0.1003, 0.1356] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0718), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 344 | 56 | 0.0001 | 0.0253 |
| 200–1,000 km | 410 | 740 | 0.0421 | 0.0604 |
| 1,000–5,000 km | 23,070 | 1,293 | 0.0509 | 0.0718 |
| $>5{,}000$ km | 477 | 5,481 | 0.0023 | 0.0328 |

### May 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1003), and lowest for **4 AS hops** (mean loss 0.0644). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 48 | 0.0744 | 0.0849 | [0.0306, 0.1093] |
| 2 | 2,018 | 0.0364 | 0.0661 | [0.0006, 0.0966] |
| 3 | 812 | 0.0411 | 0.0705 | [0.0014, 0.1119] |
| 4 | 18,624 | 0.0445 | 0.0644 | [0.0039, 0.1138] |
| 5 | 900 | 0.0449 | 0.0648 | [0.0002, 0.1081] |
| 6 | 429 | 0.0944 | 0.1003 | [0.0745, 0.1254] |
| 7 | 4 | 0.0928 | 0.0951 | [0.0794, 0.1084] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0722), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 665 | 9 | 0.0519 | 0.0722 |
| 50–200 km | 1,512 | 134 | 0.0348 | 0.0487 |
| 200–1,000 km | 958 | 737 | 0.0341 | 0.0564 |
| 1,000–5,000 km | 37,897 | 1,397 | 0.0409 | 0.0629 |
| $>5{,}000$ km | 1,850 | 5,629 | 0.0025 | 0.0337 |

### June 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0885), and lowest for **8+ AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 468 | 0.0332 | 0.0511 | [0.0000, 0.0898] |
| 3 | 406 | 0.0180 | 0.0456 | [0.0000, 0.0841] |
| 4 | 9,875 | 0.0354 | 0.0563 | [0.0006, 0.1014] |
| 5 | 1,169 | 0.0350 | 0.0535 | [0.0000, 0.0902] |
| 6 | 388 | 0.0919 | 0.0885 | [0.0220, 0.1298] |
| 7 | 8 | 0.0610 | 0.0527 | [0.0148, 0.0888] |
| 8+ | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0945), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,660 | 141 | 0.0308 | 0.0393 |
| 200–1,000 km | 821 | 453 | 0.0153 | 0.0460 |
| 1,000–5,000 km | 26,267 | 1,309 | 0.0266 | 0.0540 |
| $>5{,}000$ km | 43 | 6,008 | 0.0779 | 0.0945 |

### July 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0535), and lowest for **7 AS hops** (mean loss 0.0114). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 575 | 0.0097 | 0.0444 | [0.0000, 0.0858] |
| 3 | 202 | 0.0114 | 0.0447 | [0.0002, 0.0786] |
| 4 | 4,301 | 0.0332 | 0.0526 | [0.0014, 0.0837] |
| 5 | 1,256 | 0.0268 | 0.0535 | [0.0003, 0.0899] |
| 6 | 461 | 0.0281 | 0.0521 | [0.0025, 0.0833] |
| 7 | 2 | 0.0114 | 0.0114 | [0.0084, 0.0145] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0482), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,562 | 56 | 0.0081 | 0.0404 |
| 200–1,000 km | 350 | 353 | 0.0134 | 0.0383 |
| 1,000–5,000 km | 17,752 | 1,314 | 0.0214 | 0.0482 |
| $>5{,}000$ km | 48 | 5,046 | 0.0225 | 0.0410 |

### August 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0575), and lowest for **7 AS hops** (mean loss 0.0024). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 782 | 0.0203 | 0.0575 | [0.0001, 0.0896] |
| 3 | 201 | 0.0207 | 0.0401 | [0.0001, 0.0663] |
| 4 | 4,454 | 0.0275 | 0.0481 | [0.0013, 0.0715] |
| 5 | 1,709 | 0.0223 | 0.0450 | [0.0002, 0.0770] |
| 6 | 394 | 0.0075 | 0.0266 | [0.0002, 0.0295] |
| 7 | 3 | 0.0032 | 0.0024 | [0.0017, 0.0035] |
| 8+ | 1 | 0.0046 | 0.0046 | [0.0046, 0.0046] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0470), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 994 | 60 | 0.0092 | 0.0461 |
| 200–1,000 km | 504 | 334 | 0.0282 | 0.0434 |
| 1,000–5,000 km | 13,223 | 1,417 | 0.0231 | 0.0470 |
| $>5{,}000$ km | 10 | 5,682 | 0.0048 | 0.0453 |

### September 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.0698), and lowest for **2 AS hops** (mean loss 0.0419). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,296 | 0.0088 | 0.0419 | [0.0000, 0.0771] |
| 3 | 588 | 0.0242 | 0.0512 | [0.0002, 0.0908] |
| 4 | 13,815 | 0.0256 | 0.0549 | [0.0002, 0.0960] |
| 5 | 3,385 | 0.0215 | 0.0491 | [0.0000, 0.0812] |
| 6 | 673 | 0.0449 | 0.0616 | [0.0098, 0.1020] |
| 7 | 16 | 0.0780 | 0.0698 | [0.0139, 0.0931] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0604), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 874 | 41 | 0.0021 | 0.0304 |
| 50–200 km | 1,292 | 73 | 0.0092 | 0.0410 |
| 200–1,000 km | 1,172 | 344 | 0.0395 | 0.0533 |
| 1,000–5,000 km | 36,598 | 1,343 | 0.0217 | 0.0517 |
| $>5{,}000$ km | 469 | 6,700 | 0.0091 | 0.0604 |

### October 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0694), and lowest for **2 AS hops** (mean loss 0.0530). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 852 | 0.0340 | 0.0530 | [0.0009, 0.0897] |
| 3 | 783 | 0.0380 | 0.0590 | [0.0016, 0.0987] |
| 4 | 18,611 | 0.0410 | 0.0650 | [0.0018, 0.1164] |
| 5 | 2,497 | 0.0286 | 0.0547 | [0.0000, 0.0943] |
| 6 | 861 | 0.0673 | 0.0694 | [0.0166, 0.1096] |
| 7 | 48 | 0.0287 | 0.0565 | [0.0214, 0.0812] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0583), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,584 | 38 | 0.0024 | 0.0332 |
| 50–200 km | 845 | 134 | 0.0284 | 0.0379 |
| 200–1,000 km | 1,545 | 344 | 0.0470 | 0.0574 |
| 1,000–5,000 km | 48,087 | 1,324 | 0.0315 | 0.0583 |
| $>5{,}000$ km | 39 | 5,857 | 0.0172 | 0.0583 |

### November 2026

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.1109), and lowest for **5 AS hops** (mean loss 0.0429). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,818 | 0.0159 | 0.0520 | [0.0000, 0.0970] |
| 3 | 1,104 | 0.0344 | 0.0576 | [0.0005, 0.0949] |
| 4 | 21,499 | 0.0380 | 0.0619 | [0.0011, 0.1122] |
| 5 | 4,081 | 0.0177 | 0.0429 | [0.0000, 0.0685] |
| 6 | 751 | 0.0679 | 0.0706 | [0.0095, 0.1097] |
| 7 | 17 | 0.0333 | 0.0611 | [0.0220, 0.0900] |
| 8+ | 5 | 0.0852 | 0.1109 | [0.0560, 0.1264] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0837), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,040 | 39 | 0.0028 | 0.0366 |
| 50–200 km | 1,017 | 141 | 0.0379 | 0.0531 |
| 200–1,000 km | 1,393 | 402 | 0.0460 | 0.0564 |
| 1,000–5,000 km | 40,022 | 1,330 | 0.0308 | 0.0568 |
| $>5{,}000$ km | 589 | 7,939 | 0.0623 | 0.0837 |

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

- Schools with $\geq 5$ tests: **0**

- Thresholds: RTT $\geq 0.0$ ms, loss $\geq 0.0000$


### March 2026

Only 5.2% of schools (6 of 116) are underserved (RTT $\geq 55.4$ ms and loss $\geq 0.1260$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **116**
- Underserved (top quartile RTT + loss): **6** (5.2%)
- Thresholds: RTT $\geq 55.4$ ms, loss $\geq 0.1260$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 82 | 51.6 | 82.9 | 0.0790 | 6 |
| [AS50973](https://asrank.caida.org/asns/50973) | 10 | 47.4 | 57.3 | 0.0000 | 0 |
| [AS21183](https://asrank.caida.org/asns/21183) | 7 | 37.8 | 81.0 | 0.0023 | 0 |
| [AS50616](https://asrank.caida.org/asns/50616) | 6 | 63.8 | 12.8 | 0.0080 | 0 |
| [AS29238](https://asrank.caida.org/asns/29238) | 2 | 49.3 | 21.1 | 0.1303 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 2 | 25.8 | 79.5 | 0.0160 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 2 | 29.2 | 49.4 | 0.0031 | 0 |
| [AS42313](https://asrank.caida.org/asns/42313) | 2 | 54.6 | 71.4 | 0.0613 | 0 |
| [AS215773](https://asrank.caida.org/asns/215773) | 2 | 35.8 | 13.4 | 0.0173 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 1 | 42.3 | 87.2 | 0.0009 | 0 |

### April 2026

Only 2.6% of schools (17 of 644) are underserved (RTT $\geq 52.8$ ms and loss $\geq 0.0846$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **644**
- Underserved (top quartile RTT + loss): **17** (2.6%)
- Thresholds: RTT $\geq 52.8$ ms, loss $\geq 0.0846$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 227 | 43.8 | 68.9 | 0.0602 | 0 |
| [AS50973](https://asrank.caida.org/asns/50973) | 70 | 55.7 | 31.5 | 0.0001 | 2 |
| [AS29238](https://asrank.caida.org/asns/29238) | 43 | 55.0 | 86.3 | 0.0203 | 7 |
| [AS42313](https://asrank.caida.org/asns/42313) | 41 | 37.0 | 54.1 | 0.0392 | 0 |
| [AS21183](https://asrank.caida.org/asns/21183) | 39 | 46.5 | 46.4 | 0.0043 | 1 |
| [AS198279](https://asrank.caida.org/asns/198279) | 37 | 26.9 | 74.6 | 0.0031 | 0 |
| [AS50616](https://asrank.caida.org/asns/50616) | 32 | 60.9 | 20.9 | 0.0024 | 1 |
| [AS205110](https://asrank.caida.org/asns/205110) | 26 | 57.7 | 74.2 | 0.0454 | 6 |
| [AS201249](https://asrank.caida.org/asns/201249) | 23 | 52.7 | 68.4 | 0.0000 | 0 |
| [AS210003](https://asrank.caida.org/asns/210003) | 19 | 26.4 | 46.5 | 0.0275 | 0 |
| [AS57388](https://asrank.caida.org/asns/57388) | 14 | 3.5 | 79.2 | 0.0000 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 9 | 40.4 | 27.2 | 0.1077 | 0 |
| [AS199276](https://asrank.caida.org/asns/199276) | 9 | 30.7 | 37.1 | 0.0058 | 0 |
| [AS205244](https://asrank.caida.org/asns/205244) | 8 | 37.8 | 86.0 | 0.0016 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 7 | 32.7 | 91.8 | 0.0000 | 0 |
| [AS207502](https://asrank.caida.org/asns/207502) | 6 | 28.7 | 74.2 | 0.0000 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 6 | 38.9 | 5.3 | 0.0089 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 6 | 13.0 | 456.7 | 0.1170 | 0 |
| [AS207876](https://asrank.caida.org/asns/207876) | 5 | 45.2 | 72.6 | 0.0149 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 4 | 4.2 | 63.0 | 0.0018 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 4 | 25.5 | 60.4 | 0.0106 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 2 | 25.3 | 71.1 | 0.0144 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 2 | 41.3 | 94.9 | 0.1614 | 0 |
| [AS215910](https://asrank.caida.org/asns/215910) | 2 | 24.7 | 173.1 | 0.0743 | 0 |
| [AS39611](https://asrank.caida.org/asns/39611) | 1 | 4.3 | 23.5 | 0.0001 | 0 |
| [AS210125](https://asrank.caida.org/asns/210125) | 1 | 38.7 | 3.3 | 0.1135 | 0 |
| [AS211356](https://asrank.caida.org/asns/211356) | 1 | 16.9 | 52.7 | 0.0024 | 0 |

### May 2026

Only 2.6% of schools (38 of 1,472) are underserved (RTT $\geq 47.6$ ms and loss $\geq 0.0755$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,472**
- Underserved (top quartile RTT + loss): **38** (2.6%)
- Thresholds: RTT $\geq 47.6$ ms, loss $\geq 0.0755$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 314 | 25.9 | 69.2 | 0.0493 | 3 |
| [AS42313](https://asrank.caida.org/asns/42313) | 150 | 30.2 | 47.5 | 0.0481 | 1 |
| [AS50973](https://asrank.caida.org/asns/50973) | 118 | 50.2 | 34.6 | 0.0000 | 3 |
| [AS50616](https://asrank.caida.org/asns/50616) | 108 | 60.7 | 20.6 | 0.0008 | 1 |
| [AS198279](https://asrank.caida.org/asns/198279) | 100 | 26.3 | 79.8 | 0.0322 | 0 |
| [AS21183](https://asrank.caida.org/asns/21183) | 90 | 42.3 | 46.0 | 0.0036 | 1 |
| [AS29238](https://asrank.caida.org/asns/29238) | 88 | 48.5 | 88.0 | 0.0225 | 12 |
| [AS209442](https://asrank.caida.org/asns/209442) | 59 | 44.8 | 55.8 | 0.0500 | 1 |
| [AS205110](https://asrank.caida.org/asns/205110) | 51 | 53.5 | 68.4 | 0.0508 | 14 |
| [AS210003](https://asrank.caida.org/asns/210003) | 49 | 26.2 | 45.9 | 0.0612 | 0 |
| [AS201249](https://asrank.caida.org/asns/201249) | 48 | 46.7 | 74.0 | 0.0005 | 0 |
| [AS57388](https://asrank.caida.org/asns/57388) | 39 | 5.5 | 60.6 | 0.0136 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 34 | 30.8 | 88.9 | 0.0181 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 25 | 13.1 | 94.4 | 0.0021 | 0 |
| [AS207502](https://asrank.caida.org/asns/207502) | 24 | 28.1 | 49.0 | 0.0161 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 23 | 40.4 | 27.6 | 0.0930 | 0 |
| [AS199276](https://asrank.caida.org/asns/199276) | 17 | 33.2 | 49.4 | 0.0037 | 0 |
| [AS205244](https://asrank.caida.org/asns/205244) | 15 | 44.1 | 90.1 | 0.0056 | 0 |
| [AS207876](https://asrank.caida.org/asns/207876) | 14 | 45.1 | 67.2 | 0.0066 | 0 |
| [AS215910](https://asrank.caida.org/asns/215910) | 13 | 24.4 | 92.2 | 0.0109 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 10 | 16.2 | 45.4 | 0.0013 | 0 |
| [AS211458](https://asrank.caida.org/asns/211458) | 9 | 45.0 | 28.2 | 0.1095 | 2 |
| [AS60471](https://asrank.caida.org/asns/60471) | 9 | 4.1 | 64.4 | 0.0086 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 9 | 39.8 | 96.4 | 0.1485 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 8 | 36.9 | 55.9 | 0.0431 | 0 |
| [AS210125](https://asrank.caida.org/asns/210125) | 8 | 38.4 | 57.8 | 0.0385 | 0 |
| [AS216312](https://asrank.caida.org/asns/216312) | 7 | 26.1 | 90.0 | 0.0045 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 7 | 25.4 | 59.6 | 0.0027 | 0 |
| [AS215773](https://asrank.caida.org/asns/215773) | 5 | 35.5 | 16.2 | 0.0243 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 4 | 25.3 | 49.0 | 0.0006 | 0 |
| [AS198890](https://asrank.caida.org/asns/198890) | 3 | 43.8 | 12.4 | 0.0409 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 3 | 0.2 | 64.9 | 0.0140 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 3 | 1.8 | 69.6 | 0.0639 | 0 |
| [AS39611](https://asrank.caida.org/asns/39611) | 1 | 4.0 | 18.6 | 0.0005 | 0 |
| [AS204894](https://asrank.caida.org/asns/204894) | 1 | 3.6 | 92.4 | 0.0000 | 0 |
| [AS201967](https://asrank.caida.org/asns/201967) | 1 | 9.0 | 45.9 | 0.0003 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 1 | 37.0 | 91.8 | 0.0000 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 1 | 2.9 | 59.1 | 0.0016 | 0 |
| [AS208172](https://asrank.caida.org/asns/208172) | 1 | 32.0 | 54.1 | 0.0000 | 0 |
| [AS212637](https://asrank.caida.org/asns/212637) | 1 | 19.9 | 10.7 | 0.1536 | 0 |
| [AS211356](https://asrank.caida.org/asns/211356) | 1 | 17.7 | 73.1 | 0.0439 | 0 |

### June 2026

Only 4.1% of schools (58 of 1,418) are underserved (RTT $\geq 46.5$ ms and loss $\geq 0.0666$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,418**
- Underserved (top quartile RTT + loss): **58** (4.1%)
- Thresholds: RTT $\geq 46.5$ ms, loss $\geq 0.0666$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 267 | 25.8 | 72.9 | 0.0330 | 9 |
| [AS42313](https://asrank.caida.org/asns/42313) | 210 | 30.8 | 51.3 | 0.0288 | 4 |
| [AS50616](https://asrank.caida.org/asns/50616) | 118 | 62.0 | 16.4 | 0.0011 | 7 |
| [AS198279](https://asrank.caida.org/asns/198279) | 112 | 32.4 | 87.0 | 0.0051 | 0 |
| [AS21183](https://asrank.caida.org/asns/21183) | 66 | 43.4 | 50.6 | 0.0090 | 4 |
| [AS50973](https://asrank.caida.org/asns/50973) | 66 | 51.4 | 27.8 | 0.0000 | 0 |
| [AS209442](https://asrank.caida.org/asns/209442) | 66 | 45.6 | 53.3 | 0.0376 | 3 |
| [AS57388](https://asrank.caida.org/asns/57388) | 49 | 5.7 | 67.0 | 0.0114 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 47 | 30.5 | 76.2 | 0.0181 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 45 | 13.3 | 86.7 | 0.0001 | 0 |
| [AS210003](https://asrank.caida.org/asns/210003) | 45 | 25.9 | 45.2 | 0.0425 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 43 | 14.9 | 37.1 | 0.0006 | 0 |
| [AS29238](https://asrank.caida.org/asns/29238) | 42 | 51.5 | 85.2 | 0.0653 | 17 |
| [AS207502](https://asrank.caida.org/asns/207502) | 33 | 28.5 | 47.8 | 0.0448 | 0 |
| [AS201249](https://asrank.caida.org/asns/201249) | 30 | 45.9 | 90.4 | 0.0000 | 0 |
| [AS205110](https://asrank.caida.org/asns/205110) | 24 | 54.5 | 77.1 | 0.0507 | 8 |
| [AS199276](https://asrank.caida.org/asns/199276) | 24 | 33.1 | 37.4 | 0.0010 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 23 | 40.5 | 27.3 | 0.0926 | 5 |
| [AS216312](https://asrank.caida.org/asns/216312) | 16 | 26.4 | 92.0 | 0.0001 | 0 |
| [AS207876](https://asrank.caida.org/asns/207876) | 15 | 45.3 | 42.5 | 0.0160 | 0 |
| [AS212637](https://asrank.caida.org/asns/212637) | 10 | 19.5 | 91.7 | 0.0537 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 10 | 36.5 | 77.5 | 0.0544 | 1 |
| [AS60471](https://asrank.caida.org/asns/60471) | 9 | 4.8 | 74.6 | 0.0015 | 0 |
| [AS211458](https://asrank.caida.org/asns/211458) | 8 | 43.2 | 25.4 | 0.0377 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 8 | 43.4 | 91.2 | 0.1326 | 0 |
| [AS202433](https://asrank.caida.org/asns/202433) | 6 | 27.4 | 31.5 | 0.0443 | 0 |
| [AS211147](https://asrank.caida.org/asns/211147) | 5 | 36.7 | 28.8 | 0.0903 | 0 |
| [AS205244](https://asrank.caida.org/asns/205244) | 4 | 45.4 | 50.2 | 0.0484 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 3 | 24.9 | 123.6 | 0.0132 | 0 |
| [AS198890](https://asrank.caida.org/asns/198890) | 3 | 42.6 | 46.7 | 0.0271 | 0 |
| [AS201967](https://asrank.caida.org/asns/201967) | 3 | 9.2 | 40.7 | 0.0031 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 3 | 36.7 | 91.4 | 0.0014 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 1 | 31.1 | 700.8 | 0.0000 | 0 |
| [AS204816](https://asrank.caida.org/asns/204816) | 1 | 39.1 | 42.9 | 0.0014 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 1 | 3.8 | 53.0 | 0.0000 | 0 |
| [AS211356](https://asrank.caida.org/asns/211356) | 1 | 16.4 | 48.8 | 0.0432 | 0 |
| [AS211210](https://asrank.caida.org/asns/211210) | 1 | 33.2 | 11.5 | 0.1146 | 0 |

### July 2026

Only 3.7% of schools (43 of 1,167) are underserved (RTT $\geq 50.4$ ms and loss $\geq 0.0552$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,167**
- Underserved (top quartile RTT + loss): **43** (3.7%)
- Thresholds: RTT $\geq 50.4$ ms, loss $\geq 0.0552$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS42313](https://asrank.caida.org/asns/42313) | 204 | 33.2 | 50.0 | 0.0291 | 2 |
| [AS35047](https://asrank.caida.org/asns/35047) | 159 | 29.9 | 77.7 | 0.0343 | 0 |
| [AS21183](https://asrank.caida.org/asns/21183) | 138 | 48.4 | 58.0 | 0.0071 | 5 |
| [AS50616](https://asrank.caida.org/asns/50616) | 118 | 61.9 | 20.7 | 0.0008 | 3 |
| [AS198279](https://asrank.caida.org/asns/198279) | 63 | 35.7 | 80.4 | 0.0169 | 6 |
| [AS29238](https://asrank.caida.org/asns/29238) | 57 | 52.8 | 55.4 | 0.0517 | 24 |
| [AS57388](https://asrank.caida.org/asns/57388) | 52 | 5.5 | 64.3 | 0.0011 | 0 |
| [AS50973](https://asrank.caida.org/asns/50973) | 52 | 55.1 | 40.0 | 0.0000 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 38 | 32.5 | 77.7 | 0.0127 | 0 |
| [AS199276](https://asrank.caida.org/asns/199276) | 34 | 33.1 | 33.7 | 0.0023 | 0 |
| [AS209442](https://asrank.caida.org/asns/209442) | 32 | 47.3 | 49.6 | 0.0330 | 0 |
| [AS210003](https://asrank.caida.org/asns/210003) | 31 | 27.2 | 49.6 | 0.0700 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 29 | 14.4 | 93.0 | 0.0001 | 0 |
| [AS207502](https://asrank.caida.org/asns/207502) | 26 | 29.6 | 50.0 | 0.0820 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 18 | 47.8 | 29.5 | 0.0716 | 2 |
| [AS207876](https://asrank.caida.org/asns/207876) | 16 | 35.7 | 74.2 | 0.0116 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 14 | 14.9 | 43.6 | 0.0005 | 0 |
| [AS211458](https://asrank.caida.org/asns/211458) | 13 | 44.9 | 26.2 | 0.0271 | 1 |
| [AS205244](https://asrank.caida.org/asns/205244) | 11 | 35.7 | 92.9 | 0.0006 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 10 | 5.6 | 53.4 | 0.0130 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 10 | 36.0 | 66.6 | 0.0451 | 0 |
| [AS216312](https://asrank.caida.org/asns/216312) | 7 | 27.8 | 58.4 | 0.0269 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 6 | 32.9 | 48.4 | 0.0007 | 0 |
| [AS198890](https://asrank.caida.org/asns/198890) | 5 | 42.3 | 149.1 | 0.0189 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 4 | 43.7 | 94.3 | 0.1614 | 0 |
| [AS211356](https://asrank.caida.org/asns/211356) | 3 | 23.4 | 44.2 | 0.0071 | 0 |
| [AS211147](https://asrank.caida.org/asns/211147) | 3 | 44.7 | 15.4 | 0.0451 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 3 | 32.0 | 136.5 | 0.0618 | 0 |
| [AS204816](https://asrank.caida.org/asns/204816) | 2 | 38.3 | 49.9 | 0.0007 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 2 | 36.4 | 45.1 | 0.0715 | 0 |
| [AS201967](https://asrank.caida.org/asns/201967) | 2 | 6.8 | 47.5 | 0.0014 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 2 | 5.1 | 34.4 | 0.0203 | 0 |
| [AS60304](https://asrank.caida.org/asns/60304) | 1 | 41.7 | 17.5 | 0.0035 | 0 |
| [AS209240](https://asrank.caida.org/asns/209240) | 1 | 46.8 | 11.3 | 0.1126 | 0 |
| [AS215025](https://asrank.caida.org/asns/215025) | 1 | 51.9 | 38.5 | 0.0067 | 0 |

### August 2026

Only 3.2% of schools (27 of 840) are underserved (RTT $\geq 47.9$ ms and loss $\geq 0.0554$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **840**
- Underserved (top quartile RTT + loss): **27** (3.2%)
- Thresholds: RTT $\geq 47.9$ ms, loss $\geq 0.0554$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS42313](https://asrank.caida.org/asns/42313) | 128 | 31.9 | 49.8 | 0.0361 | 1 |
| [AS21183](https://asrank.caida.org/asns/21183) | 117 | 45.1 | 57.3 | 0.0055 | 0 |
| [AS35047](https://asrank.caida.org/asns/35047) | 106 | 31.7 | 69.8 | 0.0269 | 1 |
| [AS50616](https://asrank.caida.org/asns/50616) | 78 | 61.3 | 15.1 | 0.0013 | 2 |
| [AS29238](https://asrank.caida.org/asns/29238) | 59 | 47.7 | 51.8 | 0.0409 | 5 |
| [AS198279](https://asrank.caida.org/asns/198279) | 34 | 49.7 | 76.2 | 0.0164 | 10 |
| [AS210003](https://asrank.caida.org/asns/210003) | 30 | 26.7 | 40.8 | 0.0079 | 0 |
| [AS50973](https://asrank.caida.org/asns/50973) | 30 | 47.7 | 27.0 | 0.0000 | 0 |
| [AS57388](https://asrank.caida.org/asns/57388) | 26 | 5.6 | 39.0 | 0.0065 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 24 | 40.9 | 71.9 | 0.0149 | 1 |
| [AS209442](https://asrank.caida.org/asns/209442) | 22 | 46.6 | 57.3 | 0.0552 | 1 |
| [AS216312](https://asrank.caida.org/asns/216312) | 20 | 27.2 | 42.2 | 0.0025 | 0 |
| [AS201249](https://asrank.caida.org/asns/201249) | 20 | 46.8 | 73.3 | 0.0001 | 0 |
| [AS207502](https://asrank.caida.org/asns/207502) | 14 | 29.8 | 49.8 | 0.0946 | 0 |
| [AS210125](https://asrank.caida.org/asns/210125) | 13 | 31.0 | 288.1 | 0.0720 | 0 |
| [AS199276](https://asrank.caida.org/asns/199276) | 13 | 35.9 | 45.1 | 0.0059 | 0 |
| [AS207876](https://asrank.caida.org/asns/207876) | 11 | 35.6 | 40.3 | 0.0021 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 11 | 48.3 | 54.0 | 0.0683 | 5 |
| [AS211147](https://asrank.caida.org/asns/211147) | 8 | 43.1 | 105.8 | 0.1073 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 8 | 15.0 | 92.2 | 0.0028 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 7 | 5.0 | 41.4 | 0.0061 | 0 |
| [AS211458](https://asrank.caida.org/asns/211458) | 6 | 39.7 | 75.4 | 0.0607 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 6 | 39.9 | 96.1 | 0.1448 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 5 | 30.7 | 58.7 | 0.0389 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 4 | 15.4 | 38.1 | 0.0001 | 0 |
| [AS216325](https://asrank.caida.org/asns/216325) | 4 | 42.5 | 36.5 | 0.0000 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 4 | 5.8 | 63.6 | 0.0457 | 0 |
| [AS205244](https://asrank.caida.org/asns/205244) | 4 | 37.0 | 38.5 | 0.0092 | 0 |
| [AS198890](https://asrank.caida.org/asns/198890) | 4 | 45.6 | 166.1 | 0.0121 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 3 | 27.0 | 26.6 | 0.0000 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 3 | 32.2 | 71.2 | 0.0081 | 0 |
| [AS212637](https://asrank.caida.org/asns/212637) | 3 | 20.1 | 85.8 | 0.0018 | 0 |
| [AS211356](https://asrank.caida.org/asns/211356) | 3 | 18.4 | 36.6 | 0.0155 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 2 | 42.7 | 55.3 | 0.0024 | 0 |
| [AS215910](https://asrank.caida.org/asns/215910) | 2 | 32.4 | 92.8 | 0.0000 | 0 |
| [AS211210](https://asrank.caida.org/asns/211210) | 2 | 48.9 | 72.8 | 0.0000 | 0 |
| [AS39611](https://asrank.caida.org/asns/39611) | 1 | 38.2 | 57.5 | 0.1112 | 0 |
| [AS201967](https://asrank.caida.org/asns/201967) | 1 | 4.9 | 65.4 | 0.0041 | 0 |
| [AS209240](https://asrank.caida.org/asns/209240) | 1 | 51.7 | 8.4 | 0.1391 | 1 |
| [AS202433](https://asrank.caida.org/asns/202433) | 1 | 27.9 | 26.0 | 0.0396 | 0 |
| [AS204894](https://asrank.caida.org/asns/204894) | 1 | 4.9 | 72.8 | 0.0066 | 0 |
| [AS212766](https://asrank.caida.org/asns/212766) | 1 | 28.1 | 69.1 | 0.0743 | 0 |

### September 2026

Only 4.4% of schools (84 of 1,916) are underserved (RTT $\geq 46.4$ ms and loss $\geq 0.0646$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,916**
- Underserved (top quartile RTT + loss): **84** (4.4%)
- Thresholds: RTT $\geq 46.4$ ms, loss $\geq 0.0646$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 303 | 28.9 | 63.8 | 0.0351 | 4 |
| [AS42313](https://asrank.caida.org/asns/42313) | 236 | 30.8 | 58.5 | 0.0184 | 0 |
| [AS50616](https://asrank.caida.org/asns/50616) | 194 | 60.8 | 19.9 | 0.0006 | 4 |
| [AS21183](https://asrank.caida.org/asns/21183) | 126 | 43.3 | 63.5 | 0.0037 | 0 |
| [AS198279](https://asrank.caida.org/asns/198279) | 119 | 35.8 | 90.7 | 0.0271 | 19 |
| [AS209442](https://asrank.caida.org/asns/209442) | 112 | 38.1 | 55.5 | 0.0441 | 2 |
| [AS50973](https://asrank.caida.org/asns/50973) | 89 | 49.9 | 40.1 | 0.0000 | 0 |
| [AS29238](https://asrank.caida.org/asns/29238) | 84 | 47.0 | 82.4 | 0.0806 | 33 |
| [AS57388](https://asrank.caida.org/asns/57388) | 73 | 5.5 | 51.6 | 0.0070 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 60 | 13.6 | 94.0 | 0.0015 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 51 | 36.2 | 91.3 | 0.0160 | 0 |
| [AS210003](https://asrank.caida.org/asns/210003) | 48 | 26.0 | 49.2 | 0.0468 | 0 |
| [AS210125](https://asrank.caida.org/asns/210125) | 37 | 31.2 | 89.2 | 0.0001 | 0 |
| [AS207502](https://asrank.caida.org/asns/207502) | 37 | 28.8 | 49.9 | 0.0784 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 37 | 13.8 | 75.0 | 0.0006 | 0 |
| [AS216312](https://asrank.caida.org/asns/216312) | 36 | 26.3 | 86.5 | 0.0000 | 0 |
| [AS201249](https://asrank.caida.org/asns/201249) | 34 | 47.0 | 65.4 | 0.0001 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 27 | 48.1 | 31.5 | 0.0741 | 14 |
| [AS199276](https://asrank.caida.org/asns/199276) | 25 | 35.7 | 70.7 | 0.0003 | 0 |
| [AS205110](https://asrank.caida.org/asns/205110) | 21 | 53.0 | 44.1 | 0.0482 | 4 |
| [AS211458](https://asrank.caida.org/asns/211458) | 21 | 45.0 | 16.7 | 0.0487 | 2 |
| [AS215910](https://asrank.caida.org/asns/215910) | 17 | 31.7 | 92.6 | 0.0000 | 0 |
| [AS39611](https://asrank.caida.org/asns/39611) | 13 | 38.4 | 50.5 | 0.0792 | 0 |
| [AS207876](https://asrank.caida.org/asns/207876) | 13 | 36.3 | 29.0 | 0.0347 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 12 | 5.1 | 35.5 | 0.0069 | 0 |
| [AS215773](https://asrank.caida.org/asns/215773) | 11 | 33.8 | 90.2 | 0.0000 | 0 |
| [AS205244](https://asrank.caida.org/asns/205244) | 11 | 35.7 | 91.6 | 0.0062 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 10 | 31.2 | 72.1 | 0.0323 | 0 |
| [AS211210](https://asrank.caida.org/asns/211210) | 6 | 31.6 | 25.2 | 0.0827 | 0 |
| [AS202433](https://asrank.caida.org/asns/202433) | 6 | 27.7 | 24.5 | 0.0422 | 0 |
| [AS209240](https://asrank.caida.org/asns/209240) | 6 | 41.5 | 91.0 | 0.0206 | 1 |
| [AS201967](https://asrank.caida.org/asns/201967) | 5 | 4.1 | 61.8 | 0.0024 | 0 |
| [AS198890](https://asrank.caida.org/asns/198890) | 5 | 44.9 | 85.6 | 0.0024 | 1 |
| [AS211356](https://asrank.caida.org/asns/211356) | 5 | 18.2 | 59.3 | 0.0118 | 0 |
| [AS204894](https://asrank.caida.org/asns/204894) | 5 | 2.8 | 94.6 | 0.0000 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 4 | 38.8 | 96.2 | 0.1316 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 3 | 33.0 | 121.9 | 0.0227 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 3 | 2.3 | 34.0 | 0.0971 | 0 |
| [AS212637](https://asrank.caida.org/asns/212637) | 3 | 19.8 | 91.2 | 0.0308 | 0 |
| [AS206088](https://asrank.caida.org/asns/206088) | 2 | 37.7 | 18.6 | 0.0940 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 2 | 34.3 | 370.4 | 0.0002 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 1 | 41.6 | 91.7 | 0.0004 | 0 |
| [AS205923](https://asrank.caida.org/asns/205923) | 1 | 45.0 | 24.5 | 0.1160 | 0 |
| [AS211147](https://asrank.caida.org/asns/211147) | 1 | 43.1 | 109.2 | 0.1150 | 0 |
| [AS216325](https://asrank.caida.org/asns/216325) | 1 | 40.9 | 90.9 | 0.0000 | 0 |

### October 2026

Only 3.8% of schools (82 of 2,144) are underserved (RTT $\geq 46.5$ ms and loss $\geq 0.0739$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2,144**
- Underserved (top quartile RTT + loss): **82** (3.8%)
- Thresholds: RTT $\geq 46.5$ ms, loss $\geq 0.0739$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 364 | 42.2 | 65.2 | 0.0498 | 13 |
| [AS42313](https://asrank.caida.org/asns/42313) | 279 | 30.2 | 47.2 | 0.0171 | 0 |
| [AS50616](https://asrank.caida.org/asns/50616) | 197 | 60.3 | 22.6 | 0.0005 | 7 |
| [AS209442](https://asrank.caida.org/asns/209442) | 154 | 38.3 | 53.8 | 0.0577 | 5 |
| [AS198279](https://asrank.caida.org/asns/198279) | 127 | 33.6 | 90.9 | 0.0109 | 2 |
| [AS21183](https://asrank.caida.org/asns/21183) | 106 | 42.6 | 59.4 | 0.0058 | 2 |
| [AS50973](https://asrank.caida.org/asns/50973) | 90 | 50.7 | 31.9 | 0.0000 | 0 |
| [AS57388](https://asrank.caida.org/asns/57388) | 77 | 5.5 | 50.6 | 0.0035 | 0 |
| [AS29238](https://asrank.caida.org/asns/29238) | 70 | 46.9 | 80.8 | 0.0995 | 24 |
| [AS57070](https://asrank.caida.org/asns/57070) | 61 | 13.5 | 92.4 | 0.0035 | 0 |
| [AS209277](https://asrank.caida.org/asns/209277) | 50 | 40.2 | 90.2 | 0.0165 | 0 |
| [AS210125](https://asrank.caida.org/asns/210125) | 50 | 31.3 | 85.9 | 0.0002 | 0 |
| [AS210003](https://asrank.caida.org/asns/210003) | 47 | 26.2 | 42.0 | 0.0548 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 42 | 14.3 | 45.4 | 0.0018 | 0 |
| [AS205110](https://asrank.caida.org/asns/205110) | 40 | 54.2 | 59.8 | 0.0369 | 3 |
| [AS207502](https://asrank.caida.org/asns/207502) | 40 | 28.5 | 48.5 | 0.0544 | 0 |
| [AS201249](https://asrank.caida.org/asns/201249) | 36 | 47.1 | 46.2 | 0.0001 | 0 |
| [AS216312](https://asrank.caida.org/asns/216312) | 36 | 27.4 | 80.7 | 0.0002 | 1 |
| [AS199276](https://asrank.caida.org/asns/199276) | 35 | 34.5 | 71.1 | 0.0001 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 32 | 48.8 | 32.1 | 0.0844 | 19 |
| [AS205244](https://asrank.caida.org/asns/205244) | 24 | 35.6 | 84.1 | 0.0065 | 0 |
| [AS212637](https://asrank.caida.org/asns/212637) | 22 | 19.8 | 89.5 | 0.0475 | 0 |
| [AS215910](https://asrank.caida.org/asns/215910) | 19 | 31.6 | 90.6 | 0.0000 | 0 |
| [AS216325](https://asrank.caida.org/asns/216325) | 16 | 27.3 | 91.7 | 0.0000 | 0 |
| [AS39611](https://asrank.caida.org/asns/39611) | 13 | 38.6 | 41.8 | 0.0529 | 0 |
| [AS211385](https://asrank.caida.org/asns/211385) | 12 | 38.6 | 100.4 | 0.1269 | 0 |
| [AS215773](https://asrank.caida.org/asns/215773) | 10 | 44.1 | 90.9 | 0.0000 | 0 |
| [AS207876](https://asrank.caida.org/asns/207876) | 10 | 35.2 | 73.1 | 0.0143 | 0 |
| [AS211458](https://asrank.caida.org/asns/211458) | 10 | 47.3 | 25.6 | 0.0967 | 3 |
| [AS204894](https://asrank.caida.org/asns/204894) | 9 | 2.7 | 94.6 | 0.0000 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 8 | 5.4 | 44.0 | 0.0024 | 0 |
| [AS47394](https://asrank.caida.org/asns/47394) | 7 | 30.6 | 71.1 | 0.0426 | 0 |
| [AS211210](https://asrank.caida.org/asns/211210) | 6 | 41.4 | 70.0 | 0.0098 | 1 |
| [AS211356](https://asrank.caida.org/asns/211356) | 5 | 35.4 | 43.0 | 0.0106 | 0 |
| [AS202080](https://asrank.caida.org/asns/202080) | 5 | 43.1 | 57.0 | 0.0505 | 0 |
| [AS202433](https://asrank.caida.org/asns/202433) | 5 | 27.6 | 27.9 | 0.0391 | 0 |
| [AS209240](https://asrank.caida.org/asns/209240) | 5 | 41.4 | 90.4 | 0.0200 | 1 |
| [AS198890](https://asrank.caida.org/asns/198890) | 5 | 42.6 | 79.2 | 0.0002 | 0 |
| [AS211147](https://asrank.caida.org/asns/211147) | 3 | 43.6 | 55.7 | 0.0046 | 0 |
| [AS201967](https://asrank.caida.org/asns/201967) | 3 | 7.7 | 43.3 | 0.0009 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 3 | 1.9 | 91.0 | 0.1032 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 3 | 32.1 | 73.6 | 0.0022 | 0 |
| [AS212766](https://asrank.caida.org/asns/212766) | 2 | 27.9 | 81.1 | 0.0187 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1 | 48.7 | 5.6 | 0.1031 | 1 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 32.7 | 1.9 | 0.0000 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 1 | 44.9 | 91.5 | 0.0006 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 1 | 31.2 | 704.0 | 0.0000 | 0 |
| [AS204816](https://asrank.caida.org/asns/204816) | 1 | 39.8 | 45.5 | 0.0000 | 0 |
| [AS212752](https://asrank.caida.org/asns/212752) | 1 | 64.6 | 87.0 | 0.0244 | 0 |

### November 2026

Only 2.6% of schools (50 of 1,887) are underserved (RTT $\geq 46.3$ ms and loss $\geq 0.0720$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,887**
- Underserved (top quartile RTT + loss): **50** (2.6%)
- Thresholds: RTT $\geq 46.3$ ms, loss $\geq 0.0720$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS35047](https://asrank.caida.org/asns/35047) | 335 | 26.2 | 75.9 | 0.0316 | 9 |
| [AS42313](https://asrank.caida.org/asns/42313) | 244 | 29.8 | 57.5 | 0.0263 | 0 |
| [AS50616](https://asrank.caida.org/asns/50616) | 139 | 60.3 | 17.5 | 0.0006 | 3 |
| [AS209442](https://asrank.caida.org/asns/209442) | 125 | 38.4 | 54.4 | 0.0387 | 3 |
| [AS198279](https://asrank.caida.org/asns/198279) | 119 | 26.3 | 91.3 | 0.0115 | 5 |
| [AS21183](https://asrank.caida.org/asns/21183) | 91 | 48.3 | 53.5 | 0.0052 | 5 |
| [AS50973](https://asrank.caida.org/asns/50973) | 78 | 54.9 | 28.8 | 0.0001 | 2 |
| [AS29238](https://asrank.caida.org/asns/29238) | 70 | 45.7 | 47.8 | 0.1085 | 8 |
| [AS57388](https://asrank.caida.org/asns/57388) | 58 | 19.5 | 48.7 | 0.0120 | 0 |
| [AS210125](https://asrank.caida.org/asns/210125) | 53 | 32.1 | 73.7 | 0.0184 | 3 |
| [AS210003](https://asrank.caida.org/asns/210003) | 50 | 26.2 | 46.1 | 0.0548 | 0 |
| [AS57070](https://asrank.caida.org/asns/57070) | 49 | 13.5 | 92.4 | 0.0006 | 0 |
| [AS207502](https://asrank.caida.org/asns/207502) | 44 | 29.6 | 43.8 | 0.0230 | 3 |
| [AS216312](https://asrank.caida.org/asns/216312) | 39 | 26.1 | 90.9 | 0.0001 | 0 |
| [AS205110](https://asrank.caida.org/asns/205110) | 39 | 51.3 | 76.2 | 0.0373 | 2 |
| [AS209277](https://asrank.caida.org/asns/209277) | 38 | 40.0 | 90.8 | 0.0183 | 0 |
| [AS201249](https://asrank.caida.org/asns/201249) | 37 | 45.8 | 46.6 | 0.0001 | 0 |
| [AS199276](https://asrank.caida.org/asns/199276) | 33 | 38.7 | 73.7 | 0.0001 | 0 |
| [AS209302](https://asrank.caida.org/asns/209302) | 31 | 14.2 | 43.4 | 0.0050 | 0 |
| [AS209839](https://asrank.caida.org/asns/209839) | 29 | 38.6 | 32.3 | 0.0832 | 1 |
| [AS215910](https://asrank.caida.org/asns/215910) | 23 | 30.3 | 90.7 | 0.0024 | 0 |
| [AS205244](https://asrank.caida.org/asns/205244) | 23 | 35.3 | 66.3 | 0.0112 | 0 |
| [AS39611](https://asrank.caida.org/asns/39611) | 15 | 39.7 | 27.8 | 0.0499 | 0 |
| [AS216325](https://asrank.caida.org/asns/216325) | 15 | 28.6 | 90.8 | 0.0000 | 0 |
| [AS212637](https://asrank.caida.org/asns/212637) | 13 | 42.0 | 84.4 | 0.0629 | 0 |
| [AS211458](https://asrank.caida.org/asns/211458) | 9 | 43.6 | 19.5 | 0.0924 | 2 |
| [AS211385](https://asrank.caida.org/asns/211385) | 8 | 44.6 | 93.2 | 0.1696 | 1 |
| [AS47394](https://asrank.caida.org/asns/47394) | 7 | 31.2 | 57.8 | 0.0172 | 0 |
| [AS211210](https://asrank.caida.org/asns/211210) | 7 | 28.1 | 90.5 | 0.0576 | 1 |
| [AS207876](https://asrank.caida.org/asns/207876) | 7 | 35.9 | 79.4 | 0.0089 | 0 |
| [AS60471](https://asrank.caida.org/asns/60471) | 7 | 4.7 | 41.3 | 0.0358 | 0 |
| [AS202433](https://asrank.caida.org/asns/202433) | 7 | 30.9 | 20.0 | 0.0277 | 0 |
| [AS204894](https://asrank.caida.org/asns/204894) | 5 | 2.7 | 93.5 | 0.0000 | 0 |
| [AS211356](https://asrank.caida.org/asns/211356) | 5 | 16.8 | 105.6 | 0.0013 | 0 |
| [AS201967](https://asrank.caida.org/asns/201967) | 5 | 8.7 | 41.6 | 0.0019 | 0 |
| [AS209240](https://asrank.caida.org/asns/209240) | 4 | 41.5 | 89.9 | 0.0252 | 1 |
| [AS215773](https://asrank.caida.org/asns/215773) | 4 | 29.5 | 31.6 | 0.0002 | 0 |
| [AS198890](https://asrank.caida.org/asns/198890) | 4 | 42.4 | 77.0 | 0.0057 | 0 |
| [AS205278](https://asrank.caida.org/asns/205278) | 4 | 16.6 | 91.8 | 0.1533 | 0 |
| [AS202080](https://asrank.caida.org/asns/202080) | 3 | 39.7 | 57.5 | 0.0569 | 0 |
| [AS60352](https://asrank.caida.org/asns/60352) | 3 | 47.7 | 90.6 | 0.0012 | 0 |
| [AS212752](https://asrank.caida.org/asns/212752) | 2 | 56.3 | 43.0 | 0.0118 | 0 |
| [AS211147](https://asrank.caida.org/asns/211147) | 2 | 43.8 | 55.1 | 0.1177 | 0 |
| [AS35444](https://asrank.caida.org/asns/35444) | 1 | 24.9 | 90.8 | 0.0362 | 0 |
| [AS202558](https://asrank.caida.org/asns/202558) | 1 | 55.3 | 29.3 | 0.0728 | 1 |
| [AS215883](https://asrank.caida.org/asns/215883) | 1 | 27.4 | 41.0 | 0.0319 | 0 |
| [AS216046](https://asrank.caida.org/asns/216046) | 1 | 27.0 | 6.8 | 0.0976 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 37,857 of 44,065 traceroutes (85.9%) were attributed to a school, covering 765 of 765 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 5065 client IPs carry 765 schools: counting IPs overstates the school count by $6.62\times$. 1114 IPs (22.0%) serve more than one school (up to 16), and 603 schools (78.8%) appear on more than one IP (up to 200). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 724 schools with at least 5 attributed tests, median RTT across schools is 30 ms and 30 (4.1%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 0.2% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 71% of the variance in school median RTT (log scale; 28 ISPs, 704 schools), leaving 29% unexplained. Most of the gap between schools is therefore explained by *which* ISP they are on, making procurement the lever rather than routing. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.18$ | $<10^{-4}$ | 724 | yes |
| AS path length vs median RTT | $+0.37$ | $<10^{-4}$ | 724 | yes |
| Transit countries vs median RTT | $+0.60$ | $<10^{-4}$ | 724 | yes |
| Path churn vs median loss | $-0.15$ | $<10^{-4}$ | 724 | yes |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 5 distinct IXPs; 62 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 48 | 0.1% | 21 | ITCOM Shpk ([AS57070](https://asrank.caida.org/asns/57070)), Vodafone Albania Sh.A. ([AS209302](https://asrank.caida.org/asns/209302)) |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 10 | 0.0% | 5 | Abissnet sh.a. ([AS35047](https://asrank.caida.org/asns/35047)) |
| [MIX-IT](https://www.peeringdb.com/search?q=MIX-IT) | 8 | 0.0% | 4 | Netway Broadband LTD ([AS198890](https://asrank.caida.org/asns/198890)), Tele.Co.Albania SHPK ([AS199276](https://asrank.caida.org/asns/199276)) |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 4 | 0.0% | 2 | Albtelecom Sh.a. ([AS42313](https://asrank.caida.org/asns/42313)) |
| [ANIX](https://www.peeringdb.com/search?q=ANIX) | 2 | 0.0% | 1 | Artur Imeraj trading as FIRST.COM ([AS205244](https://asrank.caida.org/asns/205244)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `09176bfd` | Abissnet sh.a. ([AS35047](https://asrank.caida.org/asns/35047)) | Tirana-Tiranë-AL | 33 | 115 | 1.3 | 0.231 | 0% | — | 4 | yes |
| `2d3c0121` | Abissnet sh.a. ([AS35047](https://asrank.caida.org/asns/35047)) | Tirana-Tiranë-AL | 250 | 96 | 1.0 | 0.001 | 0% | — | 4 |  |
| `4799ea6e` | NEXT-TV SHPK ([AS205110](https://asrank.caida.org/asns/205110)) | Tirana-Tiranë-AL | 18 | 74 | 3.0 | 0.005 | 0% | — | 6 |  |
| `60719889` | Abissnet sh.a. ([AS35047](https://asrank.caida.org/asns/35047)) | Tirana-Tiranë-AL | 22 | 67 | 0.4 | 0.014 | 0% | — | 4 |  |
| `0132da8f` | Albanian Telecommunications Union SH. P.K. ([AS198279](https://asrank.caida.org/asns/198279)) | Elbasan-Elbasan-AL | 18 | 67 | 125.1 | 0.135 | 0% | — | 4 | yes |
| `8d398625` | Abissnet sh.a. ([AS35047](https://asrank.caida.org/asns/35047)) | Tirana-Tiranë-AL | 41 | 66 | 0.2 | 0.000 | 0% | — | 4 |  |
| `17684913` | Business Strategic Solution SHPK ([AS212752](https://asrank.caida.org/asns/212752)) | Tirana-Tiranë-AL | 6 | 66 | 87.5 | 0.029 | 0% | — | 7 |  |
| `1c0b1c27` | Telekom Albania SH.A ([AS50616](https://asrank.caida.org/asns/50616)) | Tirana-Tiranë-AL | 60 | 64 | 22.4 | 0.001 | 0% | — | 4 |  |
| `6eeaba5e` | Telekom Albania SH.A ([AS50616](https://asrank.caida.org/asns/50616)) | Tirana-Tiranë-AL | 54 | 63 | 30.6 | 0.000 | 0% | — | 4 |  |
| `633464fb` | Telekom Albania SH.A ([AS50616](https://asrank.caida.org/asns/50616)) | Tirana-Tiranë-AL | 27 | 63 | 41.9 | 0.000 | 0% | — | 4 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Abissnet sh.a. | [AS35047](https://asrank.caida.org/asns/35047) | 185 | 26 | 5 | 0% ± 2% | 3 |
| Albtelecom Sh.a. | [AS42313](https://asrank.caida.org/asns/42313) | 107 | 29 | 9 | 0% ± 1% | 1 |
| Telekom Albania SH.A | [AS209442](https://asrank.caida.org/asns/209442) | 67 | 45 | 7 | 0% ± 0% | 3 |
| Albanian Telecommunications Union SH. P.K. | [AS198279](https://asrank.caida.org/asns/198279) | 48 | 26 | 1 | 0% ± 0% | 1 |
| I.B.C shpk | [AS57388](https://asrank.caida.org/asns/57388) | 32 | 19 | 2 | 0% ± 0% | 0 |
| Nisatel LTD | [AS29238](https://asrank.caida.org/asns/29238) | 30 | 45 | 3 | 0% ± 0% | 15 |
| Telekom Albania SH.A | [AS50616](https://asrank.caida.org/asns/50616) | 24 | 59 | 3 | 0% ± 0% | 1 |
| ABCOM Shpk | [AS21183](https://asrank.caida.org/asns/21183) | 23 | 36 | 17 | 0% ± 1% | 0 |
| IPRO Sh.p.k. | [AS201249](https://asrank.caida.org/asns/201249) | 22 | 46 | 3 | 0% ± 0% | 3 |
| Albtelecom Sh.a. | [AS209839](https://asrank.caida.org/asns/209839) | 18 | 38 | 2 | 0% ± 0% | 1 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 12,870 of 37,857 attributed tests (34.0%) reported a Wi-Fi link, across 375 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **6% of Wi-Fi tests (720, across 117 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.47 km from the school GIGA has registered, but 25 km at the 90th percentile and 163 km at worst, with 1,502 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 305 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 234 | 77% |
| Generation | 802.11ac | 57 | 19% |
| Generation | 802.11ax | 10 | 3% |
| Generation | 802.11g | 2 | 1% |
| Band | 2.4 GHz | 243 | 80% |
| Band | 5 GHz | 62 | 20% |
| Security | WPA2 | 286 | 94% |
| Security | Open | 8 | 3% |
| Security | WPA3 | 5 | 2% |
| Security | WPA/WEP (legacy) | 4 | 1% |

12 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 34.4 Mb/s — a ratio of 0.21. Only 16.9% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

441 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.21$ | $2.7\times 10^{-4}$ | 303 | yes |
| Signal strength vs RTT | $+0.00$ | $0.976$ | 303 | no |
| Signal strength vs loss | $+0.00$ | $0.998$ | 303 | no |
| Radio rate vs throughput | $+0.42$ | $<10^{-4}$ | 303 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 10% (2 groups, 305 schools); Wi-Fi generation explains 9% (3 groups, 301 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 243 | 31.8 | 130 | -52 | 37 |
| 5 GHz | 62 | 68.4 | 390 | -54 | 30 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 234 | 32.1 | 130 | 37 |
| 802.11ac | 57 | 68.0 | 390 | 29 |
| 802.11ax | 10 | 39.5 | 260 | 41 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### February 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### March 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### April 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### May 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### June 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### July 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### August 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### September 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### October 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### November 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### December 2025

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### January 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### February 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._


### March 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

There is a pronounced diurnal RTT swing of **25.2 ms** between the best hour (22:00, 38.6 ms) and the worst (04:00, 63.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (810 tests); quietest: 04:00 (5)
- Median RTT: best at 22:00 (38.6 ms), worst at 04:00 (63.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 278 | 49.9 | 83.4 | 0.0491 |
| Tuesday | 889 | 43.6 | 76.5 | 0.0684 |
| Wednesday | 666 | 25.6 | 78.7 | 0.0485 |
| Thursday | 1,542 | 55.1 | 76.5 | 0.0707 |
| Friday | 672 | 65.0 | 75.3 | 0.0844 |
| Saturday | 242 | 63.9 | 85.2 | 0.0571 |
| Sunday | 155 | 49.4 | 87.9 | 0.0801 |

- Tests/day: mean=127, min=1, max=839
- IPs/day: mean=22

### April 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (5.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,326 tests); quietest: 05:00 (43)
- Median RTT: best at 20:00 (40.7 ms), worst at 21:00 (45.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,677 | 26.5 | 63.9 | 0.0438 |
| Tuesday | 4,962 | 44.9 | 59.2 | 0.0566 |
| Wednesday | 4,943 | 45.2 | 67.6 | 0.0502 |
| Thursday | 4,908 | 44.8 | 64.4 | 0.0488 |
| Friday | 4,209 | 44.3 | 61.1 | 0.0503 |
| Saturday | 808 | 44.8 | 79.3 | 0.0390 |
| Sunday | 794 | 44.5 | 83.1 | 0.0393 |

- Tests/day: mean=784, min=39, max=1,880
- IPs/day: mean=142

### May 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (9.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (8,900 tests); quietest: 05:00 (122)
- Median RTT: best at 03:00 (25.5 ms), worst at 22:00 (34.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7,983 | 29.1 | 57.5 | 0.0407 |
| Tuesday | 8,329 | 33.1 | 59.1 | 0.0390 |
| Wednesday | 7,240 | 41.8 | 58.2 | 0.0427 |
| Thursday | 7,290 | 26.2 | 65.9 | 0.0318 |
| Friday | 7,846 | 26.3 | 62.2 | 0.0412 |
| Saturday | 2,116 | 28.1 | 73.1 | 0.0298 |
| Sunday | 2,096 | 28.9 | 68.6 | 0.0317 |

- Tests/day: mean=1,100, min=48, max=3,261
- IPs/day: mean=260

### June 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (16.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,678 tests); quietest: 05:00 (71)
- Median RTT: best at 03:00 (26.2 ms), worst at 21:00 (42.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6,989 | 28.9 | 56.0 | 0.0273 |
| Tuesday | 4,449 | 29.3 | 61.7 | 0.0232 |
| Wednesday | 5,624 | 29.1 | 58.9 | 0.0274 |
| Thursday | 3,836 | 32.5 | 58.5 | 0.0330 |
| Friday | 4,643 | 29.0 | 57.0 | 0.0262 |
| Saturday | 1,650 | 32.7 | 55.4 | 0.0245 |
| Sunday | 1,600 | 33.2 | 55.3 | 0.0195 |

- Tests/day: mean=823, min=14, max=1,756
- IPs/day: mean=323

### July 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (13.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,577 tests); quietest: 04:00 (68)
- Median RTT: best at 08:00 (34.0 ms), worst at 23:00 (47.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,057 | 39.0 | 51.2 | 0.0170 |
| Tuesday | 3,279 | 40.1 | 53.2 | 0.0195 |
| Wednesday | 3,547 | 37.5 | 55.7 | 0.0223 |
| Thursday | 3,384 | 37.5 | 52.2 | 0.0207 |
| Friday | 3,306 | 36.1 | 59.6 | 0.0210 |
| Saturday | 1,662 | 41.2 | 49.8 | 0.0235 |
| Sunday | 1,479 | 40.8 | 50.0 | 0.0176 |

- Tests/day: mean=505, min=22, max=1,035
- IPs/day: mean=233

### August 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (16.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,535 tests); quietest: 04:00 (63)
- Median RTT: best at 03:00 (29.8 ms), worst at 20:00 (46.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,953 | 39.9 | 54.1 | 0.0247 |
| Tuesday | 2,031 | 43.3 | 54.3 | 0.0244 |
| Wednesday | 2,028 | 35.2 | 55.1 | 0.0234 |
| Thursday | 2,064 | 37.9 | 58.3 | 0.0230 |
| Friday | 1,963 | 38.4 | 52.3 | 0.0185 |
| Saturday | 1,940 | 39.2 | 47.9 | 0.0219 |
| Sunday | 1,753 | 39.4 | 49.7 | 0.0213 |

- Tests/day: mean=378, min=39, max=1,050
- IPs/day: mean=178

### September 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (12.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (8,082 tests); quietest: 05:00 (100)
- Median RTT: best at 00:00 (32.7 ms), worst at 21:00 (45.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6,114 | 37.0 | 54.5 | 0.0205 |
| Tuesday | 8,366 | 39.9 | 56.1 | 0.0247 |
| Wednesday | 8,211 | 36.7 | 57.7 | 0.0232 |
| Thursday | 6,669 | 34.2 | 57.1 | 0.0210 |
| Friday | 6,174 | 36.2 | 56.5 | 0.0212 |
| Saturday | 2,495 | 40.8 | 51.3 | 0.0123 |
| Sunday | 2,376 | 38.7 | 51.3 | 0.0133 |

- Tests/day: mean=1,063, min=49, max=2,056
- IPs/day: mean=427

### October 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

RTT variation across the day is modest (11.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (12,127 tests); quietest: 04:00 (121)
- Median RTT: best at 19:00 (36.9 ms), worst at 22:00 (48.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8,807 | 36.6 | 56.1 | 0.0299 |
| Tuesday | 8,874 | 41.1 | 55.8 | 0.0285 |
| Wednesday | 9,099 | 43.3 | 58.2 | 0.0333 |
| Thursday | 10,642 | 41.9 | 57.8 | 0.0355 |
| Friday | 9,943 | 32.2 | 57.9 | 0.0275 |
| Saturday | 2,608 | 36.6 | 53.4 | 0.0296 |
| Sunday | 2,132 | 38.0 | 52.9 | 0.0244 |

- Tests/day: mean=1,336, min=34, max=2,460
- IPs/day: mean=458

### November 2026

_Day-of-week and hour-of-day are in local time (Europe/Tirane)._

There is a pronounced diurnal RTT swing of **26.7 ms** between the best hour (03:00, 26.2 ms) and the worst (23:00, 52.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (10,515 tests); quietest: 04:00 (86)
- Median RTT: best at 03:00 (26.2 ms), worst at 23:00 (52.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7,284 | 32.6 | 57.8 | 0.0301 |
| Tuesday | 8,600 | 37.1 | 58.8 | 0.0338 |
| Wednesday | 8,408 | 34.0 | 60.4 | 0.0320 |
| Thursday | 8,364 | 35.4 | 59.0 | 0.0341 |
| Friday | 7,567 | 27.0 | 60.5 | 0.0331 |
| Saturday | 1,680 | 30.0 | 65.3 | 0.0202 |
| Sunday | 2,162 | 35.4 | 56.1 | 0.0171 |

- Tests/day: mean=1,160, min=24, max=2,304
- IPs/day: mean=396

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

Reachability is low at 0.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 0.0% of traceroutes reach the destination ASN


**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 0 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 69.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| sof01 | 76.0% | 96 |
| sof02 | 82.0% | 111 |
| tgd01 | 68.9% | 4,237 |

The median detour ratio $\rho = 12.64$ is substantially above 1.0, indicating that typical school traffic travels roughly 12.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 20.16$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=20.16, median=12.64
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| sof01 | 5.85 | 2.40 | 96 |
| sof02 | 15.37 | 19.20 | 111 |
| tgd01 | 20.61 | 12.65 | 4,237 |

Path stability is moderate: 51.1% of flows use a single AS path, with an average of 1.50 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 176
- Mean distinct AS paths per flow: 1.50
- Flows with a single stable path: 51.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 246 / 4,444 measurements have a reverse traceroute (5.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.8, reverse: 4.0

### April 2026

Reachability is low at 62.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| sof01 | 83.7% | 424 |
| sof02 | 85.3% | 457 |
| tgd01 | 61.5% | 23,420 |

The median detour ratio $\rho = 10.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.59, median=10.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| sof01 | 2.49 | 2.22 | 424 |
| sof02 | 8.83 | 9.08 | 457 |
| tgd01 | 12.85 | 10.07 | 23,420 |

Path stability is high: 89.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 995
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 89.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,429 / 24,301 measurements have a reverse traceroute (18.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.8, reverse: 4.0

### May 2026

Reachability is low at 53.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 53.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 104 |
| ams11 | 100.0% | 4 |
| ams15830 | 100.0% | 67 |
| ams396982 | 100.0% | 72 |
| ath03 | 0.0% | 6 |
| beg01 | 39.3% | 56 |
| chs396982 | 0.0% | 1 |
| cmh396982 | 0.0% | 60 |
| mia02 | 100.0% | 120 |
| mia04 | 100.0% | 82 |
| mia05 | 100.0% | 89 |
| mil05 | 100.0% | 6 |
| mil06 | 100.0% | 6 |
| mil07 | 100.0% | 5 |
| mil09 | 100.0% | 2 |
| oma02 | 100.0% | 1 |
| oma396982 | 0.0% | 59 |
| sof01 | 52.7% | 888 |
| sof02 | 53.5% | 909 |
| tgd01 | 51.5% | 39,302 |
| yul03 | 100.0% | 258 |
| yul06 | 100.0% | 269 |
| yul08 | 100.0% | 50 |
| yyz06 | 100.0% | 1 |
| zrh02 | 100.0% | 483 |

The median detour ratio $\rho = 10.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 21.69$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=21.69, median=10.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 2.49 | 2.59 | 104 |
| ams11 | 2.32 | 2.36 | 4 |
| ams15830 | 306.79 | 305.12 | 67 |
| ams396982 | 1.13 | 1.01 | 72 |
| ath03 | 3.79 | 3.84 | 6 |
| beg01 | 5.33 | 7.11 | 56 |
| chs396982 | 13.88 | 13.88 | 1 |
| cmh396982 | 18.38 | 18.38 | 60 |
| mia02 | 1.28 | 1.29 | 120 |
| mia04 | 1.04 | 1.04 | 82 |
| mia05 | 1.09 | 1.09 | 89 |
| mil05 | 1.20 | 1.20 | 6 |
| mil06 | 1.03 | 1.03 | 6 |
| mil07 | 11.25 | 13.59 | 5 |
| mil09 | 4.74 | 4.74 | 2 |
| oma02 | 8.18 | 8.18 | 1 |
| oma396982 | 8.18 | 8.18 | 59 |
| sof01 | 3.54 | 2.22 | 888 |
| sof02 | 6.68 | 9.08 | 909 |
| tgd01 | 13.61 | 10.07 | 39,302 |
| yul03 | 1071.17 | 1071.08 | 258 |
| yul06 | 1.09 | 1.12 | 269 |
| yul08 | 1006.94 | 1071.08 | 50 |
| yyz06 | 1.00 | 1.00 | 1 |
| zrh02 | 74.18 | 1.75 | 483 |

Path stability is high: 86.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,119
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 86.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7,089 / 42,900 measurements have a reverse traceroute (16.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.7, reverse: 4.2

### June 2026

Reachability is low at 42.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 0.0% | 7 |
| beg01 | 19.1% | 89 |
| sof01 | 44.6% | 625 |
| sof02 | 47.9% | 682 |
| tgd01 | 42.7% | 27,388 |

The median detour ratio $\rho = 10.07$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.71, median=10.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 4.43 | 4.82 | 7 |
| beg01 | 4.25 | 4.14 | 89 |
| sof01 | 3.96 | 2.31 | 625 |
| sof02 | 4.71 | 2.36 | 682 |
| tgd01 | 13.14 | 10.29 | 27,388 |

Path stability is moderate: 74.5% of flows use a single AS path, with an average of 1.30 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,191
- Mean distinct AS paths per flow: 1.30
- Flows with a single stable path: 74.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,885 / 28,791 measurements have a reverse traceroute (20.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.7, reverse: 4.2

### July 2026

Reachability is low at 34.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 34.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 0.0% | 9 |
| beg01 | 7.1% | 42 |
| fog202870 | 39.3% | 89 |
| sof01 | 39.8% | 304 |
| sof02 | 41.9% | 339 |
| tgd01 | 34.3% | 18,931 |

The median detour ratio $\rho = 9.97$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.19, median=9.97
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 23.76 | 32.14 | 9 |
| beg01 | 4.91 | 4.15 | 42 |
| fog202870 | 5.87 | 5.15 | 89 |
| sof01 | 3.90 | 2.40 | 304 |
| sof02 | 5.19 | 6.44 | 339 |
| tgd01 | 12.49 | 10.29 | 18,931 |

Path stability is high: 84.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,728
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 84.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,033 / 19,714 measurements have a reverse traceroute (20.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.7, reverse: 4.2

### August 2026

Reachability is low at 51.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 51.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 0.0% | 28 |
| bcn01 | 100.0% | 1 |
| beg01 | 50.0% | 52 |
| fog202870 | 41.8% | 196 |
| lax06 | 100.0% | 1 |
| par05 | 100.0% | 1 |
| prg05 | 0.0% | 1 |
| sof01 | 62.5% | 269 |
| sof02 | 60.9% | 248 |
| tgd01 | 51.1% | 13,935 |

The median detour ratio $\rho = 10.30$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=11.37, median=10.30
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 5.41 | 4.78 | 28 |
| bcn01 | 1.08 | 1.08 | 1 |
| beg01 | 5.15 | 4.31 | 52 |
| fog202870 | 6.21 | 5.18 | 196 |
| lax06 | 1.16 | 1.16 | 1 |
| par05 | 2.40 | 2.40 | 1 |
| prg05 | 1.76 | 1.76 | 1 |
| sof01 | 4.34 | 2.51 | 269 |
| sof02 | 5.27 | 3.20 | 248 |
| tgd01 | 11.73 | 10.39 | 13,935 |

Path stability is high: 92.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,312
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,332 / 14,732 measurements have a reverse traceroute (29.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 4.0, reverse: 4.1

### September 2026

Reachability is low at 48.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 48.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams15830 | 0.0% | 2 |
| ath03 | 0.0% | 27 |
| beg01 | 40.0% | 165 |
| fog202870 | 50.3% | 437 |
| sof01 | 57.4% | 714 |
| sof02 | 56.3% | 686 |
| tgd01 | 48.7% | 38,374 |

The median detour ratio $\rho = 10.44$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.44, median=10.44
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams15830 | 1.58 | 1.58 | 2 |
| ath03 | 4.93 | 5.15 | 27 |
| beg01 | 5.45 | 4.29 | 165 |
| fog202870 | 7.87 | 5.17 | 437 |
| sof01 | 3.98 | 2.36 | 714 |
| sof02 | 6.51 | 6.42 | 686 |
| tgd01 | 12.79 | 10.46 | 38,374 |

Path stability is moderate: 64.5% of flows use a single AS path, with an average of 1.40 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,055
- Mean distinct AS paths per flow: 1.40
- Flows with a single stable path: 64.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 12,709 / 40,405 measurements have a reverse traceroute (31.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.9, reverse: 4.1

### October 2026

Reachability is low at 45.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 45.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 0.0% | 10 |
| beg01 | 22.3% | 184 |
| ber03 | 100.0% | 14 |
| dfw02 | 0.0% | 3 |
| dfw08 | 0.0% | 1 |
| dfw15830 | 0.0% | 1 |
| fog202870 | 58.2% | 536 |
| sof01 | 51.1% | 937 |
| sof02 | 49.9% | 901 |
| tgd01 | 45.2% | 49,518 |

The median detour ratio $\rho = 10.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=11.56, median=10.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 5.04 | 5.14 | 10 |
| beg01 | 5.54 | 4.28 | 184 |
| ber03 | 2.31 | 2.33 | 14 |
| dfw02 | 1.12 | 1.16 | 3 |
| dfw08 | 1.09 | 1.09 | 1 |
| dfw15830 | 3.16 | 3.16 | 1 |
| fog202870 | 6.32 | 5.17 | 536 |
| sof01 | 3.83 | 2.36 | 937 |
| sof02 | 6.33 | 6.44 | 901 |
| tgd01 | 11.89 | 10.37 | 49,518 |

Path stability is moderate: 75.7% of flows use a single AS path, with an average of 1.28 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,316
- Mean distinct AS paths per flow: 1.28
- Flows with a single stable path: 75.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17,531 / 52,105 measurements have a reverse traceroute (33.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.8, reverse: 4.1

### November 2026

Reachability is low at 66.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 66.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 20.0% | 10 |
| beg01 | 40.5% | 111 |
| cmh396982 | 0.0% | 1 |
| den02 | 0.0% | 1 |
| den05 | 0.0% | 1 |
| dfw02 | 56.5% | 23 |
| dfw03 | 58.8% | 17 |
| dfw08 | 39.1% | 23 |
| dfw15830 | 57.1% | 21 |
| dfw396982 | 40.0% | 25 |
| fog202870 | 51.7% | 414 |
| lga04 | 75.5% | 98 |
| lga05 | 67.3% | 113 |
| lga06 | 63.6% | 88 |
| lga08 | 65.6% | 96 |
| mia04 | 0.0% | 3 |
| oma03 | 28.6% | 7 |
| sof01 | 77.2% | 895 |
| sof02 | 73.2% | 843 |
| tgd01 | 66.3% | 41,275 |

The median detour ratio $\rho = 10.72$ is substantially above 1.0, indicating that typical school traffic travels roughly 10.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.73, median=10.72
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 5.49 | 5.29 | 10 |
| beg01 | 4.92 | 1.17 | 111 |
| cmh396982 | 1.08 | 1.08 | 1 |
| den02 | 1.14 | 1.14 | 1 |
| den05 | 1.14 | 1.14 | 1 |
| dfw02 | 1.07 | 1.09 | 23 |
| dfw03 | 1.08 | 1.05 | 17 |
| dfw08 | 1.08 | 1.08 | 23 |
| dfw15830 | 1.08 | 1.08 | 21 |
| dfw396982 | 1.14 | 1.09 | 25 |
| fog202870 | 5.81 | 5.18 | 414 |
| lga04 | 1.07 | 1.06 | 98 |
| lga05 | 1.05 | 1.06 | 113 |
| lga06 | 1.08 | 1.07 | 88 |
| lga08 | 1.07 | 1.07 | 96 |
| mia04 | 1.15 | 1.15 | 3 |
| oma03 | 1.21 | 1.24 | 7 |
| sof01 | 3.67 | 2.36 | 895 |
| sof02 | 6.52 | 6.46 | 843 |
| tgd01 | 13.29 | 10.72 | 41,275 |

Path stability is high: 86.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,068
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 86.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 16,073 / 44,065 measurements have a reverse traceroute (36.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 4.0, reverse: 4.1

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### March 2026

The single largest RTT contributor is **AS5391**, adding a mean of **8.9 ms** per traceroute (20.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS5391](https://asrank.caida.org/asns/5391) | 8.9 | 6.3 | 20.4% | 4,229 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.1 | 5.5 | 13.4% | 4,229 |
| [AS35047](https://asrank.caida.org/asns/35047) | 9.9 | 1.2 | 22.9% | 3,026 |
| [AS174](https://asrank.caida.org/asns/174) | 23.6 | 26.1 | 56.1% | 2,757 |
| [AS1299](https://asrank.caida.org/asns/1299) | 57.3 | 57.8 | 87.4% | 1,662 |
| [AS1273](https://asrank.caida.org/asns/1273) | 16.8 | 14.0 | 36.4% | 433 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.1 | 6.1 | 28.2% | 96 |
| [AS50616](https://asrank.caida.org/asns/50616) | 0.3 | 0.0 | 0.5% | 38 |
| [AS198279](https://asrank.caida.org/asns/198279) | 0.1 | 0.1 | 0.4% | 31 |
| [AS42313](https://asrank.caida.org/asns/42313) | 0.8 | 0.0 | 2.1% | 27 |

By country, **HR** contributes the most to RTT with a mean of 2.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 2.7 | 1.0 | 21,208 |
| AL | 5.1 | 0.0 | 11,582 |
| ME | 3.0 | 3.3 | 8,455 |
| IT | 9.4 | 10.1 | 4,997 |
| RS | 7.2 | 7.4 | 2,737 |
| AT | 11.1 | 11.8 | 1,822 |
| BG | 6.4 | 5.9 | 1,713 |
| DE | 9.5 | 9.3 | 1,551 |

### April 2026

The single largest RTT contributor is **AS8585**, adding a mean of **6.0 ms** per traceroute (17.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 6.0 | 5.4 | 17.6% | 23,336 |
| [AS5391](https://asrank.caida.org/asns/5391) | 9.9 | 11.2 | 26.9% | 22,992 |
| [AS174](https://asrank.caida.org/asns/174) | 20.4 | 15.5 | 50.9% | 22,092 |
| [AS35047](https://asrank.caida.org/asns/35047) | 10.7 | 1.0 | 28.2% | 14,320 |
| [AS1273](https://asrank.caida.org/asns/1273) | 27.6 | 31.8 | 50.1% | 4,100 |
| [AS1299](https://asrank.caida.org/asns/1299) | 47.6 | 37.2 | 80.6% | 1,390 |
| [AS3257](https://asrank.caida.org/asns/3257) | 7.3 | 6.0 | 30.7% | 541 |
| [AS198279](https://asrank.caida.org/asns/198279) | 0.3 | 0.2 | 0.8% | 485 |
| [AS42313](https://asrank.caida.org/asns/42313) | 1.5 | 0.2 | 3.5% | 317 |
| [AS3356](https://asrank.caida.org/asns/3356) | 17.4 | 14.5 | 46.1% | 248 |

By country, **HR** contributes the most to RTT with a mean of 2.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 2.9 | 1.3 | 104,904 |
| AL | 5.5 | 0.1 | 65,192 |
| ME | 3.0 | 1.5 | 46,981 |
| RS | 7.2 | 7.0 | 21,932 |
| BG | 8.5 | 6.9 | 10,617 |
| IT | 9.6 | 0.5 | 8,534 |
| AT | 10.0 | 10.7 | 2,131 |
| DE | 9.9 | 8.8 | 1,071 |

### May 2026

The single largest RTT contributor is **AS8585**, adding a mean of **6.2 ms** per traceroute (20.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 6.2 | 5.2 | 20.9% | 39,182 |
| [AS5391](https://asrank.caida.org/asns/5391) | 9.6 | 10.5 | 29.6% | 37,768 |
| [AS174](https://asrank.caida.org/asns/174) | 17.0 | 13.0 | 92.8% | 34,676 |
| [AS35047](https://asrank.caida.org/asns/35047) | 10.0 | 1.0 | 32.6% | 18,006 |
| [AS1273](https://asrank.caida.org/asns/1273) | 25.2 | 27.1 | 54.1% | 7,640 |
| [AS1299](https://asrank.caida.org/asns/1299) | 36.6 | 34.6 | 73.9% | 3,765 |
| [AS3257](https://asrank.caida.org/asns/3257) | 14.2 | 6.2 | 968.8% | 1,411 |
| [AS198279](https://asrank.caida.org/asns/198279) | 0.5 | 0.3 | 1.5% | 1,257 |
| [AS42313](https://asrank.caida.org/asns/42313) | 1.1 | 0.0 | 2.7% | 1,185 |
| [AS9009](https://asrank.caida.org/asns/9009) | 0.0 | 0.0 | 0.0% | 933 |

By country, **HR** contributes the most to RTT with a mean of 2.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 2.9 | 1.2 | 173,976 |
| AL | 6.0 | 0.0 | 91,970 |
| ME | 3.0 | 1.3 | 79,572 |
| RS | 7.2 | 7.0 | 34,558 |
| BG | 7.5 | 6.5 | 22,857 |
| IT | 7.2 | 0.4 | 15,233 |
| AT | 11.3 | 14.6 | 4,648 |
| US | 6.1 | 0.2 | 2,362 |

### June 2026

The single largest RTT contributor is **AS8585**, adding a mean of **6.2 ms** per traceroute (22.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 6.2 | 5.1 | 22.7% | 27,341 |
| [AS5391](https://asrank.caida.org/asns/5391) | 9.5 | 7.8 | 30.7% | 25,678 |
| [AS174](https://asrank.caida.org/asns/174) | 37.1 | 13.1 | 129.5% | 20,240 |
| [AS35047](https://asrank.caida.org/asns/35047) | 9.2 | 1.0 | 32.3% | 9,161 |
| [AS1299](https://asrank.caida.org/asns/1299) | 47.4 | 40.2 | 85.7% | 4,772 |
| [AS1273](https://asrank.caida.org/asns/1273) | 23.4 | 20.3 | 47.8% | 3,926 |
| [AS42313](https://asrank.caida.org/asns/42313) | 1.4 | 0.0 | 3.7% | 1,393 |
| [AS198279](https://asrank.caida.org/asns/198279) | 0.6 | 0.3 | 1.6% | 1,257 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.0 | 0.7 | 7.8% | 907 |
| [AS3257](https://asrank.caida.org/asns/3257) | 12.9 | 6.2 | 37.5% | 857 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 1.1 | 121,706 |
| ME | 3.0 | 1.2 | 56,770 |
| AL | 24.6 | 0.1 | 55,543 |
| RS | 7.3 | 7.1 | 20,733 |
| BG | 6.6 | 6.0 | 15,111 |
| IT | 9.0 | 7.9 | 11,590 |
| AT | 7.2 | 0.3 | 5,270 |
| DE | 3.9 | 0.0 | 3,257 |

### July 2026

The single largest RTT contributor is **AS8585**, adding a mean of **5.9 ms** per traceroute (21.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 5.9 | 5.1 | 21.9% | 18,884 |
| [AS5391](https://asrank.caida.org/asns/5391) | 9.2 | 6.5 | 26.4% | 17,305 |
| [AS174](https://asrank.caida.org/asns/174) | 21.4 | 16.2 | 59.3% | 13,094 |
| [AS1273](https://asrank.caida.org/asns/1273) | 21.1 | 18.6 | 41.1% | 3,679 |
| [AS35047](https://asrank.caida.org/asns/35047) | 12.4 | 1.0 | 35.5% | 3,172 |
| [AS1299](https://asrank.caida.org/asns/1299) | 47.8 | 45.9 | 89.3% | 2,964 |
| [AS42313](https://asrank.caida.org/asns/42313) | 2.0 | 0.7 | 5.1% | 1,608 |
| [AS3356](https://asrank.caida.org/asns/3356) | 15.8 | 15.1 | 41.4% | 1,177 |
| [AS198279](https://asrank.caida.org/asns/198279) | 1.3 | 0.2 | 3.1% | 1,098 |
| [AS50616](https://asrank.caida.org/asns/50616) | 0.5 | 0.0 | 0.8% | 712 |

By country, **HR** contributes the most to RTT with a mean of 3.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.8 | 1.1 | 82,750 |
| ME | 2.9 | 1.2 | 39,003 |
| AL | 23.7 | 0.2 | 32,011 |
| RS | 7.6 | 7.3 | 13,474 |
| BG | 7.2 | 6.4 | 11,058 |
| IT | 9.4 | 1.9 | 5,830 |
| AT | 2.5 | 0.0 | 3,883 |
| DE | 3.6 | 0.0 | 2,452 |

### August 2026

The single largest RTT contributor is **AS8585**, adding a mean of **1.2 ms** per traceroute (5.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 1.2 | 1.0 | 5.4% | 13,942 |
| [AS5391](https://asrank.caida.org/asns/5391) | 10.7 | 9.5 | 29.2% | 12,790 |
| [AS174](https://asrank.caida.org/asns/174) | 20.0 | 14.1 | 54.2% | 9,609 |
| [AS35047](https://asrank.caida.org/asns/35047) | 4.3 | 1.2 | 12.3% | 3,276 |
| [AS1273](https://asrank.caida.org/asns/1273) | 19.4 | 7.1 | 40.9% | 3,017 |
| [AS1299](https://asrank.caida.org/asns/1299) | 46.2 | 42.6 | 83.3% | 2,560 |
| [AS50973](https://asrank.caida.org/asns/50973) | 9.8 | 11.8 | 22.5% | 1,751 |
| [AS42313](https://asrank.caida.org/asns/42313) | 4.8 | 2.2 | 12.7% | 1,351 |
| [AS198279](https://asrank.caida.org/asns/198279) | 1.6 | 0.8 | 4.0% | 1,173 |
| [AS50616](https://asrank.caida.org/asns/50616) | 0.5 | 0.0 | 0.7% | 1,048 |

By country, **HR** contributes the most to RTT with a mean of 2.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 2.9 | 1.1 | 60,233 |
| AL | 9.9 | 2.6 | 35,233 |
| ME | 2.7 | 1.0 | 14,832 |
| RS | 5.8 | 5.7 | 9,993 |
| BG | 4.0 | 0.3 | 8,604 |
| IT | 8.1 | 2.6 | 4,511 |
| AT | 25.2 | 34.6 | 2,225 |
| DE | 8.9 | 0.0 | 1,421 |

### September 2026

The single largest RTT contributor is **AS8585**, adding a mean of **3.8 ms** per traceroute (14.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 3.8 | 5.0 | 14.3% | 38,353 |
| [AS5391](https://asrank.caida.org/asns/5391) | 10.1 | 9.4 | 29.8% | 35,915 |
| [AS174](https://asrank.caida.org/asns/174) | 21.7 | 14.1 | 62.9% | 26,546 |
| [AS35047](https://asrank.caida.org/asns/35047) | 6.5 | 1.1 | 18.6% | 10,879 |
| [AS1299](https://asrank.caida.org/asns/1299) | 43.0 | 41.7 | 83.4% | 7,351 |
| [AS1273](https://asrank.caida.org/asns/1273) | 22.7 | 20.2 | 47.7% | 5,600 |
| [AS42313](https://asrank.caida.org/asns/42313) | 3.3 | 1.2 | 9.3% | 2,797 |
| [AS198279](https://asrank.caida.org/asns/198279) | 2.0 | 0.7 | 5.6% | 2,648 |
| [AS6821](https://asrank.caida.org/asns/6821) | 2.9 | 1.9 | 7.7% | 2,142 |
| [AS50973](https://asrank.caida.org/asns/50973) | 7.1 | 9.6 | 15.9% | 2,006 |

By country, **HR** contributes the most to RTT with a mean of 4.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 4.1 | 1.3 | 158,370 |
| AL | 9.4 | 0.4 | 87,130 |
| ME | 2.1 | 1.1 | 73,507 |
| RS | 6.8 | 6.5 | 27,999 |
| BG | 5.5 | 4.8 | 19,501 |
| IT | 7.6 | 1.4 | 12,591 |
| DE | 4.2 | 0.0 | 4,075 |
| MK | 3.6 | 2.1 | 3,196 |

### October 2026

The single largest RTT contributor is **AS8585**, adding a mean of **5.7 ms** per traceroute (18.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 5.7 | 5.0 | 18.9% | 49,483 |
| [AS5391](https://asrank.caida.org/asns/5391) | 10.1 | 9.6 | 28.8% | 46,719 |
| [AS174](https://asrank.caida.org/asns/174) | 20.2 | 15.9 | 54.5% | 35,734 |
| [AS35047](https://asrank.caida.org/asns/35047) | 10.5 | 1.0 | 25.7% | 15,624 |
| [AS1299](https://asrank.caida.org/asns/1299) | 43.3 | 41.8 | 85.8% | 9,064 |
| [AS1273](https://asrank.caida.org/asns/1273) | 24.9 | 30.6 | 51.2% | 6,443 |
| [AS198279](https://asrank.caida.org/asns/198279) | 1.7 | 0.5 | 4.4% | 2,927 |
| [AS42313](https://asrank.caida.org/asns/42313) | 1.9 | 0.1 | 5.1% | 2,902 |
| [AS6821](https://asrank.caida.org/asns/6821) | 3.4 | 1.8 | 8.4% | 2,390 |
| [AS3257](https://asrank.caida.org/asns/3257) | 14.4 | 13.0 | 35.7% | 1,689 |

By country, **HR** contributes the most to RTT with a mean of 4.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 4.4 | 3.1 | 183,896 |
| ME | 2.4 | 1.1 | 138,297 |
| AL | 8.3 | 0.2 | 109,167 |
| RS | 7.6 | 7.4 | 36,877 |
| BG | 7.3 | 6.5 | 23,637 |
| IT | 7.8 | 5.0 | 14,793 |
| DE | 5.0 | 0.0 | 6,008 |
| MK | 4.0 | 1.9 | 2,998 |

### November 2026

The single largest RTT contributor is **AS8585**, adding a mean of **1.4 ms** per traceroute (5.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 1.4 | 1.0 | 5.4% | 41,275 |
| [AS5391](https://asrank.caida.org/asns/5391) | 10.7 | 9.4 | 32.9% | 38,969 |
| [AS174](https://asrank.caida.org/asns/174) | 21.9 | 14.2 | 63.7% | 26,783 |
| [AS35047](https://asrank.caida.org/asns/35047) | 6.6 | 1.0 | 18.9% | 17,243 |
| [AS1299](https://asrank.caida.org/asns/1299) | 42.1 | 39.6 | 81.1% | 5,987 |
| [AS1273](https://asrank.caida.org/asns/1273) | 27.7 | 22.4 | 55.3% | 5,519 |
| [AS3320](https://asrank.caida.org/asns/3320) | 9.1 | 6.5 | 18.9% | 5,297 |
| [AS198279](https://asrank.caida.org/asns/198279) | 7.5 | 0.9 | 25.2% | 4,281 |
| [AS50973](https://asrank.caida.org/asns/50973) | 6.0 | 8.5 | 14.1% | 4,033 |
| [AS42313](https://asrank.caida.org/asns/42313) | 3.6 | 2.7 | 10.7% | 3,017 |

By country, **HR** contributes the most to RTT with a mean of 2.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 2.6 | 1.1 | 182,342 |
| AL | 8.4 | 1.1 | 120,337 |
| ME | 1.3 | 1.0 | 44,276 |
| RS | 5.7 | 5.7 | 28,208 |
| DE | 14.0 | 4.9 | 14,098 |
| AT | 4.1 | 1.7 | 12,817 |
| BG | 5.7 | 5.5 | 11,578 |
| IT | 5.6 | 0.5 | 9,414 |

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

